#!/usr/bin/env python3
"""Generate the xschem schematic + symbol of a plain N-bit voltage-mode R-2R DAC (sky130).

Usage (inside the iic-osic-tools container):
    python3 gen_sch.py [--bits 12] [--W 1.0] [--L 9.5] [--out .]

Topology (voltage mode, MSB at the output):
        n0 --R-- n1 --R-- ... --R-- n(N-1) -> out
        |        |                  |
       2R       2R                 2R          one 2R leg per bit  (2R = two unit resistors in series)
       |        |                  |
      SW0      SW1               SW(N-1)       SPDT: leg -> vref (bit=1) or vss (bit=0)
   termination: 2R from n0 to vss
 vout = vref * code / 2^N     (max = vref*(2^N-1)/2^N)

Every unit resistor is one sky130_fd_pr__res_xhigh_po (W x L).  The SPDT is two
transmission gates built from 5 V devices (nfet/pfet_g5v0d10v5) plus one inverter
per bit that makes the complement bit.  Everything runs from one 3.3 V supply, so the
logic inputs b0..b(N-1) are 3.3 V here (the real chip adds 1.8 V -> 3.3 V level shifters).
"""
import argparse, os

ap = argparse.ArgumentParser()
ap.add_argument('--bits', type=int, default=12)
ap.add_argument('--W', type=float, default=1.0, help='unit resistor width  [um]')
ap.add_argument('--L', type=float, default=9.5, help='unit resistor length [um]')
ap.add_argument('--wn', type=float, default=3.0, help='switch NMOS width [um]')
ap.add_argument('--wp', type=float, default=6.0, help='switch PMOS width [um]')
ap.add_argument('--leg_dL', type=float, default=0.0, help='shorten each switched-leg resistor by this length [um] to absorb the switch Ron')
ap.add_argument('--style', choices=['wires', 'labels'], default='wires',
                help="wires: signal connections drawn as wires, labels only for rails/bulks/pins (default); labels: legacy, every pin labelled")
ap.add_argument('--out', default='.')
args = ap.parse_args()
N = args.bits
PITCH = 500          # horizontal distance between bit columns
sch = []             # xschem body lines

def rot_xy(x, y, rot):
    return {0: (x, y), 1: (-y, x), 2: (-x, -y), 3: (y, -x)}[rot]

def wire(x1, y1, x2, y2, lab=None):
    sch.append('N %g %g %g %g {%s}' % (x1, y1, x2, y2, ('lab=' + lab) if lab else ''))

def label(x, y, net, rot=0):
    sch.append('C {devices/lab_pin.sym} %g %g %d 0 {name=l%d lab=%s}' % (x, y, rot, len(sch), net))

_n = {'R': 0, 'M': 0}
def res(cx, cy, rot, bulk='vss', dL=0.0):
    _n['R'] += 1
    sch.append('C {sky130_fd_pr/res_xhigh_po.sym} %g %g %d 0 {name=R%d W=%g L=%g model=res_xhigh_po spiceprefix=X mult=1}'
               % (cx, cy, rot, _n['R'], args.W, round(args.L - dL, 4)))
    bx, by = rot_xy(-20, 0, rot); label(cx + bx, cy + by, bulk, rot=0)
    p = rot_xy(0, -30, rot); m = rot_xy(0, 30, rot)
    return (cx + p[0], cy + p[1]), (cx + m[0], cy + m[1])

def fet(kind, cx, cy, d, g, s, b, w):
    _n['M'] += 1
    sym = 'nfet' if kind == 'n' else 'pfet'
    sch.append('C {sky130_fd_pr/%s_g5v0d10v5.sym} %g %g 0 0 {name=M%d L=0.5 W=%g nf=1 mult=1 model=%s_g5v0d10v5 spiceprefix=X}'
               % (sym, cx, cy, _n['M'], w, sym))
    if kind == 'n':
        pins = {'D': (20, -30), 'G': (-20, 0), 'S': (20, 30), 'B': (20, 0)}
    else:
        pins = {'D': (20, 30), 'G': (-20, 0), 'S': (20, -30), 'B': (20, 0)}
    for pin, net in zip('DGSB', (d, g, s, b)):
        px, py = pins[pin]
        label(cx + px, cy + py, net, rot=(2 if pin == 'G' else 0))

PIN0 = {'n': {'D': (20, -30), 'G': (-20, 0), 'S': (20, 30), 'B': (20, 0)},
        'p': {'D': (20, 30), 'G': (-20, 0), 'S': (20, -30), 'B': (20, 0)}}

def fet_w(kind, cx, cy, rot, w, nets=None):
    """Place a FET, return its pin coordinates {'D':(x,y),...}. rot 0 or 2 (180 deg: D/S swap top-bottom, gate on the right).
    nets: pins to label (e.g. {'B': 'vss'}); everything else is connected with wires by the caller."""
    _n['M'] += 1
    sym = 'nfet' if kind == 'n' else 'pfet'
    sch.append('C {sky130_fd_pr/%s_g5v0d10v5.sym} %g %g %d 0 {name=M%d L=0.5 W=%g nf=1 mult=1 model=%s_g5v0d10v5 spiceprefix=X}'
               % (sym, cx, cy, rot, _n['M'], w, sym))
    pins = {}
    for pin, (px, py) in PIN0[kind].items():
        rx, ry = rot_xy(px, py, rot)
        pins[pin] = (cx + rx, cy + ry)
    for pin, net in (nets or {}).items():
        label(pins[pin][0], pins[pin][1], net, rot=0)
    return pins

def switch_block_wires(xk, k):
    """SPDT leg switch + complement-bit inverter, wired with real wires. Only the supply rails and the
    bulk ties use net-name labels. Layout (x relative to the bit column xk, y absolute):
        l<k> --- top wire y=270 ---+- nfet|pfet (to vref)  +- nfet|pfet (to vss)
        b<k> ipin ---- wire y=410 ---- gates;  inverter below makes bb<k>"""
    Ys, Yb, Yp = 300, 410, 470
    # TG to vref: nfet (D=l top, S=vref bottom) and pfet rotated 180 deg (D=l top, S=vref bottom)
    n1 = fet_w('n', xk - 180, Ys, 0, args.wn, {'B': 'vss'})
    p1 = fet_w('p', xk - 100, Ys, 2, args.wp, {'B': 'vdd'})
    # TG to vss
    n2 = fet_w('n', xk + 20, Ys, 0, args.wn, {'B': 'vss'})
    p2 = fet_w('p', xk + 100, Ys, 2, args.wp, {'B': 'vdd'})
    ytop, ybot = Ys - 30, Ys + 30
    wire(n1['D'][0], ytop, p2['D'][0], ytop)                  # one wire joins all four drain/source pins on net l<k>
    wire(xk, 180, xk, ytop)                                   # up to the bottom of the 2R leg
    label(xk, ytop, 'l%d' % k, rot=1)
    wire(n1['S'][0], ybot, p1['S'][0], ybot); label((n1['S'][0] + p1['S'][0]) / 2, ybot, 'vref', rot=1)
    wire(n2['S'][0], ybot, p2['S'][0], ybot); label((n2['S'][0] + p2['S'][0]) / 2, ybot, 'vss', rot=1)
    # gates: b<k> on nfet_vref and pfet_vss (loop under the row); bb<k> on pfet_vref and nfet_vss
    gx_l, gx_r = n1['G'][0], p2['G'][0]
    wire(gx_l, Ys, gx_l, Yb); wire(gx_l, Yb, gx_r, Yb); wire(gx_r, Yb, gx_r, Ys)
    wire(p1['G'][0], Ys, n2['G'][0], Ys)                      # bb<k> between the two middle gates
    label(p1['G'][0] + 20, Ys, 'bb%d' % k, rot=1)
    sch.append('C {devices/ipin.sym} %g %g 0 0 {name=p%d lab=b%d}' % (gx_l - 60, Yb, k, k))
    wire(gx_l - 60, Yb, gx_l, Yb)
    # inverter: pfet on top (S=vdd, D=bb), nfet below (D=bb, S=vss), gates tied to the b wire
    ip = fet_w('p', xk - 60, Yp, 0, args.wp, {'B': 'vdd', 'S': 'vdd'})
    inn = fet_w('n', xk - 60, Yp + 120, 0, args.wn, {'B': 'vss', 'S': 'vss'})
    wire(ip['G'][0], Yb, ip['G'][0], Yp)                      # b wire down to the inverter gates
    wire(ip['G'][0], Yp, inn['G'][0], inn['G'][1])
    wire(ip['D'][0], ip['D'][1], inn['D'][0], inn['D'][1])    # bb node
    ymid = (ip['D'][1] + inn['D'][1]) / 2
    wire(ip['D'][0], ymid, xk, ymid); wire(xk, ymid, xk, Ys)  # bb up to the switch gates
    label(xk, ymid, 'bb%d' % k, rot=1)

# ---------------------------------------------------------------- ladder
Y0 = 0                                     # ladder rail y
for k in range(N):
    xk = PITCH * k
    # rail resistor to next node
    if k < N - 1:
        p, m = res(xk + PITCH / 2, Y0, 1)  # horizontal
        wire(xk, Y0, min(p[0], m[0]), Y0, 'n%d' % k)
        wire(max(p[0], m[0]), Y0, xk + PITCH, Y0, 'n%d' % (k + 1))
    # 2R leg = two unit resistors in series
    wire(xk, Y0, xk, 60, 'n%d' % k)
    a_p, a_m = res(xk, 90, 0, dL=args.leg_dL)
    b_p, b_m = res(xk, 150, 0, dL=args.leg_dL)
    wire(a_m[0], a_m[1], b_p[0], b_p[1], 'lm%d' % k)
    label(xk, 120, 'lm%d' % k, rot=0)
    label(xk, Y0, 'out' if k == N - 1 else 'n%d' % k, rot=1)
    # leg bottom node l<k> -> switch
    wire(b_m[0], b_m[1], xk, 210, 'l%d' % k)
    label(xk, 210, 'l%d' % k, rot=1)
    if args.style == 'wires':
        switch_block_wires(xk, k)
        continue
    # legacy style: SPDT switch of 4 FETs on a row, y=300, every pin connected by net-name labels
    cy = 300
    fet('n', xk - 150, cy, 'l%d' % k, 'b%d' % k,  'vref', 'vss', args.wn)
    fet('p', xk - 50,  cy, 'l%d' % k, 'bb%d' % k, 'vref', 'vdd', args.wp)
    fet('n', xk + 50,  cy, 'l%d' % k, 'bb%d' % k, 'vss',  'vss', args.wn)
    fet('p', xk + 150, cy, 'vss', 'b%d' % k, 'l%d' % k, 'vdd', args.wp)   # S=l, D=vss (symmetric)
    # inverter making bb<k>
    fet('n', xk - 50, 450, 'bb%d' % k, 'b%d' % k, 'vss', 'vss', args.wn)
    fet('p', xk + 50, 450, 'bb%d' % k, 'b%d' % k, 'vdd', 'vdd', args.wp)
    sch.append('C {devices/ipin.sym} %g 560 0 0 {name=p%d lab=b%d}' % (xk, k, k))

# termination leg at the LSB end
xt = -250
wire(0, Y0, xt, Y0, 'n0')
wire(xt, Y0, xt, 60, 'n0')
a_p, a_m = res(xt, 90, 0); b_p, b_m = res(xt, 150, 0)
wire(a_m[0], a_m[1], b_p[0], b_p[1], 'lmt')
label(xt, 120, 'lmt', rot=0)
wire(b_m[0], b_m[1], xt, 210, 'vss')
label(xt, 210, 'vss', rot=1)

# output
xo = PITCH * (N - 1)
wire(xo, Y0, xo + 120, Y0, 'out')
sch.append('C {devices/opin.sym} %g %g 0 0 {name=pout lab=out}' % (xo + 120, Y0))
# supplies as input pins
for i, nm in enumerate(['vdd', 'vss', 'vref']):
    sch.append('C {devices/ipin.sym} %g %g 0 0 {name=p%s lab=%s}' % (-400, -200 + 40 * i, nm, nm))
sch.append('T {%d-bit voltage-mode R-2R DAC, sky130 (xhrpoly unit R, 5V TG switches)  vout = vref*code/2^%d} -400 -300 0 0 0.6 0.6 {}'
           % (N, N))

head = 'v {xschem version=3.4.8 file_version=1.2}\nG {}\nK {type=subcircuit\nformat="@name @pinlist @symname"\ntemplate="name=x1"}\nV {}\nS {}\nE {}\n'
name = 'r2r%d' % N
os.makedirs(args.out, exist_ok=True)
open(os.path.join(args.out, name + '.sch'), 'w').write(head + '\n'.join(sch) + '\n')

# symbol (so the testbench can instantiate it hierarchically)
pins_in = ['vdd', 'vss', 'vref'] + ['b%d' % i for i in range(N)]
sym = ['v {xschem version=3.4.8 file_version=1.2}', 'G {}',
       'K {type=subcircuit\nformat="@name @pinlist @symname"\ntemplate="name=x1"}', 'V {}', 'S {}', 'E {}']
H = 20 * (len(pins_in) + 1)
sym.append('B 4 -100 0 100 %d {}' % H)
for i, p in enumerate(pins_in):
    y = 20 * (i + 1)
    sym.append('B 5 -102.5 %g -97.5 %g {name=%s dir=in}' % (y - 2.5, y + 2.5, p))
    sym.append('L 4 -120 %g -100 %g {}' % (y, y))
    sym.append('T {%s} -92 %g 0 0 0.2 0.2 {}' % (p, y - 4))
sym.append('B 5 97.5 17.5 102.5 22.5 {name=out dir=out}')
sym.append('L 4 100 20 120 20 {}')
sym.append('T {out} 92 16 0 1 0.2 0.2 {}')
sym.append('T {@symname} 0 -20 0 0 0.3 0.3 {}')
open(os.path.join(args.out, name + '.sym'), 'w').write('\n'.join(sym) + '\n')
print('wrote', os.path.join(args.out, name + '.sch'), 'and .sym;', _n['R'], 'resistors,', _n['M'], 'FETs')
