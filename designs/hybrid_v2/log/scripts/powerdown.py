"""Supply current after switching off and wake-up time, in a transient (a DC solution of the 'off' state can be a false one)."""
import os, re, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
import lab, numpy as np
from concurrent.futures import ThreadPoolExecutor
def go(q):
    n, S, k = q; c = dict(corner=k[0], temp=float(k[1]), avdd=float(k[2])); v = c['avdd']
    t = lab.deck(S, c, 128, 0, '', 'save v(out) i(Vavdd)\ntran 20n 160u 0 50n\nwrdata a.txt v(out) i(Vavdd)')
    t = t.replace('Ven en 0 %g' % v, 'Ven en 0 PWL(0 %g 5u %g 5.01u 0 105u 0 105.01u %g)' % (v, v, v)).replace('Venb enb 0 0', 'Venb enb 0 PWL(0 0 5u 0 5.01u %g 105u %g 105.01u 0)' % (v, v))
    a = lab.run(t, 1); T = a[:, 0] * 1e6; i = -a[:, 3] * 1e6 if a.shape[1] > 3 else -a[:, 2] * 1e6; m = (T > 80) & (T < 104); w = T > 105; x = a[w, 1]
    return '%-3s %s: on %.0f uA, off %.4f uA (after 75-99 us), wake-up to 0.5 LSB %.2f us' % (n, k, i[T < 4].mean(), i[m].mean(), T[w][np.where(abs(x - x[-1]) > v / 8192)[0][-1]] - 105)
jobs = [(n, S, k) for k in (('tt', 27, 3.3), ('ss', -40, 3.0), ('ff', 110, 3.6)) for n, S in (('v1', lab.g.S), ('v2', lab.g.V2))]
with ThreadPoolExecutor(3) as ex: print('\n'.join(ex.map(go, jobs)))
