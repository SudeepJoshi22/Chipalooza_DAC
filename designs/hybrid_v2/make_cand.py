#!/usr/bin/env python3
"""Write complete-DAC candidates (netlist + bench yaml) into cand/.  python3 make_cand.py"""
import os, sys; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, H + '/log/plans']
import gen_netlist as g
from k5 import K5
K = dict(K5, r_pmir=(24., 8.))
CAND = dict(A6=dict(K, split=6), B7=dict(K, split=7), C7s=dict(K, split=7, src=(2.0, 16.0)), A6m=dict(K, bmatch=1), A6s=dict(K, bmatch=1, snake=1), B7s=dict(K, split=7, bmatch=1, snake=1),
            A6f=dict(K, bmatch=1, snake=1, safe=1), B7f=dict(K, split=7, bmatch=1, snake=1, safe=1), A6h=dict(K, snake=1, hold=1))
Y = open(H + '/../hybrid/hybrid12_ref.yaml').read().split('\n', 1)[1]
for n, ov in CAND.items():
    bad = [k for k in ov if k not in g.S]; assert not bad, bad
    open('%s/cand/%s.spice' % (H, n), 'w').write(g.netlist(dict(g.S, **ov)))
    open('%s/cand/%s.yaml' % (H, n), 'w').write('# complete DAC, candidate %s, written by make_cand.py\n' % n + Y.replace('name: hybrid12_ref', 'name: ' + n).replace('hybrid12_ref.spice', n + '.spice').replace('results: results_ref', 'results: results_' + n))
