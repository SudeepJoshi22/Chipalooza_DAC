import sys; sys.path.insert(0, 'log/plans'); from k5 import K5 as BASE
TESTS = ['mc', 'noise']
EXPS = [('k5', 'offset and gain spread, noise', {}), ('k5_pm8', 'servo mirror 24/8', dict(r_pmir=(24., 8.)))]
