BASE = dict(amp='ab', ab_in=(80., 2.), ab_in_m=3, cff=21.0, ab_rzp=(1.0, 16.0), ab_rzn=(1.0, 16.0), ab_op_m=20, ab_dp=(48.0, .5), ab_tail_m=2, ab_sink_m=2, r_in=(80., 2.), r_pmir=(24., 4.), r_tail_m=1, r_sink_m=1,
            ab_on=(10., .7), ab_dn=(2.5, .7), d_bnc=(1.6, 6.5), ab_ncas=(20., 1.), ab_cc=(25., 25.))
TESTS = ['settle', 'loop']
EXPS = [
 ('k1', 'j4 with 27x27 caps', dict(ab_cc=(27., 27.))),
 ('k2', 'j4 with 1.5x output current', dict(ab_dp=(32., .5), ab_dn=(1.65, .7))),
 ('k3', 'j4 with PMOS output 20/0.5 x14 (less gate capacitance)', dict(ab_op_m=14, ab_dp=(33.6, .5))),
 ('k4', 'j4 with 1/22 zero resistors', dict(ab_rzp=(1., 22.), ab_rzn=(1., 22.))),
 ('k5', 'k1 + k4', dict(ab_cc=(27., 27.), ab_rzp=(1., 22.), ab_rzn=(1., 22.))),
]
CONDS = [('tt', 27, 3.3)]
