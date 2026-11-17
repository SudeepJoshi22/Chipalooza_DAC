"""Pseudo Monte Carlo: 12-bit hybrid DAC = 6-bit coarse resistor string (MSBs)
+ two buffers (A, B) + 6-bit voltage-mode R-2R ladder (LSBs) interpolating
between the two buffered taps, + output buffer (pure offset, no INL)."""
import numpy as np, sys
rng = np.random.default_rng(7)
VREF = 3.3; NC = 64; NF = 6; M = 4096; LSB = VREF/M

def ladder_weights(sig, ron, sig_ron):
    """Weights c_i of each LSB bit (leg i at 1 V, others at 0 V), mismatched.
    Series R between nodes, 2R legs made of two unit resistors, plus switch Ron
    (as a fraction of R). Terminating 2R leg also has a switch (needed to swap ends)."""
    R  = 1 + sig*rng.standard_normal(NF-1)                       # series resistors
    R2 = 2 + sig*rng.standard_normal((NF+1, 2)).sum(1)           # 2R legs: two units
    Rs = ron*(1 + sig_ron*rng.standard_normal(NF+1))             # switch resistance
    Rl = R2 + Rs                                                 # legs 0..5, term = index 6
    c = np.zeros(NF)
    for k in range(NF):
        G = np.zeros((NF, NF)); I = np.zeros(NF)
        for i in range(NF):
            G[i, i] += 1/Rl[i]
            if i == k: I[i] += 1/Rl[i]
        G[0, 0] += 1/Rl[NF]
        for i in range(NF-1):
            g = 1/R[i]; G[i,i]+=g; G[i+1,i+1]+=g; G[i,i+1]-=g; G[i+1,i]-=g
        c[k] = np.linalg.solve(G, I)[NF-1]
    return c

bits = (np.arange(64)[:, None] >> np.arange(NF)) & 1

def one_chip(sig_c, sig_f, ron, sig_ron, sig_os, leap, grad=0.0):
    pos = np.arange(NC)/(NC-1) - 0.5
    rc = (1 + grad*pos)*(1 + sig_c*rng.standard_normal(NC))
    taps = np.concatenate([[0], np.cumsum(rc)])/rc.sum()*VREF      # 65 coarse taps
    w = bits @ ladder_weights(sig_f, ron, sig_ron)                 # 64 fine weights
    osA, osB = sig_os*rng.standard_normal(2)
    k = np.arange(NC)
    if leap:   # A always on even taps, B on odd taps
        osL = np.where(k % 2 == 0, osA, osB); osH = np.where(k % 2 == 0, osB, osA)
    else:      # A always on the lower tap
        osL = np.full(NC, osA); osH = np.full(NC, osB)
    L = taps[:-1] + osL; H = taps[1:] + osH
    out = (L[:, None] + w[None, :]*(H - L)[:, None]).ravel()
    lsb = (out[-1] - out[0])/(M-1)
    inl = (out - out[0] - lsb*np.arange(M))/lsb
    dnl = np.diff(out)/lsb - 1
    return np.abs(inl).max(), dnl.min(), dnl.max()

def scenario(name, n=400, **kw):
    r = np.array([one_chip(**kw) for _ in range(n)])
    inl, dmin, dmax = r.T
    mono = (dmin > -1).mean()*100
    ok = ((dmin > -1) & (inl <= 4)).mean()*100
    print(f"{name:58s} INL median {np.median(inl):5.2f}  p99 {np.percentile(inl,99):5.2f}  worst {inl.max():5.2f} | "
          f"DNL worst {dmin.min():6.2f} / {dmax.max():5.2f} | monotonic {mono:5.1f}% | INL<=4 & mono {ok:5.1f}%")

base = dict(sig_c=0.003, sig_f=0.003, ron=0.01, sig_ron=0.2, sig_os=0.001, leap=True)
print("Each row: 400 simulated chips. Units: 12-bit LSB (0.806 mV). sig = 1-sigma.\n")
print("--- resistor mismatch sweep (offsets 1 mV, Ron 1% of R, leapfrog) ---")
for s in [0.001, 0.003, 0.01, 0.014]:
    scenario(f"unit resistor mismatch {s*100:.1f}% (coarse and fine)", **{**base, 'sig_c': s, 'sig_f': s})
print("--- buffer offset sweep (mismatch 0.3%) ---")
for o in [0.0005, 0.001, 0.002, 0.005]:
    scenario(f"buffer offset {o*1e3:.1f} mV, leapfrog", **{**base, 'sig_os': o})
    scenario(f"buffer offset {o*1e3:.1f} mV, fixed buffers", **{**base, 'sig_os': o, 'leap': False})
print("--- switch resistance sweep (Ron as % of unit R, 20% Ron mismatch) ---")
for r in [0.0, 0.01, 0.05, 0.1]:
    scenario(f"Ron = {r*100:.0f}% of R", **{**base, 'ron': r})
print("--- fine-ladder-only mismatch (coarse perfect, offsets 0) ---")
for s in [0.003, 0.01, 0.02, 0.03]:
    scenario(f"R-2R unit mismatch {s*100:.1f}%", **{**base, 'sig_c': 0, 'sig_f': s, 'sig_os': 0, 'ron': 0})
print("--- gradient on coarse string (straight layout), 0.3% mismatch ---")
for g in [0.002, 0.01]:
    scenario(f"gradient {g*100:.1f}% end to end", **{**base, 'grad': g})
