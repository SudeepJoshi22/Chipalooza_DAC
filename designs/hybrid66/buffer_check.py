#!/usr/bin/env python3
"""Output buffer (out_buffer + out_bias exactly as netlisted in net/hybrid66.spice) over the proposal's operating range.
Source 100 kohm (ladder), load 100 kohm || 30 pF. Writes buffer_err/<tag>.txt (vin, vout) for buffered_curve.py.
usage: buffer_check.py corner temp avdd ibias_uA load(gnd|mid)      one condition, prints one line"""
import os, re, subprocess, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/../../bench')
from dacbench import deck as D
c, T, V, I, load = sys.argv[1], *map(float, sys.argv[2:5]), sys.argv[5]
tag = '%s_%gC_%gV_%guA_%s' % (c, T, V, I, load); wd = '%s/buffer_err/%s.d' % (H, tag); os.makedirs(wd, exist_ok=True)
net = re.sub(r'\n\+', ' ', open(H + '/net/hybrid66.spice').read()); sub = ''
for n in ('out_buffer', 'out_bias'):
    sub += re.search(r'(?ms)^\.subckt %s .*?^\.ends.*?$' % n, net).group(0) + '\n'
pins = {n: re.search(r'\.subckt %s (.*)' % n, sub).group(1).split() for n in ('out_buffer', 'out_bias')}
M = dict(vdd='vdd', vss='0', en='vdd', enb='0', vbn1='ib', ibias='ib'); inst = lambda n: 'X%s %s %s' % (n, ' '.join(M.get(p, p) for p in pins[n]), n)
d = ['* buffer', '.lib /foss/pdks/sky130A/libs.tech/combined/sky130.lib.spice ' + c, '.temp %g' % T, '.option reltol=1e-5 vntol=1e-8', sub, inst('out_buffer'), inst('out_bias'),
     'Vdd vdd 0 %g' % V, 'Ib vdd ib %gu' % I, 'Rs s in 100k', 'Vl l 0 %g' % (V / 2 if load == 'mid' else 0), 'RL out l 100k noisy=0', 'CL out 0 30p',
     'Vin s 0 dc %g ac 1 pulse(%g %g 1u 1n 1n 30u 100u)' % (V / 2, V / 32, V * 31 / 32), '.control', 'set wr_singlescale', 'op', 'print i(vdd)',
     'dc Vin 0 %g 0.02' % V, 'wrdata dc.txt v(out)', 'tran 10n 61u 0 20n', 'wrdata tr.txt v(out)', 'ac dec 20 100 100meg', 'wrdata ac.txt vdb(out)',
     'noise v(out) Vin dec 20 10 100k', 'setplot noise2', 'print onoise_total', '.endc', '.end']
os.chdir(wd); open('.spiceinit', 'w').write(D.SPICEINIT % 1); open('t.spice', 'w').write('\n'.join(d) + '\n')
o = subprocess.run(['ngspice', '-b', 't.spice'], capture_output=True, text=True).stdout
g = lambda k: next((float(l.split('=')[1]) for l in o.splitlines() if l.startswith(k)), float('nan'))
x = np.loadtxt('dc.txt'); np.savetxt('../%s.txt' % tag, x); e = (x[:, 1] - x[:, 0]) * 1e3; r = (x[:, 0] >= .0999) & (x[:, 0] <= V - .0999)
lin = abs(e[r] - np.polyval(np.polyfit(x[r, 0], e[r], 1), x[r, 0])).max() / (V / 4.096); t = np.loadtxt('tr.txt')
def st(a, b):
    q = t[(t[:, 0] >= a) & (t[:, 0] < b)]; k = np.where(abs(q[:, 1] - q[-1, 1]) > V / 8192)[0]; return (q[k[-1], 0] - a) * 1e6
print('%-24s Idd %5.1f uA | max error %.2f mV in range, curvature %.2f LSB | settling up %.1f down %.1f us | peaking %.1f dB | noise %.0f uV' % (
    tag, -g('i(vdd)') * 1e6, abs(e[r]).max(), lin, st(1e-6, 31e-6), st(31.002e-6, 61e-6), np.loadtxt('ac.txt')[:, 1].max(), g('onoise_total') * 1e6))
