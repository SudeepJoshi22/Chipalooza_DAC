#!/usr/bin/env python3
"""Finds the resistor lengths that give the wanted ohms in the sky130A tt model, writes calibrated.txt for gen_sch.py."""
import subprocess, sys
sys.path.insert(0, '/foss/designs/bench')
from dacbench import deck as D
import gen_sch as G
WANT = {('nobuf', 'sL'): 500, ('buf', 'sL'): 4107, ('nobuf', 'L'): 100e3, ('buf', 'L'): 20e3}
open('.spiceinit', 'w').write(D.SPICEINIT % 1)
def ohm(model, W, Ls):
    d = ['*', '.lib /foss/pdks/sky130A/libs.tech/combined/sky130.lib.spice tt']
    for i, L in enumerate(Ls): d += ['V%d a%d 0 0.05' % (i, i), 'X%d a%d 0 0 sky130_fd_pr__%s W=%g L=%g' % (i, i, model, W, L)]
    d += ['.control', 'op'] + ['print v%d#branch' % i for i in range(len(Ls))] + ['.endc', '.end']
    open('cal.spice', 'w').write('\n'.join(d) + '\n')
    o = subprocess.run(['ngspice', '-b', 'cal.spice'], capture_output=True, text=True).stdout
    return [-0.05 / float(l.split('=')[1]) for l in o.splitlines() if 'branch =' in l]
out = []
for (v, k), R in WANT.items():
    c = G.SIZES[v]; m, W = ('res_high_po', c['sW']) if k == 'sL' else ('res_xhigh_po', c['W'])
    r1, r2 = ohm(m, W, (c[k] * .9, c[k] * 1.1)); sl = (r2 - r1) / (.2 * c[k]); L = c[k] * .9 + (R - r1) / sl
    out.append('%s %s %.3f' % (v, k, L)); print(v, k, m, 'W=%g L=%.3f ->' % (W, L), '%.1f ohm (target %g), area %.0f um2' % (ohm(m, W, (L, L))[0], R, W * L))
    if (v, k) == ('buf', 'L'): out.append('buf leg_dL %.3f' % (2188 / 2 / sl)); print('   leg units shorter by %.3f um (2188 ohm per leg, model fit)' % (2188 / 2 / sl))
open('calibrated.txt', 'w').write('\n'.join(out) + '\n')
import os; [os.remove(f) for f in ('cal.spice', '.spiceinit')]
