BASE = dict(amp='ab', ab_in=(80., 2.), ab_in_m=4, cff=18.0, ab_rzp=(1.0, 8.0), ab_rzn=(1.0, 8.0), ab_op_m=20, ab_dp=(32.0, .5), ab_tail_m=2, ab_sink_m=2, r_in=(80., 2.), r_pmir=(24., 12.), r_tail_m=1, r_sink_m=1)
TESTS = ['loop', 'settle', 'idd']
half = dict(ab_on=(10., .5), ab_dn=(1.65, .5))
EXPS = [
 ('g1', 'lower NMOS cascode bias: wider bias diode', dict(d_bnc=(1.6, 6.5))),
 ('g2', 'wider diode and wider amp cascode', dict(d_bnc=(2.0, 6.5), ab_ncas=(30., 1.))),
 ('g3', 'output NMOS half as wide, same current: higher gate voltage', half),
 ('g4', 'g2 + g3', dict(half, d_bnc=(2.0, 6.5), ab_ncas=(30., 1.))),
 ('g5', 'g1 + output NMOS 10/0.7 x2', dict(ab_on=(10., .7), ab_dn=(1.65, .7), d_bnc=(1.6, 6.5), ab_ncas=(20., 1.))),
]
CONDS = [('ff', 110, 3.6), ('ss', -40, 3.0)]
