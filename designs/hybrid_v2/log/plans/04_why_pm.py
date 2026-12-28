BASE = dict(amp='ab')
TESTS = ['loop']
EXPS = [
 ('in40_rz8_cff10', 'which of the three combined changes costs phase margin', dict(ab_in_m=1, cff=10., ab_rzp=(1., 8.), ab_rzn=(1., 8.))),
 ('in40_rz4_cff12', 'same', dict(ab_in_m=1, cff=12.)),
 ('in80_rz8_cff12', 'same', dict(cff=12., ab_rzp=(1., 8.), ab_rzn=(1., 8.))),
 ('in40_rz8_cff0', 'same', dict(ab_in_m=1, ab_rzp=(1., 8.), ab_rzn=(1., 8.))),
 ('in40_rz6_cff10', 'same', dict(ab_in_m=1, cff=10., ab_rzp=(1., 6.), ab_rzn=(1., 6.))),
 ('in40_rz4_cff14', 'same', dict(ab_in_m=1, cff=14.)),
]
