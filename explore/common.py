"""Helpers shared by explore/compare.py and explore/sweep.py: run the bench on a behavioural design, read its report."""
import json, os, subprocess, sys
import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..'))
BENCH = os.path.join(ROOT, 'bench', 'bench.py')
sys.path.insert(0, HERE)
import gen_beh

# bench.py command for each test name of spec_v3.yaml
TEST_CMD = {'static_buf': ['static', '--profile', 'static_buf'], 'static_core': ['static', '--profile', 'static_core'],
            'settle_up': ['settle', '--dir', 'up'], 'settle_down': ['settle', '--dir', 'down'],
            'glitch': ['glitch'], 'wake': ['wake'], 'noise': ['noise'], 'idd': ['idd']}
STATIC = ('static_buf', 'static_core')


def bench(args, log=None):
    """run bench/bench.py with args; True if it exited 0"""
    cmd = [sys.executable, BENCH] + [str(a) for a in args]
    print('$ bench.py ' + ' '.join(str(a) for a in args), flush=True)
    p = subprocess.run(cmd, cwd=ROOT, stdout=log, stderr=subprocess.STDOUT if log else None)
    return p.returncode == 0


def simulate(yaml_path, tests, mc=0, jobs=4, seed0=1, log=None):
    """generate the netlist, then run each test once at typical and, if mc > 0, the static tests as Monte Carlo"""
    gen_beh.generate(yaml_path)
    ok = True
    for t in tests:
        ok &= bench(TEST_CMD[t] + [yaml_path, '-j', jobs], log)
    mc_tests = [t for t in tests if t in STATIC]
    if mc and mc_tests:
        ok &= bench(['mc', yaml_path, '-n', mc, '--seed0', seed0, '--tests', ','.join(mc_tests), '-j', jobs], log)
    bench(['report', yaml_path], open(os.devnull, 'w'))
    return ok


def report_rows(yaml_path):
    """the spec rows of the design's results/report.json, keyed by row name"""
    cfg = yaml.safe_load(open(yaml_path))
    res = cfg.get('results', 'results')
    if not os.path.isabs(res):
        res = os.path.join(os.path.dirname(os.path.abspath(yaml_path)), res)
    p = os.path.join(res, 'report.json')
    if not os.path.exists(p):
        return {}
    return {r['row']['name']: r for r in json.load(open(p))}


def counts(yaml_path):
    """element counts of the generated netlist: a rough measure of what each candidate needs"""
    cfg = yaml.safe_load(open(yaml_path))
    net = cfg['netlist']
    if not os.path.isabs(net):
        net = os.path.join(os.path.dirname(os.path.abspath(yaml_path)), net)
    lines = open(net).read().split('.ends buf_beh', 1)[1].splitlines()
    n = dict(resistors=0, switches=0, buffers=0, current_cells=0)
    for l in lines:
        w = l.split()
        if not w:
            continue
        if w[0][0] in 'Rr' and not l.rstrip().endswith('noisy=0') and not w[0].lower().startswith('rib'):
            n['resistors'] += 1
        elif w[0][0] in 'Bb' and '*(1e-15+' in l:
            n['switches'] += 1
        elif w[0][0] in 'Xx' and 'buf_beh' in w:
            n['buffers'] += 1
        elif w[0][0] in 'Bb' and ' avdd pcore I =' in l:
            n['current_cells'] += 1
    return n


def fmt(v):
    if v is None or v == '':
        return '-'
    if isinstance(v, float):
        return '%.4g' % v
    return str(v)


def limit(row):
    if 'equals' in row:
        return '= %s' % row['equals']
    lo, hi = row.get('min'), row.get('max')
    s = ('%s .. %s' % (lo, hi)) if lo is not None and hi is not None else ('>= %s' % lo if lo is not None
                                                                          else '<= %s' % hi)
    return (s + ' ' + row.get('unit', '')).strip()


def cell(r):
    """one report row as 'typical / MC mean-3s .. mean+3s (n), yield, verdict' text"""
    if not r:
        return '-'
    verdict = lambda p: '' if p is None else (' PASS' if p else ' FAIL')
    s = fmt(r.get('typ')) + verdict(r.get('pvt_pass'))
    if r.get('mc') and r['mc'] != '-':
        s += ' / MC %s, %s%s' % (r['mc'], r.get('mc_yield', ''), verdict(r.get('mc_pass')))
    elif r.get('mc_yield') and r['mc_yield'] != '-':
        s += ' / MC yield %s%s' % (r['mc_yield'], verdict(r.get('mc_pass')))
    return s
