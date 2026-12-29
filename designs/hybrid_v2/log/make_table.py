#!/usr/bin/env python3
"""Turn experiments.jsonl into EXPERIMENTS.md: every block-bench run in time order, one table per plan.  python3 log/make_table.py"""
import glob, json, os, re
H = os.path.dirname(os.path.abspath(__file__)); recs = [json.loads(l) for l in open(H + '/experiments.jsonl')]
plans = [(os.path.basename(p)[:-3], open(p).read()) for p in sorted(glob.glob(H + '/plans/[0-9]*.py'))]
def plan_of(r, start):
    for i in range(start, len(plans)):
        if "'%s'" % r['name'] in plans[i][1] and r['why'][:30] in plans[i][1].replace('\\n', ''): return i
    return None
def cell(r, k, f):
    q = r['result'].get(k)
    if q is None: return ''
    if 'error' in q: return 'failed'
    if 'INVALID' in q: return 'invalid'
    try: return f(q)
    except Exception: return ''
COL = [('settle up / down (us)', 'settle', lambda q: '%.2f / %.2f' % (q['up'], q['down'])), ('overshoot (LSB)', 'settle', lambda q: '%.0f / %.0f' % (q['over_up'], q['over_down'])),
       ('amp loop: MHz, PM low/mid/high', 'loop', lambda q: '%.1f, %d/%d/%d' % (q['mid']['fc_MHz'], q['low']['PM'], q['mid']['PM'], q['high']['PM'])), ('loop gain (dB)', 'loop', lambda q: '%d/%d/%d' % tuple(q[x]['A0'] for x in ('low', 'mid', 'high'))),
       ('servo PM', 'servo', lambda q: '%d' % q['PM']), ('top codes squeezed', 'top', lambda q: '%d' % q['squeezed']), ('amp INL (LSB)', 'lin', lambda q: '%.2f / %+.2f' % (q['inl_min'], q['inl_max'])),
       ('noise mid / high (uV)', 'noise', lambda q: '%.1f / %.1f' % (q['mid'], q['high'])), ('Iavdd (uA)', 'idd', lambda q: '%.0f' % q['total']), ('sigma offset (mV) / gain (%)', 'mc', lambda q: '%.2f / %.3f' % (q['offset_sig'], q['gain_sig']))]
groups = {}; cur = 0
for r in recs:
    i = plan_of(r, 0)
    cand = [j for j in range(len(plans)) if "'%s'" % r['name'] in plans[j][1] and r['why'][:30] in plans[j][1]]
    j = next((c for c in cand if c >= cur), cand[-1] if cand else cur); cur = max(cur, j); groups.setdefault(j, []).append(r)
o = ['# All block-bench experiments', '', 'Written by `log/make_table.py` from `log/experiments.jsonl` (%d runs). Newest last. Do not edit by hand.' % len(recs), '',
     'Bench: real bias, servo, ladder and amplifier; the current-cell array is lumped (see `lab.py`). Typical corner, 27 C, 3.3 V, unless the name says otherwise.',
     'PM = phase margin in degrees at low / mid / high code. "invalid" = a mistake in the bench, explained in the raw log and in `LESSONS.md`; repeated in a later plan.', '']
for j in sorted(groups):
    G = groups[j]; use = [c for c in COL if any(cell(r, c[1], c[2]) for r in G)]
    o += ['## Plan %s' % plans[j][0], '', 'Base circuit and exact changes: `log/plans/%s.py`' % plans[j][0], '', '| Run | Question | ' + ' | '.join(c[0] for c in use) + ' |', '|---|---|' + '---|' * len(use)]
    for r in G:
        c = r['cond']; k = '' if (c['corner'], c['temp'], c['avdd']) == ('tt', 27, 3.3) else ' (%s, %g C, %g V)' % (c['corner'], c['temp'], c['avdd'])
        o.append('| %s%s | %s | ' % (r['name'], k, r['why']) + ' | '.join(cell(r, x[1], x[2]) for x in use) + ' |')
    o.append('')
open(H + '/EXPERIMENTS.md', 'w').write('\n'.join(o)); print(len(recs), 'runs,', len(groups), 'plans')
