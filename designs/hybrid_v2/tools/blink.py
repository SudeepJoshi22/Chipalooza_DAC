#!/usr/bin/env python3
"""Which cells blink at a code step? Records the switch signals of all cells for 12 ns with 20 ps steps.   blink.py cand/A6.yaml 2047 2048 ..."""
import os, re, subprocess, sys, tempfile
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', '..', '..', 'bench'))
from dacbench import twin, deck as D
def one(yaml, a, b):
    d = D.Design(yaml); E = os.environ.get; c = D.full_cond(corner=E('CORNER', 'tt'), temp=float(E('TEMP', 27)), avdd=float(E('AVDD', 3.3))); L, vl = D._common(d, c, 'blink'); L += D._load(d, c, 'out'); txt = open(d.netlist).read(); U = 7 if 'hd_dec4' in txt else 6
    for k in range(12):
        x, y = (a >> k) & 1, (b >> k) & 1; L.append('Vd%d d%d 0 ' % (k, k) + ('%g' % (vl * x) if x == y else 'PWL(0 %g 20n %g 21n %g)' % (vl * x, vl * x, vl * y)))
    m = 'hd_bdrv' in txt; sig = ['xdut.xarr.xu%d.swn' % k for k in range(1, 2 ** U)] + [('xdut.xarr.s%d' if m else 'xdut.b%db') % q for q in range(11 - U, -1, -1)]; w8 = [2 ** (12 - U)] * (2 ** U - 1) + [2 ** q for q in range(11 - U, -1, -1)]
    rows = ['xdut.xarr.r%d' % j for j in range(1, 16 if U == 7 else 8)] + ['xdut.xarr.c%d' % j for j in range(1, 8)]
    L = L[:2] + ['.option reltol=1e-4 vntol=1e-7'] + L[2:] + ['.control', 'set wr_singlescale', 'set wr_vecnames', 'save ' + ' '.join('v(%s)' % s for s in sig + rows), 'tran 20p 33n 19n 20p', 'wrdata a.txt ' + ' '.join('v(%s)' % s for s in sig + rows), '.endc', '.end']
    with tempfile.TemporaryDirectory(prefix='bl_') as w:
        open(w + '/.spiceinit', 'w').write(D.SPICEINIT % 1); open(w + '/d.spice', 'w').write('\n'.join(L) + '\n'); twin.add_guess(d, w + '/d.spice'); p = subprocess.run(['ngspice', '-b', 'd.spice'], cwd=w, capture_output=True, text=True)
        if not os.path.exists(w + '/a.txt'): return (p.stdout + p.stderr)[-800:]
        A = np.loadtxt(w + '/a.txt', skiprows=1)
    t = A[:, 0] * 1e9 - 20; on = (A[:, 1:1 + len(sig)] < c['avdd'] / 2 - .25); W = on @ np.array(w8); o = ['%s %d->%d %s %g C: on-weight min %d max %d LSB, error area %+.0f LSB ns' % (os.path.basename(yaml), a, b, c['corner'], c['temp'], W.min(), W.max(), np.trapezoid(W - np.clip(W, min(a, b), max(a, b)), t))]
    def ev(M, names, inv):
        q = []
        for j, n in enumerate(names):
            e = np.where(np.diff(M[:, j].astype(int)) != 0)[0]
            if len(e): q.append('%s %s %s' % (n.split('.')[-2] + '.' + n.split('.')[-1] if 'xu' in n else n.split('.')[-1], 'BLINK' if len(e) > 1 else 'step', ','.join('%.2f' % t[k] for k in e)))
        return q
    e = ev(on, sig, 1); o.append('  cells: ' + '; '.join(e[:40]) + (' ... %d in all' % len(e) if len(e) > 40 else '')); o.append('  lines: ' + '; '.join(ev(A[:, 1 + len(sig):] > c['avdd'] / 2, rows, 0))); return '\n'.join(o)
if __name__ == '__main__':
    n = list(map(int, sys.argv[2:])); [print(one(sys.argv[1], a, b), flush=True) for a, b in zip(n[::2], n[1::2])]
