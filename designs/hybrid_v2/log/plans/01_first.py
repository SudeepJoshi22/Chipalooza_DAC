BASE = {}
EXPS = [
 ('v1', 'baseline: the block bench must give the numbers of the complete DAC', {}),
 ('ab1', 'first class-AB output stage, + input = pin inp', dict(amp='ab')),
 ('ab1p', 'same with the input pair swapped, to find the right polarity', dict(amp='ab', ab_pol='in fb')),
]
