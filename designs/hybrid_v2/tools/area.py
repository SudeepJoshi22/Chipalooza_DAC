#!/usr/bin/env python3
"""Area estimate of hybrid12 from its reference netlist. No layout exists yet, so this is an estimate, not a measurement.

  python3 designs/hybrid_v2/tools/area.py <netlist>

Device footprint = drawn size plus hand-chosen margins (contacts, end caps, spacing). Standard cells use their LEF size.
The routing factors at the end are assumptions; they cover wells, guard rings, dummies, wiring and unused space.
"""
import math, os, sys
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, D + '/../hybrid')
from compare_ref import flat, load
dev = flat(load(sys.argv[1]), 'hybrid12')
CELL_W = dict(a21o_1=4.32, a21oi_1=3.36, and2_1=3.36, and3_1=3.84, buf_1=2.40, buf_4=4.80, inv_1=1.44, inv_2=2.40, lsbuflv2hv_1=21.12,
              nand2_1=2.40, o21a_1=4.32, or2_1=3.36, or3_1=3.84, xor2_1=5.28, dlxtp_1=8.16, nor3_1=3.36, buf_2=3.36, buf_8=9.6, inv_4=3.84)                    # um, hvl LEF; lsbuflv2hv_1 is two rows high
ROW = 4.07


def fet(w, l, m):
    nf = max(1, math.ceil(w / 20.0)); wf = w / nf                                   # fold wide devices to fingers of 20 um or less
    return m * nf * (l + 0.8) * (wf + 1.2)                                          # one shared contact + spacing per finger; end caps + spacing


def group(n, mod):
    if 'sc_hvl' in mod: return 'logic cells'
    if 'cap_mim' in mod: return 'MiM capacitor (metal, may sit above devices)'
    if 'res_' in mod: return 'resistors'
    if n.startswith('xarr.') : return 'current cells, array'
    if n.startswith('xref.xc.'): return 'current cells, reference (64 units)'
    return 'amplifiers, bias, switches'


if __name__ == '__main__':
    A = {}
    for n, (mod, _, p) in dev.items():
        k = mod.split('__')[-1]
        if 'sc_hvl' in mod: a = CELL_W[k] * ROW
        elif 'cap_mim' in mod: a = (p['w'] + 1.4) * (p['l'] + 1.4) * (p.get('m') or p.get('mf'))
        elif 'res_' in mod: a = (p['w'] + 1.3) * (p['l'] + 5.0)                     # head contacts and spacing
        else: a = fet(p['w'], p['l'], p.get('m', 1))
        g = group(n, mod); A[g] = A.get(g, 0) + a
    tot = sum(A.values()); mim = sum(v for k, v in A.items() if 'MiM' in k)
    for k, v in sorted(A.items(), key=lambda x: -x[1]): print('%-48s %8.0f um2' % (k, v))
    print('%-48s %8.0f um2' % ('sum of footprints', tot))
    for f, t in ((1.4, 'tight'), (1.7, 'expected'), (2.2, 'loose')): print('x %.1f %-9s %.3f mm2   (%.3f with the MiM placed above devices)' % (f, t, tot * f / 1e6, (tot - mim) * f / 1e6))
