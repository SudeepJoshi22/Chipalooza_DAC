#!/usr/bin/env python3
"""Lists, per cell of a netlist, nets with only one connection (floating) and counts transistors when flattened."""
import re, sys, collections
for f in sys.argv[1:]:
    t = re.sub(r'\n\+', ' ', open(f).read()); cells = {}; cur = None
    for l in t.splitlines():
        w = l.split()
        if not w or l[0] == '*': continue
        if w[0].lower() == '.subckt': cur = w[1]; cells[cur] = (w[2:], []); continue
        if w[0].lower() == '.ends': cur = None; continue
        if cur and l[0] in 'xXcCrR':
            a = [q for q in w[1:] if '=' not in q and "'" not in q]
            q = [i for i, z in enumerate(a) if z.startswith('sky130_') or z in t and re.search(r'^\.subckt %s\b' % re.escape(z), t, re.M | re.I)]
            cells[cur][1].append((w[0], a[:q[-1]] if q else a, a[q[-1]] if q else ''))
    print('==', f); 
    for c, (ports, dev) in cells.items():
        n = collections.Counter(p for _, nets, _ in dev for p in nets)
        bad = [x for x in n if n[x] == 1 and x not in ports] + [p + ' (pin unused)' for p in ports if n[p] == 0]
        print('  %-24s %3d devices  %s' % (c, len(dev), 'FLOATING: ' + ', '.join(bad) if bad else 'ok'))
    def cnt(c): return sum(1 if 'fet' in m else cnt(m) if m in cells else {'nand2_1':4,'nand3_1':6,'inv_2':2,'inv_4':2,'inv_8':2,'a22oi_1':8,'xor2_1':10,'lsbuflv2hv_1':12}.get(m.split('__')[-1],0) for _, _, m in cells[c][1])
    top = [c for c in cells if not any(m == c for _, d in cells.values() for _, _, m in d)]
    print('  transistors (std cells approx.):', {c: cnt(c) for c in top})
