BASE = dict(amp='ab', ab_in=(80., 2.), ab_in_m=4, cff=18.0, ab_rzp=(1.0, 8.0), ab_rzn=(1.0, 8.0), ab_op_m=20, ab_dp=(48.0, .5), ab_tail_m=2, ab_sink_m=2, r_in=(80., 2.), r_pmir=(24., 12.), r_tail_m=1, r_sink_m=1,
            ab_on=(10., .7), ab_dn=(2.5, .7), d_bnc=(1.6, 6.5), ab_ncas=(20., 1.))
TESTS = ['settle', 'loop', 'servo']
EXPS = [
 ('i1', 'servo mirror back to 24/4: faster mirror pole', dict(r_pmir=(24., 4.))),
 ('i2', 'amp tail 30 uA', dict(ab_tail_m=3, ab_sink_m=3)),
 ('i3', 'compensation caps 25x25 instead of 30x30', dict(ab_cc=(25., 25.))),
 ('i4', '1 pF servo compensation', dict(r_cc=22.)),
 ('i5', 'amp input 80/2 x3', dict(ab_in_m=3)),
 ('i6', 'zero resistors 1/12', dict(ab_rzp=(1., 12.), ab_rzn=(1., 12.))),
]
CONDS = [('tt', 27, 3.3), ('ff', 110, 3.6)]
