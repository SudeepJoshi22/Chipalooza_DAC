"""Design description + ngspice deck writer.

A design is any subcircuit. Its YAML file maps the subcircuit's ports onto the bench's standard nets, which are
the proposal's top-level pins (rdac12_proposal.tex, v3):

  supplies : avdd avss dvdd dvss          reference : vrefh          bias : ibias
  digital  : d0 .. d{N-1}  ena  ref_sel  buf_byp  tst0 tst1 tst2
  outputs  : out  out_unbuf               probes    : probe_<name>  (any internal node you want recorded)

A core-only exploration schematic maps just what it has (e.g. vdd->avdd, vss->avss, vref->vrefh, b{i}->d{i},
out->out). Nets that are not mapped get no source. Anything else must be listed under fixed_nets.
"""
import os, re
import yaml

STD_NETS = ['avdd', 'avss', 'dvdd', 'dvss', 'vrefh', 'ibias', 'ena', 'ref_sel', 'buf_byp',
            'tst0', 'tst1', 'tst2', 'out', 'out_unbuf']
CONTROL_NETS = ['ena', 'ref_sel', 'buf_byp', 'tst0', 'tst1', 'tst2']

# typical conditions from the proposal: tt, avdd 3.3 V, dvdd 1.8 V, 27 C, ref_sel 0, ibias 10 uA
DEFAULT_COND = dict(corner='tt', temp=27.0, avdd=3.3, dvdd=1.8, vrefh=None, ref_sel=0, ena=1, buf_byp=0, tst=0,
                    ibias=10e-6, load_r=100e3, load_to='gnd', load_c=30e-12, mc_seed=None)

SPICEINIT = """* written by bench/dacbench/deck.py; ngspice reads .spiceinit from the deck's folder
* (settings from $PDK_ROOT/sky130A/libs.tech/ngspice/spinit EXCEPT 'option klu': with KLU every DC point of the
*  r2r12 sweep failed Newton and fell back to source stepping, 15x slower, tested 2026-12-02 on ngspice-47)
set ngbehavior=hsa
set skywaterpdk
set ng_nomodcheck
set enable_noisy_r
set num_threads=%d
option noinit
"""


class Design:
    def __init__(self, path):
        self.path = os.path.abspath(path)
        self.dir = os.path.dirname(self.path)
        c = yaml.safe_load(open(path))
        self.cfg = c
        self.name = c['name']
        self.nbits = int(c.get('nbits', 12))
        self.subckt = c['subckt']
        self.netlist = self._abs(c['netlist'])
        self.schematic = self._abs(c['schematic']) if c.get('schematic') else None
        self.logic_supply = c.get('logic_supply', 'dvdd')
        if self.logic_supply not in ('dvdd', 'avdd'):
            raise ValueError('logic_supply must be dvdd or avdd')
        self.fixed = c.get('fixed_nets', {}) or {}
        # extra SPICE files the netlist needs (e.g. standard-cell models); $VARS expanded, relative to the YAML
        self.includes = [self._abs(os.path.expandvars(p)) for p in (c.get('includes') or [])]
        self.ibias = c.get('ibias')                   # {direction: into_dut | out_of_dut}
        self.lib = c.get('pdk_lib', '/foss/pdks/sky130A/libs.tech/combined/sky130.lib.spice')
        self.results = self._abs(c.get('results', 'results'))
        if not os.path.exists(self.netlist):
            # only 'bench.py netlist' can work on a design that has no netlist yet
            self.ports, self.port_net, self.nets = None, {}, set()
            return
        self.ports = self._read_ports()
        self.port_net = self._map_ports(c['port_map'])
        self.nets = set(self.port_net.values()) - {'nc'}
        for n in ('avdd', 'avss'):
            if n not in self.nets:
                raise ValueError('%s: port_map must provide %s' % (path, n))
        if not any(n in self.nets for n in ('out', 'out_unbuf')):
            raise ValueError('%s: no output mapped (out or out_unbuf)' % path)

    def _abs(self, p):
        return p if os.path.isabs(p) else os.path.normpath(os.path.join(self.dir, p))

    def _read_ports(self):
        txt = open(self.netlist).read().replace('\n+', ' ')
        m = re.search(r'^\.subckt\s+%s\s+(.*)$' % re.escape(self.subckt), txt, re.M | re.I)
        if not m:
            raise ValueError('subckt %s not found in %s' % (self.subckt, self.netlist))
        return [p for p in m.group(1).split() if '=' not in p]

    def _map_ports(self, pm):
        """port_map entries are exact names or patterns with {i} (bit index 0..nbits-1)."""
        out = {}
        for port in self.ports:
            hit = None
            for k, val in pm.items():
                if '{i}' in k:
                    mm = re.fullmatch(re.escape(k).replace(r'\{i\}', r'(\d+)'), port)
                    if mm:
                        hit = val.replace('{i}', mm.group(1))
                elif k == port:
                    hit = val
            if hit is None:
                raise ValueError('port %s of %s is not in port_map' % (port, self.subckt))
            ok = hit in STD_NETS or re.fullmatch(r'd\d+', hit) or hit.startswith('probe_') or hit in self.fixed or hit == 'nc'
            if not ok:
                raise ValueError('port %s maps to unknown net %s' % (port, hit))
            out[port] = hit
        bits = sorted(int(n[1:]) for n in out.values() if re.fullmatch(r'd\d+', n))
        if bits != list(range(self.nbits)):
            raise ValueError('data bits mapped: %s, expected d0..d%d' % (bits, self.nbits - 1))
        return out

    def has(self, net):
        return net in self.nets

    def vref(self, cond):
        """reference the ideal transfer uses: avdd if ref_sel=0 (or no vrefh pin), else vrefh"""
        vrefh = cond['vrefh'] if cond['vrefh'] is not None else cond['avdd']
        if self.has('ref_sel'):
            return vrefh if cond['ref_sel'] else cond['avdd']
        return vrefh if self.has('vrefh') else cond['avdd']

    def probes(self):
        return sorted(n for n in self.nets if n.startswith('probe_'))


def full_cond(**kw):
    """DEFAULT_COND updated with kw. Pass only what you want to change (None is a real value: no load, no seed)."""
    c = dict(DEFAULT_COND)
    for k, v in kw.items():
        if k not in c:
            raise KeyError('unknown condition %s' % k)
        c[k] = v
    return c


def _common(d, cond, title):
    """header, models, supplies, controls, DUT and load. Returns (lines, logic voltage)."""
    vl = cond[d.logic_supply]
    vrefh = cond['vrefh'] if cond['vrefh'] is not None else cond['avdd']
    corner = cond['corner'] + ('_mm' if cond['mc_seed'] else '')
    L = ['* %s' % title,
         '.lib %s %s' % (d.lib, corner)]
    if cond['mc_seed']:
        L.append('.option seed=%d' % cond['mc_seed'])
    L += ['.temp %g' % cond['temp']] + ['.include %s' % p for p in d.includes] + ['.include %s' % d.netlist,
          'Vavdd avdd 0 %g' % cond['avdd'], 'Vavss avss 0 0']
    if d.has('dvdd') or d.logic_supply == 'dvdd':
        L.append('Vdvdd dvdd 0 %g' % cond['dvdd'])
    if d.has('dvss'):
        L.append('Vdvss dvss 0 0')
    if d.has('vrefh'):
        L.append('Vvrefh vrefh 0 %g' % vrefh)
    tst = int(cond['tst'])
    ctrl = dict(ena=cond['ena'], ref_sel=cond['ref_sel'], buf_byp=cond['buf_byp'],
                tst0=tst & 1, tst1=(tst >> 1) & 1, tst2=(tst >> 2) & 1)
    for n in CONTROL_NETS:
        if d.has(n):
            L.append('V%s %s 0 %g' % (n, n, vl * ctrl[n]))
    if d.has('ibias'):
        # checked here, not when the design loads, so a new design can be netlisted before the direction is decided
        if not d.ibias or d.ibias.get('direction') not in ('into_dut', 'out_of_dut'):
            raise ValueError("ibias is mapped: set ibias: {direction: into_dut | out_of_dut} in %s" % d.path)
        # the harness bias source has its own supply, so its current is not counted in the DUT's avdd current
        if d.ibias['direction'] == 'into_dut':
            L.append('Vibsup ibsup 0 %g' % cond['avdd'])
            L.append('Iibias ibsup ibias %g' % cond['ibias'])     # SPICE: current flows n+ -> source -> n-
        else:
            L.append('Iibias ibias 0 %g' % cond['ibias'])
    for n, val in d.fixed.items():
        L.append('Vfix_%s %s 0 %g' % (n, n, float(val)))
    # 'nc' = no connect: the pin gets its own node and nothing else
    L.append('Xdut %s %s' % (' '.join('nc_' + p if d.port_net[p] == 'nc' else d.port_net[p] for p in d.ports), d.subckt))
    return L, vl


def _load(d, cond, node):
    if cond['load_r'] is None and not cond['load_c']:
        return []
    L = []
    if cond['load_r'] is not None:
        if cond['load_to'] == 'mid':
            L.append('Vmid lmid 0 %g' % (cond['avdd'] / 2))
            to = 'lmid'
        else:
            to = '0'
        L.append('Rload %s %s %g noisy=0' % (node, to, cond['load_r']))   # the bench load is not DAC noise
    if cond['load_c']:
        L.append('Cload %s 0 %g' % (node, cond['load_c']))
    return L


def _saves(d, node, extra=()):
    s = ['v(%s)' % node] + ['v(%s)' % p for p in d.probes()] + list(extra)
    s.append('i(Vavdd)')
    if d.has('dvdd') or d.logic_supply == 'dvdd':
        s.append('i(Vdvdd)')
    if d.has('vrefh'):
        s.append('i(Vvrefh)')
    return s


def _control(saves, out_txt, raw):
    L = ['.control', 'set wr_singlescale', 'set wr_vecnames', 'set filetype=ascii', 'run',
         'wrdata %s %s' % (out_txt, ' '.join(saves))]
    if raw:
        L += ['set filetype=binary', 'write %s' % out_txt.replace('.txt', '.raw')]
    L += ['.endc', '.end']
    return L


def bit_sources_dc(d, vl):
    """bit k of the swept code. +0.25 guards against v(code) landing at 2^k - 1e-12."""
    return ['Bd%d d%d 0 V = %g*(floor((v(code)+0.25)/%d) - 2*floor((v(code)+0.25)/%d))'
            % (k, k, vl, 2 ** k, 2 ** (k + 1)) for k in range(d.nbits)]


# One XSPICE event-driven instance, connected to nothing else. With 'ngbehavior=hsa' (needed by the PDK) ngspice solves
# every .dc point from scratch (src/spicelib/analysis/dctrcurv.c: 'if (newcompat.hs) CKTop(... MODEINITJCT ...)'). When
# the deck contains an event-driven instance it takes the other branch and starts each point from the previous solution.
# Same results, far fewer iterations (checked on ngspice-47 2026-12-26: golden tests unchanged).
WARM_START = ['Vevt_dummy evt_a 0 0',
              'aevt_adc [evt_a] [evt_d] evt_adc_m', '.model evt_adc_m adc_bridge(in_low=0.4 in_high=0.6)',
              'aevt_inv evt_d evt_q evt_inv_m', '.model evt_inv_m d_inverter(rise_delay=1n fall_delay=1n)']


def static_deck(d, cond, node, lo, hi, step, raw=False):
    L, vl = _common(d, cond, '%s static %s' % (d.name, node))
    L += _load(d, cond, node) + WARM_START
    L += ['Vcode code 0 0'] + bit_sources_dc(d, vl)
    L.append('.dc Vcode %d %d %d' % (lo, hi, step))
    sv = _saves(d, node, ['v(code)'])
    if not raw:
        L.append('.save ' + ' '.join(sv))
    return L + _control(sv, 'data.txt', raw)


def _pwl(v0, v1, t1, tr):
    return 'PWL(0 %g %g %g %g %g)' % (v0, t1, v0, t1 + tr, v1)


def step_deck(d, cond, node, c0, c1, t0, tstop, tmax, skew=0.0, trise=1e-9, raw=False):
    """code step c0 -> c1 at t0. Falling bits switch at t0, rising bits at t0+skew (worst-case major-carry glitch).
    The transient starts from the DC operating point at code c0 (no 'uic')."""
    L, vl = _common(d, cond, '%s step %d->%d %s' % (d.name, c0, c1, node))
    L += _load(d, cond, node)
    for k in range(d.nbits):
        b0, b1 = (c0 >> k) & 1, (c1 >> k) & 1
        t1 = t0 + (0 if b0 > b1 else skew)
        L.append('Vd%d d%d 0 %s' % (k, k, _pwl(vl * b0, vl * b1, t1, trise)))
    L.append('.tran %g %g 0 %g' % (tmax, tstop, tmax))
    sv = _saves(d, node)
    if not raw:
        L.append('.save ' + ' '.join(sv))
    return L + _control(sv, 'data.txt', raw)


def wake_deck(d, cond, node, code, t0, tstop, tmax, trise=1e-9, raw=False):
    """ena 0 -> 1 at t0 with a fixed code."""
    if not d.has('ena'):
        raise ValueError('design has no ena pin')
    c = dict(cond, ena=0)
    L, vl = _common(d, c, '%s wake-up code %d %s' % (d.name, code, node))
    L = [x for x in L if not x.startswith('Vena ')]
    L.append('Vena ena 0 %s' % _pwl(0, vl, t0, trise))
    L += _load(d, cond, node)
    for k in range(d.nbits):
        L.append('Vd%d d%d 0 %g' % (k, k, vl * ((code >> k) & 1)))
    L.append('.tran %g %g 0 %g' % (tmax, tstop, tmax))
    sv = _saves(d, node)
    if not raw:
        L.append('.save ' + ' '.join(sv))
    return L + _control(sv, 'data.txt', raw)


def noise_deck(d, cond, node, code, f_lo, f_hi, ppd=50):
    L, vl = _common(d, cond, '%s noise code %d %s' % (d.name, code, node))
    L += _load(d, cond, node)
    for k in range(d.nbits):
        L.append('Vd%d d%d 0 %g' % (k, k, vl * ((code >> k) & 1)))
    L = [x + ' AC 1' if x.startswith('Vavdd ') else x for x in L]   # noise needs an input source with an AC value
    L.append('.option sparse')          # ngspice-47: .noise is not supported with KLU; keep sparse even if KLU is set
    L += ['.control', 'set wr_singlescale', 'set wr_vecnames', 'set filetype=ascii',
          'noise v(%s) Vavdd dec %d %g %g' % (node, ppd, f_lo, f_hi),
          'setplot noise1', 'wrdata data.txt onoise_spectrum',
          'setplot noise2', 'echo "onoise_total $&onoise_total" > total.txt',
          'op', 'wrdata op.txt v(%s)' % node,
          '.endc', '.end']
    return L


def idd_deck(d, cond, code):
    """supply currents at a fixed code, unloaded, with ena = 0 and ena = 1 (if the design has ena)."""
    c = dict(cond, load_r=None, load_c=0)
    L, vl = _common(d, c, '%s supply current code %d' % (d.name, code))
    for k in range(d.nbits):
        L.append('Vd%d d%d 0 %g' % (k, k, vl * ((code >> k) & 1)))
    node = 'out' if d.has('out') else 'out_unbuf'
    if d.has('ena'):
        L.append('.dc Vena 0 %g %g' % (vl, vl))
    else:
        L.append('Vdummy dummy 0 0')
        L.append('.dc Vdummy 0 0 1')
    sv = _saves(d, node)
    L.append('.save ' + ' '.join(sv))
    return L + _control(sv, 'data.txt', False)
