#!/usr/bin/env python3
"""DAC test bench for any DAC schematic. Run inside IIC-OSIC-TOOLS (scripts/bench.sh wraps it):

  bench.py netlist  DESIGN.yaml                       xschem schematic -> netlist (if 'schematic' is set)
  bench.py static   DESIGN.yaml [--profile static_buf|static_core] [--lo --hi --step] [--chunks N]
  bench.py settle   DESIGN.yaml [--dir up|down|both]
  bench.py glitch   DESIGN.yaml [--skew 100e-12]
  bench.py wake     DESIGN.yaml [--code 2048]
  bench.py noise    DESIGN.yaml [--code 2048]
  bench.py idd      DESIGN.yaml
  bench.py typical  DESIGN.yaml                       every test once at the typical condition
  bench.py pvt      DESIGN.yaml --tests static_buf,settle_up --corners tt ss ff --temps -40 27 110 --avdd 3.0 3.3 3.6
  bench.py mc       DESIGN.yaml -n 200 [--tests static_buf,static_core] [--seed0 1]
  bench.py report   DESIGN.yaml                       spec check of everything simulated so far -> results/report.md
Condition options (all commands): --corner --temp --avdd --dvdd --vrefh --ref_sel --ibias --load spec|none|mid
                                  --mc SEED   -j JOBS (parallel ngspice runs)   --raw (keep full raw file)
"""
import argparse, itertools, os, subprocess, sys, traceback
from concurrent.futures import ThreadPoolExecutor, as_completed
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dacbench import deck as D, run as R, report as REP

STATIC = ('static_buf', 'static_core')
STEP = ('settle_up', 'settle_down', 'glitch')


def cond_from(a):
    kw = {}
    for k in ('corner', 'temp', 'avdd', 'dvdd', 'vrefh', 'ref_sel', 'ibias'):
        v = getattr(a, k, None)
        if v is not None:
            kw[k] = v
    if a.mc:
        kw['mc_seed'] = a.mc
    return D.full_cond(**kw)


def apply_load(c, prof_cond, load):
    """--load none|mid overrides the profile's load ('spec' keeps it)"""
    pc = dict(prof_cond or {})
    if load == 'none':
        pc.update(load_r=None, load_c=0)
    elif load == 'mid':
        pc.update(load_to='mid')
    return pc


def one(d, spec, test, c, a, tag=None, threads=4):
    spec = dict(spec, profiles={k: dict(v, cond=apply_load(c, v.get('cond'), a.load)) for k, v in spec['profiles'].items()})
    if test in STATIC:
        return R.run_static(d, test, c, spec, a.lo, a.hi, a.step, tag, threads, a.raw, chunks=getattr(a, 'chunks', 1))
    if test in STEP:
        return R.run_step(d, test, c, spec, tag, threads, a.raw, skew=getattr(a, 'skew', None))
    if test == 'wake':
        return R.run_wake(d, c, spec, tag, threads, a.raw, code=getattr(a, 'code', None))
    if test == 'noise':
        return R.run_noise(d, c, spec, tag, threads, code=getattr(a, 'code', None))
    if test == 'idd':
        return R.run_idd(d, c, spec, tag, threads)
    raise ValueError('unknown test %s' % test)


def summary(res):
    m = res['metrics']
    keys = ['monotonic', 'dnl_min', 'dnl_max', 'inl_ep_neg', 'inl_ep_pos', 'offset_mV', 'gain_err_pct',
            'inl_linrange_max', 't_settle_us', 'settled_in_window', 'glitch_peak_LSB', 'noise_uVrms',
            'noise_uVrms_ngspice', 'enabled', 'disabled']
    s = ', '.join('%s=%s' % (k, ('%.4g' % m[k]) if isinstance(m[k], float) else m[k]) for k in keys if k in m)
    return '%-12s %-26s %6.1fs  %s' % (res['test'], res['tag'], res['sim_seconds'], s)


def batch(d, spec, jobs, a):
    """jobs: list of (test, cond). Parallel with a.j workers, one ngspice thread each when parallel."""
    threads = 1 if a.j > 1 else 4
    fails = 0
    with ThreadPoolExecutor(max_workers=a.j) as ex:
        fut = {ex.submit(one, d, spec, t, c, a, None, threads): (t, c) for t, c in jobs}
        for f in as_completed(fut):
            try:
                print(summary(f.result()), flush=True)
            except Exception as e:
                fails += 1
                t, c = fut[f]
                print('FAILED %s %s: %s' % (t, R._cond_tag(c), e), flush=True)
                if a.verbose:
                    traceback.print_exc()
    return fails


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('cmd', choices=['netlist', 'static', 'settle', 'glitch', 'wake', 'noise', 'idd', 'typical', 'pvt',
                                    'mc', 'report'])
    ap.add_argument('design')
    ap.add_argument('--spec', default=None, help='spec yaml (default bench/spec_v3.yaml)')
    ap.add_argument('--profile', default='static_buf', choices=STATIC)
    ap.add_argument('--lo', type=int, default=0); ap.add_argument('--hi', type=int, default=None)
    ap.add_argument('--step', type=int, default=1)
    ap.add_argument('--timeout', type=float, default=7200, help='seconds allowed per ngspice run (default 2 h)')
    ap.add_argument('--chunks', type=int, default=1, help='static: split the sweep into N parallel ngspice runs')
    ap.add_argument('--dir', default='both', choices=['up', 'down', 'both'])
    ap.add_argument('--skew', type=float, default=None); ap.add_argument('--code', type=int, default=None)
    for k in ('temp', 'avdd', 'dvdd', 'vrefh', 'ibias'):
        ap.add_argument('--' + k, type=float, default=None)
    ap.add_argument('--corner', default=None); ap.add_argument('--ref_sel', type=int, default=None)
    ap.add_argument('--load', default='spec', choices=['spec', 'none', 'mid'])
    ap.add_argument('--mc', type=int, default=0)
    ap.add_argument('--tests', default='static_buf,static_core')
    ap.add_argument('--corners', nargs='+', default=['tt']); ap.add_argument('--temps', nargs='+', type=float, default=[27])
    ap.add_argument('--avdds', '--avdd_list', dest='avdds', nargs='+', type=float, default=None)
    ap.add_argument('-n', type=int, default=20); ap.add_argument('--seed0', type=int, default=1)
    ap.add_argument('-j', type=int, default=4)
    ap.add_argument('--raw', action='store_true'); ap.add_argument('-v', '--verbose', action='store_true')
    a = ap.parse_args()

    R.TIMEOUT = a.timeout
    d = D.Design(a.design)
    spec = R.load_spec(a.spec)
    c = cond_from(a)

    if a.cmd == 'netlist':
        if not d.schematic:
            sys.exit('no schematic: in %s' % a.design)
        os.makedirs(os.path.dirname(d.netlist), exist_ok=True)
        cmd = ['xschem', '--no_x', '--rcfile', os.path.expandvars('$PDK_ROOT/sky130A/libs.tech/xschem/xschemrc'),
               '--tcl', 'set top_is_subckt 1', '-n', '-s', '-q', '-o', os.path.dirname(d.netlist),
               '-N', os.path.basename(d.netlist), d.schematic]
        p = subprocess.run(cmd, env=dict(os.environ, PDK='sky130A'), capture_output=True, text=True,
                           cwd=os.path.dirname(d.schematic))
        ok = os.path.exists(d.netlist) and 'IS MISSING' not in open(d.netlist).read()
        print(p.stdout[-2000:], p.stderr[-2000:])
        print('netlist %s: %s' % (d.netlist, 'OK' if ok else 'PROBLEM (missing file or IS MISSING symbols)'))
        sys.exit(0 if ok else 1)
    if d.ports is None:
        sys.exit('%s: netlist %s does not exist; run: bench.py netlist %s' % (d.name, d.netlist, a.design))
    if a.cmd == 'report':
        print(REP.build(d, spec)); return

    if a.cmd == 'static':
        jobs = [(a.profile, c)]
    elif a.cmd == 'settle':
        jobs = [(t, c) for t in (['settle_up', 'settle_down'] if a.dir == 'both' else ['settle_' + a.dir])]
    elif a.cmd in ('glitch', 'wake', 'noise', 'idd'):
        jobs = [(a.cmd, c)]
    elif a.cmd == 'typical':
        tests = list(STATIC) + list(STEP) + ['noise', 'idd'] + (['wake'] if d.has('ena') else [])
        jobs = [(t, c) for t in tests]
    elif a.cmd == 'pvt':
        avdds = a.avdds or [c['avdd']]
        jobs = [(t, dict(c, corner=k, temp=T, avdd=v)) for t, k, T, v in
                itertools.product(a.tests.split(','), a.corners, a.temps, avdds)]
    elif a.cmd == 'mc':
        jobs = [(t, dict(c, mc_seed=s)) for t in a.tests.split(',') for s in range(a.seed0, a.seed0 + a.n)]
    print('%s: %d job(s), %d in parallel -> %s' % (d.name, len(jobs), a.j, d.results), flush=True)
    fails = batch(d, spec, jobs, a)
    REP.build(d, spec)
    print('report: %s' % os.path.join(d.results, 'report.md'))
    sys.exit(1 if fails else 0)


if __name__ == '__main__':
    main()
