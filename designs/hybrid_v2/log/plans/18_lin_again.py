import sys; sys.path.insert(0, 'log/plans'); from k5 import K5 as BASE
TESTS = ['top', 'lin']
EXPS = [('k5', 'repeat with a test current that follows the corner', {})]
CONDS = [('tt', 27, 3.3), ('ss_hh', -40, 3.0), ('ss_hh', 110, 3.0), ('ff_ll', -40, 3.6), ('ff_ll', 110, 3.6), ('ss_ll', 110, 3.0), ('ff_hh', 110, 3.6)]
