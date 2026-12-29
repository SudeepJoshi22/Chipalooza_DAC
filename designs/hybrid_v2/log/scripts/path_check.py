"""Hazard check of the complete path: bits d11..d6 -> XOR -> filter -> both decoders -> gates of all 63 cells. Does any cell switch more than once at a step
v -> v+1 or v+1 -> v? Gate delays random (0.7 .. 1.3 of nominal), N random sets per step.   path_check.py [netlist]    (N=40, JOBS=6 from the environment)"""
import os, sys, random, multiprocessing as mp
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); V = os.path.join(D, '..', '..')
import io, contextlib
from dec_check_fn import F
import heapq
F = dict(F); F.setdefault('xor2_1', lambda a, b: a ^ b); F.setdefault('inv_1', lambda a: 1 - a); F.setdefault('inv_2', lambda a: 1 - a); F.setdefault('a21oi_1', lambda a, b, c: 1 - (a & b | c))
NOM = dict(buf_4=1.0, buf_1=1.0, or3_1=2.0, or2_1=1.5, and2_1=1.3, and3_1=1.5, a21o_1=1.6, o21a_1=1.6, xor2_1=1.3, inv_1=.5, inv_2=.7, a21oi_1=.8)
def load(f):
    d = {}; c = None
    for l in open(f):
        w = l.split()
        if l.startswith('.subckt'): c = w[1]; d[c] = (w[2:], [])
        elif l.startswith('.ends'): c = None
        elif c and w and w[0][0] in 'Xx': d[c][1].append([x for x in w if '=' not in x])
    return d
def flat(d, top, m, p=''):
    o = []
    for w in d[top][1]:
        n = [m.get(x, p + x) for x in w[1:-1]]; k = w[-1]
        if 'sc_hvl' in k: o.append((k.split('hvl__')[1], n[:-5], n[-1]))
        elif k in d: o += flat(d, k, dict(zip(d[k][0], n)), p + w[0] + '.')
    return o
def init():
    global G, FAN, BITS, OUT
    d = load(sys.argv[1] if len(sys.argv) > 1 else V + '/hybrid12_ref.spice'); BITS = ['b%d' % i for i in range(11, 5, -1)]; G = [g for g in flat(d, 'hd_array', {x: x for x in d['hd_array'][0]}) if not (g[2].startswith('XD') or g[2][0] == 's')]
    OUT = [g[2] for g in G if g[2].endswith('.swn')]; FAN = {}
    for i, (k, a, o) in enumerate(G): [FAN.setdefault(x, []).append(i) for x in a]
def step(q):
    v0, v1, N = q; random.seed(v0 * 100 + v1); bad = {}; b = lambda v: {n: (v >> (5 - i)) & 1 for i, n in enumerate(BITS)}
    base = dict(avdd=1, avss=0, **b(v0)); [base.setdefault(o, 0) for _, _, o in G]; ch = 1
    while ch:
        ch = 0
        for k, a, o in G: x = F[k](*[base[y] for y in a]); ch |= x != base[o]; base[o] = x
    for _ in range(N):
        val = dict(base); dl = [NOM[g[0]] * random.uniform(.7, 1.3) for g in G]; n = {}; Q = []; c = 0
        for s, x in b(v1).items(): c += 1; heapq.heappush(Q, (random.uniform(0, .3), c, s, x))
        while Q:
            t, _, s, x = heapq.heappop(Q)
            if val.get(s) == x: continue
            val[s] = x; n[s] = n.get(s, 0) + 1
            for i in FAN.get(s, []): k, a, o = G[i]; c += 1; heapq.heappush(Q, (t + dl[i], c, o, F[k](*[val[y] for y in a])))
        for s in OUT:
            if n.get(s, 0) > 1: bad[s] = bad.get(s, 0) + 1
    return v0, v1, bad
if __name__ == '__main__':
    init(); N = int(os.environ.get('N', 40)); T = [(a, b, N) for v in range(63) for a, b in ((v, v + 1), (v + 1, v))]; assert len(OUT) == 63, len(OUT)
    with mp.Pool(int(os.environ.get('JOBS', 6)), init) as p: R = p.map(step, T)
    B = [r for r in R if r[2]]; print('%d gates, 63 cells, %d random delay sets per step: %d of %d unary steps have a blinking cell' % (len(G), N, len(B), len(T)))
    for a, b, q in B: print('  %d->%d (code %d->%d): %d cells, in up to %d of %d sets' % (a, b, a * 64 + (63 if b > a else 0), b * 64 + (63 if b < a else 0), len(q), max(q.values()), N))
