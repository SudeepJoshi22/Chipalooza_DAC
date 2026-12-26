#!/usr/bin/env python3
"""Input-pair offset vs device size from the sky130A mismatch models (no design choice: a table to choose from).
Each deck holds 100 independent pairs in unity feedback style: two devices at the same current, offset = Vgs1-Vgs2."""
import subprocess, sys
import numpy as np
sys.path.insert(0, '/foss/designs/bench')
from dacbench import deck as D
open('.spiceinit', 'w').write(D.SPICEINIT % 4)
LIB = '/foss/pdks/sky130A/libs.tech/combined/sky130.lib.spice'
N = 100
DEV = {'pfet_g5v0d10v5': 'p', 'nfet_g5v0d10v5': 'n', 'nfet_03v3_nvt': 'n', 'nfet_05v0_nvt': 'n'}
print('model              W    L   Id    |Vgs|   sigma(offset) mV   -> A = sigma*sqrt(WL) mV.um')
for m, t in DEV.items():
    for W, L, I in ((10, 1, 2e-6), (20, 2, 2e-6), (20, 4, 2e-6)):
        nf = 1
        d = ['* pair', '.lib %s tt' % LIB, '.param mc_mm_switch=1', '.option seed=11', '.temp 27', 'Vdd vdd 0 3.3']
        for i in range(2 * N):
            if t == 'n':   # sources grounded, diode connected
                d += ['X%d g%d g%d 0 0 sky130_fd_pr__%s W=%g L=%g nf=%d' % (i, i, i, m, W, L, nf), 'I%d vdd g%d %g' % (i, i, I)]
            else:
                d += ['X%d g%d g%d vdd vdd sky130_fd_pr__%s W=%g L=%g nf=%d' % (i, i, i, m, W, L, nf), 'I%d g%d 0 %g' % (i, i, I)]
        d += ['.control', 'op'] + ['print v(g%d)' % i for i in range(2 * N)] + ['.endc', '.end']
        open('p.spice', 'w').write('\n'.join(d) + '\n')
        r = subprocess.run(['ngspice', '-b', 'p.spice'], capture_output=True, text=True)
        v = np.array([float(l.split('=')[1]) for l in r.stdout.splitlines() if l.startswith('v(g')])
        if len(v) != 2 * N:
            print(m, W, L, 'FAILED', (r.stderr + r.stdout)[-300:].replace('\n', ' | ')); continue
        os = v[0::2] - v[1::2]
        vg = v.mean() if t == 'n' else 3.3 - v.mean()
        s = os.std(ddof=1) * 1e3
        print('%-16s %4g %4g %4.0fu  %6.3f   %6.2f             %5.1f' % (m, W, L, I * 1e6, vg, s, s * (W * L) ** .5), flush=True)
