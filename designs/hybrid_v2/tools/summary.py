#!/usr/bin/env python3
"""Collects the results of run_final.sh into log/final_results.txt (committed).   python3 designs/hybrid_v2/tools/summary.py"""
import glob, json, os, re
V = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); L = V + '/results/logs/'; o = ['Final checks of the drawn schematic hybrid12.sch (v2). Made by tools/summary.py from the logs of run_final.sh.', '']
pat = r'^(static|settle_|glitch|noise|idd|wake|dnl_|inl_|offset|gain|monotonic|row|\S+\.yaml|  cells|  lines|.*rror)'
import numpy as np
P = {}
for f in glob.glob(V + '/results/pieces/*/static_buf/*/metrics.json'): P[int(f.split('/')[-4])] = json.load(open(f))
D = {}
for f in sorted(glob.glob(L + '*.log')):
    n = os.path.basename(f)[:-4]
    if n.startswith('piece_'): continue
    o.append('## ' + n); o += [l.rstrip()[:420] for l in open(f) if re.match(pat, l)] + ['']
o.append('## all codes, buffered output, tt 27 C 3.3 V, %d of 16 pieces' % len(P))
for k in sorted(P): o.append('%5d ' % k + ', '.join('%s=%.4g' % (q, P[k][q]) if isinstance(P[k][q], float) else '%s=%s' % (q, P[k][q]) for q in ('monotonic', 'dnl_min', 'dnl_max', 'offset_mV', 'gain_err_pct') if q in P[k]))
C = {}
for f in glob.glob(V + '/results/pieces/*/static_buf/*/data.txt'):
    for q in np.loadtxt(f, skiprows=1, usecols=(0, 1)): C[int(round(q[0]))] = q[1]
if len(C) > 4000:
    c = np.array(sorted(C)); v = np.array([C[k] for k in c]); s = 3.3 / 4096; d = np.diff(v) / s - 1; m = (c >= 128) & (c <= 3967); p = np.polyfit([128, 3967], [C[128], C[3967]], 1); e = (v - np.polyval(p, c)) / p[0]
    o.append('joined: %d codes, monotonic %s, DNL %+.3f / %+.3f, squeezed (DNL < -0.5) %d, INL end points 128..3967 %+.3f / %+.3f' % (len(c), bool((np.diff(v) > 0).all()), d.min(), d.max(), (d < -.5).sum(), e[m].min(), e[m].max()))
open(V + '/log/final_results.txt', 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
