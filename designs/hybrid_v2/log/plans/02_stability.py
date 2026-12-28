BASE = dict(amp='ab')
TESTS = ['settle', 'loop']
EXPS = [
 ('cff10', 'small capacitor (0.2 pF) across the upper feedback resistor cancels the pole of the 25 kohm feedback node', dict(cff=10.0)),
 ('cff15', 'same, 0.45 pF', dict(cff=15.0)),
 ('cc2', 'compensation capacitors doubled', dict(ab_cc_m=2)),
 ('cc2_cff10', 'both', dict(ab_cc_m=2, cff=10.0)),
 ('in40_cff10', 'input pair half as wide (less gm, less input capacitance)', dict(ab_in_m=1, cff=10.0)),
 ('rz8_cff10', 'zero resistor doubled', dict(cff=10.0, ab_rzp=(1.0, 8.0), ab_rzn=(1.0, 8.0))),
 ('iq2_cff10', 'output stage twice the quiescent current', dict(cff=10.0, ab_dp=(4.0, .5), ab_dn=(1.65, .5))),
]
