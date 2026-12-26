#!/usr/bin/env python3
"""Output-buffer candidates in the DAC's real situation: source resistance 100k (ladder), load 100k || 30 pF to ground.
Same two-stage topology as buf_inner. usage: out_buf.py <pair size S|M> <output stage multiple> <Cc> <Rz> [corner temp vdd]"""
import subprocess, sys, os
import numpy as np
sys.path.insert(0, '/foss/designs/bench')
from dacbench import deck as D
size, ko, cc, rz = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
cor, T, V = (sys.argv[5], float(sys.argv[6]), float(sys.argv[7])) if len(sys.argv) > 5 else ('tt', 27, 3.3)
wd = 'o_' + '_'.join(sys.argv[1:]); os.makedirs(wd, exist_ok=True); os.chdir(wd); open('.spiceinit', 'w').write(D.SPICEINIT % 1)
mn, mp, mb, mt = {'S': (2, 4, 4, 4), 'M': (8, 16, 12, 12)}[size]
N, P, Z = ('sky130_fd_pr__' + q for q in ('nfet_g5v0d10v5', 'pfet_g5v0d10v5', 'nfet_05v0_nvt')); b = []
def m(n, d, g, s, bk, mod, W, L, k): b.append('X%s %s %s %s %s %s W=%g L=%g nf=1 mult=%d m=%d' % (n, d, g, s, bk, mod, W, L, k, k))
m('n1','pa','out','sn','0',Z,20,4,mn); m('n2','pb','in','sn','0',Z,20,4,mn); m('nt','sn','bn','0','0',N,4,2,2)
m('p1','na','out','sp','vdd',P,20,4,mp); m('p2','nb','in','sp','vdd',P,20,4,mp); m('pt','sp','bp','vdd','vdd',P,4,8,2*mt)
m('t1','pa','bp','vdd','vdd',P,4,8,2*mt); m('t2','pb','bp','vdd','vdd',P,4,8,2*mt)
m('c1','x','bp2','pa','vdd',P,10,1,2); m('c2','o1','bp2','pb','vdd',P,10,1,2); m('c3','x','bn2','na','0',N,10,1,1); m('c4','o1','bn2','nb','0',N,10,1,1)
m('b1','na','x','0','0',N,4,8,mb); m('b2','nb','x','0','0',N,4,8,mb)
m('o','out','o1','vdd','vdd',P,10,.5,4*ko); m('os','out','bn','0','0',N,4,2,4*ko)
# bias as buf_bias.sch
m('q1','bn','bn','0','0',N,4,2,4); m('q2','bp','bn','0','0',N,4,2,1); m('q3','bp2','bn','0','0',N,4,2,1); m('q4','bn2','bn2','0','0',N,1,4,1)
m('q5','bp','bp','vdd','vdd',P,4,8,mt); m('q6','bp2','bp2','vdd','vdd',P,2,4,1); m('q7','bn2','bp','vdd','vdd',P,4,8,mt)
lo, hi = .1, V - .1
seed = int(os.environ.get('SEED', 0))                  # SEED=n: mismatch run, DC only
d = ['* out buffer', '.lib /foss/pdks/sky130A/libs.tech/combined/sky130.lib.spice ' + cor, '.temp %g' % T] + (['.param mc_mm_switch=1', '.option seed=%d' % seed] if seed else []) + b + [
  'Cc out z ' + cc, 'Rz z o1 ' + rz, 'Vdd vdd 0 %g' % V, 'Ib vdd bn 10u', 'Rs s in 100k', 'Cf in 0 ' + os.environ.get('CF', '1f'), 'RL out 0 100k noisy=0', 'CL out 0 30p',
  'Vin s 0 dc 1.65 ac 1 pulse(%g %g 2u 1n 1n 30u 100u)' % (lo, hi),
  '.control', 'op', 'print i(vdd)', 'dc Vin 0 %g 0.05' % V, 'wrdata dc.txt v(out)', 'tran 20n 62u', 'wrdata tr.txt v(out)',
  'ac dec 20 100 100meg', 'wrdata ac.txt vdb(out)', 'noise v(out) Vin dec 20 10 100k', 'setplot previous', 'setplot noise2', 'print onoise_total', '.endc', '.end']
if seed: d = [q for q in d if not q.startswith(('tran', 'wrdata tr', 'ac ', 'wrdata ac', 'noise', 'setplot', 'print onoise'))]
open('t.spice', 'w').write('\n'.join(d) + '\n')
o = subprocess.run(['ngspice', '-b', 't.spice'], capture_output=True, text=True).stdout
g = lambda k: next((float(l.split('=')[1]) for l in o.splitlines() if l.startswith(k)), float('nan'))
x = np.loadtxt('dc.txt'); e = (x[:, 1] - x[:, 0]) * 1e3; in_ = (x[:, 0] >= .099) & (x[:, 0] <= V - .099)
fit = np.polyfit(x[in_, 0], e[in_], 1); lin = abs(e[in_] - np.polyval(fit, x[in_, 0])).max() / (V / 4.096)
if seed: print('MC', sys.argv[1], e[in_][0], e[len(e) // 2], e[in_][-1], lin); sys.exit()
t = np.loadtxt('tr.txt')
def st(a, b_):
    q = t[(t[:, 0] >= a) & (t[:, 0] < b_)]; bad = np.where(abs(q[:, 1] - q[-1, 1]) > .4e-3)[0]; return (q[bad[-1], 0] - a) * 1e6 if len(bad) else 0
pk = np.loadtxt('ac.txt')[:, 1].max()
print('%-26s Idd %5.1f uA | err(mV) 0V %.1f  .1V %.2f  mid %.2f  top-.1 %.2f  top %.1f | curve %.2f LSB | settle up %.1f dn %.1f us | peaking %.1f dB | noise %.0f uV'
      % (' '.join(sys.argv[1:]), -g('i(vdd)') * 1e6, e[0], e[in_][0], e[len(e) // 2], e[in_][-1], e[-1], lin, st(2e-6, 32e-6), st(32.002e-6, 62e-6), pk, g('onoise_total') * 1e6))
