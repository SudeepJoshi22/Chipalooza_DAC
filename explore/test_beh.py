#!/usr/bin/env python3
"""Checks that the behavioural candidates (explore/gen_beh.py) simulate what they claim to, through the real bench.

Each case builds a variant of designs/explore/archA|B|C.yaml in a temporary folder, generates its netlist, runs it with
bench/dacbench (ngspice) and compares the bench's metrics with values computed independently here in numpy:
  1. ideal A, B, C: no static error on out and out_unbuf
  2. systematic errors with known answers: A buffer offsets and coarse gradient, B leg-switch resistance (weights from
     model/arch.py ladder_weights, the repo's own nodal solver), C gradient and resistor-ratio gain error, output
     buffer finite gain (-1/a0)
  3. Monte Carlo: nominal runs ignore every sigma; the same seed gives the same chip; another seed another chip; the
     coarse resistors, the unary cells and the buffer offsets come out with the sigma that was asked for
  4. transient, noise and supply current run, with hand values for a buffer with a known GBW and noise resistor
Run inside the container (needs ngspice):  scripts/dk.sh . 'python3 explore/test_beh.py'
"""
import copy, math, os, shutil, sys, tempfile
import numpy as np
import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..'))
sys.path.insert(0, os.path.join(ROOT, 'bench'))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, 'model'))
from dacbench import deck as D, run as R, metrics as M
import gen_beh

SPEC = R.load_spec()
TMP = tempfile.mkdtemp(prefix='explore_test_')
K_B = 1.380649e-23
fails = []


def merge(a, b):
    out = copy.deepcopy(a)
    for k, v in (b or {}).items():
        out[k] = merge(out.get(k) or {}, v) if isinstance(v, dict) else v
    return out


def ideal(arch):
    """the example's structure with every error, random term and parasitic set to ideal"""
    if arch in ('A', 'B'):
        b = dict(coarse=dict(sigma=0, grad=0, r_on=0), fine=dict(sigma=0, r_on=0),
                 buf_in=dict(vos_a=0, vos_b=0, sigma_vos=0))
        if arch == 'B':
            b['fine']['sigma_ron'] = 0
        return b
    return dict(cells=dict(ratio_err=0, sigma_ratio=0, sigma_unit=0, grad=0, r_out_unit=0, headroom=0))


def make(arch, name, beh=None):
    base = yaml.safe_load(open(os.path.join(ROOT, 'designs/explore/arch%s.yaml' % arch)))
    cfg = dict(base, name=name, subckt=name, netlist='net/%s.spice' % name, results='results_%s' % name,
               pdk_lib=os.path.join(HERE, 'nopdk.lib'))
    cfg['beh'] = merge(merge(base['beh'], ideal(arch)), beh)
    path = os.path.join(TMP, name + '.yaml')
    yaml.safe_dump(cfg, open(path, 'w'), sort_keys=False)
    gen_beh.generate(path)
    return D.Design(path)


def expect(name, got, want, tol):
    ok = got is not None and abs(got - want) <= tol
    print('%s %-58s got %-13.6g want %-13.6g tol %g' % ('PASS' if ok else 'FAIL', name, got if got is not None
                                                         else float('nan'), want, tol))
    if not ok:
        fails.append(name)


def check(name, ok, detail=''):
    print('%s %-58s %s' % ('PASS' if ok else 'FAIL', name, detail))
    if not ok:
        fails.append(name)


# ---- independent numpy models of the deterministic circuits (same equations as the netlists, written separately)
VREF, N = 3.3, 4096
CODES = np.arange(N)


def string_taps(n, grad):
    r = 1 + grad * ((np.arange(n) + 0.5) / n - 0.5)
    return np.concatenate([[0], np.cumsum(r)]) / r.sum() * VREF


def model_A(nc=6, vos_a=0.0, vos_b=0.0, grad=0.0):
    nf = 12 - nc
    taps = string_taps(2 ** nc, grad)
    s, f = CODES >> nf, CODES & (2 ** nf - 1)
    even = s % 2 == 0
    clip = lambda v: np.clip(v, 0.0, VREF)          # a buffer output cannot pass its rails (vhr = vfr = 0)
    lo = clip(taps[s] + np.where(even, vos_a, vos_b))
    hi = clip(taps[s + 1] + np.where(even, vos_b, vos_a))
    return lo + (hi - lo) * f / 2 ** nf


def model_B(ron_frac, nc=6):
    import arch                                    # model/arch.py: the repo's own R-2R nodal solver (6 bits)
    w = arch.ladder_weights(np.random.default_rng(0), 0.0, ron_frac, 0.0)
    nf = 12 - nc
    taps = string_taps(2 ** nc, 0)
    s, f = CODES >> nf, CODES & (2 ** nf - 1)
    frac = ((f[:, None] >> np.arange(nf)) & 1) @ w
    return taps[s] + (taps[s + 1] - taps[s]) * frac


def model_C(nu=6, grad=0.0, ratio_err=0.0, headroom=0.0):
    nb = 12 - nu
    nU = 2 ** nu - 1
    wu = 2 ** nb * (1 + grad * ((np.arange(1, nU + 1) - 0.5) / nU - 0.5))
    unary = np.concatenate([[0], np.cumsum(wu)])
    units = unary[CODES >> nb] + (CODES & (2 ** nb - 1))
    v = units * VREF / N * (1 + ratio_err)          # = I*R with full current
    if headroom:                                    # I scales by (avdd - out)/headroom when out > avdd - headroom
        v = np.where(v > VREF - headroom, v * VREF / (headroom + v), v)
    return v


def static(d, prof, want_v=None, cond=None, tol=2e-3, keys=('offset_mV', 'gain_err_pct', 'inl_ep_pos', 'inl_ep_neg',
                                                               'dnl_max', 'dnl_min', 'inl_bf_max')):
    r = R.run_static(d, prof, cond or D.full_cond(), SPEC, plot=False)
    m = r['metrics']
    if want_v is not None:
        a = SPEC['profiles'][prof]['analysis']
        lin = (a['linear_margin_v'], VREF - a['linear_margin_v']) if a.get('linear_margin_v') else None
        want, _ = M.static(CODES, want_v, VREF, 12, inl_range=tuple(a['inl_range']), gain_range=tuple(a['gain_range']),
                           offset_code=a['offset_code'], linear_range_v=lin)
        for k in keys:
            t = {'offset_mV': 1e-3, 'gain_err_pct': 2e-4}.get(k, tol)      # 1 uV, 2 ppm FS, else LSB
            expect('%s %s %s' % (d.name, prof, k), m[k], want[k], t)
        check('%s %s monotonic' % (d.name, prof), m['monotonic'] is want['monotonic'], str(m['monotonic']))
    return r


def data_of(r, d):
    return R.read_wrdata(os.path.join(d.results, r['test'], r['tag'], 'data.txt'))


def main():
    print('temporary designs in', TMP)
    # 1. ideal candidates
    for arch in 'ABC':
        d = make(arch, 'ideal' + arch)
        for prof in ('static_buf', 'static_core'):
            static(d, prof, model_C() if arch == 'C' else model_A())

    # 2. systematic errors with known answers
    d = make('A', 'A_vos', dict(buf_in=dict(vos_a=0.5e-3, vos_b=-0.5e-3)))
    static(d, 'static_core', model_A(vos_a=0.5e-3, vos_b=-0.5e-3))    # top segment: A clips at avdd (+0.5 mV)
    r = static(d, 'static_buf', model_A(vos_a=0.5e-3, vos_b=-0.5e-3))
    m = r['metrics']
    # hand values: the error is a triangle between +0.5 mV (A) and -0.5 mV (B); the endpoint line starts at +0.5 mV
    # (code 128 is on A), so the most negative INL is -1 mV = -1.241 LSB; each fine step is 1 mV/64 = 0.019 LSB
    expect('A_vos hand: inl_ep_neg = -1 mV / LSB', m['inl_ep_neg'], -1e-3 / (VREF / N), 0.01)
    expect('A_vos hand: |dnl| = 1 mV / (64 LSB)', max(-m['dnl_min'], m['dnl_max']), 1e-3 / 64 / (VREF / N), 2e-3)

    d = make('A', 'A_grad', dict(coarse=dict(grad=0.005)))
    r = static(d, 'static_core', model_A(grad=0.005))
    m = r['metrics']
    expect('A_grad hand: |INL| ~ 4096 * grad / 8 = 2.56 LSB (endpoint over 128..4095)',
           max(abs(m['inl_ep_pos']), abs(m['inl_ep_neg'])), 2.56, 0.15)

    d = make('B', 'B_ron', dict(fine=dict(r_on=0.01 * 20e3)))
    static(d, 'static_core', model_B(0.01))

    d = make('C', 'C_grad', dict(cells=dict(grad=0.01)))
    static(d, 'static_core', model_C(grad=0.01))
    d = make('C', 'C_head', dict(cells=dict(headroom=0.5)))
    static(d, 'static_core', model_C(headroom=0.5))
    d = make('C', 'C_ratio', dict(cells=dict(ratio_err=0.005)))
    r = static(d, 'static_core', model_C(ratio_err=0.005))
    expect('C_ratio hand: gain error = +0.5 %', r['metrics']['gain_err_pct'], 0.5, 1e-3)

    a0 = 1e3
    d = make('A', 'A_a0', dict(buf_out=dict(a0=a0)))
    r = static(d, 'static_buf', model_A() * a0 / (1 + a0))
    expect('A_a0 hand: gain error = -100/(1+a0) %', r['metrics']['gain_err_pct'], -100 / (1 + a0), 2e-4)

    # 3. Monte Carlo
    dA = make('A', 'A_mc', dict(coarse=dict(sigma=0.01), fine=dict(sigma=0.01), buf_in=dict(sigma_vos=1e-3)))
    m0 = static(dA, 'static_core', cond=D.full_cond())['metrics']
    check('nominal run ignores every sigma (|INL| < 0.02 LSB)', max(abs(m0['inl_ep_pos']), abs(m0['inl_ep_neg'])) < 0.02,
          'INL %.4f / %.4f' % (m0['inl_ep_pos'], m0['inl_ep_neg']))
    m1 = static(dA, 'static_core', cond=D.full_cond(mc_seed=7))['metrics']
    m1b = static(dA, 'static_core', cond=D.full_cond(mc_seed=7))['metrics']
    m2 = static(dA, 'static_core', cond=D.full_cond(mc_seed=8))['metrics']
    check('same seed, same chip', m1['inl_ep_pos'] == m1b['inl_ep_pos'] and m1['dnl_min'] == m1b['dnl_min'],
          'INL+ %.4f / %.4f' % (m1['inl_ep_pos'], m1b['inl_ep_pos']))
    check('other seed, other chip', m1['inl_ep_pos'] != m2['inl_ep_pos'],
          'INL+ %.4f / %.4f' % (m1['inl_ep_pos'], m2['inl_ep_pos']))
    check('mismatch is visible in MC (|INL| > 0.1 LSB)', max(abs(m1['inl_ep_pos']), abs(m1['inl_ep_neg'])) > 0.1,
          'INL %.3f / %.3f' % (m1['inl_ep_pos'], m1['inl_ep_neg']))

    # coarse units: code 64*s sits exactly on coarse tap s (fine index 0 on even segments, 64 on odd ones)
    sig = 0.01
    d = make('A', 'A_sigc', dict(coarse=dict(sigma=sig)))
    e = []
    for seed in range(1, 6):
        r = static(d, 'static_core', cond=D.full_cond(mc_seed=seed))
        v = data_of(r, d)
        taps = v['v(out_unbuf)'][np.rint(v['v(code)']).astype(int) % 64 == 0]
        du = np.diff(taps)
        e += list(du / du.mean() - 1)
    expect('coarse unit sigma from 5 chips x 63 units (rel. tol 15 %)', float(np.std(e)), sig, 0.15 * sig)

    # unary cells: code 64*j minus code 64*(j-1) is unary cell j alone; sigma of a 64-unit cell = sigma_u / 8
    sig_u = 0.015
    d = make('C', 'C_sigu', dict(cells=dict(sigma_unit=sig_u)))
    e = []
    for seed in range(1, 6):
        r = static(d, 'static_core', cond=D.full_cond(mc_seed=seed))
        v = data_of(r, d)
        tops = v['v(out_unbuf)'][np.rint(v['v(code)']).astype(int) % 64 == 0]
        e += list(np.diff(tops) / (64 * VREF / N) - 1)
    expect('unary cell sigma = sigma_u/sqrt(64), 5 chips x 63 cells (15 %)', float(np.std(e)), sig_u / 8,
           0.15 * sig_u / 8)

    # buffer offsets: at code 2048 buffer A sits on tap 32 (1.65 V) and B on tap 33
    sig_v = 1e-3
    d = make('A', 'A_sigv', dict(buf_in=dict(sigma_vos=sig_v)))
    vos = []
    for seed in range(1, 31):
        r = R.run_static(d, 'static_core', D.full_cond(mc_seed=seed), SPEC, lo=2048, hi=2049, plot=False)
        v = data_of(r, d)
        vos += [v['v(probe_va)'][0] - VREF * 32 / 64, v['v(probe_vb)'][0] - VREF * 33 / 64]
    expect('buffer offset sigma, 30 chips x 2 buffers (rel. tol 30 %)', float(np.std(vos)), sig_v, 0.3 * sig_v)
    check('buffer offsets of one chip differ (A != B)', abs(vos[0] - vos[1]) > 1e-9, '%.3g / %.3g V' % (vos[0], vos[1]))

    # 4. dynamics, noise, supply current: one buffer with a known small-signal response and noise resistor
    gbw, rn, iq = 1e6, 10e3, 50e-6
    d = make('A', 'A_dyn', dict(buf_out=dict(gbw=gbw, rn=rn, iq=iq), buf_in=dict(iq=iq)))
    lsb = VREF / N
    for test, c0, c1 in (('settle_up', 128, 3967), ('settle_down', 3967, 128)):
        r = R.run_step(d, test, D.full_cond(), SPEC)
        # unity follower with GBW = first-order lag tau = 1/(2 pi gbw), the 30 pF load is driven by rout ~ 0
        tau = 1 / (2 * math.pi * gbw)
        want = tau * math.log(abs(model_A()[c1] - model_A()[c0]) / (0.5 * lsb)) * 1e6
        expect('A_dyn %s t_settle_us (slew not limiting)' % test, r['metrics']['t_settle_us'], want, 0.02 * want)
    r = R.run_step(d, 'glitch', D.full_cond(), SPEC)
    expect('A_dyn glitch with simultaneous bit edges (LSB)', r['metrics']['glitch_peak_LSB'], 0.0, 0.05)
    # internal skew: d11 switches 100 ns after the other bits, so 2047 -> 2048 passes through code 0 for 100 ns and the
    # output buffer's lag pulls the output down by V(2047) * (1 - exp(-100 ns / tau))
    dk = make('A', 'A_skew', dict(buf_out=dict(gbw=gbw), logic=dict(delay_per_bit=[0.0] * 11 + [100e-9])))
    r = R.run_step(dk, 'glitch', D.full_cond(), SPEC)
    want = model_A()[2047] * (1 - math.exp(-100e-9 * 2 * math.pi * gbw)) / lsb
    expect('A_skew glitch peak, d11 100 ns late (LSB)', r['metrics']['glitch_peak_LSB'], want, 0.03 * want)
    r = R.run_noise(d, D.full_cond(), SPEC)
    # code 2048: out = buffer A on coarse tap 32 (fine index 0). Noise = 4kT * (Thevenin resistance of tap 32, 32 units
    # up || 32 units down = 16 units, + the output buffer's rn), through the output buffer's lag (pole at gbw)
    T = 27 + 273.15
    rth = 16 * 20e3
    want = math.sqrt(4 * K_B * T * (rth + rn) * gbw * (math.atan(1e5 / gbw) - math.atan(10 / gbw))) * 1e6
    expect('A_dyn noise 10 Hz-100 kHz, uV rms (string + rn)', r['metrics']['noise_uVrms'], want, 0.01 * want)
    r = R.run_idd(d, D.full_cond(), SPEC)
    en = r['metrics']['enabled']['i_avdd_uA']
    string = VREF / (64 * 20e3) * 1e6                  # coarse string current
    fine = VREF / 64 / (64 * 20e3) * 1e6                # fine string current, sourced by the upper buffer
    expect('A_dyn idd enabled = 3 iq + coarse + fine string, uA', en, 3 * iq * 1e6 + string + fine, 1e-3)
    check('A_dyn idd disabled < 1 nA', r['metrics']['disabled']['i_avdd_uA'] < 1e-3,
          '%.3g uA' % r['metrics']['disabled']['i_avdd_uA'])

    print('\n%d failure(s)' % len(fails))
    shutil.rmtree(TMP, ignore_errors=True)
    sys.exit(1 if fails else 0)


if __name__ == '__main__':
    main()
