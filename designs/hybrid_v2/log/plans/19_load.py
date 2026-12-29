from gen_netlist import V2 as BASE
TESTS = ['settle', 'loop', 'top']
EXPS = [
 ('v2_cl5p', 'load 5 pF instead of 30 pF', dict(_cl=5e-12)),
 ('v2_cl30p', 'specified load 100 kohm, 30 pF', {}),
 ('v2_cl60p', 'load 60 pF', dict(_cl=6e-11)),
 ('v2_cl100p', 'load 100 pF', dict(_cl=1e-10)),
 ('v2_cl200p', 'load 200 pF', dict(_cl=2e-10)),
 ('v2_rl10k', 'load 10 kohm, 30 pF', dict(_rl=1e4)),
]
