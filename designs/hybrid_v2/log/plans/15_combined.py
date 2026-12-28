BASE = dict(amp='ab', ab_in=(80., 2.), ab_in_m=3, cff=18.0, ab_rzp=(1.0, 12.0), ab_rzn=(1.0, 12.0), ab_op_m=20, ab_dp=(48.0, .5), ab_tail_m=2, ab_sink_m=2, r_in=(80., 2.), r_pmir=(24., 4.), r_tail_m=1, r_sink_m=1,
            ab_on=(10., .7), ab_dn=(2.5, .7), d_bnc=(1.6, 6.5), ab_ncas=(20., 1.))
TESTS = ['settle', 'loop']
EXPS = [
 ('j1', 'i1 + i5 + i6 together', {}),
 ('j2', 'j1 with 27x27 compensation caps', dict(ab_cc=(27., 27.))),
 ('j3', 'j1 with 25x25 caps and 1/16 zero resistors', dict(ab_cc=(25., 25.), ab_rzp=(1., 16.), ab_rzn=(1., 16.))),
 ('j4', 'j3 with cff 0.9 pF', dict(ab_cc=(25., 25.), ab_rzp=(1., 16.), ab_rzn=(1., 16.), cff=21.)),
]
CONDS = [('tt', 27, 3.3), ('ff', 110, 3.6)]
