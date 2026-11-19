#!/usr/bin/env python3
"""Write ngspice testbenches for the r2r12 DAC (netlist from xschem: net/r2r12.spice).

    python3 tb.py static  [--temp 27] [--corner tt] [--mc SEED] [--step 1] [--tag name]
    python3 tb.py tran    [--from 2047 --to 2048] [--skew 100p] [--cload 2p]
    python3 tb.py ac      [--code 2048]          # Zout, vref->out bandwidth, noise
Each writes sim/<tag>.spice ; run it with:  ngspice -b sim/<tag>.spice
"""
import argparse, os

ap = argparse.ArgumentParser()
ap.add_argument('mode', choices=['static', 'tran', 'ac'])
ap.add_argument('--bits', type=int, default=12)
ap.add_argument('--temp', type=float, default=27)
ap.add_argument('--corner', default='tt')
ap.add_argument('--mc', type=int, default=0, help='Monte Carlo seed (0 = nominal, no mismatch)')
ap.add_argument('--vref', type=float, default=3.3)
ap.add_argument('--vdd', type=float, default=3.3)
ap.add_argument('--lo', type=int, default=0)
ap.add_argument('--hi', type=int, default=None)
ap.add_argument('--step', type=int, default=1, help='code step for the static sweep')
ap.add_argument('--cload', default='2p')
ap.add_argument('--rload', default='100meg')
ap.add_argument('--code', type=int, default=2048)
ap.add_argument('--from', dest='c0', type=int, default=2047)
ap.add_argument('--to', dest='c1', type=int, default=2048)
ap.add_argument('--skew', default='100p', help='bit-to-bit timing skew in the transient test')
ap.add_argument('--trise', default='200p')
ap.add_argument('--tag', default=None)
ap.add_argument('--raw', action='store_true',
                help='also write the full ngspice raw file(s) sim/<tag>*.raw (every node and current) for a waveform viewer such as gaw')
a = ap.parse_args()
N = a.bits

def raw_lines(name):
    """ngspice commands that dump all vectors of the CURRENT plot to sim/<name>.raw (binary), only with --raw"""
    if not a.raw:
        return []
    return ['set filetype=binary', 'write sim/%s.raw' % name, 'set filetype=ascii']
tag = a.tag or (a.mode + ('_mc%d' % a.mc if a.mc else '') + ('' if a.temp == 27 else '_T%g' % a.temp))
os.makedirs('sim', exist_ok=True)
# ngspice reads .spiceinit from the folder of the INPUT FILE (tested 2026-11-19; the container's ~/.spiceinit is not
# applied). Without enable_noisy_r the sky130 poly resistors (behavioural models) are noiseless in .noise analyses.
open('sim/.spiceinit', 'w').write('set num_threads=4\nset ngbehavior=hsa\nset ng_nomodcheck\nset enable_noisy_r\n')

L = []
L.append('* r2r%d testbench: %s' % (N, tag))
L.append('.lib /foss/pdks/sky130A/libs.tech/combined/sky130.lib.spice %s' % a.corner)
# the PDK lib resets the switches inside each corner section, so set them AFTER .lib
L.append('.param mc_mm_switch=%d' % (1 if a.mc else 0))
L.append('.param mc_pr_switch=0')
if a.mc:
    L.append('.option seed=%d' % a.mc)
L.append('.temp %g' % a.temp)
L.append('.include net/r2r12.spice')
L.append('Vdd vdd 0 %g' % a.vdd)
L.append('Vss vss 0 0')
L.append('Vref vref 0 %g' % a.vref)
ports = ' '.join(['vdd', 'vss', 'vref'] + ['b%d' % i for i in range(N)] + ['out'])
L.append('Xdut %s r2r%d' % (ports, N))
L.append('Rload out 0 %s' % a.rload)
L.append('Cload out 0 %s' % a.cload)

if a.mode == 'static':
    # code is a DC sweep variable; bits are derived with behavioural sources
    L.append('Vcode code 0 0')
    for k in range(N):
        L.append('Bb%d b%d 0 V = %g*((floor((v(code)+0.25)/%d) - 2*floor((v(code)+0.25)/%d)) > 0.5 ? 1 : 0)'
                 % (k, k, a.vdd, 2 ** k, 2 ** (k + 1)))
    L.append('.dc Vcode %d %d %d' % (a.lo, a.hi if a.hi is not None else 2 ** N - 1, a.step))
    L.append('.control')
    L.append('set filetype=ascii')
    L.append('run')
    L.append('wrdata sim/%s.txt v(out) i(Vref) i(Vdd)' % tag)
    L += raw_lines(tag)
    L.append('.endc')

elif a.mode == 'tran':
    # per-bit PWL so the bit-to-bit skew is explicit; falling bits switch first (worst-case glitch)
    def bit(c, k):
        return (c >> k) & 1
    t_step = 20e-9
    sk = float(a.skew.replace('p', 'e-12').replace('n', 'e-9')) if a.skew[-1] in 'pn' else float(a.skew)
    tr = float(a.trise.replace('p', 'e-12').replace('n', 'e-9'))
    for k in range(N):
        b0, b1 = bit(a.c0, k), bit(a.c1, k)
        # falling bits early, rising bits late by 'sk' -> momentary wrong code (the classic major-carry glitch)
        d = (0 if (b0 == 1 and b1 == 0) else sk)
        t1 = t_step + d
        L.append('Vb%d b%d 0 PWL(0 %g %g %g %g %g)' % (k, k, a.vdd * b0, t1, a.vdd * b0, t1 + tr, a.vdd * b1))
    L.append('.ic v(out)=%g' % (a.vref * a.c0 / 2 ** N))
    L.append('.tran 0.2n 3u uic')
    L.append('.control')
    L.append('set filetype=ascii')
    L.append('run')
    L.append('wrdata sim/%s.txt v(out) i(Vref)' % tag)
    L += raw_lines(tag)
    L.append('.endc')

elif a.mode == 'ac':
    for k in range(N):
        L.append('Vb%d b%d 0 %g' % (k, k, a.vdd * ((a.code >> k) & 1)))
    L.append('Iz 0 out DC 0 AC 1')                  # 1 A test current into out -> |v(out)| = Zout
    L.append('Vref2 vref_ac 0 0')                    # (unused helper)
    L.append('.control')
    L.append('set filetype=ascii')
    L.append('op')
    L.append('alter Vref ac = 1')
    L.append('noise v(out) Vref dec 20 10 100meg')
    L.append('print onoise_total')
    L.append('setplot noise1')
    L.append('wrdata sim/%s_noise.txt onoise_spectrum' % tag)
    L += raw_lines(tag + '_noise')
    L.append('alter Vref ac = 0')
    L.append('ac dec 20 100 1G')
    L.append('wrdata sim/%s_zout.txt mag(v(out)) ph(v(out))' % tag)
    L += raw_lines(tag + '_zout')
    # vref -> out transfer (gain / bandwidth)
    L.append('alter Iz ac = 0')
    L.append('alter Vref ac = 1')
    L.append('ac dec 20 100 1G')
    L.append('wrdata sim/%s_vref.txt mag(v(out)) ph(v(out))' % tag)
    L += raw_lines(tag + '_vref')
    # vdd -> out (supply rejection)
    L.append('alter Vref ac = 0')
    L.append('alter Vdd ac = 1')
    L.append('ac dec 20 100 1G')
    L.append('wrdata sim/%s_vdd.txt mag(v(out)) ph(v(out))' % tag)
    L += raw_lines(tag + '_vdd')
    L.append('.endc')

L.append('.end')
open('sim/%s.spice' % tag, 'w').write('\n'.join(L) + '\n')
print('sim/%s.spice' % tag)
