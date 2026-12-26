#!/usr/bin/env python3
"""Direct DC points of the complete DAC (hybrid66, 100 kohm load), to check buffered_curve.py.  usage: corner temp avdd ibias_uA"""
import os, re, subprocess, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/../../bench')
from dacbench import deck as D
c, T, V, I = sys.argv[1], *map(float, sys.argv[2:5]); tag = '%s_%gC_%gV_%guA' % (c, T, V, I); wd = H + '/buffer_err/full_' + tag; os.makedirs(wd, exist_ok=True); os.chdir(wd)
codes = [128, 511, 512, 1000, 1023, 1024, 1503, 1504, 2016, 2047, 2048, 2399, 2400, 3071, 3072, 3551, 3552, 3967]
net = H + '/net/hybrid66.spice'; pins = re.sub(r'\n\+', ' ', open(net).read()).split('.subckt hybrid66 ')[1].split('\n')[0].split()
d = ['* pts', '.lib /foss/pdks/sky130A/libs.tech/combined/sky130.lib.spice ' + c, '.temp %g' % T, '.include /foss/pdks/sky130A/libs.ref/sky130_fd_sc_hvl/spice/sky130_fd_sc_hvl.spice', '.include ' + net,
     '.option reltol=1e-6 vntol=1e-9', 'X1 ' + ' '.join(pins) + ' hybrid66', 'Va avdd 0 %g' % V, 'Vd dvdd 0 1.8', 'Vs1 avss 0 0', 'Vs2 dvss 0 0', 'Vr vrefh 0 %g' % V, 'Ib avdd ibias %gu' % I,
     'RL out 0 100k', 'Ven ena 0 1.8', 'Vrs ref_sel 0 0', 'Vby buf_byp 0 0'] + ['Rt%d tst%d 0 1meg' % (i, i) for i in range(3)] + ['Vb%d d%d 0 0' % (i, i) for i in range(12)] + ['.control', 'set numdgt=10']
for k in codes: d += ['alter vb%d %g' % (i, 1.8 * ((k >> i) & 1)) for i in range(12)] + ['op', 'print v(out) v(out_unbuf) i(va)']
open('.spiceinit', 'w').write(D.SPICEINIT % 1); open('t.spice', 'w').write('\n'.join(d + ['.endc', '.end']) + '\n')
r = subprocess.run(['ngspice', '-b', 't.spice'], capture_output=True, text=True).stdout
x = np.array([float(l.split('=')[1]) for l in r.splitlines() if re.match(r'(v\(out|i\(v)', l)]).reshape(-1, 3)
np.savetxt('../full_%s.txt' % tag, np.c_[codes[:len(x)], x], fmt='%d %.9f %.9f %.4g', header='code out out_unbuf i_avdd'); print(tag, len(x), 'points')
