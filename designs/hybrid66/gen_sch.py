#!/usr/bin/env python3
"""Draws the 6+6 hybrid DAC (64-segment string + 6-bit R-2R) as wired xschem schematics, in two versions:
     hybrid66_nobuf.sch  string taps drive the ladder directly (low-R string, wide tap switches, 100k ladder)
     hybrid66.sch        the complete DAC: hybrid66_nobuf core + reference select + output buffer + bypass, v3 pins
     hybrid66_buf.sch    two own buffers (buf_inner) between string and ladder (20k ladder, shortened legs)
Run:  scripts/dk.sh designs/hybrid66 'python3 gen_sch.py'     All sizes are in the SIZES block below.
The generator overwrites the .sch/.sym files: after hand edits in xschem, do not run it again."""
import os, re, sys
X = os.path.expandvars('$PDK_ROOT/sky130A/libs.tech/xschem/')
DEVLIB = os.environ.get('XSCHEM_SHAREDIR', '/foss/tools/xschem/share/xschem') + '/xschem_library/'

# ------------------------------------------------------------------ SIZES (user decisions 2026-12-26, see README.md)
#   string unit: res_high_po W, L, units in series per segment;  tap_sw / leg_sw: number of parallel 8-bit switches
#   ladder: res_xhigh_po W, L (unit R), leg_dL = every 2R-leg unit is shorter by this much (absorbs the leg switch)
REF_SW = 100                                          # ref_sel switch, x 8-bit switch
SIZES = {
 'nobuf': dict(sW=14.5, sL=21.67, sN=1, tap_sw=20, W=1.0, L=45.0, leg_dL=0.0, leg_sw=4),
 'buf':   dict(sW=2.5, sL=31.2, sN=4, tap_sw=1, W=1.1, L=11.0, leg_dL=0.6, leg_sw=4),
}
if os.path.exists('calibrated.txt'):                  # L values that give the wanted ohms (calibrate.py)
    for l in open('calibrated.txt'):
        v, k, x = l.split(); SIZES[v][k] = float(x)


# ------------------------------------------------------------------ drawing helpers
def pins_of(sym):
    for base in ('', X, DEVLIB):
        if os.path.exists(base + sym):
            t = open(base + sym).read(); break
    else:
        sys.exit('symbol not found: ' + sym)
    out = {}
    for m in re.finditer(r'^B 5 (\S+) (\S+) (\S+) (\S+) \{name=([^\s}]+)', t, re.M):
        a = [float(q) for q in m.groups()[:4]]
        out[m.group(5)] = (round((a[0] + a[2]) / 2), round((a[1] + a[3]) / 2))
    return out


class Sheet:
    def __init__(s, name, title):
        s.name, s.b, s.n, s.ports = name, [], {}, []
        s.title = title

    def wire(s, *pts, lab=None):
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            if (x1, y1) != (x2, y2):
                s.b.append('N %g %g %g %g {%s}' % (x1, y1, x2, y2, 'lab=' + lab if lab else ''))

    def text(s, x, y, t, sz=0.3):
        s.b.append('T {%s} %g %g 0 0 %g %g {}' % (t, x, y, sz, sz))

    def put(s, sym, x, y, props='', flip=0, name='x'):
        s.n[name] = s.n.get(name, 0) + 1
        s.b.append('C {%s} %g %g 0 %d {name=%s%d%s}' % (sym, x, y, flip, name, s.n[name], (' ' + props) if props else ''))
        return {k: (x + (-px if flip else px), y + py) for k, (px, py) in pins_of(sym).items()}

    def lab(s, p, net, left=False):                       # net label at a point; text to the left or right
        s.n['l'] = s.n.get('l', 0) + 1
        s.b.append('C {devices/lab_pin.sym} %g %g 0 %d {name=l%d sig_type=std_logic lab=%s}' % (p[0], p[1], 0 if left else 1, s.n['l'], net))

    def named(s, x, y, net):                              # name printed on a wire
        s.n['l'] = s.n.get('l', 0) + 1
        s.b.append('C {devices/lab_wire.sym} %g %g 0 0 {name=l%d sig_type=std_logic lab=%s}' % (x, y, s.n['l'], net))

    def port(s, x, y, net, kind='i', flip=0):
        s.n['p'] = s.n.get('p', 0) + 1
        s.b.append('C {devices/%spin.sym} %g %g 0 %d {name=p%d lab=%s}' % (kind, x, y, flip, s.n['p'], net)); s.ports.append((net, kind))

    def gate(s, kind, x, y, vdd='vdd', vss='vss'):
        return s.put('sky130_stdcells/%s.sym' % kind, x, y, 'VGND=%s VNB=%s VPB=%s VPWR=%s prefix=sky130_fd_sc_hvl__' % (vss, vss, vdd, vdd))

    def res(s, x, y, model, W, L, bulk='vss'):
        p = s.put('sky130_fd_pr/%s.sym' % model, x, y, 'W=%g L=%g model=%s spiceprefix=X mult=1' % (W, round(L, 3), model), name='R')
        s.lab(p['B'], bulk, left=True); return p

    def fet(s, model, x, y, W, L, m=1, flip=0, bulk='label'):
        p = s.put('sky130_fd_pr/%s.sym' % model, x, y, 'L=%g W=%g nf=1 mult=%d model=%s spiceprefix=X\n'
                  'ad="\'int((nf+1)/2) * W/nf * 0.29\'" pd="\'2*int((nf+1)/2) * (W/nf + 0.29)\'"\n'
                  'as="\'int((nf+2)/2) * W/nf * 0.29\'" ps="\'2*int((nf+2)/2) * (W/nf + 0.29)\'"\n'
                  'nrd="\'0.29 / W\'" nrs="\'0.29 / W\'" sa=0 sb=0 sd=0' % (L, W, m, model), flip=flip, name='M')
        net = 'vdd' if model[0] == 'p' else 'vss'
        if bulk == 'source': s.wire(p['B'], p['S'])                       # source sits on the same rail
        elif bulk == 'label':                                             # label placed clear of the device text
            q = (p['B'][0] + (-90 if flip else 90), p['B'][1]); s.wire(p['B'], q); s.lab(q, net, left=bool(flip))
        return p

    def save(s, frame):
        x0, y0, x1, y1 = frame
        out = ['v {xschem version=3.4.8 file_version=1.2}', 'G {}', 'K {}', 'V {}', 'S {}', 'E {}']
        out += ['L 4 %g %g %g %g {}' % q for q in ((x0, y0, x1, y0), (x1, y0, x1, y1), (x0, y1, x1, y1), (x0, y0, x0, y1))]
        s.text(x0 + 20, y0 + 15, s.title, 0.5)
        open(s.name + '.sch', 'w').write('\n'.join(out + s.b) + '\n')


def symbol(name, left=(), right=(), top=(), bottom=(), w=100, h=100, title=None):
    """Box symbol. Each side: list of (pin, dir, offset along the side)."""
    b = ['v {xschem version=3.4.8 file_version=1.2}', 'G {}',
         'K {type=subcircuit\nformat="@name @pinlist @symname"\ntemplate="name=x1"}', 'V {}', 'S {}', 'E {}',
         'P 4 5 %g %g %g %g %g %g %g %g %g %g {}' % (-w, -h, w, -h, w, h, -w, h, -w, -h)]
    b += ['T {%s} %g %g 0 0 0.3 0.3 {hcenter=true vcenter=true}' % (title or '@symname', 0, 0), 'T {@name} %g %g 0 0 0.2 0.2 {}' % (w + 6, -h + 2)]
    def pin(n, d, x, y): b.append('B 5 %g %g %g %g {name=%s dir=%s }' % (x - 2.5, y - 2.5, x + 2.5, y + 2.5, n, d))
    for n, d, o in left:   pin(n, d, -w - 20, o); b.append('L 4 %g %g %g %g {}' % (-w - 20, o, -w, o)); b.append('T {%s} %g %g 0 0 0.2 0.2 {}' % (n, -w + 5, o - 6))
    for n, d, o in right:  pin(n, d, w + 20, o);  b.append('L 4 %g %g %g %g {}' % (w, o, w + 20, o));   b.append('T {%s} %g %g 0 1 0.2 0.2 {}' % (n, w - 5, o - 6))
    for n, d, o in top:    pin(n, d, o, -h - 20); b.append('L 4 %g %g %g %g {}' % (o, -h - 20, o, -h)); b.append('T {%s} %g %g 0 0 0.2 0.2 {hcenter=true}' % (n, o, -h + 5))
    for n, d, o in bottom: pin(n, d, o, h + 20);  b.append('L 4 %g %g %g %g {}' % (o, h, o, h + 20));   b.append('T {%s} %g %g 0 0 0.2 0.2 {hcenter=true}' % (n, o, h - 18))
    open(name + '.sym', 'w').write('\n'.join(b) + '\n')


def tg_symbol(name, k):
    b = ['v {xschem version=3.4.8 file_version=1.2}', 'G {}', 'K {type=subcircuit\nformat="@name @pinlist @symname"\ntemplate="name=x1"}', 'V {}', 'S {}', 'E {}',
         'P 4 4 -30 -20 -30 20 30 -20 -30 -20 {}', 'P 4 4 30 20 30 -20 -30 20 30 20 {}', 'L 4 -60 0 -30 0 {}', 'L 4 30 0 60 0 {}',
         'L 4 0 -40 0 -8 {}', 'A 4 0 -4 4 0 360 {}', 'L 4 0 0 0 40 {}', 'L 4 40 -40 40 -30 {}', 'L 4 40 30 40 40 {}',
         'T {x%d} -28 22 0 0 0.2 0.2 {}' % k, 'T {@name} -50 -36 0 0 0.15 0.15 {}']
    for n, x, y in (('vdd', 40, -40), ('enab', 0, -40), ('out', 60, 0), ('in', -60, 0), ('ena', 0, 40), ('vss', 40, 40)):
        b.append('B 5 %g %g %g %g {name=%s dir=%s }' % (x - 2.5, y - 2.5, x + 2.5, y + 2.5, n, 'in' if n[:3] == 'ena' else 'inout'))
    open(name + '.sym', 'w').write('\n'.join(b) + '\n')


# ------------------------------------------------------------------ cells
def tg(k):
    """k parallel copies of the 8-bit DAC's passtrans (NMOS 0.65/0.5, PMOS 1/0.5)."""
    n = 'tg_x%d' % k; tg_symbol(n, k)
    s = Sheet(n, 'Switch: %d x 8-bit passtrans' % k)
    p = s.fet('pfet_g5v0d10v5', 0, -80, 1, 0.5, k); q = s.fet('nfet_g5v0d10v5', 0, 80, 0.65, 0.5, k)
    s.wire(p['G'], (-120, -80)); s.port(-120, -80, 'enab'); s.wire(q['G'], (-120, 80)); s.port(-120, 80, 'ena')
    s.wire(p['D'], q['D']); s.wire((20, 0), (-120, 0)); s.port(-120, 0, 'in', 'io', 1)
    s.wire(p['S'], (20, -140), (160, -140), (160, 140), (20, 140), q['S']); s.wire((160, 0), (220, 0)); s.port(220, 0, 'out', 'io')
    s.port(-120, -160, 'vdd', 'io', 1); s.port(-120, 160, 'vss', 'io', 1)
    s.save((-240, -260, 320, 220))


def decoder(n):
    """n -> 2^n one-hot decoder, active high: nandN + inv_4 per output."""
    N = 2**n; name = 'dec%dto%d' % (n, N)
    h = 40 * N // 2 + 20
    symbol(name, left=[('a%d' % i, 'in', (n - 1 - 2 * i) * 30) for i in range(n)],
           right=[('y%d' % i, 'out', 20 * (N - 1) - 40 * i) for i in range(N)], top=[('vdd', 'inout', 0)], bottom=[('vss', 'inout', 0)], w=80, h=h)
    s = Sheet(name, '%d to %d decoder: y_k is high when a = k' % (n, N))
    g = 'nand%d_1' % n; pitch = 140
    rails = {}
    ytop = -pitch * (N - 1) - 80
    for i in range(n):
        y = 160 + 80 * i; x = 260 + 80 * i
        s.port(0, y, 'a%d' % i); q = s.gate('inv_4', 100, y); s.wire((0, y), q['A'])
        s.wire((30, y), (30, y + 40), (x, y + 40), (x, ytop)); s.wire(q['Y'], (x + 40, y), (x + 40, ytop))
        s.text(x - 12, ytop - 25, 'a%d' % i, 0.2); s.text(x + 28, ytop - 25, '/a%d' % i, 0.2)
        rails[i] = (x + 40, x)                                    # (when bit = 0, when bit = 1)
    xg = 260 + 80 * n + 100
    for k in range(N):
        y = -pitch * k; q = s.gate(g, xg, y)
        for i in range(n):
            pin = q['ABC'[i]]; s.wire((rails[i][(k >> i) & 1], pin[1]), pin)
        v = s.gate('inv_4', xg + 160, y); s.wire(q['Y'], v['A']); s.wire(v['Y'], (xg + 280, y)); s.port(xg + 280, y, 'y%d' % k, 'o')
    s.port(0, ytop, 'vdd', 'io', 1); s.port(0, ytop + 40, 'vss', 'io', 1)
    s.save((-120, ytop - 140, xg + 380, 160 + 80 * n + 40))


def level_shift12():
    symbol('level_shift12', left=[('d%d' % i, 'in', 260 - 40 * i + (0 if i < 6 else -40)) for i in range(12)],
           right=[('h%d' % i, 'out', 260 - 40 * i + (0 if i < 6 else -40)) for i in range(12)] + [('h6b', 'out', 40)],
           top=[('vdd', 'inout', -40), ('dvdd', 'inout', 40)], bottom=[('vss', 'inout', -40), ('dvss', 'inout', 40)], w=90, h=300)
    s = Sheet('level_shift12', '12 level shifters (8-bit DAC cell): 1.8 V bits in, 3.3 V bits out')
    for i in range(12):
        x, y = 0 if i >= 6 else 900, -(i % 6) * 160
        q = s.put('level_shifter.sym', x, y)
        for a, net in (('vdd', 'vdd'), ('dvdd', 'dvdd'), ('dvss', 'dvss')): s.lab(q[a], net, left=True)
        s.wire((x - 260, q['bit_in'][1]), q['bit_in']); s.port(x - 260, q['bit_in'][1], 'd%d' % i)
        s.wire(q['bit_out'], (x + 260, q['bit_out'][1])); s.port(x + 260, q['bit_out'][1], 'h%d' % i, 'o')
        if i == 6: s.wire(q['bitb_out'], (x + 260, q['bitb_out'][1])); s.port(x + 260, q['bitb_out'][1], 'h6b', 'o')
    s.port(-260, 140, 'vdd', 'io', 1); s.port(-260, 180, 'dvdd', 'io', 1); s.port(0, 140, 'vss', 'io', 1); s.port(0, 180, 'dvss', 'io', 1)
    s.text(60, 125, 'vss: only passed through for the pin list, the shifters use dvss', 0.2)
    s.save((-400, -960, 1300, 230))


def string_slice(v):
    c = SIZES[v]; n = 'string_slice_' + v; k = 'tg_x%d.sym' % c['tap_sw']
    symbol(n, left=[('row', 'in', -60), ('blk', 'in', -20), ('s0', 'in', 20), ('s0b', 'in', 60)], right=[('b', 'inout', -30), ('a', 'inout', 30)],
           top=[('rhi', 'inout', -60), ('sel', 'out', 20), ('vdd', 'inout', 80)], bottom=[('rlo', 'inout', -60), ('selp', 'in', 20), ('vss', 'inout', 80)], w=110, h=90)
    s = Sheet(n, 'String slice: 2 segments, even tap to bus a, odd tap to bus b')
    N = c['sN']; step = 80; seg = step * N + 40
    ylo = 0; ymid = -max(seg, 320); yhi = ymid - max(seg, 320)
    def segment(y0, y1):
        prev = (0, y0); y = y0 - 60
        for _ in range(N):
            r = s.res(0, y, 'res_high_po', c['sW'], c['sL']); s.wire(prev, r['M']); prev = r['P']; y -= step
        s.wire(prev, (0, y1))
    segment(ylo, ymid); segment(ymid, yhi)
    s.wire((0, 60), (0, ylo)); s.port(0, 60, 'rlo', 'io', 1); s.wire((0, yhi), (0, yhi - 40)); s.port(0, yhi - 40, 'rhi', 'io', 1)
    xs = 900
    A = s.put(k, xs, ylo); B = s.put(k, xs, ymid)
    for t in (A, B): s.lab(t['vdd'], 'vdd'); s.lab(t['vss'], 'vss')
    s.wire((0, ylo), A['in']); s.wire((0, ymid), B['in']); s.named(200, ylo, 'tap_even'); s.named(200, ymid, 'tap_odd')
    s.wire(A['out'], (1080, ylo)); s.port(1080, ylo, 'a', 'io'); s.wire(B['out'], (1080, ymid)); s.port(1080, ymid, 'b', 'io')
    # select logic: sel = row & blk
    yl = ymid - 100
    q = s.gate('nand2_1', 420, yl); i = s.gate('inv_2', 620, yl)
    s.wire((180, q['A'][1]), q['A']); s.port(180, q['A'][1], 'row'); s.wire((180, q['B'][1]), q['B']); s.port(180, q['B'][1], 'blk')
    s.wire(q['Y'], i['A']); 
    s.wire((530, yl), (530, yl - 50), (900, yl - 50), B['enab'])
    s.wire(i['Y'], (760, yl), (760, ymid + 80), (900, ymid + 80), B['ena'])
    s.wire((760, yl), (760, yl - 110), (1080, yl - 110)); s.port(1080, yl - 110, 'sel', 'o'); s.named(700, yl, 'sel')
    # even tap: on when (sel & s0b) | (selp & s0)
    ya = ylo - 150
    q = s.gate('a22oi_1', 420, ya); i = s.gate('inv_2', 660, ya)
    for pin, net in (('A2', 's0b'), ('B1', 'selp'), ('B2', 's0')): s.wire((180, q[pin][1]), q[pin]); s.port(180, q[pin][1], net)
    s.lab(q['A1'], 'sel', left=True)
    s.wire(q['Y'], i['A']); s.wire((560, ya), (560, ya - 50), (900, ya - 50), A['enab'])
    s.wire(i['Y'], (760, ya), (760, ylo + 80), (900, ylo + 80), A['ena'])
    s.port(180, 60, 'vdd', 'io', 1); s.port(300, 60, 'vss', 'io', 1)
    s.text(400, 50, 'even tap on when (sel and /s0) or (selp and s0)', 0.25); s.text(1000, ymid + 60, 'odd tap on when sel = row and blk', 0.25)
    s.save((-160, yhi - 160, 1260, 130))


def string_block(v):
    n = 'string_block_' + v; sl = 'string_slice_' + v
    symbol(n, left=[('row[7:0]', 'in', -60), ('blk', 'in', -20), ('s0', 'in', 20), ('s0b', 'in', 60)], right=[('b', 'inout', -30), ('a', 'inout', 30)],
           top=[('rhi', 'inout', -60), ('sel', 'out', 20), ('vdd', 'inout', 80)], bottom=[('rlo', 'inout', -60), ('selp', 'in', 20), ('vss', 'inout', 80)], w=110, h=90)
    s = Sheet(n, 'String block: 8 slices = 16 segments'); P = 280
    prev = None; top = -7 * P
    for i in range(8):
        y = -i * P; q = s.put(sl + '.sym', 0, y)
        s.lab(q['vdd'], 'vdd'); s.lab(q['vss'], 'vss')
        if prev: s.wire(prev['rhi'], q['rlo']); s.wire(prev['sel'], q['selp'])
        else: s.wire(q['rlo'], (-60, 180)); s.port(-60, 180, 'rlo', 'io', 1); s.wire(q['selp'], (20, 180)); s.port(20, 180, 'selp')
        tp = s.put('devices/bus_tap.sym', -430, y - 50, 'lab=[%d]' % i, name='l'); s.wire(tp['tap'], q['row']); s.text(-400, y - 76, 'row[%d]' % i, 0.2)
        for pin, x in (('blk', -200), ('s0', -240), ('s0b', -280)): s.wire(q[pin], (x, q[pin][1]))
        s.wire(q['b'], (220, y - 30)); s.wire(q['a'], (270, y + 30)); prev = q
    s.wire(prev['rhi'], (-60, top - 180)); s.port(-60, top - 180, 'rhi', 'io', 1); s.wire(prev['sel'], (20, top - 180)); s.port(20, top - 180, 'sel', 'o')
    for pin, x, dy in (('blk', -200, -20), ('s0', -240, 20), ('s0b', -280, 60)):
        s.wire((x, top + dy), (x, 180 + (-200 - x) )); s.wire((x, 180 + (-200 - x)), (-460, 180 + (-200 - x))); s.port(-460, 180 + (-200 - x), pin)
    s.wire((220, top - 30), (220, 100)); s.wire((220, 100), (340, 100)); s.port(340, 100, 'b', 'io')
    s.wire((270, top + 30), (270, 140)); s.wire((270, 140), (340, 140)); s.port(340, 140, 'a', 'io')
    s.port(-460, top - 180, 'row[7:0]'); s.wire((-460, top - 180), (-430, top - 180), (-430, -30), lab='row[7:0]')
    s.port(-460, top - 100, 'vdd', 'io', 1); s.port(-460, top - 60, 'vss', 'io', 1)
    s.save((-640, top - 320, 480, 320))


def string_end(v):
    c = SIZES[v]; n = 'string_end_' + v
    symbol(n, left=[('s0', 'in', 20)], right=[('a', 'inout', 30)], bottom=[('tap', 'inout', -60), ('selp', 'in', 20), ('vss', 'inout', 80)], top=[('vdd', 'inout', 80)], w=110, h=60)
    s = Sheet(n, 'Top tap (even) of the string: used only in the last segment')
    A = s.put('tg_x%d.sym' % c['tap_sw'], 500, 0); s.lab(A['vdd'], 'vdd'); s.lab(A['vss'], 'vss')
    s.wire((-100, 0), A['in']); s.port(-100, 0, 'tap', 'io', 1); s.wire(A['out'], (680, 0)); s.port(680, 0, 'a', 'io')
    q = s.gate('nand2_1', 60, -140); i = s.gate('inv_2', 260, -140)
    s.wire((-100, -160), q['A']); s.port(-100, -160, 'selp'); s.wire((-100, -120), q['B']); s.port(-100, -120, 's0')
    s.wire(q['Y'], i['A']); s.wire((170, -140), (170, -190), (500, -190), A['enab']); s.wire(i['Y'], (360, -140), (360, 80), (500, 80), A['ena'])
    s.port(-100, 100, 'vdd', 'io', 1); s.port(-100, 140, 'vss', 'io', 1)
    s.save((-240, -300, 800, 190))


def leg_switch(v):
    c = SIZES[v]; n = 'leg_switch_' + v; k = 'tg_x%d.sym' % c['leg_sw']
    symbol(n, top=[('leg', 'inout', 0), ('vdd', 'inout', 80)], bottom=[('a', 'inout', -60), ('b', 'inout', -20), ('s0', 'in', 20), ('d', 'in', 60), ('vss', 'inout', 90)], w=110, h=60, title='leg_switch')
    s = Sheet(n, 'Ladder leg switch with role swap: leg = a when (d xor s0) = 0, else b')
    q = s.gate('xor2_1', 0, 0); i = s.gate('inv_4', 200, 0)
    s.wire((-180, -20), q['A']); s.port(-180, -20, 'd'); s.wire((-180, 20), q['B']); s.port(-180, 20, 's0')
    s.wire(q['X'], i['A'])
    A = s.put(k, 600, -120); B = s.put(k, 600, 120)
    for t in (A, B): s.lab(t['vdd'], 'vdd'); s.lab(t['vss'], 'vss')
    s.wire((110, 0), (110, -200), (600, -200), A['enab']); s.wire((110, 0), (110, 200), (600, 200), B['ena'])         # c
    s.wire(i['Y'], (420, 0)); s.wire((420, -60), (420, 60)); s.wire((420, -60), (600, -60), A['ena']); s.wire((420, 60), (600, 60), B['enab'])
    s.named(120, 0, 'c'); s.named(300, 0, 'cb')
    s.wire((480, -120), A['in']); s.port(480, -120, 'a', 'io', 1); s.wire((480, 120), B['in']); s.port(480, 120, 'b', 'io', 1)
    s.wire(A['out'], (760, -120), (760, 120), B['out']); s.wire((760, 0), (820, 0)); s.port(820, 0, 'leg', 'io')
    s.port(-180, 120, 'vdd', 'io', 1); s.port(-180, 160, 'vss', 'io', 1)
    s.save((-320, -320, 940, 270))


def ladder(v):
    c = SIZES[v]; n = 'r2r6_' + v
    symbol(n, left=[('a', 'inout', -120), ('b', 'inout', -80), ('s0', 'in', -40)] + [('d%d' % i, 'in', 120 - 20 * i) for i in range(6)], right=[('out', 'inout', 0)],
           top=[('vdd', 'inout', 0)], bottom=[('vss', 'inout', 0)], w=100, h=160)
    s = Sheet(n, '6-bit R-2R ladder between buses a and b (unit R: res_xhigh_po W=%g L=%g, leg units %g shorter)' % (c['W'], c['L'], c['leg_dL']))
    P = 320; ya, yb, ys = 420, 460, 500
    for j in range(7):                                     # column 0 = termination, columns 1..6 = d0..d5
        x = j * P; q = s.put('leg_switch_%s.sym' % v, x, 300); s.lab(q['vdd'], 'vdd'); s.lab(q['vss'], 'vss')
        r2 = s.res(x, 170, 'res_xhigh_po', c['W'], c['L'] - c['leg_dL']); r1 = s.res(x, 70, 'res_xhigh_po', c['W'], c['L'] - c['leg_dL'])
        s.wire(r2['M'], q['leg']); s.wire(r1['M'], r2['P']); s.wire((x, 0), r1['P'])
        s.wire(q['a'], (x - 60, ya)); s.wire(q['b'], (x - 20, yb)); s.wire(q['s0'], (x + 20, ys))
        if j == 0: s.lab(q['d'], 'vss'); s.text(x - 90, -60, 'termination leg', 0.25)
        else: s.wire(q['d'], (x + 60, 580)); s.port(x + 60, 580, 'd%d' % (j - 1)); s.text(x + 15, 110, '2R, bit %d' % (j - 1), 0.25)
    # top line: n0 is shared by termination and d0; a series R sits between bit columns (drawn on its side)
    s.wire((0, 0), (P, 0)); s.named(150, 0, 'n0')
    for j in range(1, 6):
        x = j * P; s.n['R'] += 1
        s.b.append('C {sky130_fd_pr/res_xhigh_po.sym} %g 0 3 0 {name=R%d W=%g L=%g model=res_xhigh_po spiceprefix=X mult=1}' % (x + P / 2, s.n['R'], c['W'], c['L']))
        s.wire((x, 0), (x + P / 2 - 30, 0)); s.wire((x + P / 2 + 30, 0), (x + P, 0)); s.lab((x + P / 2, 20), 'vss')
        if j < 5: s.named(x + P + 60, 0, 'n%d' % j)
    s.wire((6 * P, 0), (6 * P + 140, 0)); s.port(6 * P + 140, 0, 'out', 'io')
    for y, net, off, k in ((ya, 'a', -60, 'io'), (yb, 'b', -20, 'io'), (ys, 's0', 20, 'i')):
        s.wire((-220, y), (6 * P + off, y)); s.port(-220, y, net, k, 1 if k == 'io' else 0)
    s.port(-220, 0, 'vdd', 'io', 1); s.port(-220, 40, 'vss', 'io', 1)
    s.save((-360, -160, 6 * P + 300, 640))


NN, PP, NV = 'nfet_g5v0d10v5', 'pfet_g5v0d10v5', 'nfet_05v0_nvt'


def buffer(out=False):
    # multipliers: native pair, PMOS pair, mirror, top source (one unit = 2.5 uA), output stage
    mn, mp, mb, mt, ko = (2, 4, 4, 4, 4) if out else (8, 16, 12, 12, 1); name = 'out_buffer' if out else 'buf_inner'
    symbol(name, left=[('in', 'in', 0)] + ([('en', 'in', 40)] if out else []), right=[('out', 'out', 0)], top=[('vbp1', 'in', -60), ('vbp2', 'in', -20), ('vdd', 'inout', 60)],
           bottom=[('vbn1', 'in', -60), ('vbn2', 'in', -20), ('vss', 'inout', 60)], w=100, h=60)
    s = Sheet(name, ('Output buffer with power-down:' if out else 'Unity-gain buffer:') + ' native NMOS + PMOS input pairs, folded cascode, common-source output')
    xl, xr, xo = 620, 900, 1300                            # columns: left / right cascode branch, output stage
    n1 = s.fet(NV, -320, -60, 20, 4, mn, bulk=''); n2 = s.fet(NV, -20, -60, 20, 4, mn, flip=1, bulk=''); nt = s.fet(NN, -190, 60, 4, 2, 2, bulk='source')
    p2 = s.fet(PP, 120, -60, 20, 4, mp, bulk=''); p1 = s.fet(PP, 420, -60, 20, 4, mp, flip=1, bulk=''); pt = s.fet(PP, 250, -180, 4, 8, 2 * mt, bulk='source')
    t1 = s.fet(PP, xl + 20, -340, 4, 8, 2 * mt, flip=1, bulk='source'); t2 = s.fet(PP, xr - 20, -340, 4, 8, 2 * mt, bulk='source')
    c1 = s.fet(PP, xl + 20, -200, 10, 1, 2, flip=1); c2 = s.fet(PP, xr - 20, -200, 10, 1, 2)
    c3 = s.fet(NN, xl + 20, 0, 10, 1, 1, flip=1); c4 = s.fet(NN, xr - 20, 0, 10, 1, 1)
    b1 = s.fet(NN, xl + 20, 160, 4, 8, mb, flip=1, bulk='source'); b2 = s.fet(NN, xr - 20, 160, 4, 8, mb, bulk='source')
    o = s.fet(PP, xo - 20, -100, 10, 0.5, 4 * ko, bulk='source'); os_ = s.fet(NN, xo - 20, 160, 4, 2, 4 * ko, bulk='source')
    xt, xp = nt['S'][0], pt['S'][0]
    s.wire((xp, -400), (xo, -400)); s.port(xp, -400, 'vdd', 'io', 1); s.wire((xt, 240), (xo, 240)); s.port(xt, 240, 'vss', 'io', 1)
    for q in (t1, t2, o, pt): s.wire(q['S'], (q['S'][0], -400))
    for q in (nt, b1, b2, os_): s.wire(q['S'], (q['S'][0], 240))
    # input pairs: shared bulk line, shared source line, tail
    s.wire(n1['B'], n2['B']); s.lab((-170, -60), 'vss'); s.wire(p2['B'], p1['B']); s.lab((270, -60), 'vdd')
    s.wire(n1['S'], (n1['S'][0], -10), (n2['S'][0], -10), n2['S']); s.wire(nt['D'], (xt, -10))
    s.wire(p2['S'], (p2['S'][0], -120), (p1['S'][0], -120), p1['S']); s.wire(pt['D'], (xp, -120))
    # folded into the cascode branches
    s.wire(n1['D'], (n1['D'][0], -285), (xl, -285)); s.wire(n2['D'], (n2['D'][0], -255), (xr, -255))
    s.named(-200, -285, 'pa'); s.named(20, -255, 'pb')
    s.wire(p1['D'], (p1['D'][0], 80), (xl, 80)); s.wire(p2['D'], (p2['D'][0], 105), (xr, 105)); s.named(460, 80, 'na'); s.named(180, 105, 'nb')
    for u, d in ((t1, c1), (t2, c2)): s.wire(u['D'], d['S'])
    for u, d in ((c1, c3), (c2, c4)): s.wire(u['D'], d['D'])
    for u, d in ((c3, b1), (c4, b2)): s.wire(u['S'], d['D'])
    for q, w_, y, net in ((t1, t2, -340, 'vbp1'), (c1, c2, -200, 'vbp2'), (c3, c4, 0, 'vbn2')):
        s.wire(q['G'], w_['G']); s.wire((xl + 80, y), (xl + 80, y - 30)); s.lab((xl + 80, y - 30), net)
    s.wire(b1['G'], b2['G']); s.wire((xl, -100), (xl + 160, -100), (xl + 160, 160)); s.named(xl + 60, -100, 'x')
    # output stage and compensation (Rz about 10k, Cc about 4 pF)
    s.wire((xr, -100), o['G']); s.named(xr + 60, -100, 'o1')
    xc = xr + 200; r = s.res(xc, -50, 'res_xhigh_po', 1, 4.6); s.wire((xc, -100), r['P'])
    cc = s.put('sky130_fd_pr/cap_mim_m3_1.sym', xc, 20, 'model=cap_mim_m3_1 W=31 L=31 MF=2 spiceprefix=X', name='C')
    s.wire(r['M'], cc['c0']); s.wire(cc['c1'], (xc, 80), (xo, 80))
    s.wire(o['D'], os_['D']); s.wire((xo, 80), (xo + 160, 80)); s.port(xo + 160, 80, 'out', 'o')
    s.wire((xo + 100, 80), (xo + 100, 300), (-400, 300), (-400, -60), n1['G']); s.wire((470, 300), (470, -60), p1['G']); s.named(-300, 300, 'out')
    s.wire(n2['G'], p2['G']); s.wire((50, -60), (50, 200), (-460, 200)); s.port(-460, 200, 'in')
    s.lab(nt['G'], 'vbn1', left=True); s.lab(os_['G'], 'vbn1', left=True); s.lab(pt['G'], 'vbp1', left=True)
    for i, net in enumerate(('vbp1', 'vbp2', 'vbn1', 'vbn2')): s.port(-460, -400 + 40 * i, net)
    if out:                                                # en = 0: output PMOS gate pulled to vdd
        q = s.fet(PP, 1160, -250, 4, 0.5, 1, bulk='source'); s.wire(q['S'], (1180, -400)); s.wire(q['D'], (1180, -100)); s.lab(q['G'], 'en', left=True)
        s.port(-460, -240, 'en')
    s.save((-600, -520, xo + 280, 350))


def bias():
    symbol('buf_bias', left=[('ibias', 'in', 0)], right=[('vbp1', 'out', -60), ('vbp2', 'out', -20), ('vbn2', 'out', 60)],
           top=[('vdd', 'inout', 0)], bottom=[('vss', 'inout', 0)], w=80, h=80)
    s = Sheet('buf_bias', 'Bias for buf_inner: 10 uA in, 2.5 uA per branch')
    m1 = s.fet(NN, 0, 200, 4, 2, 4, bulk='source'); m2 = s.fet(NN, 200, 200, 4, 2, 1, bulk='source'); m3 = s.fet(NN, 400, 200, 4, 2, 1, bulk='source'); m5 = s.fet(NN, 600, 200, 1, 4, 1, bulk='source')
    p1 = s.fet(PP, 200, -100, 4, 8, 12, bulk='source'); p2 = s.fet(PP, 400, -100, 2, 4, 1, bulk='source'); p4 = s.fet(PP, 600, -100, 4, 8, 12, bulk='source')
    s.wire((20, -260), (620, -260)); s.port(20, -260, 'vdd', 'io', 1); s.wire((20, 340), (620, 340)); s.port(20, 340, 'vss', 'io', 1)
    for q in (p1, p2, p4): s.wire(q['S'], (q['S'][0], -260))
    for q in (m1, m2, m3, m5): s.wire(q['S'], (q['S'][0], 340))
    s.wire((-160, 140), (20, 140), m1['D']); s.port(-160, 140, 'ibias')
    s.wire((-40, 140), (-40, 280), (380, 280)); s.wire((-40, 200), m1['G'])
    for q in (m2, m3): s.wire(q['G'], (q['G'][0], 280))
    s.text(-280, 80, 'the ibias pin is also the NMOS bias line of the buffers', 0.2)
    s.wire(p1['D'], m2['D']); s.wire((220, -40), (160, -40), (160, -180), (760, -180)); s.wire((160, -100), p1['G']); s.wire((560, -180), (560, -100), p4['G']); s.port(760, -180, 'vbp1', 'o')
    s.wire(p2['D'], m3['D']); s.wire((420, -40), (360, -40), (360, -100), p2['G']); s.wire((420, 40), (760, 40)); s.port(760, 40, 'vbp2', 'o')
    s.wire(p4['D'], m5['D']); s.wire((620, 140), (560, 140), (560, 200), m5['G']); s.wire((620, 100), (760, 100)); s.port(760, 100, 'vbn2', 'o')
    s.save((-300, -380, 880, 400))


def out_bias():
    symbol('out_bias', left=[('ibias', 'in', -40), ('en', 'in', 0), ('enb', 'in', 40)], right=[('vbp1', 'out', -40), ('vbp2', 'out', 0), ('vbn2', 'out', 40)],
           top=[('vdd', 'inout', 0)], bottom=[('vss', 'inout', 0)], w=100, h=80)
    s = Sheet('out_bias', 'Bias for out_buffer: 10 uA in, 2.5 uA per branch; en = 0 pulls every bias line to its off level')
    f = lambda *a: s.fet(*a, bulk='source')
    m1 = f(NN, 0, 200, 4, 2, 4); m2 = f(NN, 200, 200, 4, 2, 1); m3 = f(NN, 400, 200, 4, 2, 1); m5 = f(NN, 600, 200, 1, 4, 1)
    p1 = f(PP, 200, -100, 4, 8, 4); p2 = f(PP, 400, -100, 2, 4, 1); p4 = f(PP, 600, -100, 4, 8, 4)
    d1 = f(NN, -140, 240, 4, 0.5, 1); d2 = f(PP, 700, -300, 4, 0.5, 1); d3 = f(PP, 860, -60, 4, 0.5, 1); d4 = f(NN, 860, 200, 4, 0.5, 1)
    s.wire((120, -420), (880, -420)); s.port(120, -420, 'vdd', 'io', 1); s.wire((-120, 340), (880, 340)); s.port(-120, 340, 'vss', 'io', 1)
    for q in (p1, p2, p4, d2, d3): s.wire(q['S'], (q['S'][0], -420))
    for q in (m1, m2, m3, m5, d1, d4): s.wire(q['S'], (q['S'][0], 340))
    s.wire((-240, 140), (20, 140), m1['D']); s.port(-240, 140, 'ibias'); s.wire(d1['D'], (-120, 140))
    s.wire((-40, 140), (-40, 280), (380, 280)); s.wire((-40, 200), m1['G'])
    for q in (m2, m3): s.wire(q['G'], (q['G'][0], 280))
    s.wire(p1['D'], m2['D']); s.wire((220, -40), (160, -40), (160, -180), (1000, -180)); s.wire((160, -100), p1['G']); s.wire((560, -180), (560, -100), p4['G']); s.port(1000, -180, 'vbp1', 'o')
    s.wire(d2['D'], (720, -180))
    s.wire(p2['D'], m3['D']); s.wire((420, -40), (360, -40), (360, -100), p2['G']); s.wire((420, 40), (1000, 40)); s.port(1000, 40, 'vbp2', 'o'); s.wire(d3['D'], (880, 40))
    s.wire(p4['D'], m5['D']); s.wire((620, 140), (560, 140), (560, 200), m5['G']); s.wire((620, 100), (1000, 100)); s.port(1000, 100, 'vbn2', 'o'); s.wire(d4['D'], (880, 100))
    for q, net in ((d1, 'enb'), (d2, 'en'), (d3, 'en'), (d4, 'enb')): s.lab(q['G'], net, left=True)
    s.port(-240, -100, 'en'); s.port(-240, -60, 'enb')
    s.text(-300, 70, 'ibias is also the NMOS bias line of out_buffer', 0.2)
    s.save((-420, -540, 1120, 400))


def full():
    """Complete DAC with the proposal v3 pin list."""
    symbol('hybrid66_nobuf', left=[('d%d' % i, 'in', 220 - 40 * i) for i in range(12)], right=[('out', 'out', 0)],
           top=[('vrefh', 'inout', -60), ('avdd', 'inout', 20), ('dvdd', 'inout', 80)], bottom=[('avss', 'inout', 20), ('dvss', 'inout', 80)], w=120, h=260)
    tg(REF_SW); tg(1); buffer(out=True); out_bias()
    s = Sheet('hybrid66', '12-bit hybrid DAC: 6-bit string + 6-bit R-2R core, reference select, output buffer, bypass')
    x = s.put('hybrid66_nobuf.sym', 600, 0)
    for i in range(12): s.wire((-400, x['d%d' % i][1]), x['d%d' % i]); s.port(-400, x['d%d' % i][1], 'd%d' % i)
    for a in ('avdd', 'dvdd', 'avss', 'dvss'): s.lab(x[a], a, left=a[0] == 'a')
    def shifter(y, net):
        q = s.put('level_shifter.sym', -100, y); s.wire((-400, q['bit_in'][1]), q['bit_in']); s.port(-400, q['bit_in'][1], net)
        for a, n in (('vdd', 'avdd'), ('dvdd', 'dvdd'), ('dvss', 'dvss')): s.lab(q[a], n, left=True)
        return q
    # reference select
    q = shifter(-640, 'ref_sel'); k = 'tg_x%d.sym' % REF_SW; A = s.put(k, 420, -780); V = s.put(k, 420, -520)
    for g in (A, V): s.lab(g['vdd'], 'avdd'); s.lab(g['vss'], 'avss')
    y1, y0 = q['bit_out'][1], q['bitb_out'][1]
    s.wire(q['bit_out'], (240, y1)); s.wire(A['enab'], (420, -850), (240, -850), (240, -450), (420, -450), V['ena']); s.named(130, y1, 'rs')
    s.wire(q['bitb_out'], (300, y0)); s.wire(A['ena'], (420, -720), (300, -720), (300, -580), (420, -580), V['enab']); s.named(130, y0, 'rsb')
    s.lab(A['in'], 'avdd', left=True); s.wire((-400, -520), V['in']); s.port(-400, -520, 'vrefh', 'io', 1)
    s.wire(A['out'], (540, -780), (540, -520)); s.wire(V['out'], (540, -520)); s.wire((540, -520), x['vrefh']); s.named(540, -400, 'vtop')
    s.text(560, -800, 'ref_sel = 0: string top = avdd,  1: vrefh', 0.25)
    # output buffer and bypass
    b = s.put('out_buffer.sym', 1400, 0); z = s.put('out_bias.sym', 1400, -400)
    for g in (b, z): s.lab(g['vdd'], 'avdd'); s.lab(g['vss'], 'avss')
    s.wire(x['out'], b['in']); s.named(860, 0, 'out_unbuf')
    s.wire(b['out'], (1760, 0)); s.port(1760, 0, 'out', 'o')
    for a in ('vbp1', 'vbp2', 'vbn2'): s.wire(z[a], (z[a][0] + 40, z[a][1])); s.lab((z[a][0] + 40, z[a][1]), a)
    s.lab(b['vbp1'], 'vbp1', left=True); s.lab(b['vbp2'], 'vbp2'); s.lab(b['vbn1'], 'ibias', left=True); s.lab(b['vbn2'], 'vbn2')
    s.wire((1000, -440), z['ibias']); s.port(1000, -440, 'ibias')
    T = s.put('tg_x1.sym', 1400, 280); s.lab(T['vdd'], 'avdd'); s.lab(T['vss'], 'avss')
    s.wire((920, 0), (920, 460), (1760, 460)); s.port(1760, 460, 'out_unbuf', 'o'); s.wire((920, 280), T['in']); s.wire(T['out'], (1640, 280), (1640, 0))
    s.text(1480, 200, 'bypass, on when buf_byp = 1', 0.2)
    # enable logic: buffer on when ena = 1 and buf_byp = 0
    e = shifter(560, 'ena'); w = shifter(760, 'buf_byp')
    g = s.gate('and2_1', 320, e['bit_out'][1] + 20, 'avdd', 'avss'); v = s.gate('inv_4', 520, e['bit_out'][1] + 20, 'avdd', 'avss'); ye = e['bit_out'][1] + 20
    s.wire(e['bit_out'], g['A']); s.wire(w['bitb_out'], (160, w['bitb_out'][1]), (160, g['B'][1]), g['B'])
    s.wire(g['X'], v['A']); s.named(425, ye, 'en') ; s.named(640, ye, 'enb')
    s.wire((430, ye), (430, ye + 60), (1160, ye + 60), (1160, z['en'][1]), z['en']); s.wire((1160, b['en'][1]), b['en'])
    s.wire(v['Y'], (1100, ye), (1100, z['enb'][1]), z['enb'])
    s.wire(w['bit_out'], (1400, w['bit_out'][1]), T['ena']); s.named(700, w['bit_out'][1], 'byp')
    s.wire((160, w['bitb_out'][1]), (1240, w['bitb_out'][1]), (1240, 220), (1400, 220), T['enab']); s.named(700, w['bitb_out'][1], 'bypb')
    for i, net in enumerate(('avdd', 'avss', 'dvdd', 'dvss')): s.port(-400, -960 + 40 * i, net, 'io', 1)
    for i in range(3): s.port(-400, 900 + 40 * i, 'tst%d' % i)
    s.text(-360, 930, 'tst0..tst2 reserved, not connected', 0.25)
    s.save((-580, -1080, 1900, 1040))


def top(v):
    n = 'hybrid66_' + v
    s = Sheet(n, '12-bit hybrid DAC, 6-bit string + 6-bit R-2R, ' + ('no buffers' if v == 'nobuf' else 'own buffers between string and ladder'))
    ls = s.put('level_shift12.sym', 0, 0)
    for a in ('vdd', 'dvdd'): s.wire(ls[a], (ls[a][0], -360))
    for a in ('vss', 'dvss'): s.wire(ls[a], (ls[a][0], 360))
    s.lab((-40, -360), 'avdd', left=True); s.lab((40, -360), 'dvdd'); s.lab((-40, 360), 'avss', left=True); s.lab((40, 360), 'dvss')
    for i in range(12): s.wire((-280, ls['d%d' % i][1]), ls['d%d' % i]); s.port(-280, ls['d%d' % i][1], 'd%d' % i)
    # decoders above/right of the shifters
    d2 = s.put('dec2to4.sym', 460, -900); d3 = s.put('dec3to8.sym', 460, -480)
    for q in (d2, d3): s.lab(q['vdd'], 'avdd'); s.lab(q['vss'], 'avss')
    for k, (i, q, a) in enumerate(((11, d2, 'a1'), (10, d2, 'a0'), (9, d3, 'a2'), (8, d3, 'a1'), (7, d3, 'a0'))):
        x = 200 + 25 * k; s.wire(ls['h%d' % i], (x, ls['h%d' % i][1]), (x, q[a][1]), q[a])
    # string: 4 blocks stacked, chained upward
    X0 = 1200; P = 320; B = []
    for b in range(4): B.append(s.put('string_block_%s.sym' % v, X0, -100 - P * b))
    e = s.put('string_end_%s.sym' % v, X0, -100 - P * 4 + 30)
    for q in B + [e]: s.lab(q['vdd'], 'avdd'); s.lab(q['vss'], 'avss')
    for lo, hi in zip(B, B[1:]): s.wire(lo['rhi'], hi['rlo']); s.wire(lo['sel'], hi['selp'])
    s.wire(B[3]['rhi'], e['tap']); s.wire(B[3]['sel'], e['selp'])
    yr = (B[3]['rhi'][1] + e['tap'][1]) / 2; s.wire((X0 - 60, yr), (X0 - 460, yr)); s.port(X0 - 460, yr, 'vrefh', 'io', 1)
    s.wire(B[0]['rlo'], (X0 - 60, 80)); s.lab((X0 - 60, 80), 'avss', left=True); s.wire(B[0]['selp'], (X0 + 20, 80)); s.lab((X0 + 20, 80), 'avss')
    s.text(X0 - 100, 105, 'bottom of string', 0.25)
    # row bus: decoder outputs are tapped onto a drawn bus that feeds all blocks
    xb = 740; ytap = [d3['y%d' % i][1] for i in range(8)]
    s.wire((xb, min(ytap + [B[3]['row[7:0]'][1]]) - 0), (xb, max(ytap + [B[0]['row[7:0]'][1]]) + 20), lab='row[7:0]')
    for i in range(8):
        tp = s.put('devices/bus_tap.sym', xb, ytap[i] + 10, 'lab=[%d]' % i, flip=1, name='l'); s.wire(d3['y%d' % i], tp['tap'])
        s.text(xb - 90, ytap[i] - 16, 'row[%d]' % i, 0.2)
    for q in B: s.wire((xb, q['row[7:0]'][1]), q['row[7:0]'], lab='row[7:0]')
    s.named(xb + 90, B[3]['row[7:0]'][1], 'row[7:0]')
    # block selects, one wire each
    for b, q in enumerate(B):
        x = 790 + 25 * b; y0 = d2['y%d' % b][1]; s.wire(d2['y%d' % b], (x, y0), (x, q['blk'][1]), q['blk']); s.named(640, y0, 'blk%d' % b)
    # s0 / s0b: segment LSB, vertical lines left of the blocks
    xs, xsb = 910, 940
    s.wire(ls['h6'], (xs, ls['h6'][1])); s.wire(ls['h6b'], (xsb, ls['h6b'][1])); s.named(560, ls['h6'][1], 's0'); s.named(560, ls['h6b'][1], 's0b')
    ys, ysb = e['s0'][1], B[3]['s0b'][1]
    s.wire((xs, ys), (xs, 420)); s.wire((xsb, ysb), (xsb, ls['h6b'][1]))
    s.wire((xs, ys), e['s0'])
    for q in B: s.wire((xs, q['s0'][1]), q['s0']); s.wire((xsb, q['s0b'][1]), q['s0b'])
    # a / b buses on the right of the string
    xa, xbb = X0 + 260, X0 + 210
    s.wire((xa, e['a'][1]), (xa, 340 if v == 'nobuf' else 260)); s.wire((xbb, B[3]['b'][1]), (xbb, 380 if v == 'nobuf' else 560))
    s.wire(e['a'], (xa, e['a'][1]))
    for q in B: s.wire(q['a'], (xa, q['a'][1])); s.wire(q['b'], (xbb, q['b'][1]))
    XL = X0 + (560 if v == 'nobuf' else 1000)
    L = s.put('r2r6_%s.sym' % v, XL, 460); s.wire(L['vdd'], (XL, 260)); s.lab((XL, 260), 'avdd'); s.wire(L['vss'], (XL, 660)); s.lab((XL, 660), 'avss')
    if v == 'nobuf':
        s.wire((xa, 340), L['a']); s.wire((xbb, 380), L['b'])
        s.named(xa + 20, 340, 'bus_a'); s.named(xa + 20, 380, 'bus_b')
    else:
        A_ = s.put('buf_inner.sym', X0 + 520, 260); B_ = s.put('buf_inner.sym', X0 + 520, 560)
        s.wire((xa, 260), A_['in']); s.wire((xbb, 560), B_['in']); s.named(xa + 20, 260, 'bus_a'); s.named(xa + 20, 560, 'bus_b')
        s.wire(A_['out'], (X0 + 740, 260), (X0 + 740, 340), L['a']); s.wire(B_['out'], (X0 + 700, 560), (X0 + 700, 380), L['b'])
        s.named(X0 + 760, 340, 'va'); s.named(X0 + 760, 380, 'vb')
        for q in (A_, B_):
            for a in ('vbp1', 'vbp2', 'vbn1', 'vbn2'): s.lab(q[a], 'ibias' if a == 'vbn1' else a, left=a[-1] == '1')
            s.lab(q['vdd'], 'avdd'); s.lab(q['vss'], 'avss')
        z = s.put('buf_bias.sym', X0 + 520, 0); s.wire((X0 + 340, 0), z['ibias']); s.port(X0 + 340, 0, 'ibias'); s.lab(z['vdd'], 'avdd'); s.lab(z['vss'], 'avss')
        for a in ('vbp1', 'vbp2', 'vbn2'): s.wire(z[a], (z[a][0] + 40, z[a][1])); s.lab((z[a][0] + 40, z[a][1]), a)
    s.wire((xs, 420), (L['s0'][0], 420))
    # fine bits run under the string to the ladder, one wire each
    for i in range(6):
        y0 = ls['h%d' % i][1]; y1 = (700 if v == 'nobuf' else 800) - 20 * i; x = 200 + 25 * i; xr = L['d%d' % i][0] - 40 - 20 * i
        s.wire(ls['h%d' % i], (x, y0), (x, y1), (xr, y1), (xr, L['d%d' % i][1]), L['d%d' % i]); s.named(560, y1, 'f%d' % i)
    s.wire(L['out'], (L['out'][0] + 120, 460)); s.port(L['out'][0] + 120, 460, 'out', 'o')
    for i, net in enumerate(('avdd', 'avss', 'dvdd', 'dvss')): s.port(-280, -1200 + 40 * i, net, 'io', 1)
    s.text(-300, -1500, 'segment k = d11..d6 selects taps k and k+1.  Even taps go to bus a, odd taps to bus b.', 0.35)
    s.text(-300, -1460, 's0 = d6 = odd segment: the ladder swaps a and b, so only one tap moves per segment step.', 0.35)
    s.text(-300, -1420, 'd5..d0 divide the step between the two taps.   out = vrefh x code / 4096', 0.35)
    s.save((-480, -1640, L['out'][0] + 300, 900))
    import json
    return [p for p, _ in s.ports]


if __name__ == '__main__':
    decoder(2); decoder(3); level_shift12(); buffer(); bias()
    for k in sorted({c[t] for c in SIZES.values() for t in ('tap_sw', 'leg_sw')}): tg(k)
    for v in SIZES: string_slice(v); string_block(v); string_end(v); leg_switch(v); ladder(v); top(v)
    full()
    print('wrote', len([f for f in os.listdir('.') if f.endswith('.sch')]), 'schematics')
