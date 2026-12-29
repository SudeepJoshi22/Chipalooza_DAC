#!/usr/bin/env python3
"""Glitch at any code step on the complete DAC, with the core node and timing of the cell switches. Shorter window than the bench test (2.0 us after
the step at 0.2 us), so a run takes 1-3 min instead of 14.   glitch.py cand/A6.yaml 2047 2048 [2048 2047 ...]"""
import os, re, subprocess, sys, tempfile
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', '..', '..', 'bench'))
from dacbench import twin, deck as D
SK = float(os.environ.get('SKEW_NS', 0))                                              # rising bits arrive this much later than falling bits
def one(yaml, a, b, corner='tt', temp=27, avdd=3.3, keep=None):
    d = D.Design(yaml); c = D.full_cond(corner=corner, temp=temp, avdd=avdd); L, vl = D._common(d, c, 'glitch'); L += D._load(d, c, 'out'); LSB = avdd / 4096
    for k in range(12):
        x, y = (a >> k) & 1, (b >> k) & 1; L.append('Vd%d d%d 0 ' % (k, k) + ('%g' % (vl * x) if x == y else 'PWL(0 %g %gn %g %gn %g)' % (vl * x, 200 + SK * (y > x), vl * x, 201 + SK * (y > x), vl * y)))
    L = L[:2] + ['.option reltol=1e-5 vntol=1e-9'] + L[2:] + ['.control', 'set wr_singlescale', 'set wr_vecnames', 'save v(out) v(xdut.core)', 'tran 0.5n 2.2u 0 0.5n', 'wrdata a.txt v(out) v(xdut.core)', '.endc', '.end']
    with tempfile.TemporaryDirectory(prefix='gl_') as w:
        open(w + '/.spiceinit', 'w').write(D.SPICEINIT % 1); open(w + '/d.spice', 'w').write('\n'.join(L) + '\n'); twin.add_guess(d, w + '/d.spice'); p = subprocess.run(['ngspice', '-b', 'd.spice'], cwd=w, capture_output=True, text=True); A = np.loadtxt(w + '/a.txt', skiprows=1)
    t, v, k = A[:, 0] * 1e9 - 200, A[:, 1], 2 * A[:, 2]; r = []
    for q in (v, k):
        e = (q - np.where(t < 0, q[0], q[-1])) / LSB; m = t > 0; lo, hi = min(q[0], q[-1]), max(q[0], q[-1]); over = np.maximum(q - hi, lo - q) / LSB; r += [over[m].max(), np.trapezoid(e[m], t[m])]
    s = np.where(abs(v - v[-1]) > LSB / 2)[0][-1]
    if keep: np.savetxt(keep, np.c_[t, v, A[:, 2]], header='t_ns out core')
    return '%s %d->%d %s %g C%s: output peak %.2f LSB, area %+.0f LSB ns, settled to 0.5 LSB in %.0f ns; core peak %.1f LSB, area %+.0f LSB ns' % (os.path.basename(yaml), a, b, corner, temp, ' skew %g ns' % SK if SK else '', r[0], r[1], max(t[s], 0), r[2], r[3])
if __name__ == '__main__':
    n = list(map(int, sys.argv[2:])); env = os.environ
    for a, b in zip(n[::2], n[1::2]): print(one(sys.argv[1], a, b, env.get('CORNER', 'tt'), float(env.get('TEMP', 27)), float(env.get('AVDD', 3.3)), env.get('KEEP')), flush=True)
