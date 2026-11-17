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
    # SPDT switch: 4 FETs placed on a row, y=300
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
