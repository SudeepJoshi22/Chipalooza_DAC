#!/usr/bin/env python3
"""Is the drawn schematic the same circuit as the reference? Matches every flattened device by instance name, model,
size and connection (nets may have other names, one to one).   usage: compare_ref.py net/hybrid12.spice hybrid12_ref.spice"""
import ast, operator, re, sys

OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv, ast.USub: operator.neg, ast.UAdd: operator.pos}


def calc(expr, names):
    """arithmetic only (+ - * / int() and known names): a netlist must never be able to run code here"""
    def ev(n):
        if isinstance(n, ast.Constant) and type(n.value) in (int, float): return n.value
        if isinstance(n, ast.Name):
            if n.id not in names: raise NameError(n.id)
            return names[n.id]
        if isinstance(n, ast.BinOp) and type(n.op) in OPS: return OPS[type(n.op)](ev(n.left), ev(n.right))
        if isinstance(n, ast.UnaryOp) and type(n.op) in OPS: return OPS[type(n.op)](ev(n.operand))
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == 'int' and len(n.args) == 1 and not n.keywords: return int(ev(n.args[0]))
        raise ValueError('unsupported expression: %r' % expr)
    return ev(ast.parse(expr, mode='eval').body)


def load(f):
    c = {}; cur = None
    for l in re.sub(r'\n\+', ' ', open(f).read()).lower().splitlines():
        w = l.replace('**.', '.').split()
        if not w or l[0] == '*' and not l.startswith('**.'): continue
        if w[0] == '.subckt': cur = w[1]; c[cur] = ([x for x in w[2:] if '=' not in x], []); continue
        if w[0] == '.ends': cur = None; continue
        if cur and w[0][0] == 'x': c[cur][1].append(l)
    return c


def flat(c, top):
    out = {}
    def go(n, m, path, par):
        for l in c[n][1]:
            l = re.sub(r"'([^']*)'", lambda q: q.group(1).replace(' ', ''), l); l = re.sub(r'[{}]', '', l); w = l.split()
            pos = [x for x in w if '=' not in x]; p = dict(x.split('=', 1) for x in w if '=' in x); mod = pos[-1]; nets = [m.get(x, path + x) for x in pos[1:-1]]
            for _ in range(2):
                for k, v in list(p.items()):
                    try: p[k] = float(calc(str(v), {**par, **{a: b for a, b in p.items() if isinstance(b, float)}}))
                    except NameError: pass
            if mod in c: go(mod, dict(zip(c[mod][0], nets)), path + w[0] + '.', p)
            else: out[path + w[0]] = (mod, nets, {k: v for k, v in p.items() if k in 'w l nf mult m ad as pd ps nrd nrs'.split()})
    go(top, {x: 'pin:' + x for x in c[top][0]}, '', {}); return out


if __name__ == '__main__':
    A, R = (flat(load(f), 'hybrid12') for f in sys.argv[1:3]); bad = []; ab, ba = {}, {}
    if set(A) != set(R): bad.append('instances only in one netlist: %s' % sorted(set(A) ^ set(R))[:10])
    for k in sorted(set(A) & set(R)):
        (m, n, p), (m2, n2, p2) = A[k], R[k]
        if m != m2 or len(n) != len(n2): bad.append('%s: %s %d / %s %d' % (k, m, len(n), m2, len(n2))); continue
        for q in set(p) | set(p2):
            d = 1 if q in ('m', 'mult', 'nf') else 0; a, b = p.get(q, d), p2.get(q, d)          # xschem omits m=1
            if q in ('mult', 'm') and ('cap_mim' in m): a, b = p.get('m', 1), p2.get('m', 1)
            if abs(a - b) > 1e-3 * max(abs(a), abs(b)): bad.append('%s: %s %g / %g' % (k, q, a, b))
        for x, y in zip(n, n2):
            if ab.setdefault(x, y) != y or ba.setdefault(y, x) != x: bad.append('%s: net %s / %s' % (k, x, y))
        for x, y in zip(n, n2):
            if (x.startswith('pin:') or y.startswith('pin:')) and x != y: bad.append('%s: pin %s / %s' % (k, x, y))
    print('%d devices and gates, %d nets: %s' % (len(A), len(ab), 'SAME CIRCUIT as the reference' if not bad else '%d DIFFERENCES' % len(bad))); print('\n'.join(bad[:25])); sys.exit(bool(bad))
