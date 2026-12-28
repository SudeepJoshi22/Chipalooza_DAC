BASE = dict(amp='ab', ab_in=(80., 2.), ab_in_m=4, cff=18.0, ab_rzp=(1.0, 8.0), ab_rzn=(1.0, 8.0), ab_op_m=20, ab_dp=(32.0, .5), ab_tail_m=2, ab_sink_m=2, r_in=(80., 2.), r_pmir=(24., 12.))
TESTS = ['mc']
EXPS = [
 ('m_pmir', 'amp mirror 24/16 instead of 24/8', dict(ab_pmir=(24., 16.))),
 ('m_servo_half', 'servo at half current: spread', dict(r_tail_m=1, r_sink_m=1)),
]
