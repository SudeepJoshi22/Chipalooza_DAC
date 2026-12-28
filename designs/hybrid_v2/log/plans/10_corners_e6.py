E6 = dict(amp='ab', ab_in=(80., 2.), ab_in_m=4, cff=18.0, ab_rzp=(1.0, 8.0), ab_rzn=(1.0, 8.0), ab_op_m=20, ab_dp=(32.0, .5), ab_tail_m=2, ab_sink_m=2, r_in=(80., 2.), r_pmir=(24., 12.), r_tail_m=1, r_sink_m=1)
BASE = E6
TESTS = ['settle', 'loop', 'servo', 'top', 'idd']
EXPS = [('e6', 'first check over process, temperature and supply', {})]
CONDS = [('tt', 27, 3.3), ('ss', -40, 3.0), ('ss', 110, 3.0), ('ff', -40, 3.6), ('ff', 110, 3.6), ('sf', 27, 3.0), ('fs', 27, 3.0)]
