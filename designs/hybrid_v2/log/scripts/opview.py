"""Node voltages and saturation margins of the output amplifier. usage: opview.py "<overrides>" corner temp avdd [off]"""
import ast, os, re, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
import lab
S = dict(lab.g.S, **ast.literal_eval(sys.argv[1])); c = dict(corner=sys.argv[2], temp=float(sys.argv[3]), avdd=float(sys.argv[4])); off = len(sys.argv) > 5
non = 128
nodes = 'out core vbp nb pb vbnc vbpc vcp ibias fb xref.vr xamp.fb xamp.vgp xamp.vgn xamp.nba xamp.pba xamp.xota.tail xamp.xota.f1 xamp.xota.f2 xamp.xota.y1 xamp.xota.z1 xamp.xota.z2 xamp.xota.vabn xamp.xota.vabp xamp.xota.dn xamp.xota.dp'.split()
dv = [(k, 'n' if k in ('x3', 'x4', 'x5', 'x6', 'xan', 'xn1', 'xn2', 'xp3') else 'p') for k in 'x0 x1 x2 x3 x4 x5 x6 x7 x8 x9 x10 xan xap xn1 xn2 xn3 xp1 xp2 xp3'.split()]
el = lambda k, t: '@m.xamp.xota.%s.msky130_fd_pr__%sfet_g5v0d10v5' % (k, t)
ctl = ('alter ven dc=0\nalter venb dc=%g\n' % c['avdd'] if off else '') + 'op\n' + '\n'.join('print v(%s)' % n for n in nodes) + '\nprint i(vavdd)\n' + '\n'.join('print %s[%s]' % (el(k, t), q) for k, t in dv for q in ('id', 'vds', 'vdsat', 'gm', 'gds'))
o = lab.run(lab.deck(S, c, non, 0, '', ctl)); v = {n: lab.val(o, 'v(%s)' % n) for n in nodes}
print(c, 'Iavdd %.2f uA' % (-lab.val(o, 'i(vavdd)') * 1e6)); print('  '.join('%s %.3f' % (n.replace('xamp.', '').replace('xota.', ''), x) for n, x in v.items()))
for k, t in dv:
    q = {x: abs(lab.val(o, '%s[%s]' % (el(k, t), x))) for x in ('id', 'vds', 'vdsat', 'gm', 'gds')}
    print('%-4s id %7.2f uA  vds %.3f  vdsat %.3f  margin %+.3f  gm/gds %.0f' % (k, q['id'] * 1e6, q['vds'], q['vdsat'], q['vds'] - q['vdsat'], q['gm'] / max(q['gds'], 1e-15)))
