#!/usr/bin/env python3
"""Summarise the sweep tables of explore/sweep.py (designs/explore/sweeps/*.csv) into one page:
for each swept parameter and value, PASS or the failing spec rows, and the largest value that still meets every row
(the tolerance of that one error with the other random errors at 0, see explore/run_budget_sweeps.sh).

    python3 explore/summarize_sweeps.py            -> designs/explore/sweeps/SUMMARY.md
Verdicts are the bench's: a typical-only run must pass; a Monte Carlo row must have mean +- 3 sigma inside the limit
(yes/no rows: 100 % yield). The MC yield (raw fraction of chips inside) is shown next to it.
"""
import csv, glob, os, re

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
SW = os.path.join(ROOT, 'designs', 'explore', 'sweeps')


def verdict(cell):
    """(pass?, yield text or '') of one table cell: the MC verdict if there is one, else the typical one"""
    m = re.search(r'MC .*?([\d.]+ %) (PASS|FAIL)\s*$', cell)
    if m:
        return m.group(2) == 'PASS', m.group(1)
    m = re.search(r'(PASS|FAIL)', cell)
    return (m.group(1) == 'PASS', '') if m else (None, '')


def worst_band(cell):
    """MC mean-3s .. mean+3s of a cell, or the typical value"""
    m = re.search(r'MC (-?[\d.e+-]+) \.\. (-?[\d.e+-]+)', cell)
    if m:
        return '%s .. %s' % (m.group(1), m.group(2))
    return cell.split(' ')[0]


def main():
    out = ['# Error-budget sweeps: summary', '',
           'One error swept at a time, other random errors at 0 (see the header of each table for what was fixed).',
           'PASS = every spec row of the swept tests meets the limit (Monte Carlo: mean +- 3 sigma inside, yes/no rows '
           '100 % yield). The ranges are neutral test points, not proposals. Full tables: `<design>__<param>.md`.', '']
    for path in sorted(glob.glob(os.path.join(SW, '*.csv'))):
        name = os.path.basename(path)[:-4]
        design, param = name.split('__', 1)
        rows = list(csv.reader(open(path)))
        values = rows[0][2:]
        body = rows[1:]
        md = path[:-4] + '.md'
        fixed = ''
        if os.path.exists(md):
            hdr = open(md).read().split('\n')
            fixed = next((l for l in hdr if l.startswith('Base design')), '')
        out += ['## %s: %s' % (design, param), '', fixed, '',
                '| value | result | failing rows (MC yield) | INL worst rows: band |', '|---|---|---|---|']
        tol = None
        for i, v in enumerate(values):
            fails, inl = [], []
            for r in body:
                ok, y = verdict(r[2 + i])
                if ok is False:
                    fails.append('%s%s' % (r[0], (' (%s)' % y) if y else ''))
                if r[0].startswith('INL') or r[0].startswith('DNL') or r[0].startswith('Settling') or 'glitch' in r[0]:
                    inl.append('%s: %s' % (r[0].split(' (')[0], worst_band(r[2 + i])))
            res = 'PASS' if not fails else '**FAIL**'
            if not fails:
                tol = v
            out.append('| %s | %s | %s | %s |' % (v, res, '; '.join(fails) or '-', '<br>'.join(inl)))
        out += ['', 'Largest value that passes: **%s**' % (tol if tol is not None else 'none of the values'), '']
    open(os.path.join(SW, 'SUMMARY.md'), 'w').write('\n'.join(out) + '\n')
    print('wrote', os.path.join(SW, 'SUMMARY.md'))


if __name__ == '__main__':
    main()
