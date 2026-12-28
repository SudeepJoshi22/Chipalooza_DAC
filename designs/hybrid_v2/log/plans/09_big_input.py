BASE = dict(amp='ab', ab_in=(80., 2.), ab_in_m=4, cff=12.0, ab_rzp=(1.0, 8.0), ab_rzn=(1.0, 8.0), ab_op_m=20, ab_dp=(32.0, .5), ab_tail_m=2, ab_sink_m=2, r_in=(80., 2.), r_pmir=(24., 12.))
TESTS = ['settle', 'loop', 'noise', 'servo']
EXPS = [
 ('e1', 'big amp input 80/2 x4, big servo input', {}),
 ('e2', 'feedback capacitor 0.7 pF', dict(cff=18.)),
 ('e3', 'feedback capacitor 1.2 pF', dict(cff=24.)),
 ('e4', 'input 80/2 x3', dict(ab_in_m=3, cff=18.)),
 ('e5', 'input 80/2 x4, 30 uA tail', dict(cff=18., ab_tail_m=3, ab_sink_m=3)),
 ('e6', 'e2 with half the servo current', dict(cff=18., r_tail_m=1, r_sink_m=1)),
]
