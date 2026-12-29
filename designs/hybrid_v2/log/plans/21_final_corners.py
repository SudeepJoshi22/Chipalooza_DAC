from gen_netlist import V2 as BASE
TESTS = ['settle', 'loop', 'servo', 'top', 'lin', 'noise', 'idd']
EXPS = [('v2', 'final v2 sizes, all corners', {})]
CONDS = [('tt', 27, 3.3), ('ss', -40, 3.0), ('ss', 110, 3.0), ('ff', -40, 3.6), ('ff', 110, 3.6), ('sf', 110, 3.0), ('fs', -40, 3.0), ('ss_hh', -40, 3.0), ('ss_hh', 110, 3.0), ('ff_ll', -40, 3.6), ('ff_hh', 110, 3.6), ('ss_ll', 110, 3.0)]
