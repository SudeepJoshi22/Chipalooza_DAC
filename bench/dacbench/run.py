"""Run tests: write the deck into its own job folder, run ngspice, parse, compute metrics, save metrics.json + plot."""
import json, os, subprocess, time, shutil, threading, functools
import numpy as np
import yaml
from . import deck as D, metrics as M, twin

HERE = os.path.dirname(os.path.abspath(__file__))
SPEC_FILE = os.path.join(HERE, '..', 'spec_v3.yaml')
TIMEOUT = 7200            # seconds per ngspice run; bench.py --timeout changes it


def load_spec(path=None):
    return yaml.safe_load(open(path or SPEC_FILE))


def read_wrdata(path):
    """wrdata with wr_vecnames + wr_singlescale: one header line of names, first column is the scale."""
    with open(path) as f:
        names = f.readline().split()
    a = np.atleast_2d(np.loadtxt(path, skiprows=1))
    return {n: a[:, i] for i, n in enumerate(names)}


def _cond_tag(c):
    t = '%s_%gC_%gV' % (c['corner'], c['temp'], c['avdd'])
    if c['ref_sel']:
        t += '_vrefh%g' % (c['vrefh'] if c['vrefh'] is not None else c['avdd'])
    if c['load_r'] is not None and c['load_to'] == 'mid':
        t += '_loadmid'
    if c['mc_seed']:
        t += '_mc%03d' % c['mc_seed']
    return t


class Job:
    def __init__(self, design, test, cond, tag=None, threads=4, timeout=None):
        self.d, self.test, self.cond = design, test, cond
        self.tag = tag or _cond_tag(cond)
        self.dir = os.path.join(design.results, test, self.tag)
        self.threads, self.timeout = threads, timeout or TIMEOUT

    def prepare(self, lines, options=''):
        """options: simulator .option line(s) from spec['sim_options'], inserted after the .lib line"""
        if options:
            lines = lines[:2] + [options] + lines[2:]
        if os.path.isdir(self.dir):
            shutil.rmtree(self.dir)
        os.makedirs(self.dir)
        open(os.path.join(self.dir, '.spiceinit'), 'w').write(D.SPICEINIT % self.threads)
        open(os.path.join(self.dir, 'deck.spice'), 'w').write('\n'.join(lines) + '\n')

    def simulate(self):
        t = time.time()
        twin.add_guess(self.d, os.path.join(self.dir, 'deck.spice'))
        with open(os.path.join(self.dir, 'ngspice.log'), 'w') as log:
            p = subprocess.run(['ngspice', '-b', 'deck.spice'], cwd=self.dir, stdout=log, stderr=subprocess.STDOUT,
                               timeout=self.timeout)
        self.sim_s = time.time() - t
        out = os.path.join(self.dir, 'data.txt')
        if not os.path.exists(out) or os.path.getsize(out) == 0:
            tail = open(os.path.join(self.dir, 'ngspice.log')).read()[-1500:]
            raise RuntimeError('ngspice produced no data in %s (exit %d)\n%s' % (self.dir, p.returncode, tail))
        return read_wrdata(out)

    def save(self, metrics, extra=None):
        m = dict(design=self.d.name, test=self.test, tag=self.tag, cond=self.cond, sim_seconds=round(self.sim_s, 1),
                 **(extra or {}), metrics=metrics)
        json.dump(m, open(os.path.join(self.dir, 'metrics.json'), 'w'), indent=1, default=float)
        return m


def _node(d, prof):
    node = prof['node']
    if node == 'out_unbuf' and not d.has('out_unbuf'):
        node = 'out'
    if not d.has(node):
        raise ValueError('design has no %s pin' % node)
    return node


def _prof_cond(d, prof, cond):
    c = dict(cond)
    for k, v in (prof.get('cond') or {}).items():
        c[k] = v
    return c


def _supply_currents(data, d, i=None):
    """supply currents in uA, positive = drawn from the supply (SPICE reports source current the other way)"""
    out = {}
    for n in ('Vavdd', 'Vdvdd', 'Vvrefh'):
        k = 'i(%s)' % n.lower()
        key = next((x for x in data if x.lower() == k), None)
        if key is not None:
            a = -data[key] * 1e6
            out['i_%s_uA' % n[1:]] = float(a[i]) if i is not None else [float(a.min()), float(a.max())]
    return out


def run_static(d, profname, cond, spec, lo=0, hi=None, step=1, tag=None, threads=4, raw=False, plot=True, chunks=1):
    prof = spec['profiles'][profname]
    c = _prof_cond(d, prof, cond)
    node = _node(d, prof)
    hi = 2 ** d.nbits - 1 if hi is None else hi
    opts = spec.get('sim_options', {}).get('dc', '')
    j = Job(d, profname, c, tag, threads)
    j.prepare(D.static_deck(d, c, node, lo, hi, step, raw), opts)
    if chunks > 1:
        data = _static_chunks(d, profname, c, node, lo, hi, step, j, opts, chunks)
    else:
        data = j.simulate()
    code, v = data['v(code)'], data['v(%s)' % node]
    vref = d.vref(c)
    a = prof.get('analysis', {})

    def rng(key):
        r = a.get(key)
        return tuple(r) if r else None
    inl, gain, offc = rng('inl_range'), rng('gain_range'), a.get('offset_code')
    measured = set(np.rint(code).astype(int).tolist())
    need = set(inl or ()) | set(gain or ()) | ({offc} if offc is not None else set())
    full = set(range(2 ** d.nbits)) <= measured
    partial = not full or not need <= measured
    if not need <= measured:
        inl, gain, offc = None, None, None             # the spec's codes were not simulated: use the measured span
    lin = None
    if a.get('linear_margin_v') is not None and not partial:
        lin = (a['linear_margin_v'], vref - a['linear_margin_v'])
    m, arr = M.static(code, v, vref, d.nbits, inl_range=inl, gain_range=gain, offset_code=offc, linear_range_v=lin)
    m['partial_sweep'] = partial                       # True: exploratory run, excluded from the spec report
    m.update(_supply_currents(data, d))
    if raw or a.get('save_arrays', True):
        np.savez_compressed(os.path.join(j.dir, 'arrays.npz'), **arr)
    if plot:
        _plot_static(j, m, arr, node)
    return j.save(m, dict(node=node, sweep=[lo, hi, step]))


def _static_chunks(d, profname, c, node, lo, hi, step, j, opts, chunks):
    """Split the code sweep into `chunks` ngspice runs in parallel (one thread each), merge them into j.dir/data.txt.
    Each DC point is solved on its own, so the merged curve equals one long sweep (to the solver tolerance).
    The chunk folders are <results>/<profile>_chunks/<tag>_NN/; j.dir/deck.spice is the equivalent single deck."""
    from concurrent.futures import ThreadPoolExecutor
    codes = np.arange(lo, hi + 1, step)
    parts = [p for p in np.array_split(codes, chunks) if len(p)]

    def run(k):
        jk = Job(d, profname + '_chunks', c, '%s_%02d' % (j.tag, k), threads=1, timeout=j.timeout)
        jk.prepare(D.static_deck(d, c, node, int(parts[k][0]), int(parts[k][-1]), step, False), opts)
        return jk.simulate()
    t = time.time()
    with ThreadPoolExecutor(len(parts)) as ex:
        res = list(ex.map(run, range(len(parts))))
    j.sim_s = time.time() - t
    names = list(res[0])
    data = {n: np.concatenate([r[n] for r in res]) for n in names}
    np.savetxt(os.path.join(j.dir, 'data.txt'), np.column_stack([data[n] for n in names]), header=' '.join(names),
               comments='', fmt='%.12e')
    return data


_PLOT_LOCK = threading.Lock()     # pyplot keeps global state: jobs run in threads (-j), so one plot at a time


def _one_plot_at_a_time(f):
    @functools.wraps(f)
    def g(*a, **k):
        with _PLOT_LOCK:
            return f(*a, **k)
    return g


@_one_plot_at_a_time
def _plot_static(j, m, arr, node):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(3, 1, figsize=(9, 9), sharex=True)
    ax[0].plot(arr['code'], arr['v'], lw=.8); ax[0].set_ylabel('v(%s) [V]' % node)
    ax[0].set_title('%s %s %s | offset %.2f mV, gain %.3f %%' % (j.d.name, j.test, j.tag, m['offset_mV'],
                                                                  m['gain_err_pct']))
    ax[1].plot(arr['inl_code'], arr['inl_ep'], lw=.8, label='endpoint %d..%d' % tuple(m['inl_range']))
    ax[1].plot(arr['inl_code'], arr['inl_bf'], lw=.8, label='best fit'); ax[1].legend(); ax[1].set_ylabel('INL [LSB]')
    if m.get('dnl_max') is not None:
        ax[2].plot(arr['dnl_code'], arr['dnl'], lw=.5)
    ax[2].set_ylabel('DNL [LSB]'); ax[2].set_xlabel('code')
    for x in ax:
        x.grid(alpha=.3)
    plt.tight_layout(); plt.savefig(os.path.join(j.dir, 'plot.png'), dpi=100); plt.close()


def run_step(d, testname, cond, spec, tag=None, threads=4, raw=False, **over):
    """settling (code step) and glitch tests; parameters from spec['tests'][testname], overridable."""
    t = dict(spec['tests'][testname]); t.update({k: v for k, v in over.items() if v is not None})
    prof = spec['profiles'][t['profile']]
    c = _prof_cond(d, prof, cond)
    node = _node(d, prof)
    j = Job(d, testname, c, tag, threads)
    j.prepare(D.step_deck(d, c, node, t['from'], t['to'], t['t0'], t['tstop'], t['tmax'], t.get('skew', 0),
                          t.get('trise', 1e-9), raw), spec.get('sim_options', {}).get('tran', ''))
    data = j.simulate()
    tt, v = data['time'], data['v(%s)' % node]
    lsb = d.vref(c) / 2 ** d.nbits
    v_before = float(np.interp(t['t0'] * 0.999, tt, v))
    m = M.settling(tt, v, t['t0'], t['tol_lsb'] * lsb)
    m['t_settle_us'] = m['t_settle'] * 1e6
    m.update(M.glitch(tt, v, t['t0'], v_before, m['v_final'], lsb))
    m['v_initial'] = v_before
    m['step_LSB'] = (m['v_final'] - v_before) / lsb
    _plot_tran(j, tt, v, t['t0'], m['v_final'], lsb, t['tol_lsb'])
    return j.save(m, dict(node=node, params=t))


def run_wake(d, cond, spec, tag=None, threads=4, raw=False, **over):
    t = dict(spec['tests']['wake']); t.update({k: v for k, v in over.items() if v is not None})
    prof = spec['profiles'][t['profile']]
    c = _prof_cond(d, prof, cond)
    node = _node(d, prof)
    j = Job(d, 'wake', c, tag, threads)
    j.prepare(D.wake_deck(d, c, node, t['code'], t['t0'], t['tstop'], t['tmax'], raw=raw),
              spec.get('sim_options', {}).get('tran', ''))
    data = j.simulate()
    tt, v = data['time'], data['v(%s)' % node]
    lsb = d.vref(c) / 2 ** d.nbits
    m = M.settling(tt, v, t['t0'], t['tol_lsb'] * lsb)
    m['t_settle_us'] = m['t_settle'] * 1e6
    _plot_tran(j, tt, v, t['t0'], m['v_final'], lsb, t['tol_lsb'])
    return j.save(m, dict(node=node, params=t))


@_one_plot_at_a_time
def _plot_tran(j, t, v, t0, vf, lsb, tol):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(2, 1, figsize=(9, 6))
    ax[0].plot(t * 1e6, v, lw=.8); ax[0].set_ylabel('V'); ax[0].set_title('%s %s %s' % (j.d.name, j.test, j.tag))
    ax[1].plot((t - t0) * 1e6, (v - vf) / lsb, lw=.8); ax[1].set_ylim(-5, 5)
    ax[1].axhline(tol, ls='--', c='gray'); ax[1].axhline(-tol, ls='--', c='gray')
    ax[1].set_ylabel('(v - final) [LSB]'); ax[1].set_xlabel('time after input change [us]')
    for x in ax:
        x.grid(alpha=.3)
    plt.tight_layout(); plt.savefig(os.path.join(j.dir, 'plot.png'), dpi=100); plt.close()


def run_noise(d, cond, spec, tag=None, threads=4, **over):
    t = dict(spec['tests']['noise']); t.update({k: v for k, v in over.items() if v is not None})
    prof = spec['profiles'][t['profile']]
    c = _prof_cond(d, prof, cond)
    node = _node(d, prof)
    j = Job(d, 'noise', c, tag, threads)
    j.prepare(D.noise_deck(d, c, node, t['code'], t['f_lo'], t['f_hi'], t.get('ppd', 50)),
              spec.get('sim_options', {}).get('dc', ''))
    data = j.simulate()
    f = data['frequency']; s = data['onoise_spectrum']
    m = dict(noise_uVrms=M.integrate_psd(f, s, t['f_lo'], t['f_hi']) * 1e6,
             density_1kHz_nV=float(np.interp(1e3, f, s) * 1e9) if f[0] <= 1e3 <= f[-1] else None)
    try:
        m['noise_uVrms_ngspice'] = float(open(os.path.join(j.dir, 'total.txt')).read().split()[1]) * 1e6
    except Exception:
        m['noise_uVrms_ngspice'] = None
    m['noise_LSB_rms'] = m['noise_uVrms'] * 1e-6 / (d.vref(c) / 2 ** d.nbits)
    return j.save(m, dict(node=node, params=t))


def run_idd(d, cond, spec, tag=None, threads=4):
    t = spec['tests']['idd']
    c = dict(cond)
    j = Job(d, 'idd', c, tag, threads)
    j.prepare(D.idd_deck(d, c, t['code']), spec.get('sim_options', {}).get('dc', ''))
    data = j.simulate()
    m = {}
    if d.has('ena'):
        m['disabled'] = _supply_currents(data, d, 0)
        m['enabled'] = _supply_currents(data, d, -1)
    else:
        m['enabled'] = _supply_currents(data, d, 0)
    return j.save(m, dict(params=t))
