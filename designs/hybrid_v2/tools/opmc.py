#!/usr/bin/env python3
"""One-operating-point Monte Carlo of the hybrid DAC (split 6+2+4 or 7+1+4).

A full 4096-code sweep per chip is slow. This solves the complete transistor-level DAC at only two codes per chip:
  code 3967: read the current of all current cells (from the switch that carries it) and the 13 ladder resistors
  code 128 : read the buffered output, for offset and gain
and computes all 4096 codes by superposition, V(code) = sum of (cell current x ladder transfer resistance).
Valid because the cells' output resistance adds < 0.1 LSB and the x2 amplifier is linear to < 0.2 LSB; those two effects
are checked by the full sweeps, not here.  Validated on v1 against one full sweep (chip 1).
Needs the instance names of the reference netlist (XARR, XU1..63, XB5..0, XLAD, XC, XA, XB).

  python3 designs/hybrid_v2/tools/opmc.py designs/hybrid_v2/cand/B7.yaml -n 200 -j 8 [--corner ss --temp 110 --avdd 3.0 --seed0 1 --csv out.csv]
"""
import argparse, os, re, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'bench'))
from dacbench import deck as D, metrics as M
FET = 'msky130_fd_pr__pfet_g5v0d10v5'
U = 6                                              # number of unary bits; set from the netlist in main()


def cells():
    return ['xu%d.xc' % k for k in range(1, 2 ** U)] + ['xb%d' % b for b in range(11 - U, -1, -1)]
RES = ['xrl0_0', 'xrl0_1', 'xrs0_0', 'xrl1_0', 'xrl1_1', 'xrs1_0', 'xrl2_0', 'xrl2_1', 'xrs2_0', 'xrl3_0', 'xrl3_1', 'xrs3_0', 'xrt_0']


def simulate(d, cond, keep=None):
    w = tempfile.mkdtemp(prefix='opmc_', dir=keep)
    L, vl = D._common(d, cond, 'op monte carlo'); inc = '.include %s' % d.netlist
    if d.cfg.get('dc_netlist') and not os.environ.get('REAL_LATCH'): L[L.index(inc)] = '.include %s' % d._abs(d.cfg['dc_netlist'])   # same analog circuit, no timing cells
    L += D._load(d, cond, 'out')
    c0 = 3967
    L += ['Vd%d d%d 0 %g' % (k, k, vl * ((c0 >> k) & 1)) for k in range(12)]
    ids = ['@m.xdut.xarr.%s.x%s.%s[id]' % (c, s, FET) for c in cells() for s in 'ab']
    rs = ['@r.xdut.xarr.xlad.%s.%s[resistance]' % (r, p) for r in RES for p in ('rhead', 'rbody')]
    ctl = ['.control', 'op', 'print v(out) v(xdut.core) v(xdut.xref.vr) v(xdut.fb)'] + ['print ' + x for x in ids + rs]
    ctl += ['alter vd%d dc = %g' % (k, vl * ((128 >> k) & 1)) for k in range(12)] + ['op', 'print v(out) v(xdut.core)', '.endc', '.end']
    L = L[:2] + ['.option reltol=1e-6 vntol=1e-9'] + L[2:] + ctl
    open(w + '/.spiceinit', 'w').write(D.SPICEINIT % 1); open(w + '/deck.spice', 'w').write('\n'.join(L) + '\n')
    p = subprocess.run(['ngspice', '-b', 'deck.spice'], cwd=w, capture_output=True, text=True); o = p.stdout + p.stderr
    num = r'([-+]?\d[\d.]*(?:e[-+]?\d+)?)'
    vo = [float(x) for x in re.findall(r'^v\(out\) = ' + num, o, re.M)]; vc = [float(x) for x in re.findall(r'^v\(xdut\.core\) = ' + num, o, re.M)]
    at = dict(re.findall(r'^(@\S+) = ' + num, o, re.M))
    if len(vo) != 2 or len(at) != len(ids) + len(rs): raise RuntimeError('op failed in %s\n%s' % (w, o[-1500:]))
    I = np.array([sum(abs(float(at['@m.xdut.xarr.%s.x%s.%s[id]' % (c, s, FET)])) for s in 'ab') for c in cells()])
    R = np.array([float(at['@r.xdut.xarr.xlad.%s.rhead[resistance]' % r]) + float(at['@r.xdut.xarr.xlad.%s.rbody[resistance]' % r]) for r in RES])
    if not keep:
        import shutil; shutil.rmtree(w, ignore_errors=True)
    return I, R, np.array(vo), np.array(vc)


def transfer(I, R):
    """core voltage for all 4096 codes from cell currents and ladder resistors"""
    G = np.zeros((5, 5)); leg = [R[0] + R[1], R[3] + R[4], R[6] + R[7], R[9] + R[10], R[12]]; ser = [R[2], R[5], R[8], R[11]]
    for k in range(5): G[k, k] += 1 / leg[k]
    for k in range(4): g = 1 / ser[k]; G[k, k] += g; G[k + 1, k + 1] += g; G[k, k + 1] -= g; G[k + 1, k] -= g
    Z = np.linalg.inv(G)[0]                               # core volts per ampere injected into n0 .. n4
    c = np.arange(4096); n = 2 ** U - 1; un = np.concatenate([[0], np.cumsum(I[:n])]); nb = 8 - U; bi = I[n:n + nb]; ls = I[n + nb:]
    v = un[c >> (12 - U)].copy()
    for k in range(nb): v += ((c >> (11 - U - k)) & 1) * bi[k]
    return Z[0] * v + sum(((c >> (3 - j)) & 1) * ls[j] * Z[1 + j] for j in range(4))


def chip(d, cond, keep=None):
    I, R, vo, vc = simulate(d, cond, keep); vref = d.vref(cond); core = transfer(I, R)
    mc, _ = M.static(np.arange(4096), core, vref, 12, inl_range=(0, 4095), gain_range=(0, 4095), offset_code=0)
    g = (vo[0] - vo[1]) / (core[3967] - core[128]); buf = vo[1] + g * (core - core[128])
    mb, _ = M.static(np.arange(4096), buf, vref, 12, inl_range=(128, 3967), gain_range=(128, 3967), offset_code=128)
    return dict(dnl_min=mb['dnl_min'], dnl_max=mb['dnl_max'], inl_buf_neg=mb['inl_ep_neg'], inl_buf_pos=mb['inl_ep_pos'], inl_core_neg=mc['inl_ep_neg'],
                inl_core_pos=mc['inl_ep_pos'], offset_mV=mb['offset_mV'], gain_pct=mb['gain_err_pct'], sig_cell_pct=float(np.std(I[:2 ** U - 1], ddof=1) / np.mean(I[:2 ** U - 1]) * 100),
                check_core_LSB=float((core[3967] - vc[0]) / (vref / 8192)), monotonic=bool(mb['monotonic'])), core


LIM = dict(dnl_min=(-1, None), dnl_max=(None, 1), inl_buf_neg=(-4, None), inl_buf_pos=(None, 4), inl_core_neg=(-3, None),
           inl_core_pos=(None, 3), offset_mV=(-10, 10), gain_pct=(-1, 1))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('design'); ap.add_argument('-n', type=int, default=20); ap.add_argument('--seed0', type=int, default=1); ap.add_argument('-j', type=int, default=2)
    ap.add_argument('--corner', default='tt'); ap.add_argument('--temp', type=float, default=27); ap.add_argument('--avdd', type=float, default=3.3)
    ap.add_argument('--nominal', action='store_true'); ap.add_argument('--csv'); ap.add_argument('--keep')
    a = ap.parse_args(); d = D.Design(a.design); global U; U = 7 if 'hd_dec4' in open(d.netlist).read() else 6; seeds = [None] if a.nominal else list(range(a.seed0, a.seed0 + a.n))

    def one(s):
        t = time.time(); m, _ = chip(d, D.full_cond(corner=a.corner, temp=a.temp, avdd=a.avdd, mc_seed=s), a.keep)
        print('%s %4.0fs ' % ('nominal ' if s is None else 'seed %3d' % s, time.time() - t) + ' '.join('%s=%s' % (k, ('%.3f' % v) if not isinstance(v, bool) else v) for k, v in m.items()), flush=True)
        return dict(seed=s or 0, **m)
    with ThreadPoolExecutor(a.j) as ex: rows = list(ex.map(one, seeds))
    if a.csv:
        import csv
        with open(a.csv, 'w', newline='') as f: w = csv.DictWriter(f, rows[0].keys()); w.writeheader(); w.writerows(rows)
    if len(rows) > 2:
        print('\n%-14s %9s %9s   mean-3s .. mean+3s   limit' % ('row', 'mean', 'sigma'))
        for k, (lo, hi) in LIM.items():
            x = np.array([r[k] for r in rows]); m, s = x.mean(), x.std(ddof=1); ok = (lo is None or m - 3 * s >= lo) and (hi is None or m + 3 * s <= hi)
            print('%-14s %9.3f %9.3f   %8.3f .. %-8.3f  %s..%s  %s' % (k, m, s, m - 3 * s, m + 3 * s, '' if lo is None else lo, '' if hi is None else hi, 'PASS' if ok else 'FAIL'))
        print('monotonic: %d of %d chips' % (sum(r['monotonic'] for r in rows), len(rows)))


if __name__ == '__main__':
    main()
