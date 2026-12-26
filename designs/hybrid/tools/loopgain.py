#!/usr/bin/env python3
"""Loop gain of the reference servo and of the output amplifier inside the complete DAC (the bench has no such test).

  python3 designs/hybrid/tools/loopgain.py designs/hybrid/hybrid12_ref.yaml servo
  python3 designs/hybrid/tools/loopgain.py designs/hybrid/hybrid12_ref.yaml amp --code 2048 --corner ss --temp 110 --avdd 3.0

The loop is opened at the amplifier input 'inp' (net fb): 1 TH passes DC, 1 TF injects the AC test signal, and the signal that
comes back on fb is the loop gain. Phase margin is read against the phase at 0.01 Hz. Wanted: 60 deg or more in every corner.
Works on the reference netlist and on the xschem one, as long as the cell and port names are the same.
"""
import argparse, os, re, subprocess, sys, tempfile
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'bench'))
from dacbench import deck as D
WHERE = dict(servo=('hd_ref', 'ota_ref', 'xdut.fb'), amp=('amp2', 'ota_buf', 'xdut.xamp.fb'))   # cell, amplifier inside it, node to probe


def open_loop(txt, cell, sub):
    """put the L/C break in series with port 'inp' of the instance of `sub` inside `cell`"""
    L = txt.replace('\n+', ' ').split('\n'); inside = False
    ports = [l.split()[2:] for l in L if l.lower().startswith('.subckt %s ' % sub)][0]; k = [p.lower() for p in ports].index('inp') + 1
    for i, l in enumerate(L):
        w = l.split()
        if w and w[0].lower() == '.subckt': inside = w[1].lower() == cell
        if inside and w and w[0][0] in 'xX' and w[-1].lower() == sub:
            net, w[k] = w[k], 'lg_in'; L[i] = ' '.join(w) + '\nLlg %s lg_in 1T\nClg lg_in lg_ac 1T\nVlg lg_ac 0 AC 1' % net
            return '\n'.join(L)
    raise SystemExit('no %s instance found inside %s' % (sub, cell))


def loop(yaml, which, code=2048, **cond):
    cell, sub, probe = WHERE[which]; d = D.Design(yaml); c = D.full_cond(**cond); w = tempfile.mkdtemp(prefix='loop_')
    open(w + '/n.spice', 'w').write(open_loop(open(d.netlist).read(), cell, sub))
    L, vl = D._common(d, c, 'loop gain'); L = [l.replace(d.netlist, 'n.spice') for l in L] + D._load(d, c, 'out')
    L += ['Vd%d d%d 0 %g' % (k, k, vl * ((code >> k) & 1)) for k in range(12)]
    L = L[:2] + ['.option reltol=1e-5 vntol=1e-9'] + L[2:] + ['.control', 'set wr_singlescale', 'set wr_vecnames', 'ac dec 20 0.01 100Meg', 'wrdata a.txt vdb(%s) cph(%s)' % (probe, probe), '.endc', '.end']
    open(w + '/.spiceinit', 'w').write(D.SPICEINIT % 1); open(w + '/deck.spice', 'w').write('\n'.join(L) + '\n')
    p = subprocess.run(['ngspice', '-b', 'deck.spice'], cwd=w, capture_output=True, text=True)
    if not os.path.exists(w + '/a.txt'): raise SystemExit('ngspice failed in %s\n%s' % (w, (p.stdout + p.stderr)[-1500:]))
    a = np.loadtxt(w + '/a.txt', skiprows=1); f, g, ph = a[:, 0], a[:, 1], np.unwrap(a[:, 2]) * 180 / np.pi
    i = np.where((g[:-1] > 0) & (g[1:] <= 0))[0][0]; x = g[i] / (g[i] - g[i + 1])
    return g[0], 10 ** (np.log10(f[i]) + x * np.log10(f[i + 1] / f[i])) / 1e6, 180 - abs(ph[i] + x * (ph[i + 1] - ph[i]) - ph[0])


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('design'); ap.add_argument('which', choices=list(WHERE)); ap.add_argument('--code', type=int, default=2048)
    ap.add_argument('--corner', default='tt'); ap.add_argument('--temp', type=float, default=27); ap.add_argument('--avdd', type=float, default=3.3); ap.add_argument('--vrefh', type=float)
    a = ap.parse_args(); kw = dict(corner=a.corner, temp=a.temp, avdd=a.avdd)
    if a.vrefh: kw.update(ref_sel=1, vrefh=a.vrefh)
    print('%s loop, %s: DC gain %.0f dB, crossover %.2f MHz, phase margin %.0f deg' % ((a.which, kw) + loop(a.design, a.which, a.code, **kw)))
