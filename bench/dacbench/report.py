"""Collect every metrics.json of a design, check the spec rows, write results/<design>/report.md (+ report.json)."""
import glob, json, os
import numpy as np
from . import metrics as M


def _get(m, key):
    return m['metrics'].get(key)


def check(row, val):
    if val is None:
        return None
    if 'equals' in row:
        return val == row['equals']
    ok = True
    if 'min' in row:
        ok &= val >= row['min']
    if 'max' in row:
        ok &= val <= row['max']
    return bool(ok)


def collect(results_dir):
    runs = []
    for p in sorted(glob.glob(os.path.join(results_dir, '*', '*', 'metrics.json'))):
        r = json.load(open(p)); r['_path'] = os.path.dirname(p); runs.append(r)
    return runs


def build(design, spec):
    runs = collect(design.results)
    out, lines = [], []
    lines.append('# %s: results against the proposal v3 spec\n' % design.name)
    lines.append('Runs found: %d. PVT columns: worst value over all non-Monte-Carlo runs of that test. '
                 'MC columns: mean +- 3 sigma over the Monte Carlo runs (pass = inside the limits) and raw yield.\n'
                 % len(runs))
    lines.append('| spec row | limit | typ run | worst PVT (n) | PVT | MC mean-3s .. mean+3s (n) | MC yield | MC |')
    lines.append('|---|---|---|---|---|---|---|---|')
    for row in spec['rows']:
        rs = [r for r in runs if r['test'] == row['test'] and not r['metrics'].get('partial_sweep')]
        pvt = [r for r in rs if not r['cond'].get('mc_seed')]
        mc = [r for r in rs if r['cond'].get('mc_seed')]
        lim = ('= %s' % row['equals']) if 'equals' in row else '%s .. %s' % (row.get('min', ''), row.get('max', ''))
        lim += (' ' + row.get('unit', '')) if row.get('unit') else ''
        typ = next((r for r in pvt if r['tag'].startswith('tt_27C_3.3V') and len(r['tag']) == len('tt_27C_3.3V')), None)
        typ_v = _get(typ, row['key']) if typ else None
        vals = [(_get(r, row['key']), r) for r in pvt if _get(r, row['key']) is not None]
        unsettled = [r['tag'] for r in pvt if r['metrics'].get('settled_in_window') is False]
        worst, wpass, wtag = None, None, ''
        if vals:
            if 'equals' in row:
                bad = [(v, r) for v, r in vals if v != row['equals']]
                worst, wr = (bad[0] if bad else vals[0])
            elif 'min' in row and 'max' not in row:
                worst, wr = min(vals, key=lambda x: x[0])
            elif 'max' in row and 'min' not in row:
                worst, wr = max(vals, key=lambda x: x[0])
            else:                                   # two-sided: farthest outside / closest to a limit
                mid = (row['min'] + row['max']) / 2
                worst, wr = max(vals, key=lambda x: abs(x[0] - mid))
            wpass = check(row, worst) and not unsettled
            wtag = wr['tag']
        mcs, mcy, mcpass = '', '', None
        mvals = [_get(r, row['key']) for r in mc if _get(r, row['key']) is not None]
        if mvals:
            if 'equals' in row:
                y = np.mean([v == row['equals'] for v in mvals]) * 100
                mcs, mcy, mcpass = '-', '%.1f %%' % y, y == 100
            else:
                s = M.mc_summary([{'x': v} for v in mvals], ['x'])['x']
                mcs = '%.3g .. %.3g (%d)' % (s['m3s'], s['p3s'], len(mvals))
                mcpass = check(row, s['m3s']) and check(row, s['p3s'])
                mcy = '%.1f %%' % (np.mean([check(row, v) for v in mvals]) * 100)
        f = lambda v: '-' if v is None else (str(v) if isinstance(v, bool) else '%.4g' % v)
        mark = lambda p: '' if p is None else ('PASS' if p else '**FAIL**')
        note = (' (not settled in window: %s)' % ', '.join(unsettled)) if unsettled else ''
        lines.append('| %s | %s | %s | %s (%d) %s%s | %s | %s | %s | %s |' % (
            row['name'], lim, f(typ_v), f(worst), len(vals), wtag, note, mark(wpass), mcs or '-', mcy or '-',
            mark(mcpass)))
        b = lambda p: None if p is None else bool(p)       # numpy bools would be written to JSON as the text 'False'
        out.append(dict(row=row, typ=typ_v, worst=worst, worst_tag=wtag, n_pvt=len(vals), pvt_pass=b(wpass),
                        mc=mcs, mc_yield=mcy, mc_pass=b(mcpass)))
    idd = [r for r in runs if r['test'] == 'idd']
    if idd:
        lines.append('\n## Supply current (reported, not checked: commented out of proposal v3)\n')
        for r in idd:
            lines.append('- %s: %s' % (r['tag'], json.dumps(r['metrics'])))
    part = [r['tag'] for r in runs if r['metrics'].get('partial_sweep')]
    if part:
        lines.append('\nPartial sweeps (not all codes, or the spec codes missing) are excluded from the table: %s\n'
                     % ', '.join(sorted(set(part))))
    lines.append('\n## All runs\n')
    lines.append('| test | tag | sim s | folder |')
    lines.append('|---|---|---|---|')
    for r in runs:
        lines.append('| %s | %s | %s | %s |' % (r['test'], r['tag'], r.get('sim_seconds'),
                                              os.path.relpath(r['_path'], design.results)))
    txt = '\n'.join(lines) + '\n'
    open(os.path.join(design.results, 'report.md'), 'w').write(txt)
    json.dump(out, open(os.path.join(design.results, 'report.json'), 'w'), indent=1, default=str)
    return txt
