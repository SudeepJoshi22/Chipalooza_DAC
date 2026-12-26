#!/usr/bin/env python3
"""Own inner buffer, exploration only (sizes are examples, not a decision).
Two-stage unity-gain buffer: complementary folded-cascode input (native NMOS pair + 5 V PMOS pair) + PMOS
common-source output with NMOS sink. Bias from ideal 2.5 uA sources, shared by all copies in a deck.
usage: buf_explore.py <size S|M|L> <pairs np|n|p> <seed|0 = nominal> [copies]"""
import subprocess, sys, os
import numpy as np
sys.path.insert(0, '/foss/designs/bench')
from dacbench import deck as D
size, pairs, seed = sys.argv[1], sys.argv[2], int(sys.argv[3]); N = int(sys.argv[4]) if len(sys.argv) > 4 else 1
wd = 'run_%s_%s_%d' % (size, pairs, seed); os.makedirs(wd, exist_ok=True); os.chdir(wd)
# PDK: mult= only scales mismatch, m= only scales current -> always give both
open('.spiceinit', 'w').write(D.SPICEINIT % 1)
#        multiplier of: native pair 20/4, PMOS pair 20/4, bottom mirror 4/8, top source 4/8
SZ = {'S': (2, 4, 4, 4), 'M': (8, 16, 12, 12), 'L': (16, 32, 24, 24)}[size]
NN, PP, NV = 'sky130_fd_pr__nfet_g5v0d10v5', 'sky130_fd_pr__pfet_g5v0d10v5', 'sky130_fd_pr__nfet_05v0_nvt'
mn, mp, mb, mt = SZ
b = ['.subckt buf in out vdd vss vbn1 vbp1 vbn2 vbp2']; area = [0]
def m(n, d, g, s, bk, mod, W, L, k):
    b.append('X%s %s %s %s %s %s W=%g L=%g nf=1 mult=%d m=%d' % (n, d, g, s, bk, mod, W, L, k, k)); area[0] += W * L * k
if 'n' in pairs:
    m('n1', 'pa', 'out', 'sn', 'vss', NV, 20, 4, mn); m('n2', 'pb', 'in', 'sn', 'vss', NV, 20, 4, mn); m('nt', 'sn', 'vbn1', 'vss', 'vss', NN, 4, 2, 2)
if 'p' in pairs:
    m('p1', 'na', 'out', 'sp', 'vdd', PP, 20, 4, mp); m('p2', 'nb', 'in', 'sp', 'vdd', PP, 20, 4, mp); m('pt', 'sp', 'vbp1', 'vdd', 'vdd', PP, 4, 8, 2 * mt)
# top sources are 2 units = 5 uA (bias diode is mt units at 2.5 uA)
m('t1', 'pa', 'vbp1', 'vdd', 'vdd', PP, 4, 8, 2 * mt); m('t2', 'pb', 'vbp1', 'vdd', 'vdd', PP, 4, 8, 2 * mt)
m('c1', 'x', 'vbp2', 'pa', 'vdd', PP, 10, 1, 2); m('c2', 'o1', 'vbp2', 'pb', 'vdd', PP, 10, 1, 2)
m('c3', 'x', 'vbn2', 'na', 'vss', NN, 10, 1, 1); m('c4', 'o1', 'vbn2', 'nb', 'vss', NN, 10, 1, 1)
m('b1', 'na', 'x', 'vss', 'vss', NN, 4, 8, mb); m('b2', 'nb', 'x', 'vss', 'vss', NN, 4, 8, mb)
m('o', 'out', 'o1', 'vdd', 'vdd', PP, 10, .5, 4); m('os', 'out', 'vbn1', 'vss', 'vss', NN, 4, 2, 4)
b += ['Cc out z %s' % os.environ.get('CC', '2p'), 'Rz z o1 %s' % os.environ.get('RZ', '1'), '.ends']
d = ['* own buffer', '.lib /foss/pdks/sky130A/libs.tech/combined/sky130.lib.spice tt']
if seed: d += ['.param mc_mm_switch=1', '.option seed=%d' % seed]
d += b + ['Vdd vdd 0 3.3', 'Vin in 0 1.65',
     'Ib1 vdd vbn1 2.5u', 'Xb1 vbn1 vbn1 0 0 %s W=4 L=2 nf=1 mult=1' % NN,
     'Ib2 vbp1 0 2.5u', 'Xb2 vbp1 vbp1 vdd vdd %s W=4 L=8 nf=1 mult=%d m=%d' % (PP, mt, mt),
     'Ib3 vdd vbn2 2.5u', 'Xb3 vbn2 vbn2 0 0 %s W=1 L=4 nf=1 mult=1' % NN,
     'Ib4 vbp2 0 2.5u', 'Xb4 vbp2 vbp2 vdd vdd %s W=2 L=4 nf=1 mult=1' % PP]
for i in range(N): d += ['X%d in o%d vdd 0 vbn1 vbp1 vbn2 vbp2 buf' % (i, i), 'Cl%d o%d 0 1p' % (i, i)]
d += ['.control', 'dc Vin 0.05 3.25 0.1', 'wrdata out.txt ' + ' '.join('v(o%d)' % i for i in range(N)),
      'op', 'print i(vdd)', '.endc', '.end']
if not seed:   # step response of one buffer, 1 tap pair = 103 mV
    d[-1:-1] = []; d.insert(-2, 'alter @Vin[pulse] = [ 1.6 1.7 1u 1n 1n 20u 40u ]'); d.insert(-2, 'tran 10n 12u'); d.insert(-2, 'meas tran vfin find v(o0) at=11.9u')
    d.insert(-2, 'wrdata tr.txt v(o0)')
open('t.spice', 'w').write('\n'.join(d) + '\n')
r = subprocess.run(['ngspice', '-b', 't.spice'], capture_output=True, text=True)
try: a = np.loadtxt('out.txt')
except Exception: sys.exit('FAILED ' + wd + (r.stdout + r.stderr)[-1500:])
vin, e = a[:, 0], (a[:, 1::2] - a[:, [0]]) * 1e3
np.save('err.npy', np.c_[vin, e])
if not seed:
    idd = [l for l in r.stdout.splitlines() if l.startswith('i(vdd)')]
    print('NOM size %s pairs %-2s  gate area %.0f um2  %s' % (size, pairs, area[0], idd))
    print('   Vin  ' + ' '.join('%6.2f' % v for v in vin[::2])); print('   mV   ' + ' '.join('%6.2f' % v for v in e[::2, 0]))
    t = np.loadtxt('tr.txt'); y = t[:, 1]; bad = np.where(abs(y - y[-1]) > .4e-3)[0]
    print('   100 mV step settles to 0.4 mV in %.2f us' % ((t[bad[-1], 0] - 1e-6) * 1e6 if len(bad) else 0))
