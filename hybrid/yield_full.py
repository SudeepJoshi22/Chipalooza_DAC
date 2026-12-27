"""Yield of the complete DAC (hybrid66): core network model with random mismatch, plus the INL that the size S output
buffer adds in transistor-level mismatch runs (buffers/own/out_mc.sh). The two INL peaks are added as if they always
coincide, which is pessimistic. Needs the measured switch curves (ron.json).  usage: yield_full.py hybrid/data/switch_ron.json hybrid/data/out_buffer_mc.txt"""
import sys, json, numpy as np
import split_model as s
ron = json.load(open(sys.argv[1]))
mc = np.array([list(map(float, l.split()[2:])) for l in open(sys.argv[2]) if l.startswith('MC S')]); curv = mc[:, 3]
N = 2000
for c, T, v in (('tt', 27, 3.3), ('ss', -40, 3.0)):
    q = next(q for q in ron if (q['c'], q['T'], q['v']) == (c, T, v))
    s.VDD, s.LSB = v, v / 4096; s.RON['tt'] = (q['V'], list(np.array(q['R']) / (1e3 if max(q['R']) > 500 else 1)))
    rng = np.random.default_rng(1)
    m = np.array([s.met(s.solve(6, q['rl'], q['rs'], 4, 1 / 20, False, rng, .00136, .00696, 0, .05)) for _ in range(N)])
    tot = m[:, 0] + rng.choice(curv, N)
    print('%s %g C %.1f V: core INL p99 %.2f, DNL %.2f/%+.2f, core pass %.1f %% | with buffer INL median %.2f p99 %.2f, INL<=4 and DNL ok %.1f %%' % (
        c, T, v, np.percentile(m[:, 0], 99), m[:, 1].min(), m[:, 2].max(), 100 * np.mean((m[:, 0] <= 3) & (m[:, 1] >= -1) & (m[:, 2] <= 1)),
        np.median(tot), np.percentile(tot, 99), 100 * np.mean((tot <= 4) & (m[:, 1] >= -1) & (m[:, 2] <= 1))), flush=True)
