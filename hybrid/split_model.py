#!/usr/bin/env python3
"""Hybrid DAC split comparison: resistor string (M bits) + R-2R (N bits), M+N = 12.

Exact resistor-network solve of all 4096 codes. The switch resistance is the MEASURED curve of the 8-bit
block's `passtrans` (ngspice, sky130A), so it changes with voltage. Output unloaded (ideal output buffer).

  buffered    string taps -> two ideal-gain buffers with random offset -> R-2R (buffers leapfrog)
  unbuffered  string taps -> R-2R directly; the ladder loads the string

Not modelled: buffer gain error, headroom, drift, noise, leakage, parasitics, gradients.
"""
import argparse
import numpy as np

VDD, NB = 3.3, 12
LSB = VDD / 2**NB
RU8 = 4107.0                                  # 8-bit unit resistor, ohm (ngspice .op)
RON = {                                       # passtrans: (V, kohm), ngspice .dc
 'tt': ([0, .27, .55, .82, 1.10, 1.37, 1.65, 1.92, 2.19, 2.47, 2.74, 3.02, 3.3],
        [3.7, 4.0, 4.4, 5.1, 6.0, 7.1, 8.4, 11.4, 14.2, 11.6, 9.9, 8.7, 7.8])}   # last point extrapolated


def solve(M, R, ru_seg, wsw, mux, buffered, rng=None, s_c=0., s_r=0., s_os=0., s_ron=0.):
    """returns vout[4096]. R: ladder R; ru_seg: one string segment; wsw: leg switch width (x passtrans);
    mux: passtrans in series in each tap mux (unbuffered only); s_*: sigmas (relative, s_os in V)."""
    g = (lambda n: rng.standard_normal(n)) if rng is not None else np.zeros
    N, ns = NB - M, 2**M
    code = np.arange(2**NB); k = code >> N; f = code & (2**N - 1)
    rs = ru_seg * (1 + s_c * g(ns)); cum = np.concatenate([[0], np.cumsum(rs)]); tot = cum[-1]
    vL0, vH0 = cum[k] / tot * VDD, cum[k + 1] / tot * VDD
    ron = lambda v: np.interp(v, *RON['tt']) * 1e3
    r_ser = R * (1 + s_r * g(N - 1)) if N > 1 else np.zeros(0)
    r_leg = 2 * R * (1 + s_r / np.sqrt(2) * g(N + 1))          # leg = 2 units in series; last = termination
    sw_e = 1 + s_ron * g((N + 1, 2))
    # nodes: 0..N-1 ladder (N-1 = output), N = low rail, N+1 = high rail
    n = N + 2; G = np.zeros((2**NB, n, n)); I = np.zeros((2**NB, n)); a = np.arange(2**NB)
    def add(p, q, c):
        G[a, p, p] += c; G[a, q, q] += c; G[a, p, q] -= c; G[a, q, p] -= c
    for i in range(N - 1):
        add(np.full_like(a, i), np.full_like(a, i + 1), 1 / r_ser[i])
    rleg = ron((vL0 + vH0) / 2) / wsw
    odd = k & 1
    for i in range(N + 1):
        b = (f >> i) & 1 if i < N else np.zeros_like(f)
        phys = b ^ odd                                         # leapfrog: physical switch differs on odd k
        add(np.full_like(a, min(i, N) if i < N else 0), N + b, 1 / (r_leg[i] + rleg * sw_e[i][phys]))
    if buffered:
        os = s_os * g(2)
        for node, v, o in ((N, vL0, os[odd]), (N + 1, vH0, os[1 - odd])):
            G[a, node, node] += 1e3; I[a, node] += 1e3 * (v + o)
        return np.linalg.solve(G, I[..., None])[:, N - 1, 0]
    # unbuffered: eliminate the string: two-port Thevenin seen from tap k and tap k+1
    Rb, Rs, Rt = np.maximum(cum[k], 1e-6), rs[k], np.maximum(tot - cum[k + 1], 1e-6)
    G2 = np.zeros((2**NB, n + 2, n + 2)); G2[:, :n, :n] = G; I2 = np.zeros((2**NB, n + 2)); G = G2; I = I2
    G[a, n, n] += 1 / Rb; add(np.full_like(a, n), np.full_like(a, n + 1), 1 / Rs)
    G[a, n + 1, n + 1] += 1 / Rt; I[a, n + 1] += VDD / Rt
    rm = np.maximum(mux * ron((vL0 + vH0) / 2), 1e-3)
    add(np.full_like(a, n), np.full_like(a, N), 1 / rm); add(np.full_like(a, n + 1), np.full_like(a, N + 1), 1 / rm)
    return np.linalg.solve(G, I[..., None])[:, N - 1, 0]


def met(v):
    c = np.arange(2**NB); d = np.diff(v) / LSB - 1
    fit = v[0] + (v[-1] - v[0]) * c / c[-1]
    return np.abs((v - fit) / LSB).max(), d.min(), d.max()


def fets(M):
    """switch FETs only (passtrans = 2). Leapfrog A tree: 2^M leaf + 2^(M-1)-1 pairs..., see README"""
    a = 2**M + (2**M - 2)                 # leaf picks tap 2j or 2j+2 with the segment LSB, then a binary tree
    b = 2 * (2**(M - 1) - 1)              # odd taps, binary tree
    return 2 * (a + b) + 4 * (NB - M + 1)


if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--chips', type=int, default=100); A = p.parse_args()
    S = [(8, 1), (7, 2), (6, 4), (5, 8)]
    print('1) NO mismatch: |INL| / DNLmin / DNLmax in LSB. String segment = 4.1k x (256/2^M).')
    print('   split  R(k) sw | buffered               | unbuffered, ideal muxes | unbuffered, real mux depth')
    for M, m in S:
        for R, w in ((20e3, 1), (20e3, 4), (50e3, 1), (50e3, 4)):
            o = [met(solve(M, R, RU8 * m, w, x, b)) for b, x in ((True, 0), (False, 0), (False, M))]
            print('   %d+%d  %4.0f  x%d | ' % (M, 12 - M, R / 1e3, w) + ' | '.join('%6.2f %+6.2f %+6.2f  ' % q for q in o))
    print('\n2) Buffered, Monte Carlo %d chips, R=50k, leg switch x4, Ron mismatch 5%%: 99th percentile |INL|, worst DNL,'
          '\n   share of chips with core |INL|<=3 and |DNL|<=1' % A.chips)
    for name, sc, sr, so in (('buffer offset 0.35 mV, string 0.2 %, R-2R 0.5 %', .002, .005, .35e-3),
                             ('buffer offset 0.35 mV, string 0.2 %, R-2R 1 %', .002, .01, .35e-3),
                             ('buffer offset 1 mV,    string 0.3 %, R-2R 1 %', .003, .01, 1e-3),
                             ('string 1 % only (others ideal)', .01, 0, 0),
                             ('buffer offset 14 mV only (follower_amp)', 0, 0, 14e-3)):
        print('   ' + name)
        for M, m in S:
            rng = np.random.default_rng(1)
            q = np.array([met(solve(M, 50e3, RU8 * m, 4, 0, True, rng, sc, sr, so, .05)) for _ in range(A.chips)])
            ok = ((q[:, 0] <= 3) & (q[:, 1] >= -1) & (q[:, 2] <= 1)).mean()
            print('     %d+%d  INL p99 %6.2f   DNL min %+6.2f max %+6.2f   ok %3.0f %%   switch FETs %d'
                  % (M, 12 - M, np.percentile(q[:, 0], 99), q[:, 1].min(), q[:, 2].max(), 100 * ok, fets(M)))
