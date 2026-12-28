"""Which split of the 8 current-steering bits is best? Statistical model of the array (cells + 4-bit R-2R), 4000 chips per row.
Unary bits U, binary bits 8-U; the 4 LSBs stay in the R-2R ladder. One-sigma numbers per unit come from transistor-level runs:
argument 1 = sigma of one unit cell current (%), argument 2 = sigma of one unit resistor (%). INL is end-point. 3 sigma columns = 99.7 % of chips."""
import sys, numpy as np
sI, sR, N = float(sys.argv[1]) / 100, float(sys.argv[2]) / 100, 4000; rng = np.random.default_rng(1)
def ladder(R):
    G = np.zeros((len(R), 5, 5)); leg = [R[:, 0] + R[:, 1], R[:, 3] + R[:, 4], R[:, 6] + R[:, 7], R[:, 9] + R[:, 10], R[:, 12]]
    for k in range(5): G[:, k, k] += 1 / leg[k]
    for k in range(4): g = 1 / R[:, (2, 5, 8, 11)[k]]; G[:, k, k] += g; G[:, k + 1, k + 1] += g; G[:, k, k + 1] -= g; G[:, k + 1, k] -= g
    return np.linalg.inv(G)[:, 0]
def study(U, area=1.0, step=500):
    s = sI / area ** .5; D, I, W = [], [], []
    for _ in range(N // step):
        nu = 2 ** (8 - U); un = nu * (1 + s / nu ** .5 * rng.standard_normal((step, 2 ** U - 1))); bw = [2 ** b for b in range(7 - U, -1, -1)]
        bi = [w * (1 + s / w ** .5 * rng.standard_normal(step)) for w in bw]; ls = 1 + s * rng.standard_normal((step, 4)); Z = ladder(1 + sR * rng.standard_normal((step, 13))); Z = Z / Z[:, :1]
        c = np.arange(4096); T = np.concatenate([np.zeros((step, 1)), np.cumsum(un, 1)], 1); v = T[:, c >> (12 - U)].copy()
        for w, x in zip(bw, bi): v += ((c >> 4) // w & 1) * x[:, None]
        for j in range(4): v += ((c >> (3 - j)) & 1) * (ls[:, j] * Z[:, 1 + j])[:, None]
        v = v[:, 128:3968]; L = (v[:, -1] - v[:, 0]) / (v.shape[1] - 1); d = np.diff(v, axis=1) / L[:, None] - 1; i = (v - v[:, :1]) / L[:, None] - np.arange(v.shape[1])
        D.append(abs(d).max(1)); I.append(abs(i).max(1)); W.append(d.min(1))
    D, I, W = map(np.concatenate, (D, I, W)); return np.quantile(D, .5), np.quantile(D, .9973), np.quantile(I, .5), np.quantile(I, .9973), 100 * (W > -1).mean()
cell = 2 * 2.4 * 20 * 1.45                                   # um2 footprint of one unit's source devices, approx.
print('unit cell sigma %.2f %%, resistor sigma %.2f %%' % (sI * 100, sR * 100)); print('split U+B+4  cell area   |DNL| med  3sig   |INL| med  3sig   monotonic   source area   switch logic (cells)')
for U in (5, 6, 7, 8):
    for a in (.5, 1.0, 1.5, 2.0):
        r = study(U, a); print('  %d+%d+4      x%.1f        %.2f   %.2f      %.2f   %.2f    %5.1f %%   %.4f mm2     %d' % (U, 8 - U, a, *r, 256 * cell * a / 1e6, 2 ** U - 1))
