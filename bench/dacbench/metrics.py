"""DAC measurement math. Pure numpy, no simulator: every function here is unit-tested in bench/tests/.

Conventions (all voltages in V, codes are integers 0 .. 2^N-1):
  ideal transfer       V_ideal(c) = c * LSB_ideal,   LSB_ideal = Vref / 2^N      (proposal eq. 1, no Vlow)
  endpoint line        through (c_lo, V(c_lo)) and (c_hi, V(c_hi)) of the INL range;
                       its slope is the "endpoint LSB" (LSB_ep)
  INL (endpoint)       (V(c) - line(c)) / LSB_ep            for c in the INL range        [LSB]
  DNL                  (V(c+1) - V(c)) / LSB_ep - 1          for consecutive measured codes [LSB]
                       normalised by the SAME endpoint LSB as the INL, so INL and DNL agree:
                       INL(c+1) - INL(c) == DNL(c) inside the INL range (tested)
  INL (best fit)       deviation from the least-squares line, in units of its slope         [LSB]
  INL (absolute)       (V(c) - V_ideal(c)) / LSB_ideal: includes offset and gain error      [LSB]
                       over ALL measured codes, not only the INL range
  offset error         with offset_code given: V(c_off) - V_ideal(c_off)                    [V]
                       default: the endpoint line at code 0, line(0) - V_ideal(0), so the gain
                       error and the INL at c_lo do not leak into it (= V(c_lo) when c_lo = 0)
  gain error           slope of the endpoint line over the gain range / LSB_ideal - 1       [fraction]
                       = the full-scale error with the offset removed, as a fraction of FS
  monotonic            every step V(c+1) - V(c) between consecutive measured codes is > 0
DNL and monotonicity are only defined when consecutive codes were measured; with a coarser sweep they are None,
except that monotonic is False as soon as one measured step is <= 0 (that alone proves non-monotonicity).
"""
import numpy as np

_trapezoid = getattr(np, 'trapezoid', None) or getattr(np, 'trapz')     # NumPy >= 2.0, else 1.x


def _index(code):
    return {int(c): i for i, c in enumerate(code)}


def _given(r):
    """Whether a range argument was given: plain truthiness as before, by size for a numpy array."""
    return r.size > 0 if isinstance(r, np.ndarray) else bool(r)


def static(code, v, vref, nbits, inl_range=None, dnl_range=None, offset_code=None, gain_range=None,
           linear_range_v=None):
    """Static DAC parameters from a transfer curve.

    code, v       : measured codes (sorted, unique integers) and output voltages
    vref          : the reference the ideal transfer uses (V)
    inl_range     : (lo, hi) codes for the endpoint line and INL; default: first and last measured code
    dnl_range     : (lo, hi) codes for DNL / monotonicity; default: all measured codes
    offset_code   : code at which the offset error is read; default: the endpoint line extrapolated to code 0
    gain_range    : (lo, hi) for the gain error; default: inl_range
    linear_range_v: (vmin, vmax): also report the endpoint INL over the codes whose ideal output lies in it
    Returns (metrics dict, arrays dict).
    """
    code = np.asarray(np.rint(code), dtype=int)
    v = np.asarray(v, dtype=float)
    if len(code) < 2 or np.any(np.diff(code) <= 0):
        raise ValueError('codes must be sorted, unique, at least two')
    idx = _index(code)
    lsb = vref / 2 ** nbits

    def at(c):
        if int(c) not in idx:
            raise ValueError('code %d was not measured' % c)
        return v[idx[int(c)]]

    lo, hi = inl_range if _given(inl_range) else (int(code[0]), int(code[-1]))
    lsb_ep = (at(hi) - at(lo)) / (hi - lo)
    r = (code >= lo) & (code <= hi)
    inl_ep = (v[r] - (at(lo) + lsb_ep * (code[r] - lo))) / lsb_ep

    p = np.polyfit(code[r], v[r], 1)
    inl_bf = (v[r] - np.polyval(p, code[r])) / p[0]
    inl_abs = (v - code * lsb) / lsb

    glo, ghi = gain_range if _given(gain_range) else (lo, hi)
    gain_err = ((at(ghi) - at(glo)) / (ghi - glo)) / lsb - 1
    if offset_code is not None:
        c_off = offset_code
        offset = at(c_off) - c_off * lsb
    else:
        # endpoint line at code 0 (V_ideal(0) = 0); reading V(lo) instead would add lo * gain error + INL(lo)
        c_off = 0
        offset = at(lo) - lo * lsb_ep

    m = dict(nbits=nbits, vref_V=vref, lsb_ideal_mV=lsb * 1e3, lsb_ep_mV=lsb_ep * 1e3,
             n_codes=int(len(code)), code_first=int(code[0]), code_last=int(code[-1]),
             inl_range=[int(lo), int(hi)], gain_range=[int(glo), int(ghi)], offset_code=int(c_off),
             v_first_V=float(v[0]), v_last_V=float(v[-1]),
             offset_mV=float(offset * 1e3), offset_LSB=float(offset / lsb), gain_err_pct=float(gain_err * 100),
             inl_ep_pos=float(inl_ep.max()), inl_ep_neg=float(inl_ep.min()), inl_ep_max=float(np.abs(inl_ep).max()),
             inl_ep_argmax=int(code[r][np.argmax(np.abs(inl_ep))]),
             inl_bf_max=float(np.abs(inl_bf).max()), inl_abs_max=float(np.abs(inl_abs).max()))

    # DNL: consecutive measured codes inside dnl_range
    dlo, dhi = dnl_range if _given(dnl_range) else (int(code[0]), int(code[-1]))
    k0 = code[:-1]
    pair = (np.diff(code) == 1) & (k0 >= dlo) & (code[1:] <= dhi)
    dnl = np.full(len(code) - 1, np.nan)
    dnl[pair] = np.diff(v)[pair] / lsb_ep - 1
    n_pairs_needed = dhi - dlo
    complete = int(pair.sum()) == n_pairs_needed
    m['dnl_complete'] = bool(complete)
    if pair.any():
        steps = np.diff(v)[pair]
        n_bad = int(np.sum(steps <= 0))
        # a complete sweep decides either way; a partial one can still prove non-monotonicity
        monotonic = bool(np.all(steps > 0)) if complete else (False if n_bad else None)
        m.update(dnl_max=float(np.nanmax(dnl)), dnl_min=float(np.nanmin(dnl)),
                 dnl_argmax=int(k0[pair][np.argmax(np.abs(dnl[pair]))]),
                 monotonic=monotonic,
                 n_nonmonotonic_steps=n_bad)
        carries = {}
        for b in range(nbits):
            c = 2 ** b - 1
            j = idx.get(c)
            if j is not None and j < len(dnl) and pair[j]:
                carries['bit%d' % b] = float(dnl[j])
        m['dnl_major_carry'] = carries
    else:
        m.update(dnl_max=None, dnl_min=None, monotonic=None)

    if _given(linear_range_v):
        vmin, vmax = linear_range_v
        clo, chi = int(np.ceil(vmin / lsb)), int(np.floor(vmax / lsb))
        rr = (code >= clo) & (code <= chi)
        if rr.sum() >= 2 and clo in idx and chi in idx:
            s = (at(chi) - at(clo)) / (chi - clo)
            il = (v[rr] - (at(clo) + s * (code[rr] - clo))) / s
            m.update(linrange_codes=[clo, chi], inl_linrange_max=float(np.abs(il).max()))
    arrays = dict(code=code, v=v, inl_code=code[r], inl_ep=inl_ep, inl_bf=inl_bf, inl_abs=inl_abs,
                  dnl_code=k0, dnl=dnl)
    return m, arrays


def settling(t, v, t0, tol, tail_frac=0.05):
    """Settling time after an input change at t0.

    final value = mean of the last tail_frac of the record. settle time = (last time |v - final| > tol) - t0.
    'settled_in_window' is False if the tail itself moves by more than tol/2 (the window was too short to trust the result).
    """
    t = np.asarray(t, float); v = np.asarray(v, float)
    tail = t >= t[-1] - tail_frac * (t[-1] - t[0])
    vf = float(v[tail].mean())
    ok = bool(np.ptp(v[tail]) <= tol / 2)
    after = t >= t0
    outside = np.where(after & (np.abs(v - vf) > tol))[0]
    if len(outside) == 0:
        ts = 0.0
    else:
        j = outside[-1]
        # interpolate the crossing between sample j (outside) and j+1 (inside)
        if j + 1 < len(t):
            e0, e1 = abs(v[j] - vf) - tol, abs(v[j + 1] - vf) - tol
            frac = e0 / (e0 - e1) if e0 != e1 else 0.0
            ts = t[j] + frac * (t[j + 1] - t[j]) - t0
        else:
            ts = t[j] - t0
    return dict(t_settle=float(ts), v_final=vf, settled_in_window=ok)


def glitch(t, v, t0, v_before, v_after, lsb, t_end=None):
    """Code-transition glitch. Envelope = [min, max] of the levels before and after the step.
    peak: largest excursion outside the envelope (LSB); area: integral of that excursion (V*s).
    t_end: optional end of the window; default None = to the end of the record, as before. On a noisy record
    the area grows with the window, so pass t_end there."""
    t = np.asarray(t, float); v = np.asarray(v, float)
    lo, hi = min(v_before, v_after), max(v_before, v_after)
    m = t >= t0
    if t_end is not None:
        m &= t <= t_end
    over = np.maximum(v - hi, 0) + np.maximum(lo - v, 0)
    over = np.where(m, over, 0)
    return dict(glitch_peak_LSB=float(over.max() / lsb), glitch_area_Vs=float(_trapezoid(over, t)))


def integrate_psd(f, s, f_lo, f_hi):
    """rms of a noise spectrum. s is the amplitude density (V/sqrt(Hz)), f in Hz (increasing).
    Each segment of s^2 is integrated as a power law between its points (exact for white and 1/f^n noise,
    unlike a linear trapezoid on log-spaced points). Points are clipped to [f_lo, f_hi] by log interpolation."""
    f = np.asarray(f, float); p = np.asarray(s, float) ** 2
    if f_lo < f[0] * (1 - 1e-9) or f_hi > f[-1] * (1 + 1e-9):
        raise ValueError('band %g..%g Hz outside the simulated %g..%g Hz' % (f_lo, f_hi, f[0], f[-1]))
    if f_hi < f_lo:
        raise ValueError('band %g..%g Hz: f_hi is below f_lo' % (f_lo, f_hi))
    lf, lp = np.log(f), np.log(np.maximum(p, 1e-300))
    grid = np.unique(np.concatenate([[f_lo, f_hi], f[(f > f_lo) & (f < f_hi)]]))
    pg = np.exp(np.interp(np.log(grid), lf, lp))
    tot = 0.0
    for a, b, pa, pb in zip(grid[:-1], grid[1:], pg[:-1], pg[1:]):
        k = np.log(pb / pa) / np.log(b / a)            # p ~ f^k on this segment
        if abs(k + 1) < 1e-9:
            tot += pa * a * np.log(b / a)
        else:
            tot += pa * a / (k + 1) * ((b / a) ** (k + 1) - 1)
    return float(np.sqrt(tot))


def mc_summary(rows, keys):
    """Statistics over Monte Carlo runs: mean, sample std (ddof=1), min, max, mean-3sigma, mean+3sigma."""
    out = {'n_runs': len(rows)}
    for k in keys:
        a = np.array([r[k] for r in rows if r.get(k) is not None], float)
        if len(a) == 0:
            continue
        sd = float(a.std(ddof=1)) if len(a) > 1 else 0.0
        out[k] = dict(mean=float(a.mean()), std=sd, min=float(a.min()), max=float(a.max()),
                      m3s=float(a.mean() - 3 * sd), p3s=float(a.mean() + 3 * sd))
    return out