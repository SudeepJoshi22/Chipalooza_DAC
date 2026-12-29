"""Calculates the level of every standard-cell output in a netlist for given inputs (steady state, latches open)."""
import re

F = dict(buf=lambda a: a, inv=lambda a: 1 - a, lsbuflv2hv=lambda a: a, xor2=lambda a, b: a ^ b, xnor2=lambda a, b: 1 - (a ^ b), dlxtp=lambda d, g: d,
         and2=lambda *a: min(a), and3=lambda *a: min(a), or2=lambda *a: max(a), or3=lambda *a: max(a), nand2=lambda *a: 1 - min(a),
         nand3=lambda *a: 1 - min(a), nor2=lambda *a: 1 - max(a), nor3=lambda *a: 1 - max(a), a21o=lambda a, b, c: a & b | c,
         a21oi=lambda a, b, c: 1 - (a & b | c), o21a=lambda a, b, c: (a | b) & c, o21ai=lambda a, b, c: 1 - ((a | b) & c))


def _subckts(txt):
    d, c = {}, None
    for l in re.sub(r'\n\+', ' ', txt.lower()).split('\n'):
        w = l.split()
        if l.startswith('.subckt'): c = w[1]; d[c] = ([x for x in w[2:] if '=' not in x], [])
        elif l.startswith('.ends'): c = None
        elif c and w and w[0][0] == 'x': d[c][1].append([x for x in w if '=' not in x])
    return d


class Eval:
    def __init__(s, netlist, top, nets):
        """nets: port -> net name outside; names inside get the prefix xdut."""
        d = _subckts(open(netlist).read()); top = top.lower(); s.G = list(_flat(d, top, {p: nets.get(p, p) for p in d[top][0]}, 'xdut.'))

    def __call__(s, inputs):
        v = dict(inputs, avss=0, dvss=0, avdd=1, dvdd=1); todo = s.G
        while True:                                                  # first pass orders the gates; later calls need one pass
            rest, order = [], []
            for g in todo:
                k, a, o = g
                if all(x in v for x in a): v[o] = F[k](*[v[x] for x in a]); order.append(g)
                else: rest.append(g)
            if todo is s.G: new = order
            else: new += order
            if not rest or not order: s.G = new + rest; return v
            todo = rest


def _flat(d, top, m, path):
    for w in d[top][1]:
        k = w[-1]; n = [m.get(x, path + x) for x in w[1:-1]]
        if 'sc_hvl__' in k or 'sc_hd__' in k:
            kind = re.sub(r'_\d+$', '', k.split('__')[1]); ns = 5 if kind == 'lsbuflv2hv' else 4                # supply pins: (LVPWR) VGND VNB VPB VPWR
            yield kind, n[:-1 - ns], n[-1]
        elif k in d: yield from _flat(d, k, dict(zip(d[k][0], n)), path + w[0] + '.')
