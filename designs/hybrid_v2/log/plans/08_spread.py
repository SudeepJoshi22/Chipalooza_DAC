BASE = dict(amp='ab', ab_in_m=1, cff=12.0, ab_rzp=(1.0, 8.0), ab_rzn=(1.0, 8.0), ab_op_m=20, ab_dp=(32.0, .5), ab_tail_m=2, ab_sink_m=2)
TESTS = ['mc']
EXPS = [
 ('d3', 'offset and gain spread of the fast amplifier, same servo as v1', {}),
 ('in80x2m2', 'amp input pair of v1 (80/2 x2): 4x the area of d3', dict(ab_in=(80., 2.), ab_in_m=2)),
 ('in80x2m4', 'amp input pair 80/2 x4', dict(ab_in=(80., 2.), ab_in_m=4)),
 ('r_in80m2', 'servo input pair 80/2 x2 instead of 20/2 x2', dict(r_in=(80., 2.))),
 ('r_all', 'servo: wide input, sinks and mirror 4x area', dict(r_in=(80., 2.), r_sink_m=2, r_pmir=(24., 12.))),
]
