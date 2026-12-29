#!/usr/bin/env python3
"""v1 against v2: full-scale steps and the 2047 -> 2048 glitch, from the saved simulations.   scripts/dk.sh . 'python3 designs/hybrid_v2/tools/plot_v1_v2.py'"""
import os, re
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); C = (('v1', 'hybrid', '#f47230'), ('v2', 'hybrid_v2', '#257de0')); INK, SUB = '#191919', '#666666'
plt.rcParams.update({'font.size': 10, 'axes.edgecolor': '#cccccc', 'axes.labelcolor': SUB, 'xtick.color': SUB, 'ytick.color': SUB, 'text.color': INK, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.grid': True, 'grid.color': '#ececec'})
def step(d, k):
    p = '%s/%s/results/settle_%s/tt_27C_3.3V/' % (R, d, k); A = np.loadtxt(p + 'data.txt', skiprows=1, usecols=(0, 1)); t, v = A[:, 0] * 1e6, A[:, 1]
    mid = (v[0] + v[-1]) / 2; return t, v, mid
def edge(d, k):                                                                       # time of the code change = first moment of the input edge in the deck
    s = open('%s/%s/results/settle_%s/tt_27C_3.3V/deck.spice' % (R, d, k)).read(); m = re.search(r'^Vd11 .*PWL\((.*?)\)', s, re.M | re.I); q = m.group(1).split(); return float(re.sub('[a-z]+$', '', q[2])) * {'n': 1e-3, 'u': 1}.get(q[2][-1], 1e6)
if __name__ == '__main__':
    f, ax = plt.subplots(1, 3, figsize=(13, 4))
    for a, k, ti in zip(ax, ('up', 'down'), ('Full-scale step up', 'Full-scale step down')):
        for n, d, c in C:
            t, v, _ = step(d, k); t = t - edge(d, k); m = (t > -.3) & (t < 4.5); a.plot(t[m], v[m], color=c, lw=2, label=n)
        a.set(title=ti, xlabel='time after the code change (us)', ylabel='output (V)', xlim=(-.3, 4.5)); a.legend(frameon=False)
    for n, d, c in C:
        t, v, _ = np.loadtxt('%s/hybrid_v2/results/glitch_%s.txt' % (R, n)).T; m = (t > -50) & (t < 700); ax[2].plot(t[m], (v[m] - v[0]) / (3.3 / 4096), color=c, lw=2, label=n)
    ax[2].set(title='Hardest single step, 2047 to 2048', xlabel='time after the code change (ns)', ylabel='change of the output (LSB)', xlim=(-50, 700)); ax[2].legend(frameon=False)
    f.tight_layout(); f.savefig(R + '/hybrid_v2/img/v1_v2.png', dpi=130)
