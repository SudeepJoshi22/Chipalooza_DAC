D3 = dict(amp='ab', ab_in_m=1, cff=12.0, ab_rzp=(1.0, 8.0), ab_rzn=(1.0, 8.0), ab_op_m=20, ab_dp=(32.0, .5), ab_tail_m=2, ab_sink_m=2)
BASE = D3
TESTS = ['settle', 'noise']
EXPS = [
 ('d3', 'before', {}),
 ('rf100k', 'resistor between servo and array bias line; array gate capacitance is the filter capacitor', dict(rfilt=1e5)),
 ('rf300k', 'same', dict(rfilt=3e5)),
 ('rf1M', 'same', dict(rfilt=1e6)),
 ('rf3M', 'same', dict(rfilt=3e6)),
]
