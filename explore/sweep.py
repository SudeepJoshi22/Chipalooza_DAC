#!/usr/bin/env python3
"""Sweep one parameter of a behavioural candidate and tabulate the spec rows against it: the way to find which block
parameter moves which spec row, and how far (the error budget).

    python3 explore/sweep.py designs/explore/archA.yaml --param coarse.sigma --values 0.001 0.002 0.005 0.01 --mc 100
    python3 explore/sweep.py designs/explore/archA.yaml --param buf_in.sigma_vos --values 0.25e-3 0.5e-3 1e-3 --mc 200
    python3 explore/sweep.py designs/explore/archB.yaml --param split --values "[5, 7]" "[6, 6]" "[7, 5]" --mc 100
    python3 explore/sweep.py designs/explore/archA.yaml --param buf_out.gbw --values 1e5 3e5 1e6 \\
                             --tests settle_up,settle_down,glitch --mc 0 --set buf_out.sr=2e6

--param is a key of the YAML's beh: section (dotted for nested ones); each --values item is read as YAML, so lists
work. --set KEY=VALUE fixes other parameters for the whole sweep (repeatable). Every variant is a full design under
designs/explore/sweeps/ (YAML, netlist, results, report), so any one can be rerun or inspected with bench.py. The
table goes to designs/explore/sweeps/<base>__<param>.md and .csv.
Run inside the container: scripts/dk.sh . 'python3 explore/sweep.py ...'
"""
import argparse, copy, csv, os, re, sys
import yaml
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C


def set_key(d, dotted, value):
    keys = dotted.split('.')
    for k in keys[:-1]:
        d = d.setdefault(k, {})
    d[keys[-1]] = value


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('design')
    ap.add_argument('--param', required=True)
    ap.add_argument('--values', nargs='+', required=True)
    ap.add_argument('--set', action='append', default=[], metavar='KEY=VALUE')
    ap.add_argument('--tests', default='static_buf,static_core')
    ap.add_argument('--mc', type=int, default=50, help='Monte Carlo chips of the static tests (0: typical only)')
    ap.add_argument('--seed0', type=int, default=1)
    ap.add_argument('-j', type=int, default=4)
    ap.add_argument('--no-sim', action='store_true', help='only rebuild the table from existing results')
    a = ap.parse_args()
    tests = [t for t in a.tests.split(',') if t]
    for t in tests:
        if t not in C.TEST_CMD:
            sys.exit('unknown test %s (known: %s)' % (t, ', '.join(C.TEST_CMD)))

    base_path = os.path.abspath(a.design)
    base = yaml.safe_load(open(base_path))
    fixed = {}
    for s in a.set:
        k, _, v = s.partition('=')
        fixed[k] = yaml.safe_load(v)
    outdir = os.path.join(os.path.dirname(base_path), 'sweeps')
    os.makedirs(outdir, exist_ok=True)
    tag = re.sub(r'[^A-Za-z0-9_]', '_', a.param)
    stem = '%s__%s' % (base['name'], tag)

    variants = []
    for i, raw in enumerate(a.values):
        v = yaml.safe_load(raw)
        cfg = copy.deepcopy(base)
        name = '%s_%s_v%d' % (base['name'], tag, i)
        cfg.update(name=name, subckt=name, netlist='net/%s.spice' % name, results='results_%s' % name)
        for k, fv in fixed.items():
            set_key(cfg['beh'], k, fv)
        set_key(cfg['beh'], a.param, v)
        path = os.path.join(outdir, name + '.yaml')
        with open(path, 'w') as f:
            f.write('# variant %d of %s: beh.%s = %s%s (written by explore/sweep.py)\n'
                    % (i, os.path.relpath(base_path, C.ROOT), a.param, raw,
                       ''.join(', beh.%s = %s' % kv for kv in fixed.items())))
            yaml.safe_dump(cfg, f, sort_keys=False)
        variants.append((raw, path))
        if not a.no_sim:
            print('\n==== %s = %s' % (a.param, raw), flush=True)
            if not C.simulate(path, tests, a.mc, a.j, a.seed0):
                print('WARNING: some runs of %s failed; see the lines above' % name)

    rows = [C.report_rows(p) for _, p in variants]
    keep = [k for k in dict.fromkeys(k for r in rows for k in r)
            if any(r.get(k) and r[k]['row']['test'] in tests for r in rows)]
    lines = ['# %s: sweep of beh.%s' % (base['name'], a.param), '',
             'Base design %s%s. Tests: %s; Monte Carlo chips per variant: %d. Each cell: typical value / MC '
             'mean-3s .. mean+3s (chips), yield, verdict.' % (os.path.relpath(base_path, C.ROOT),
                                                             ''.join('; %s = %s' % kv for kv in fixed.items()),
                                                             ', '.join(tests), a.mc), '',
             '| spec row | limit | ' + ' | '.join('%s = %s' % (a.param, raw) for raw, _ in variants) + ' |',
             '|---|---|' + '---|' * len(variants)]
    table = []
    for k in keep:
        row = next(r[k]['row'] for r in rows if k in r)
        lim = C.limit(row)
        cells = [C.cell(r.get(k)) for r in rows]
        lines.append('| %s | %s | %s |' % (k, lim.strip(), ' | '.join(cells)))
        table.append([k, lim.strip()] + cells)
    out = os.path.join(outdir, stem)
    open(out + '.md', 'w').write('\n'.join(lines) + '\n')
    with open(out + '.csv', 'w', newline='') as f:
        csv.writer(f).writerows([['row', 'limit'] + [raw for raw, _ in variants]] + table)
    print('\n'.join(lines))
    print('\nwrote %s.md and %s.csv' % (out, out))


if __name__ == '__main__':
    main()
