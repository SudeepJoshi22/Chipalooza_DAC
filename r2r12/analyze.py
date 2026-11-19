#!/usr/bin/env python3
"""Compute DAC parameters from ngspice results.

    python3 analyze.py static sim/static            # reads sim/static.txt, writes sim/static_metrics.json + .png
    python3 analyze.py mc     sim/static_mc*.txt    # aggregate Monte Carlo runs
    python3 analyze.py tran   sim/tran --from 2047 --to 2048
    python3 analyze.py ac     sim/ac
Definitions (all in 12-bit LSB = vref/2^N):
  offset      : best-fit intercept (V and LSB)           gain error : best-fit slope / ideal - 1 (%)
  INL (EP)    : deviation from the line through code 0 and the last code
  INL (BF)    : deviation from the least-squares line
  DNL         : (V[k+1]-V[k]) / LSB_actual - 1     monotonic: all V[k+1]-V[k] > 0     missing code: DNL <= -1
"""
import sys, json, glob, argparse
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

VREF = 3.3


def static_metrics(code, v, i_ref=None, vref=VREF, n=12):
    lsb_ideal = vref / 2 ** n
    k = code
    # endpoint
    lsb_ep = (v[-1] - v[0]) / (k[-1] - k[0])
    inl_ep = (v - (v[0] + lsb_ep * (k - k[0]))) / lsb_ep
    # best fit
    p = np.polyfit(k, v, 1)
    inl_bf = (v - np.polyval(p, k)) / p[0]
    dcode = np.diff(k)
    dnl = (np.diff(v) / dcode) / lsb_ep - 1
    m = dict(
        n_points=int(len(k)), lsb_ideal_mV=lsb_ideal * 1e3, lsb_actual_mV=lsb_ep * 1e3,
        offset_mV=p[1] * 1e3, offset_LSB=p[1] / lsb_ideal,
        gain_error_pct=(p[0] / lsb_ideal - 1) * 100,
        full_scale_V=float(v[-1]), full_scale_ideal_V=lsb_ideal * k[-1],
        inl_ep_max_LSB=float(np.abs(inl_ep).max()), inl_ep_pos=float(inl_ep.max()), inl_ep_neg=float(inl_ep.min()),
        inl_bf_max_LSB=float(np.abs(inl_bf).max()),
        dnl_max_LSB=float(dnl.max()), dnl_min_LSB=float(dnl.min()),
        monotonic=bool(np.all(np.diff(v) > 0)),
        missing_codes=int((dnl <= -1).sum()),
    )
    if dcode.max() == 1:
        # worst transitions are at the major carries (bit k turns on, all lower bits turn off)
        worst = {}
        for b in range(n):
            c = 2 ** b - 1
            if c < len(dnl):
                worst['bit%d' % b] = float(dnl[np.where(k[:-1] == c)[0][0]])
        m['dnl_at_major_carries'] = worst
    if i_ref is not None:
        p_mw = vref * np.abs(i_ref) * 1e3
        m.update(power_mW_min=float(p_mw.min()), power_mW_max=float(p_mw.max()), power_mW_mean=float(p_mw.mean()),
                 iref_uA_max=float(np.abs(i_ref).max() * 1e6))
    return m, inl_ep, inl_bf, dnl


def cmd_static(path, vref):
    d = np.loadtxt(path + '.txt')
    code, v = d[:, 0], d[:, 1]
    iref = d[:, 3] if d.shape[1] > 3 else None
    m, inl_ep, inl_bf, dnl = static_metrics(code, v, iref, vref)
    json.dump(m, open(path + '_metrics.json', 'w'), indent=1)
    fig, ax = plt.subplots(3, 1, figsize=(9, 9), sharex=True)
    ax[0].plot(code, v, lw=.8); ax[0].set_ylabel('vout [V]'); ax[0].grid(alpha=.3)
    ax[0].set_title('%s  offset %.2f mV  gain err %.3f %%' % (path, m['offset_mV'], m['gain_error_pct']))
    ax[1].plot(code, inl_ep, lw=.8, label='endpoint'); ax[1].plot(code, inl_bf, lw=.8, label='best fit')
    ax[1].set_ylabel('INL [LSB]'); ax[1].legend(); ax[1].grid(alpha=.3)
    ax[2].plot(code[:-1], dnl, lw=.6); ax[2].set_ylabel('DNL [LSB]'); ax[2].set_xlabel('code'); ax[2].grid(alpha=.3)
    plt.tight_layout(); plt.savefig(path + '.png', dpi=110); plt.close()
    print(json.dumps(m, indent=1))


def cmd_mc(paths, vref):
    rows = []
    for p in paths:
        d = np.loadtxt(p)
        m, *_ = static_metrics(d[:, 0], d[:, 1], vref=vref)
        rows.append(m)
    keys = ['offset_mV', 'gain_error_pct', 'inl_ep_max_LSB', 'inl_bf_max_LSB', 'dnl_max_LSB', 'dnl_min_LSB']
    print('%d Monte Carlo runs' % len(rows))
    for k in keys:
        a = np.array([r[k] for r in rows]); print('%-16s mean %8.3f  std %7.3f  min %8.3f  max %8.3f' % (k, a.mean(), a.std(), a.min(), a.max()))
    mono = np.mean([r['monotonic'] for r in rows]) * 100
    inl4 = np.mean([r['inl_ep_max_LSB'] <= 4 for r in rows]) * 100
    dnl1 = np.mean([max(abs(r['dnl_min_LSB']), abs(r['dnl_max_LSB'])) <= 1 for r in rows]) * 100
    print('monotonic %.0f %%   INL<=4 LSB %.0f %%   |DNL|<=1 LSB %.0f %%' % (mono, inl4, dnl1))
    json.dump(rows, open('sim/mc_summary.json', 'w'), indent=1)


def cmd_tran(path, c0, c1, vref, n=12):
    d = np.loadtxt(path + '.txt')
    t, v = d[:, 0], d[:, 1]
    lsb = vref / 2 ** n
    t_step = 20e-9
    # reference levels are the SIMULATED settled values (static error is reported by the static test)
    v0 = float(np.mean(v[(t > 0.5 * t_step) & (t < t_step)])); v1 = float(v[-1])
    after = t > t_step
    inband = np.abs(v - v1) <= 0.5 * lsb
    # last time the output is OUTSIDE +-0.5 LSB of the final value
    out_idx = np.where(~inband & after)[0]
    t_settle = (t[out_idx[-1]] - t_step) if len(out_idx) else 0.0
    lo, hi = min(v0, v1), max(v0, v1)
    over = np.maximum(v - hi, 0) + np.maximum(lo - v, 0)           # excursion outside the two end levels
    glitch_pk = over.max() / lsb
    glitch_area = np.trapezoid(over, t) * 1e9                      # V.ns
    m = dict(step='%d->%d' % (c0, c1), settle_to_half_LSB_ns=t_settle * 1e9, glitch_peak_LSB=float(glitch_pk),
             glitch_area_V_ns=float(glitch_area), v_final_V=float(v[-1]), v_initial_V=v0)
    json.dump(m, open(path + '_metrics.json', 'w'), indent=1)
    plt.figure(figsize=(9, 4)); plt.plot((t - t_step) * 1e9, (v - v1) / lsb, lw=.8)
    plt.axhline(.5, ls='--', c='gray'); plt.axhline(-.5, ls='--', c='gray')
    plt.xlabel('time after step [ns]'); plt.ylabel('(vout - final)/LSB'); plt.title(path + '  ' + m['step']); plt.grid(alpha=.3)
    plt.tight_layout(); plt.savefig(path + '.png', dpi=110); plt.close()
    print(json.dumps(m, indent=1))


def cmd_ac(path, vref, n=12):
    out = {}
    z = np.loadtxt(path + '_zout.txt'); f, mag = z[:, 0], z[:, 1]
    out['zout_lowfreq_ohm'] = float(mag[0])
    g = np.loadtxt(path + '_vref.txt'); f2, g2 = g[:, 0], g[:, 1]
    out['vref_to_out_dc_gain'] = float(g2[0])
    below = np.where(g2 < g2[0] / np.sqrt(2))[0]
    out['bw_3dB_Hz'] = float(f2[below[0]]) if len(below) else None
    s = np.loadtxt(path + '_vdd.txt'); out['vdd_to_out_dB_lowfreq'] = float(20 * np.log10(max(s[0, 1], 1e-30)))
    try:
        nz = np.loadtxt(path + '_noise.txt'); fn, sp = nz[:, 0], nz[:, 1]
        out['noise_density_1kHz_nV_rtHz'] = float(np.interp(1e3, fn, sp) * 1e9)
        out['noise_rms_uV_10Hz_100MHz'] = float(np.sqrt(np.trapezoid(sp ** 2, fn)) * 1e6)
        band = (fn >= 10) & (fn <= 1e5)                                  # the proposal's spec band
        out['noise_rms_uV_10Hz_100kHz'] = float(np.sqrt(np.trapezoid(sp[band] ** 2, fn[band])) * 1e6)
        out['noise_rms_vs_LSB'] = out['noise_rms_uV_10Hz_100MHz'] / (vref / 2 ** n * 1e6)
    except Exception as e:
        out['noise'] = 'n/a (%s)' % e
    json.dump(out, open(path + '_metrics.json', 'w'), indent=1)
    plt.figure(figsize=(9, 4)); plt.semilogx(f, mag, label='Zout [ohm]'); plt.semilogx(f2, g2 * 1e3, label='vref->out [mV/V]')
    plt.legend(); plt.grid(alpha=.3, which='both'); plt.xlabel('Hz'); plt.tight_layout(); plt.savefig(path + '.png', dpi=110)
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('mode'); ap.add_argument('paths', nargs='+')
    ap.add_argument('--vref', type=float, default=VREF)
    ap.add_argument('--from', dest='c0', type=int, default=2047)
    ap.add_argument('--to', dest='c1', type=int, default=2048)
    a = ap.parse_args()
    if a.mode == 'static': cmd_static(a.paths[0], a.vref)
    elif a.mode == 'mc': cmd_mc(a.paths, a.vref)
    elif a.mode == 'tran': cmd_tran(a.paths[0], a.c0, a.c1, a.vref)
    elif a.mode == 'ac': cmd_ac(a.paths[0], a.vref)
