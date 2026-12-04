"""Checks of bench/dacbench/metrics.py against hand-derived answers.
Run:  python3 bench/tests/test_metrics.py      (or pytest)        no simulator needed."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from dacbench import metrics as M

N, VREF = 12, 3.3
LSB = VREF / 2 ** N
C = np.arange(2 ** N)


def close(a, b, tol=1e-9, what=''):
    assert abs(a - b) <= tol, '%s: got %r expected %r (tol %g)' % (what, a, b, tol)


def test_ideal():
    m, _ = M.static(C, C * LSB, VREF, N)
    for k in ('offset_mV', 'gain_err_pct', 'inl_ep_max', 'inl_bf_max', 'inl_abs_max', 'dnl_max', 'dnl_min'):
        close(m[k], 0, 1e-9, k)
    assert m['monotonic'] is True and m['dnl_complete']
    close(m['lsb_ideal_mV'], 0.8056640625, 1e-12, 'lsb')


def test_offset_and_gain():
    # V = 3 mV + c * LSB * (1 + 0.5 %): straight line, so endpoint/best-fit INL and DNL are 0
    off, g = 3e-3, 0.005
    v = off + C * LSB * (1 + g)
    m, _ = M.static(C, v, VREF, N, inl_range=(128, 3967), offset_code=128)
    close(m['gain_err_pct'], 0.5, 1e-9, 'gain')
    close(m['offset_mV'], (off + 128 * LSB * g) * 1e3, 1e-9, 'offset at 128')   # 3 mV + 0.516 mV
    close(m['inl_ep_max'], 0, 1e-8, 'inl'); close(m['dnl_max'], 0, 1e-8, 'dnl')
    close(m['inl_abs_max'], (off + 4095 * LSB * g) / LSB, 1e-6, 'absolute INL includes offset+gain')


def test_bow():
    # half-sine bow of amplitude 2.5 LSB, zero at both endpoints of the INL range -> endpoint INL peak = 2.5 LSB
    lo, hi, a = 128, 3967, 2.5
    bow = np.where((C >= lo) & (C <= hi), a * LSB * np.sin(np.pi * (C - lo) / (hi - lo)), 0)
    m, _ = M.static(C, C * LSB + bow, VREF, N, inl_range=(lo, hi))
    close(m['inl_ep_pos'], a, 1e-4, 'bow peak')        # the peak falls between codes -> tiny sampling error
    close(m['inl_ep_neg'], 0, 1e-9, 'bow min')
    assert abs(m['inl_ep_argmax'] - (lo + hi) / 2) <= 1
    assert m['inl_bf_max'] < a                         # best fit splits the bow -> smaller than endpoint


def test_single_dnl_step():
    # one step at the major carry 2047->2048 is (1+d) LSB. Endpoint LSB = LSB*(1+d/4095) (hand algebra), so
    # DNL(2047) = (1+d)/(1+d/4095) - 1 and every other DNL = 1/(1+d/4095) - 1
    for d in (0.7, -0.6):
        v = C * LSB + d * LSB * (C >= 2048)
        m, A = M.static(C, v, VREF, N)
        k = 1 + d / 4095
        close(A['dnl'][2047], (1 + d) / k - 1, 1e-9, 'dnl at carry')
        close(A['dnl'][100], 1 / k - 1, 1e-9, 'dnl elsewhere')
        close(m['dnl_major_carry']['bit11'], (1 + d) / k - 1, 1e-9, 'carry table')
        assert m['dnl_argmax'] == 2047 and m['monotonic'] is True


def test_inl_dnl_consistent():
    rng = np.random.default_rng(1)
    v = C * LSB + rng.normal(0, 0.3 * LSB, len(C))
    m, A = M.static(C, v, VREF, N)
    assert np.allclose(np.diff(A['inl_ep']), A['dnl'], atol=1e-9)


def test_nonmonotonic():
    v = C * LSB - 1.5 * LSB * (C >= 1024)               # step at 1023->1024 is -0.5 LSB
    m, _ = M.static(C, v, VREF, N)
    assert m['monotonic'] is False and m['n_nonmonotonic_steps'] == 1 and m['dnl_min'] < -1


def test_coarse_sweep_has_no_dnl():
    c = C[::16]
    m, _ = M.static(c, c * LSB, VREF, N)
    assert m['monotonic'] is None and m['dnl_max'] is None and not m['dnl_complete']
    close(m['inl_ep_max'], 0, 1e-9, 'inl still valid')


def test_partial_sweep_not_called_monotonic():
    c = np.concatenate([np.arange(0, 100), np.arange(200, 300)])    # a gap -> monotonicity not proven
    m, _ = M.static(c, c * LSB, VREF, N)
    assert m['monotonic'] is None


def test_linear_range():
    m, _ = M.static(C, C * LSB, VREF, N, linear_range_v=(0.1, VREF - 0.1))
    assert m['linrange_codes'] == [125, 3971]           # ceil(0.1/LSB)=125 (124.12), floor(3.2/LSB)=3971 (3971.88)


def test_settling_exponential():
    # first-order step: v = v1 + (v0 - v1) exp(-(t-t0)/tau)  ->  t_settle = tau * ln(|v0-v1| / tol)
    tau, t0, v0, v1, tol = 2e-6, 1e-6, 0.1, 3.2, 0.5 * LSB
    t = np.linspace(0, 60e-6, 600001)
    v = np.where(t < t0, v0, v1 + (v0 - v1) * np.exp(-(t - t0) / tau))
    r = M.settling(t, v, t0, tol)
    close(r['t_settle'], tau * np.log((v1 - v0) / tol), 2e-10, 'settling')
    assert r['settled_in_window']
    r2 = M.settling(t[t < 12e-6], v[t < 12e-6], t0, tol)   # window too short -> flagged
    assert not r2['settled_in_window']


def test_glitch_triangle():
    # 1-LSB step with a triangular spike of 4 LSB lasting 10 ns: peak 4 LSB, area = 0.5 * 4 LSB * 10 ns
    t = np.linspace(0, 100e-9, 100001)
    v = np.where(t < 20e-9, 0, LSB)
    spike = np.clip(1 - np.abs(t - 25e-9) / 5e-9, 0, None) * 4 * LSB
    r = M.glitch(t, v + spike, 20e-9, 0, LSB, LSB)
    # at the apex (t = 25 ns) v = LSB + 4 LSB and the envelope top is LSB -> excursion 4 LSB
    close(r['glitch_peak_LSB'], 4.0, 1e-3, 'peak')
    close(r['glitch_area_Vs'], 0.5 * 4 * LSB * 10e-9, 1e-15, 'area')


def test_noise_white_and_flicker():
    f = np.logspace(0, 7, 141)                          # 20 points/decade, 1 Hz .. 10 MHz
    s_white = np.full_like(f, 100e-9)                   # 100 nV/rtHz
    close(M.integrate_psd(f, s_white, 10, 1e5), 100e-9 * np.sqrt(1e5 - 10), 1e-12, 'white')
    k = (1e-6) ** 2                                     # s^2 = k/f  -> rms^2 = k ln(fh/fl)
    s_f = np.sqrt(k / f)
    close(M.integrate_psd(f, s_f, 10, 1e5), np.sqrt(k * np.log(1e4)), 1e-12, '1/f')
    s_m = np.sqrt(s_white ** 2 + s_f ** 2)
    exact = np.sqrt((100e-9) ** 2 * (1e5 - 10) + k * np.log(1e4))
    close(M.integrate_psd(f, s_m, 10, 1e5), exact, exact * 2e-3, 'white + 1/f')


def test_mc_summary():
    rows = [{'x': x} for x in (1.0, 2.0, 3.0, 4.0)]
    s = M.mc_summary(rows, ['x'])['x']
    close(s['mean'], 2.5, 1e-12); close(s['std'], np.std([1, 2, 3, 4], ddof=1), 1e-12)
    close(s['p3s'], 2.5 + 3 * s['std'], 1e-12)


if __name__ == '__main__':
    fails = 0
    for name, fn in sorted(globals().items()):
        if name.startswith('test_') and callable(fn):
            try:
                fn(); print('PASS', name)
            except AssertionError as e:
                fails += 1; print('FAIL', name, e)
    sys.exit(1 if fails else 0)
