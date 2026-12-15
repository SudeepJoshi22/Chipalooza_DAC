#!/usr/bin/env python3
"""Behavioural netlists of the proposal's candidate architectures, for the bench (bench/README.md).

A design YAML under designs/explore/ holds the usual bench keys plus a 'beh:' section. This script turns 'beh:' into
an ngspice subcircuit with the proposal v3 pinout and writes it to the YAML's 'netlist:' path. The bench then runs it
like any schematic (static, settle, glitch, wake, noise, idd, pvt, mc, report).

    python3 explore/gen_beh.py designs/explore/archA.yaml [more.yaml ...]

Candidates (proposal v3, section "Architectures under evaluation"):
  A  2^nc coarse string -> buffers A (even taps) / B (odd taps), leapfrog -> 2^nf fine string -> output buffer
  B  same coarse stage and buffers -> nf-bit voltage-mode R-2R between the buffer outputs, roles swap on odd
     segments (as model/arch.py) -> output buffer
  C  current steering: 2^nu - 1 unary cells (weight 2^nb) + nb binary cells into a load resistor -> output buffer;
     unit current = Vref / (4096 * r_load), so the output is ratiometric and the gain is a resistor ratio

What each block does, and which parameter is which budget item, is in explore/README.md. Every parameter defaults to
ideal (buffers: a0 = 1e7, i.e. a 1e-7 gain error) except coarse.r_unit, fine.r_unit and cells.r_load, which have no
neutral value and must be set. Switches are ideal conductances (1 mohm / 1e15 ohm, no charge injection, no
break-before-make); their resistance, where it matters, is the r_on parameter, an ordinary (noisy) resistor.

Monte Carlo: random terms are multiplied by mm_on, which explore/nopdk.lib sets to 1 only in the *_mm corner sections
that the bench uses for 'mc' runs. Each random term is drawn per instance with agauss() and seeded by the bench's
'.option seed', so 'mc -n 200' gives 200 different chips and nominal runs stay nominal.
"""
import math, os, sys
import yaml

NBITS = 12

DEFAULTS = {
    'arch': None,                     # A | B | C
    'split': None,                    # A/B: [coarse bits, fine bits]; C: [unary bits, binary bits]; sum = 12
    'ibias_load': 100.0e+3,           # ohm, ibias pin to avss (the harness pushes ibias into it)
    'logic': {'delay': 0.0,           # s, delay from a d pin to its switches (level shifter + decoder), all bits
              'delay_per_bit': None},  # list of 12 values (s), d0..d11, overrides 'delay' (skew -> glitch)
    'ref': {'r_on': 0.0},             # ohm, avdd/vrefh select switch + pin + wiring, in series with the string (A/B)
    'coarse': {'r_unit': None,        # ohm, one coarse resistor
               'sigma': 0.0,          # relative 1-sigma mismatch of one unit (MC only)
               'grad': 0.0,           # linear gradient, total relative change from bottom to top of the string
               'r_on': 0.0,           # ohm, switch tree from the selected tap to its buffer (one resistor per bus)
               'c_bus': 0.0,          # F, capacitance of each buffer-input bus (switch tree + buffer input)
               'c_tap': 0.0},         # F, capacitance on each coarse tap node
    'fine': {'r_unit': None,          # ohm, fine string resistor (A) or the R of the R-2R (B; 2R = two units)
             'sigma': 0.0,            # relative 1-sigma mismatch of one unit (MC only)
             'r_on': 0.0,             # ohm, A: fine switch tree to the output node; B: each leg switch
             'sigma_ron': 0.0,        # B: relative 1-sigma mismatch of the leg switch resistance (MC only)
             'c_bus': 0.0,            # F, A: output bus of the fine mux; B: ladder output node
             'c_tap': 0.0},           # F, capacitance on each fine string node (A)
    # buffers (explore/README.md): vos (V), a0 dc gain, gbw (Hz), sr (V/s), vhr/vfr output headroom to vdd/vss (V),
    # rout closed-loop output resistance (ohm), rn input noise resistance (ohm), iq supply current (A)
    'buf_in': {'vos_a': 0.0, 'vos_b': 0.0, 'sigma_vos': 0.0, 'a0': 1.0e+7, 'gbw': 1.0e+9, 'sr': 1.0e+9,
               'vhr': 0.0, 'vfr': 0.0, 'rout': 1.0e-3, 'rn': 1.0e-3, 'iq': 0.0},
    'buf_out': {'vos': 0.0, 'sigma_vos': 0.0, 'a0': 1.0e+7, 'gbw': 1.0e+9, 'sr': 1.0e+9,
                'vhr': 0.0, 'vfr': 0.0, 'rout': 1.0e-3, 'rn': 1.0e-3, 'iq': 0.0},
    'cells': {'r_load': None,         # ohm, C: load resistor (full scale = Vref when the cells are exact)
              'ratio_err': 0.0,       # C: r_load / servo resistor - 1 (systematic gain error)
              'sigma_ratio': 0.0,     # C: relative 1-sigma of that ratio (MC only)
              'sigma_unit': 0.0,      # C: relative 1-sigma current mismatch of a 1-LSB unit (cells of W units: /sqrt(W))
              'grad': 0.0,            # C: linear gradient along the unary switching order, total relative change
              'r_out_unit': 0.0,      # ohm, C: output resistance of a 1-LSB unit cell when on (0 = infinite)
              'headroom': 0.0,        # V, C: cells lose current linearly when avdd - out < headroom (0 = never)
              'c_out': 0.0},          # F, C: capacitance on the summing node
    'test_path': {'r_on': 1.0},       # ohm, out_unbuf switch (on when buf_byp = 1)
}

BUF_SUBCKT = """
* buf_beh: behavioural unity-gain buffer, written as its closed-loop response (no high-gain loop inside, so the DC
* sweep converges in a few Newton steps):
*   DC     y = vin * a0/(1+a0), clipped to [vss+vfr, vdd-vhr] (output swing); vin includes rn's 4kT*rn noise
*   AC     first-order lag with pole at gbw (a unity follower of a one-pole amplifier), slew rate limited to sr
*   output closed-loop output resistance rout; sources load current from vdd; high impedance when en = 0
*   supply iq from vdd to vss when enabled
* The input offset is a DC source in front of the instance (written by gen_beh.py), so a random offset is drawn once.
* Note: ngspice pastes {a*b} into a B-source as (a)*(b) without outer brackets, hence the extra ( ) below.
.subckt buf_beh in out vdd vss en a0=1e7 gbw=1e9 sr=1e9 vhr=0 vfr=0 rout=1e-3 rn=1e-3 iq=0 cint=1p
Rn in inn {rn}
By y 0 V = v(en) * min(max(v(inn) * ({a0/(1+a0)}), v(vss) + ({vfr})), v(vdd) - ({vhr}))
Bgm 0 x I = ({sr*cint}) * tanh(({2*3.14159265358979*gbw*cint}) * (v(y) - v(x)) / ({sr*cint}))
Cint x 0 {cint}
Bout 0 out I = v(en) * (v(x) - v(out)) / ({rout})
Bsupo vdd 0 I = v(en) * max((v(x) - v(out)) / ({rout}), 0)
Rleak out vss 1e12 noisy=0
Bsup vdd vss I = v(en) * ({iq}) + 1e-12
.ends buf_beh
"""


def merged(beh):
    out = {}
    for k, v in DEFAULTS.items():
        if isinstance(v, dict):
            sub = dict(v)
            for kk, vv in (beh.get(k) or {}).items():
                if kk not in v:
                    raise KeyError('beh.%s.%s is not a known parameter (known: %s)' % (k, kk, ', '.join(v)))
                sub[kk] = vv
            out[k] = sub
        else:
            out[k] = beh.get(k, v)
    for k in beh:
        if k not in DEFAULTS:
            raise KeyError('beh.%s is not a known parameter' % k)
    return out


def num(x):
    return '%.12g' % float(x)


def rnd(nominal, sigma):
    """nominal, or nominal*(1 + mm_on*agauss(0, sigma, 1)): random per instance, only in *_mm corners"""
    if not sigma:
        return num(nominal)
    return '{%s*(1+mm_on*agauss(0,%s,1))}' % (num(nominal), num(sigma))


def window(node, k):
    """1 when v(node) == k (an integer), else 0"""
    return 'u(v(%s)-%s)-u(v(%s)-%s)' % (node, num(k - 0.5), node, num(k + 0.5))


def switch(name, a, b, ctl):
    """ideal switch between a and b (1 mohm on, 1e15 ohm off), on when the expression ctl is 1. A B-source conductance,
    not a SPICE 'sw' element: ngspice 42 linearises an 'on' sw switch as 'off' in .ac/.noise (seen 2026-12-12), and a
    B-source has no hysteresis state. Noiseless: a switch's resistance, when it matters, is an explicit resistor."""
    return 'B%s %s %s I = (v(%s)-v(%s))*(1e-15+(%s)*1e3)' % (name, a, b, a, b, ctl)


def series_r(name, a, b, r, sigma=0.0):
    """resistor a-b of value r (noisy, may be random); a 1 mohm resistor when r is 0"""
    return 'R%s %s %s %s' % (name, a, b, rnd(r, sigma) if r else '1e-3 noisy=0')


def bin_value(bits):
    """B-source expression for the integer formed by logic nodes bits[0] (LSB) .."""
    return ' + '.join('v(b%d)*%d' % (b, 2 ** i) for i, b in enumerate(bits))


def buf_inst(name, inp, out, en, p, vos):
    """offset source (systematic vos + random sigma_vos, drawn once per instance) in front of a buf_beh instance"""
    sig = p['sigma_vos']
    vos_expr = ('{%s+mm_on*agauss(0,%s,1)}' % (num(vos), num(sig))) if sig else num(vos)
    return ['Vos%s %s_os %s %s' % (name, name, inp, vos_expr),
            'X%s %s_os %s avdd avss %s buf_beh a0=%s gbw=%s sr=%s vhr=%s vfr=%s rout=%s rn=%s iq=%s'
            % (name, name, out, en, num(p['a0']), num(p['gbw']), num(p['sr']), num(p['vhr']),
               num(p['vfr']), num(p['rout']), num(p['rn']), num(p['iq']))]


def ports(arch):
    p = ['avdd', 'avss', 'dvdd', 'dvss', 'vrefh', 'ibias', 'ena', 'ref_sel', 'buf_byp'] + \
        ['d%d' % i for i in range(NBITS)] + ['out', 'out_unbuf']
    p += (['pva', 'pvb', 'pcore'] if arch in ('A', 'B') else ['pcore'])
    return p


def logic(P):
    L = ['* ---- logic: thresholds at dvdd/2 (ideal level shifters), optional per-bit delay',
         'Ben en 0 V = u(v(ena)-v(dvdd)/2)',
         'Brs rs 0 V = u(v(ref_sel)-v(dvdd)/2)',
         'Bby by 0 V = u(v(buf_byp)-v(dvdd)/2)',
         'Beo eno 0 V = v(en)*(1-v(by))']
    dl = P['logic']['delay_per_bit'] or [P['logic']['delay']] * NBITS
    if len(dl) != NBITS:
        raise ValueError('logic.delay_per_bit needs %d values' % NBITS)
    for k, td in enumerate(dl):
        if td and td > 0:
            # RC then re-threshold: 50 % crossing after td
            L += ['Bdx%d dx%d 0 V = u(v(d%d)-v(dvdd)/2)' % (k, k, k),
                  'Rdx%d dx%d dy%d 1k noisy=0' % (k, k, k),
                  'Cdx%d dy%d 0 %s' % (k, k, num(td / math.log(2) / 1e3)),
                  'Bb%d b%d 0 V = u(v(dy%d)-0.5)' % (k, k, k)]
        else:
            L.append('Bb%d b%d 0 V = u(v(d%d)-v(dvdd)/2)' % (k, k, k))
    return L


def coarse_and_buffers(P, nc, nf):
    c, bi = P['coarse'], P['buf_in']
    if not c['r_unit']:
        raise ValueError('set beh.coarse.r_unit (ohm): a design value with no neutral default')
    N = 2 ** nc
    L = ['* ---- reference select and enable, then ref.r_on in series, coarse string of %d units' % N,
         switch('ra', 'avdd', 'rsel', 'v(en)*(1-v(rs))'),
         switch('rv', 'vrefh', 'rsel', 'v(en)*v(rs)'),
         series_r('ref', 'rsel', 'rtop', P['ref']['r_on'])]
    node = lambda k: 'avss' if k == 0 else ('rtop' if k == N else 'c%d' % k)
    for i in range(N):
        pos = (i + 0.5) / N - 0.5
        L.append('Rc%d %s %s %s' % (i, node(i), node(i + 1), rnd(c['r_unit'] * (1 + c['grad'] * pos), c['sigma'])))
    if c['c_tap']:
        L += ['Cct%d %s avss %s' % (k, node(k), num(c['c_tap'])) for k in range(1, N)]
    seg_bits = list(range(nf, NBITS))
    L += ['* segment s = code >> %d; buffer A sits on the even tap of segment s, B on the odd tap (leapfrog)' % nf,
          'Bseg seg 0 V = ' + bin_value(seg_bits),
          'Bpar par 0 V = v(b%d)' % nf,
          'Bia ia 0 V = v(seg)+v(par)',
          'Bib ib 0 V = v(seg)+1-v(par)']
    L += ['* tap switches (ideal) -> switch-tree resistance coarse.r_on -> bus node with coarse.c_bus -> buffer']
    for k in range(0, N + 1, 2):
        L.append(switch('sa%d' % k, node(k), 'tapa', window('ia', k)))
    for k in range(1, N, 2):
        L.append(switch('sb%d' % k, node(k), 'tapb', window('ib', k)))
    L += [series_r('ona', 'tapa', 'busa', c['r_on']), series_r('onb', 'tapb', 'busb', c['r_on'])]
    if c['c_bus']:
        L += ['Cbusa busa avss %s' % num(c['c_bus']), 'Cbusb busb avss %s' % num(c['c_bus'])]
    L += ['* ---- inner buffers (vos_a / vos_b systematic, sigma_vos random per buffer)']
    L += buf_inst('bufa', 'busa', 'pva', 'en', bi, bi['vos_a'])
    L += buf_inst('bufb', 'busb', 'pvb', 'en', bi, bi['vos_b'])
    return L


def fine_string(P, nf):
    f = P['fine']
    if not f['r_unit']:
        raise ValueError('set beh.fine.r_unit (ohm): a design value with no neutral default')
    N = 2 ** nf
    node = lambda k: 'pva' if k == 0 else ('pvb' if k == N else 'f%d' % k)
    L = ['* ---- fine string of %d units between buffer A (node 0) and buffer B (node %d)' % (N, N)]
    for j in range(N):
        L.append('Rf%d %s %s %s' % (j, node(j), node(j + 1), rnd(f['r_unit'], f['sigma'])))
    if f['c_tap']:
        L += ['Cft%d %s avss %s' % (k, node(k), num(f['c_tap'])) for k in range(1, N)]
    L += ['* fine index from the lower buffer: f on even segments (A low), %d - f on odd segments (A high)' % N,
          'Bfc fc 0 V = ' + bin_value(list(range(nf))),
          'Bfi fi 0 V = (1-v(par))*v(fc) + v(par)*(%d-v(fc))' % N]
    for k in range(N + 1):
        L.append(switch('sf%d' % k, node(k), 'fmux', window('fi', k)))
    L.append(series_r('onf', 'fmux', 'pcore', f['r_on']))           # fine switch-tree resistance, then c_bus
    if f['c_bus']:
        L.append('Ccore pcore avss %s' % num(f['c_bus']))
    return L


def fine_r2r(P, nf):
    f = P['fine']
    if not f['r_unit']:
        raise ValueError('set beh.fine.r_unit (ohm): a design value with no neutral default')
    R, s = f['r_unit'], f['sigma']
    ron = f['r_on']
    L = ['* ---- %d-bit voltage-mode R-2R between the buffer outputs; 2R legs = two units; output = MSB node' % nf,
         '* leg i goes to the upper buffer when bit i = 1; upper is B on even segments, A on odd (roles swap);',
         '* the termination leg goes to the lower buffer. Each leg has its own switch pair (r_on, sigma_ron).']
    rn = lambda i: 'pcore' if i == nf - 1 else 'r%d' % i

    def leg(name, top, ctl_a):
        out = ['Rl%s1 %s lm%s %s' % (name, top, name, rnd(R, s)),
               'Rl%s2 lm%s l%s %s' % (name, name, name, rnd(R, s)),
               'B%sa c%sa 0 V = %s' % (name, name, ctl_a)]
        for side, buf, ctl in (('a', 'pva', 'v(c%sa)' % name), ('b', 'pvb', '1-v(c%sa)' % name)):
            out += [series_r('s%s%s' % (name, side), 'l' + name, 'x%s%s' % (name, side), ron, f['sigma_ron']),
                    switch('sw%s%s' % (name, side), 'x%s%s' % (name, side), buf, ctl)]
        return out
    L += leg('t', rn(0), '1-v(par)')                                   # termination: to the lower buffer
    for i in range(nf):
        L += leg('g%d' % i, rn(i), '1-(v(b%d)+v(par)-2*v(b%d)*v(par))' % (i, i))   # to A when bit XNOR par
    for i in range(nf - 1):
        L.append('Rser%d %s %s %s' % (i, rn(i), rn(i + 1), rnd(R, s)))
    if f['c_bus']:
        L.append('Ccore pcore avss %s' % num(f['c_bus']))
    return L


def current_steering(P, nu, nb):
    c = P['cells']
    if not c['r_load']:
        raise ValueError('set beh.cells.r_load (ohm): a design value with no neutral default')
    rl = c['r_load']
    lim = '1' if not c['headroom'] else 'min(1, max(0, (v(avdd)-v(pcore))/%s))' % num(c['headroom'])
    iu = 'v(vr)/%s' % num(4096 * rl)
    L = ['* ---- current steering: %d unary cells of weight %d (thermometer, switched in order 1..%d) + %d binary cells'
         % (2 ** nu - 1, 2 ** nb, 2 ** nu - 1, nb),
         '* unit current = Vref/(4096*r_load); cell of weight W: W*Iu*(1+error)*headroom factor + W*(avdd-out)/r_out_unit',
         'Bvr vr 0 V = v(en)*(v(rs)*v(vrefh) + (1-v(rs))*v(avdd))',
         'Bmsb msb 0 V = ' + bin_value(list(range(nb, NBITS)))]

    def cell(name, on, W, pos):
        # the cell's weight (with its random error) is a DC source, so the random draw happens once per cell
        err = c['sigma_unit'] / math.sqrt(W)
        gain = W * (1 + c['grad'] * pos)
        k = ('{%s*(1+mm_on*agauss(0,%s,1))}' % (num(gain), num(err))) if err else num(gain)
        g = (' + %s*(v(avdd)-v(pcore))' % num(W / c['r_out_unit'])) if c['r_out_unit'] else ''
        return ['Vw%s w%s 0 %s' % (name, name, k),
                'B%s avdd pcore I = v(en)*(%s)*(v(w%s)*%s*%s%s)' % (name, on, name, iu, lim, g)]
    nU = 2 ** nu - 1
    for j in range(1, nU + 1):
        L += cell('u%d' % j, 'u(v(msb)-%s)' % num(j - 0.5), 2 ** nb, (j - 0.5) / nU - 0.5)
    for i in range(nb):
        L += cell('bin%d' % i, 'v(b%d)' % i, 2 ** i, 0.0)
    L.append('Rload pcore avss %s' % rnd(rl * (1 + c['ratio_err']), c['sigma_ratio']))
    if c['c_out']:
        L.append('Cout pcore avss %s' % num(c['c_out']))
    return L


def netlist(cfg):
    P = merged(cfg.get('beh') or {})
    arch, split = P['arch'], P['split']
    if arch not in ('A', 'B', 'C'):
        raise ValueError('beh.arch must be A, B or C')
    if not split or len(split) != 2 or sum(split) != NBITS:
        raise ValueError('beh.split must be two numbers adding up to %d' % NBITS)
    name = cfg['subckt']
    L = ['* %s: behavioural candidate %s, split %s, written by explore/gen_beh.py from %s' % (name, arch, split,
                                                                                               cfg.get('_src', '?')),
         '* parameters: ' + yaml.safe_dump(P, default_flow_style=True, width=10000).strip(),
         BUF_SUBCKT,
         '.subckt %s %s' % (name, ' '.join(ports(arch)))]
    L += logic(P)
    if arch in ('A', 'B'):
        nc, nf = split
        L += coarse_and_buffers(P, nc, nf)
        L += fine_string(P, nf) if arch == 'A' else fine_r2r(P, nf)
    else:
        L += current_steering(P, *split)
    bo = P['buf_out']
    L += ['* ---- output buffer (off when buf_byp = 1) and the out_unbuf test switch']
    L += buf_inst('bufo', 'pcore', 'out', 'eno', bo, bo['vos'])
    L += [switch('st', 'pcore', 'tst', 'v(by)'),
          series_r('tst', 'tst', 'out_unbuf', P['test_path']['r_on']),
          'Rib ibias avss %s' % num(P['ibias_load']),
          '.ends %s' % name]
    return '\n'.join(L) + '\n'


def generate(yaml_path):
    cfg = yaml.safe_load(open(yaml_path))
    cfg['_src'] = os.path.relpath(yaml_path)
    out = cfg['netlist']
    if not os.path.isabs(out):
        out = os.path.join(os.path.dirname(os.path.abspath(yaml_path)), out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w').write(netlist(cfg))
    return out


if __name__ == '__main__':
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for p in sys.argv[1:]:
        print('wrote', generate(p))
