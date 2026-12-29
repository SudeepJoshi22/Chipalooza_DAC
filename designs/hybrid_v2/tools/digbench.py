#!/usr/bin/env python3
"""Transistor-level bench of the digital path only: level shifters, XOR, filters, decoders, cell gates and the current switches as load. The analog
part is replaced by fixed voltages, so ALL 126 steps where a big cell switches run in minutes instead of days.

  digbench.py [netlist] [corner temp avdd dvdd ...]      e.g. digbench.py hybrid12_ref.spice tt 27 3.3 1.8 ss -40 3.0 1.62

Environment: JOBS (parallel ngspice, default 3; up to 1.5 GB each), MC=<seed> (random device mismatch), CW (extra wire capacitance on every net, fF), SKEW_NS (rising bits late).
For each step it reports the error area: integral of the switched-on weight outside the range between the two codes, in LSB ns."""
import os, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', '..', '..', 'bench'))
from dacbench import deck as D
E = os.environ.get; SLOT = float(E('SLOT', 20)); TMAX = E('TMAX', '0.25n'); TH = int(E('TH', 3)); TR = 1.0; VP = 1.9
LIB = D.Design(os.path.join(H, '..', 'hybrid12_ref.yaml'))


def cut(path):
    """level shifters + array of the netlist, with every current source replaced by a fixed voltage and the ladder removed"""
    s = open(path).read(); ls = '\n'.join(l for l in s.split('\n') if re.match(r'XLS\d+ ', l, re.I))
    s = re.sub(r'\.subckt hybrid12 .*?\.ends hybrid12', '', s, flags=re.S | re.I)
    m = re.search(r'\.subckt cs_cell .*?\n(.*?)\.ends', s, re.S | re.I); body = '\n'.join(l for l in m.group(1).split('\n') if re.match(r'X[AB] ', l, re.I)); body = re.sub(r'\bp\b(?= avdd)', 'vbp', body)
    s = s.replace(m.group(1), body + '\n'); s = re.sub(r'(?im)^XLAD .*$', '\n'.join('Rl%d n%d core 1' % (k, k) for k in range(1, 5)), s)
    cw = float(E('CW', 0))
    if cw:                                                                               # wire capacitance on every net driven by a standard cell
        s = re.sub(r'(?im)^(X\S+) (.* (\S+) sky130_fd_sc_hvl__\S+)$', lambda q: q.group(0) + '\nCw%s %s 0 %gf' % (q.group(1), q.group(3), cw), s)
    return s, ls


def codes(sel=None):
    """every unary step up and back down, then on to the next cell (that third step is not judged)"""
    return [s for v in range(63) if sel is None or v in sel for s in ((v * 64 + 63, v * 64 + 64), (v * 64 + 64, v * 64 + 63), (v * 64 + 63, v * 64 + 127))]


def run(q):
    net, ls, corner, temp, avdd, dvdd, seq = q; n = len(seq); sk = float(E('SKEW_NS', 0)); mc = E('MC')
    L = ['* digital path', '.lib %s %s%s' % (LIB.lib, corner, '_mm' if mc else '')] + (['.option seed=%s' % mc] if mc else []) + ['.temp %g' % temp] + ['.include %s' % p for p in LIB.includes] + [net, 'Vavdd avdd 0 %g' % avdd, 'Vavss avss 0 0', 'Vdvdd dvdd 0 %g' % dvdd, 'Vvbp vbp 0 %g' % (avdd - 3.3 + VP), 'Vcore core 0 0.8', ls]
    L.append('XARR avdd avss vbp vbp ' + ' '.join('b%d b%db' % (k, k) for k in range(11, -1, -1)) + ' core hd_array')
    for k in range(12):
        p = ['0 %g' % (dvdd * ((seq[0][0] >> k) & 1))]
        for i, (a, b) in enumerate(seq):
            x, y = (a >> k) & 1, (b >> k) & 1; t = SLOT * i + 4 + sk * (y > x)
            if x != y: p += ['%gn %g' % (t, dvdd * x), '%gn %g' % (t + TR, dvdd * y)]
        L.append('Vd%d d%d 0 PWL(%s)' % (k, k, ' '.join(p)))
    sig = ['xarr.xu%d.swn' % k for k in range(1, 64)] + ['xarr.s%d' % k for k in range(5, -1, -1)]
    T = SLOT * n + 4
    L += ['.option reltol=2e-3 abstol=1e-11 vntol=1e-5 method=gear', '.control', 'set wr_singlescale', 'set wr_vecnames', 'save ' + ' '.join('v(%s)' % s for s in sig), 'tran 50p %gn 0 %s' % (T, TMAX), 'wrdata a.txt ' + ' '.join('v(%s)' % s for s in sig), '.endc', '.end']
    with tempfile.TemporaryDirectory(prefix='dg_') as w:
        open(w + '/.spiceinit', 'w').write(D.SPICEINIT % TH); open(w + '/d.spice', 'w').write('\n'.join(L) + '\n'); p = subprocess.run(['ngspice', '-b', 'd.spice'], cwd=w, capture_output=True, text=True)
        if not os.path.exists(w + '/a.txt'): raise RuntimeError((p.stdout + p.stderr)[-1500:])
        A = np.loadtxt(w + '/a.txt', skiprows=1)
    t = A[:, 0] * 1e9; V = A[:, 1:]; vth = avdd / 2 - .25; on = np.clip((vth + .3 - V) / .6, 0, 1); W = on @ np.array([64.] * 63 + [32, 16, 8, 4, 2, 1]); r = []
    for i, (a, b) in enumerate(seq):
        m = (t >= SLOT * i + 3.5) & (t < SLOT * (i + 1) + 3.5); lo, hi = min(a, b), max(a, b); e = W[m] - np.clip(W[m], lo, hi); x = V[m] < vth
        bl = [k + 1 for k in range(63) if (np.diff(x[:, k].astype(int)) != 0).sum() > 1]; ok = abs(W[m][-1] - b) < .5
        c = np.where(np.diff(x.any(axis=1).astype(int)) != 0)[0]
        r.append((a, b, np.trapezoid(e, t[m]), bl, ok))
    return r


def sweep(path, corner, temp, avdd, dvdd, jobs=int(E('JOBS', 3))):
    net, ls = cut(path); S = codes(); n = -(-len(S) // jobs); P = [S[i:i + n] for i in range(0, len(S), n)]
    with ThreadPoolExecutor(jobs) as ex: return [x for r in ex.map(run, [(net, ls, corner, temp, avdd, dvdd, p) for p in P]) for x in r]


def text(R, name):
    U = [r for r in R if abs(r[0] - r[1]) == 1]; b = [r for r in U if r[3]]; w = sorted(U, key=lambda r: -abs(r[2]))[:3]; bad = [r for r in R if not r[4]]
    s = '%s: %d steps, %d with a blinking cell; error area median %.0f, worst %s LSB ns; wrong end codes %d' % (name, len(U), len(b), np.median([abs(r[2]) for r in U]), ', '.join('%.0f (%d->%d)' % (abs(r[2]), r[0], r[1]) for r in w), len(bad))
    return s + ('\n    blinking at: ' + ' '.join('%d->%d' % r[:2] for r in b[:16]) + (' ...' if len(b) > 16 else '') if b else '')


if __name__ == '__main__':
    a = sys.argv[1:]; f = a.pop(0) if a and a[0].endswith('.spice') else os.path.join(H, '..', 'hybrid12_ref.spice'); a = a or ['tt', '27', '3.3', '1.8']
    for i in range(0, len(a), 4): c, *n = a[i:i + 4]; n = list(map(float, n)); print(text(sweep(f, c, *n), '%s %s %g C %g V / %g V' % (os.path.basename(f)[:-6], c, *n)), flush=True)
