from gen_netlist import V2 as BASE
TESTS = ['settle', 'loop', 'noise', 'idd']
EXPS = [
 ('n1', 'reference branch 128 units x 2R: less reference noise, +32 uA', dict(mref=128, nref=2)),
 ('n2', 'reference divider 2 x 4R instead of 2 x 8R: +16 uA', dict(ndiv=4)),
 ('n3', 'feedback resistors 2R + 2R instead of 4R + 4R, feedback cap doubled: +16 uA', dict(nfb=2, cff=30.)),
 ('n4', 'n1 + n2 + n3', dict(mref=128, nref=2, ndiv=4, nfb=2, cff=30.)),
 ('s1', 'fast version: 40 uA tail, 1.5x output current', dict(ab_tail_m=4, ab_sink_m=3, ab_dp=(24., .5), ab_dn=(1.25, .7), ab_cc=(30., 30.))),
 ('s2', 's1 with smaller caps and input x2', dict(ab_tail_m=4, ab_sink_m=3, ab_dp=(24., .5), ab_dn=(1.25, .7), ab_in_m=2)),
 ('p1', 'low-power: output current 1/2', dict(ab_dp=(96., .5), ab_dn=(5., .7))),
]
