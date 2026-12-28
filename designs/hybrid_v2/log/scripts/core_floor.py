"""What limits the core node: the amplifier, the bias line vbp, or the core itself? (variant d3)
 full  : normal          noamp : amplifier removed, its input capacitance replaced by 0.4 pF
 vbpfix: vbp held by an ideal source at its DC value"""
import os, re, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
import lab, numpy as np
from concurrent.futures import ThreadPoolExecutor
S = dict(lab.g.S, amp='ab', ab_in_m=1, cff=12.0, ab_rzp=(1.0, 8.0), ab_rzn=(1.0, 8.0), ab_op_m=20, ab_dp=(32.0, .5), ab_tail_m=2, ab_sink_m=2)
c = dict(corner='tt', temp=27., avdd=3.3); LSB = 3.3 / 4096
def go(kind):
    t = lab.deck(S, c, 8, 240, '.tran 5n 21u 0 5n', 'save v(out) v(core) v(vbp)\nrun\nwrdata a.txt v(out) v(core) v(vbp)', sw='PWL(0 VDD 1u VDD 1.001u 0 11u 0 11.001u VDD)')
    if kind != 'full': t = re.sub(r'(?m)^XAMP .*', 'Cin core 0 0.4p', t)
    if kind == 'vbpfix':
        v = lab.val(lab.run(lab.deck(S, c, 8, 240, '', 'op\nprint v(vbp)')), 'v(vbp)'); t = t.replace('.control', 'Vfix vbp 0 %.9g\n.control' % v)
    a = lab.run(t, 1); t = a[:, 0] * 1e6; o = []
    for T, e in ((1, 'up'), (11, 'down')):
        m = (t >= T) & (t < T + 9.9); y = 2 * a[m, 2]; x = t[m] - T; b = a[m, 3]
        o.append('%s: core inside 1000/100/10/4/0.5 LSB at %s us, vbp moves %+.2f/%+.2f mV' % (e, [round(float(x[np.where(abs(y - y[-1]) > k * LSB)[0][-1]]), 3) for k in (1000, 100, 10, 4, .5)], (b.max() - b[-1]) * 1e3, (b.min() - b[-1]) * 1e3))
    return '%-7s ' % kind + '\n        '.join(o)
with ThreadPoolExecutor(3) as ex: print('\n'.join(ex.map(go, ('full', 'noamp', 'vbpfix'))))
