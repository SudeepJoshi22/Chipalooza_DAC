"""Logic check of the 7+1+4 array wiring without a simulator: for all 4096 codes the switched weights must add up to the code."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
import gen_netlist as g
F = dict(or3_1=lambda a, b, c: a | b | c, or2_1=lambda a, b: a | b, and2_1=lambda a, b: a & b, and3_1=lambda a, b, c: a & b & c, a21o_1=lambda a, b, c: (a & b) | c, o21a_1=lambda a, b, c: (a | b) & c, buf_1=lambda a: a, buf_4=lambda a: a, a21oi_1=lambda a, b, c: 1 - ((a & b) | c), inv_1=lambda a: 1 - a, inv_2=lambda a: 1 - a, xor2_1=lambda a, b: a ^ b)
def ev(sub, defs, net):
    for l in defs[sub][1:]:
        w = l.split()
        if 'sc_hvl' in w[-1]: k = w[-1].split('hvl__')[1]; net[w[-2]] = F[k](*[net[x] for x in w[1:-6]])
        elif w[-1] in defs and w[-1].startswith('hd_'):
            pins = defs[w[-1]][0].split()[2:]; inner = {p: net[x] for p, x in zip(pins, w[1:-1]) if x in net}; ev(w[-1], defs, inner)
            for p, x in zip(pins, w[1:-1]):
                if p in inner: net[x] = inner[p]
            if w[-1] == 'hd_ucell': net.setdefault('ON', []).append((inner['swn'], inner['swp']))
    return net
for split, sn, bm, sf in ((6, 0, 0, 0), (7, 0, 0, 0), (6, 1, 1, 0), (7, 1, 1, 0), (6, 1, 1, 1), (7, 1, 1, 1)):
    S = dict(g.S, split=split, snake=sn, bmatch=bm, safe=sf); txt = g.netlist(S).split('\n'); defs = {}; cur = None
    for l in txt:
        if l.startswith('.subckt'): cur = l.split()[1]; defs[cur] = [l]
        elif l.startswith('.ends'): cur = None
        elif cur: defs[cur].append(l)
    nu = int(defs['hd_ucell'][-1].split('nu=')[1]); wl = {'core': 1, 'n1': 1 / 2, 'n2': 1 / 4, 'n3': 1 / 8, 'n4': 1 / 16}; bad = 0
    for code in range(4096):
        net = {'avdd': 1, 'avss': 0}; [net.update({'b%d' % i: code >> i & 1, 'b%db' % i: 1 - (code >> i & 1)}) for i in range(12)]
        ev('hd_array', defs, net); s = sum(nu * (1 - a) for a, b in net['ON']); bad += any(a == b for a, b in net['ON'])
        for l in defs['hd_array']:
            w = l.split()
            if w[0].startswith('XB'): s += int(w[-1][3:]) * wl[w[6]] * (1 - net[w[4]])
        bad += s * 16 != code
    print('snake %d match %d safe %d ' % (sn, bm, sf) + 'split %d+%d+4: %d unary cells of %d units, %d wrong codes of 4096' % (split, 8 - split, len(net['ON']), nu, bad))
