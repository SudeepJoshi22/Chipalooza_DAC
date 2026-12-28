"""Output noise split by block and by frequency band. usage: noise_groups.py "<overrides dict>" """
import ast, os, re, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
import lab, numpy as np
from concurrent.futures import ThreadPoolExecutor
S = dict(lab.g.S, **ast.literal_eval(sys.argv[1] if len(sys.argv) > 1 else '{}')); c = dict(corner=os.environ.get('CORNER', 'tt'), temp=float(os.environ.get('TEMP', 27)), avdd=float(os.environ.get('AVDD', 3.3)))
def grp(k):
    k = k.replace('.msky130', ' ').split(' ')[0]
    for a, b in (('m.xref.xc', 'ref: 64-unit reference branch'), ('m.xref.xo.x0', 'ref: servo tail'), ('m.xref.xo.x1', 'ref: servo input pair'), ('m.xref.xo.x2', 'ref: servo input pair'), ('m.xref.xo.x3', 'ref: servo sinks'), ('m.xref.xo.x4', 'ref: servo sinks'),
                 ('m.xref.xo', 'ref: servo mirror+cascodes'), ('r.xref.xrd', 'ref: divider resistors'), ('r.xref', 'ref: 4R feedback resistor'), ('m.xref', 'ref: supply switch'), ('m.xa1', 'array current cells'), ('m.xa2', 'array current cells'), ('m.xa3', 'array current cells'), ('r.xlad', 'ladder resistors'),
                 ('m.xamp.xota.x1', 'amp: input pair'), ('m.xamp.xota.x2', 'amp: input pair'), ('m.xamp.xota.x3', 'amp: sinks'), ('m.xamp.xota.x4', 'amp: sinks'), ('m.xamp.xota.x7', 'amp: mirror'), ('m.xamp.xota.x8', 'amp: mirror'),
                 ('m.xamp', 'amp: rest'), ('r.xamp.xrf', 'amp: feedback resistors'), ('r.xamp', 'amp: rest'), ('m.xbias', 'bias block')):
        if k.startswith(a) and not (a.endswith(('x1', 'x2', 'x7')) and k[len(a):len(a) + 1].isdigit()): return b
    return 'other ' + k[:22]
def go(q):
    non, band = q; o = lab.run(lab.deck(S, c, non, 0, '', 'noise v(out) Vavdd dec 10 %s 1\nsetplot noise2\nprint all' % band)); dev = {}; tot = 0
    for k, x in re.findall(r'^onoise_total[._]?([\w.]*) = ([-+\d.eE]+)', o, re.M):
        if not k: tot = float(x); continue
        if re.search(r'(1overf|_id|_rd|_rs|_rg|_rb\w*|thermal|_ig\w|_corl)$', k): continue
        m = re.sub(r'(_(total|1ovf|flicker|thermal|id\w*))$', '', k) if not k.startswith('r.') else k
        m = re.split(r'(?<=v10d10)', m)[0].split('v10d10')[0] if 'msky' in m else m; dev[m] = max(dev.get(m, 0), float(x) ** 2)
    d = {}
    for m, x in dev.items(): d[grp(m)] = d.get(grp(m), 0) + x
    return tot * 1e6, {k: v ** .5 * 1e6 for k, v in d.items()}
runs = [(128, '10 100k'), (248, '10 100k'), (128, '10 1k'), (128, '1k 100k')]
with ThreadPoolExecutor(3) as ex: R = list(ex.map(go, runs))
print('%-34s %8s %8s %8s %8s   uV rms' % ('block', 'mid', 'high', '10-1k', '1k-100k'))
for k in sorted(R[1][1], key=lambda k: -R[1][1][k]):
    if R[1][1][k] > 1: print('%-34s' % k, ' '.join('%8.1f' % r[1].get(k, 0) for r in R))
print('%-34s' % 'root sum of squares', ' '.join('%8.1f' % sum(v ** 2 for v in r[1].values()) ** .5 for r in R)); print('%-34s' % 'TOTAL reported by ngspice', ' '.join('%8.1f' % r[0] for r in R))
