import glob, numpy as np
print('Mismatch Monte Carlo, buffer error in mV: sigma of offset at Vin; last column = sigma of offset CHANGE 0.35 V -> 2.95 V')
for t in ('S_np', 'M_np', 'L_np', 'S_n', 'M_n', 'L_n'):
    f = [np.load(x) for x in sorted(glob.glob('run_%s_[1-9]*/err.npy' % t))]
    if not f: continue
    v = f[0][:, 0]; e = np.hstack([x[:, 1:] for x in f]); at = lambda x: e[abs(v - x).argmin()]
    print('%-5s %3d copies ' % (t, e.shape[1]) + ' '.join('%.2fV:%.2f' % (x, at(x).std(ddof=1)) for x in (.15, .35, 1.05, 1.65, 2.25, 2.95, 3.15)) + '  change %.2f' % (at(.35) - at(2.95)).std(ddof=1))
