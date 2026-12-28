BASE = dict(amp='ab', ab_in_m=1, cff=12.0, ab_rzp=(1.0, 8.0), ab_rzn=(1.0, 8.0), ab_op_m=20, ab_dp=(32.0, .5))
TESTS = ['loop', 'settle']
EXPS = [
 ('d1', 'repeat of c3 with the bench fixed (wide PMOS)', {}),
 ('d2', 'twice the output quiescent current', dict(ab_dp=(16.0, .5), ab_dn=(1.65, .5))),
 ('d3', '20 uA tail (repeat of c4, wide PMOS)', dict(ab_tail_m=2, ab_sink_m=2)),
 ('d4', '20 uA tail, twice the output current', dict(ab_tail_m=2, ab_sink_m=2, ab_dp=(16.0, .5), ab_dn=(1.65, .5))),
 ('d5', '20 uA tail, bigger zero resistor', dict(ab_tail_m=2, ab_sink_m=2, ab_rzp=(1.0, 12.0), ab_rzn=(1.0, 12.0))),
 ('d6', '20 uA tail, 0.7 pF feedback cap', dict(ab_tail_m=2, ab_sink_m=2, cff=18.0)),
]
