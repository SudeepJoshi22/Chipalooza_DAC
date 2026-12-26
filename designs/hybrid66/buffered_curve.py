#!/usr/bin/env python3
"""Buffered transfer curve of the complete DAC = core curve (all codes) x reference-switch gain + buffer error(vin).
Exact at DC because the buffer input draws no current. Checked against direct points of the whole DAC (full_points.py).
usage: buffered_curve.py <core data.txt> <buffer_err/tag.txt> <buffer_err/full_tag.txt> avdd"""
import sys
import numpy as np
core = np.loadtxt(sys.argv[1], skiprows=1); b = np.loadtxt(sys.argv[2]); p = np.loadtxt(sys.argv[3]); V = float(sys.argv[4])
code, v = core[:, 2], core[:, 1]; k = np.isin(code, p[:, 0]); q = p[np.isin(p[:, 0], code)]
g = np.sum(q[:, 2] * v[k]) / np.sum(v[k] ** 2)                    # one number: loss in the ref_sel switch
u = v * g; out = u + np.interp(u, b[:, 0], b[:, 1] - b[:, 0]); lsb = V / 4096
print('ref_sel gain %.5f; combined curve vs direct whole-DAC points: worst difference %.3f LSB (core), %.3f LSB (out)' % (
    g, abs(u[k] - q[:, 2]).max() / lsb, abs(out[k] - q[:, 1]).max() / lsb))
def ana(y, lo, hi):
    m = (code >= lo) & (code <= hi); a, z = y[code == lo][0], y[code == hi][0]; l = (z - a) / (hi - lo)
    e = (y[m] - a) / l - (code[m] - lo); return e.min(), e.max(), l
lo, hi, l = ana(out, 128, 3967); d = np.diff(out) / l - 1
print('buffered: %d codes, INL %+.2f/%+.2f (128..3967), DNL %+.2f/%+.2f (all codes), DNL 128..3967 %+.2f/%+.2f, monotonic %s, offset %+.2f mV, gain %+.3f %%' % (
    len(code), lo, hi, d.min(), d.max(), d[128:3967].min(), d[128:3967].max(), bool((d > -1).all()), (out[code == 128][0] - 128 * lsb) * 1e3, (l / lsb - 1) * 100))
c = ana(u, 0, 4095); dc = np.diff(u) / c[2] - 1; print('core    : INL %+.2f/%+.2f, DNL %+.2f/%+.2f (all codes)' % (c[0], c[1], dc.min(), dc.max()))
