#!/usr/bin/env python3
"""Is hybrid12_dc.spice equivalent to hybrid12_ref.spice at DC?  1) every cell switch has the same level at all 4096 codes, and the switched weight equals the
code; 2) all blocks outside the digital path are the same text.   python3 designs/hybrid_v2/tools/dc_equiv.py"""
import os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import logic_levels as G
A, B = [os.path.join(H, '..', 'hybrid12_%s.spice' % k) for k in ('ref', 'dc')]
net = {k: k for k in ('avdd', 'avss', 'dvdd', 'dvss', 'ena', 'ref_sel', 'buf_byp')}; net.update({'d%d' % k: 'd%d' % k for k in range(12)})
bad = 0; E = [G.Eval(f, 'hybrid12', net) for f in (A, B)]
for c in range(4096):
    i = dict(ena=1, ref_sel=0, buf_byp=0, **{'d%d' % k: (c >> k) & 1 for k in range(12)}); a, b = [e(i) for e in E]
    ua = [1 - a['xdut.xarr.xu%d.swn' % k] for k in range(1, 64)]; ub = [1 - b['xdut.xarr.xu%d.swn' % k] for k in range(1, 64)]; la = [1 - a['xdut.xarr.s%d' % k] for k in range(6)]; lb = [b['xdut.b%d' % k] for k in range(6)]
    bad += ua != ub or la != lb or 64 * sum(ua) + sum(x << k for k, x in enumerate(la)) != c
print('codes with a different switch pattern or a wrong sum: %d of 4096' % bad)
S = [dict(re.findall(r'(?ms)^\.subckt (\S+)(.*?)^\.ends', open(f).read())) for f in (A, B)]; same = [k for k in S[1] if S[0].get(k) == S[1][k]]
print('blocks with identical text: %s\ndifferent: %s\nonly in the real one: %s' % (' '.join(same), ' '.join(k for k in S[1] if k not in same), ' '.join(k for k in S[0] if k not in S[1])))
