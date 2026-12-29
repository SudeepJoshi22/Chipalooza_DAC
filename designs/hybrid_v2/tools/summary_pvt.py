#!/usr/bin/env python3
"""Collects the results of run_pvt.sh into log/pvt_results.txt (committed).   python3 designs/hybrid_v2/tools/summary_pvt.py"""
import csv, glob, json, os, re
import numpy as np
V = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); L = V + '/results/pvt/'; o = ['Wide simulation set of v2 with self-timed latches, transistor level, before layout. Made by tools/summary_pvt.py from run_pvt.sh.', '']
S = {}
for f in glob.glob(L + '*/*/*/metrics.json'): p = f.split('/'); S[p[-4]] = (p[-2], json.load(open(f)), os.path.dirname(f))
def g(d, k): v = d.get(k); return '%.4g' % v if isinstance(v, float) else str(v)
o.append('## 64 codes over the range (step 63) and the last 64 codes, one code at a time'); o.append('%-14s %-34s %8s %8s %8s %8s %9s %s' % ('job', 'condition', 'INL-', 'INL+', 'offs mV', 'gain %', 'minDNL', 'squeezed / monotonic'))
for n in sorted(S):
    c, m, d = S[n]
    if '/static' not in d: continue
    A = np.loadtxt(d + '/data.txt', skiprows=1, usecols=(0, 1)); k, v = A[:, 0], A[:, 1]; v_ref = float(m.get('vref', 0)) or float(re.search(r'vrefh([\d.]+)|', c).group(1) or 0) or float(re.search(r'([\d.]+)V', c).group(1))
    if n.startswith('vref_'): v_ref = float(n.split('_')[1])
    s = v_ref / 4096; q = np.diff(v) / s
    if k[1] - k[0] == 1: o.append('%-14s %-34s %8s %8s %8s %8s %+9.3f %d / %s' % (n, c, '', '', '', '', q.min() - 1, (q < .5).sum(), (q > 0).all()))
    else:
        w = (k >= 126) & (k <= 3970); p = np.polyfit(k[w][[0, -1]], v[w][[0, -1]], 1); e = (v[w] - np.polyval(p, k[w])) / s; o.append('%-14s %-34s %+8.3f %+8.3f %+8.3f %+8.3f' % (n, c, e.min(), e.max(), (v[w][0] - k[w][0] * s) * 1e3, (p[0] / s - 1) * 100))
o += ['', '## settling, wake-up, noise, current']
for f in sorted(glob.glob(L + '*.log')):
    for l in open(f):
        if re.match(r'(settle_|glitch|noise|idd|wake) ', l) or re.match(r'\S+\.yaml', l): o.append('%-16s %s' % (os.path.basename(f)[:-4], re.sub(r'\s+', ' ', l.strip())[:300]))
for c in ('tt', 'ss'):
    R = [r for f in sorted(glob.glob(L + 'mc_%s_*.csv' % c)) for r in csv.DictReader(open(f))]
    if not R: continue
    o += ['', '## mismatch, %s, %d chips' % (c, len(R)), '%-14s %8s %8s   mean-3s .. mean+3s    worst chip' % ('', 'mean', 'sigma')]
    for k in ('dnl_min', 'dnl_max', 'inl_buf_neg', 'inl_buf_pos', 'inl_core_neg', 'inl_core_pos', 'offset_mV', 'gain_pct'):
        x = np.array([float(r[k]) for r in R]); m, s = x.mean(), x.std(ddof=1); o.append('%-14s %8.3f %8.3f   %7.3f .. %7.3f    %7.3f' % (k, m, s, m - 3 * s, m + 3 * s, x[np.abs(x).argmax()]))
    o.append('chips inside all limits: %d of %d' % (sum(float(r['dnl_min']) > -1 and float(r['dnl_max']) < 1 and max(abs(float(r['inl_buf_neg'])), abs(float(r['inl_buf_pos']))) < 4 and abs(float(r['offset_mV'])) < 10 and abs(float(r['gain_pct'])) < 1 for r in R), len(R)))
open(V + '/log/pvt_results.txt', 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
