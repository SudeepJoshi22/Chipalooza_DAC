"""Unified Monte Carlo of the two 6+6 leapfrog DAC candidates.

  'r2r'    : 64-R coarse string + buffers A/B (leapfrog) + 6-bit R-2R fine ladder   (hybrid)
  'string' : 64-R coarse string + buffers A/B (leapfrog) + 64-R fine string + mux   (frogleap/segmented)

Units: voltages in V, INL/DNL in 12-bit LSB (VREF/4096).  sigma_R = A_R/sqrt(W*L)
with A_R = 3.47 %.um (res_xhigh_po body Pelgrom coefficient in the sky130A model).
"""
import numpy as np

VREF, NC, NF, M = 3.3, 64, 6, 4096
LSB = VREF / M
A_R = 0.0347            # um  (1-sigma of one resistor = A_R/sqrt(W*L[um^2]))
RSH = 2000.0            # ohm/sq, res_xhigh_po


def sigma_from_area(a_um2):
    return A_R / np.sqrt(a_um2)


# ---------------------------------------------------------------- R-2R ladder
def ladder_weights(rng, sig, ron_frac, sig_ron):
    R = 1 + sig * rng.standard_normal(NF - 1)
    R2 = 2 + sig * rng.standard_normal((NF + 1, 2)).sum(1)      # 2R = two units in series
    Rs = ron_frac * (1 + sig_ron * rng.standard_normal(NF + 1))
    Rl = R2 + Rs
    c = np.zeros(NF)
    for k in range(NF):
        G = np.zeros((NF, NF)); I = np.zeros(NF)
        for i in range(NF):
            G[i, i] += 1 / Rl[i]
            if i == k:
                I[i] += 1 / Rl[i]
        G[0, 0] += 1 / Rl[NF]
        for i in range(NF - 1):
            g = 1 / R[i]
            G[i, i] += g; G[i + 1, i + 1] += g; G[i, i + 1] -= g; G[i + 1, i] -= g
        c[k] = np.linalg.solve(G, I)[NF - 1]
    return c


BITS = (np.arange(64)[:, None] >> np.arange(NF)) & 1


def one_chip(rng, arch, sig_c, sig_f, sig_os, ron_frac=0.02, sig_ron=0.2, grad=0.0, leap=True):
    pos = np.arange(NC) / (NC - 1) - 0.5
    rc = (1 + grad * pos) * (1 + sig_c * rng.standard_normal(NC))
    taps = np.concatenate([[0], np.cumsum(rc)]) / rc.sum() * VREF
    osA, osB = sig_os * rng.standard_normal(2)
    k = np.arange(NC)
    if leap:
        osL = np.where(k % 2 == 0, osA, osB); osH = np.where(k % 2 == 0, osB, osA)
    else:
        osL = np.full(NC, osA); osH = np.full(NC, osB)
    L = taps[:-1] + osL; H = taps[1:] + osH
    if arch == 'r2r':
        w = BITS @ ladder_weights(rng, sig_f, ron_frac, sig_ron)
        out = (L[:, None] + w[None, :] * (H - L)[:, None]).ravel()
    else:  # fine resistor string between the buffer outputs, wiring as in seg.py
        rf = 1 + sig_f * rng.standard_normal(64)
        tf = np.concatenate([[0], np.cumsum(rf)]) / rf.sum()
        out = np.zeros(M)
        j = np.arange(64)
        for kk in range(NC):
            if (not leap) or kk % 2 == 0:
                A, B, t = taps[kk] + osA, taps[kk + 1] + osB, j
            else:
                A, B, t = taps[kk + 1] + osA, taps[kk] + osB, 64 - j
            out[kk * 64:(kk + 1) * 64] = A + tf[t] * (B - A)
    lsb = (out[-1] - out[0]) / (M - 1)
    inl = (out - out[0] - lsb * np.arange(M)) / lsb
    dnl = np.diff(out) / lsb - 1
    return np.abs(inl).max(), dnl.min(), dnl.max()


def run(arch, n=300, seed=1, **kw):
    rng = np.random.default_rng(seed)
    r = np.array([one_chip(rng, arch, **kw) for _ in range(n)])
    inl, dmin, dmax = r.T
    mono = (dmin > -1)
    dnl_abs = np.maximum(-dmin, dmax)
    return dict(inl_p99=np.percentile(inl, 99), dnl_p99=np.percentile(dnl_abs, 99),
                mono=mono.mean() * 100,
                y_inl4=(inl <= 4).mean() * 100,
                y_all=((inl <= 4) & mono).mean() * 100,
                y_all_dnl1=((inl <= 4) & (dnl_abs <= 1)).mean() * 100,
                y_dnl05=((inl <= 4) & (dnl_abs <= 0.5)).mean() * 100)
