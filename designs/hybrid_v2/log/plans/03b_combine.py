BASE = dict(amp='ab', cff=12.0, ab_rzp=(1.0, 8.0), ab_rzn=(1.0, 8.0))
TESTS = ['settle', 'loop', 'top', 'idd']
EXPS = [
 ('c1', 'half input pair + zero resistor + feedback cap', dict(ab_in_m=1)),
 ('c2', 'c1 with twice the output quiescent current', dict(ab_in_m=1, ab_dp=(4.0, .5), ab_dn=(1.65, .5))),
 ('c3', 'c1 with PMOS output device 4x wider (top codes)', dict(ab_in_m=1, ab_op_m=20, ab_dp=(32.0, .5))),
 ('c4', 'c1 with only 20 uA tail: how much speed is lost', dict(ab_in_m=1, ab_tail_m=2, ab_sink_m=2)),
]
