BASE = dict(amp='ab', ab_in_m=1, cff=12.0, ab_rzp=(1.0, 8.0), ab_rzn=(1.0, 8.0), ab_op_m=20, ab_dp=(32.0, .5), ab_tail_m=2, ab_sink_m=2)
TESTS = ['servo', 'settle', 'noise']
EXPS = [
 ('d3', 'servo loop margin without filter (as in v1)', {}),
 ('rf1M_t1', '1 Mohm filter, servo current halved, 2 pF compensation', dict(rfilt=1e6, r_tail_m=1, r_sink_m=1, r_cc=31.0)),
 ('rf1M_t1_4p', 'same with 4 pF', dict(rfilt=1e6, r_tail_m=1, r_sink_m=1, r_cc=31.0, r_cc_m=2)),
 ('rf1M_t1_4p_rz', 'same with 4 pF and a 5 kohm zero resistor', dict(rfilt=1e6, r_tail_m=1, r_sink_m=1, r_cc=31.0, r_cc_m=2, r_rz=15.0)),
 ('rf300k_t1_4p_rz', 'less filtering', dict(rfilt=3e5, r_tail_m=1, r_sink_m=1, r_cc=31.0, r_cc_m=2, r_rz=15.0)),
 ('rf5M_t1_4p_rz', 'more filtering', dict(rfilt=5e6, r_tail_m=1, r_sink_m=1, r_cc=31.0, r_cc_m=2, r_rz=15.0)),
]
