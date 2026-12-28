BASE = dict(amp='ab', ab_in=(80., 2.), ab_in_m=4, cff=18.0, ab_rzp=(1.0, 8.0), ab_rzn=(1.0, 8.0), ab_op_m=20, ab_dp=(32.0, .5), ab_tail_m=2, ab_sink_m=2, r_in=(80., 2.), r_pmir=(24., 12.), r_tail_m=1, r_sink_m=1,
            ab_on=(10., .7), ab_dn=(1.65, .7), d_bnc=(1.6, 6.5), ab_ncas=(20., 1.))
TESTS = ['loop', 'settle', 'idd', 'lin']
EXPS = [
 ('v1', 'amplifier linearity of v1', {k: v for k, v in __import__('gen_netlist').S.items()}),
 ('g5', 'start point', {}),
 ('h1', 'output quiescent current 2/3', dict(ab_dp=(48., .5), ab_dn=(2.5, .7))),
 ('h2', 'output quiescent current 1/2', dict(ab_dp=(64., .5), ab_dn=(3.3, .7))),
 ('h3', 'h1 with NMOS output one device (half gm)', dict(ab_dp=(48., .5), ab_on_m=1, ab_dn=(1.25, .7))),
]
CONDS = [('tt', 27, 3.3), ('ff', 110, 3.6)]
