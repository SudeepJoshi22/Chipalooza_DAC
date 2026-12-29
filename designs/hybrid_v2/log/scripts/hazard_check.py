"""Event-driven check: does any decoder line change more than once at a step v -> v+1 or v+1 -> v?
Each gate has a random delay (0.7 .. 1.3 of nominal) to imitate load and corner differences; 60 random sets per step."""
import os, sys, heapq, random; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
import gen_netlist as g
from dec_check_fn import F
def flatten(top, defs, m, path=''):
    out = []
    for l in defs[top][1:]:
        w = l.split()
        if 'sc_hvl' in w[-1]: n = [m.get(x, path + x) for x in w[1:-1]]; out.append((w[-1].split('hvl__')[1], n[:-5], n[-1]))
        else: out += flatten(w[-1], defs, dict(zip(defs[w[-1]][0].split()[2:], [m.get(x, path + x) for x in w[1:-1]])), path + w[0] + '.')
    return out
def trial(G, dl, bits, v0, v1, lines):
    val = {'avdd': 1, 'avss': 0}; ins = {b: (v0 >> (len(bits) - 1 - i)) & 1 for i, b in enumerate(bits)}; val.update(ins); fan = {}
    for i, (k, a, o) in enumerate(G): [fan.setdefault(x, []).append(i) for x in a]; val.setdefault(o, 0)
    for _ in range(60):
        ch = 0
        for k, a, o in G:
            q = F[k](*[val[x] for x in a]); ch |= q != val[o]; val[o] = q
        if not ch: break
    n = {l: 0 for l in lines}; Q = []; c = 0; pend = {}
    for i, b in enumerate(bits):
        x = (v1 >> (len(bits) - 1 - i)) & 1
        if x != val[b]: heapq.heappush(Q, (random.uniform(0, .3), c, b, x)); c += 1
    while Q:
        t, _, s, x = heapq.heappop(Q)
        if val[s] == x: continue
        val[s] = x; n[s] = n.get(s, 0) + 1
        for i in fan.get(s, []): k, a, o = G[i]; heapq.heappush(Q, (t + dl[i], c, o, F[k](*[val[y] for y in a]))); c += 1
    return [l for l in lines if n[l] > 1]
NOM = dict(buf_4=1.0, buf_1=1.0, or3_1=2.0, or2_1=1.5, and2_1=1.3, and3_1=1.5, a21o_1=1.6, o21a_1=1.6)
random.seed(1)
for safe in (0, 1):
    for top, bits in (('hd_dec3', 'abc'), ('hd_dec4', 'abcd')):
        S = dict(g.S, split=7, safe=safe); defs = {}; cur = None
        for l in g.netlist(S).split('\n'):
            if l.startswith('.subckt'): cur = l.split()[1]; defs[cur] = [l]
            elif l.startswith('.ends'): cur = None
            elif cur: defs[cur].append(l)
        lines = [x for x in defs[top][0].split()[2:] if x[0] == 't']; G = flatten(top, defs, {x: x for x in defs[top][0].split()[2:]}); bad = {}
        for v in range(2 ** len(bits) - 1):
            for v0, v1 in ((v, v + 1), (v + 1, v)):
                for _ in range(60):
                    dl = [NOM[k] * random.uniform(.7, 1.3) for k, a, o in G]
                    for l in trial(G, dl, bits, v0, v1, lines): bad.setdefault('%d->%d' % (v0, v1), set()).add(l)
        print('%s safe=%d: %d gates, steps with a line that blinks: %d of %d  %s' % (top, safe, len(G), len(bad), 2 * (2 ** len(bits) - 1), {k: sorted(q) for k, q in list(bad.items())[:5]}))
