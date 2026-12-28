import sys; sys.path.insert(0, 'log/plans'); from k5 import K5 as BASE
TESTS = ['settle', 'loop', 'servo', 'top', 'idd', 'lin']
EXPS = [('k5', 'corners, including resistor/capacitor corners (hh = high R high C, ll = low)', {})]
CONDS = [('ss_hh', -40, 3.0), ('ss_hh', 110, 3.0), ('ff_ll', -40, 3.6), ('ff_ll', 110, 3.6), ('ss_ll', 110, 3.0), ('ff_hh', 110, 3.6), ('sf', 110, 3.0), ('fs', -40, 3.0), ('tt', 27, 3.3)]
