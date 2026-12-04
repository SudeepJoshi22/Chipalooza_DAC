"""End-to-end check of the bench: simulate the behavioural golden DACs (designs/golden) with every test and compare with
values computed independently here from the model's equation. Run INSIDE the container (needs ngspice):
    scripts/dk.sh . 'python3 bench/tests/test_golden.py'
"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from dacbench import deck as D, run as R, metrics as M

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
SPEC = R.load_spec()
K_B, Q = 1.380649e-23, 1.602176634e-19
FAULTY = dict(off=3e-3, gain=0.005, bow=2.5, dstep=0.7, tau=2e-6, rn=10e3)
fails = []


def model(code, vref, p):
    """the same equation as dac_beh in golden.spice, evaluated in numpy"""
    lsb = vref / 4096
    return p['off'] + vref * code / 4096 * (1 + p['gain']) + lsb * (p['bow'] * np.sin(np.pi * code / 4095)
                                                                   + p['dstep'] * (code >= 2048))


def expect(name, got, want, tol):
    ok = got is not None and abs(got - want) <= tol
    print('%s %-46s got %-14.8g want %-14.8g tol %g' % ('PASS' if ok else 'FAIL', name, got if got is not None else float('nan'), want, tol))
    if not ok:
        fails.append(name)


def static_case(design, p, cond, prof):
    r = R.run_static(design, prof, cond, SPEC, plot=False)
    m = r['metrics']
    vref = design.vref(r['cond'])
    c = np.arange(4096)
    a = SPEC['profiles'][prof]['analysis']
    lin = (a['linear_margin_v'], vref - a['linear_margin_v']) if a.get('linear_margin_v') else None
    want, _ = M.static(c, model(c, vref, p), vref, 12, inl_range=tuple(a['inl_range']),
                       gain_range=tuple(a['gain_range']), offset_code=a['offset_code'], linear_range_v=lin)
    tag = '%s %s %s' % (design.name, prof, r['tag'])
    for k, tol in (('offset_mV', 1e-5), ('gain_err_pct', 1e-5), ('inl_ep_pos', 1e-3), ('inl_ep_neg', 1e-3),
                   ('dnl_max', 1e-3), ('dnl_min', 1e-3), ('inl_bf_max', 1e-3), ('lsb_ideal_mV', 1e-12)):
        expect('%s %s' % (tag, k), m[k], want[k], tol)
    expect('%s DNL at major carry 2047->2048' % tag, m['dnl_major_carry']['bit11'], want['dnl_major_carry']['bit11'], 1e-3)
    if max(abs(want['dnl_max']), abs(want['dnl_min'])) > 0.01 and m['dnl_argmax'] != want['dnl_argmax']:   # ideal: argmax is rounding noise
        fails.append(tag + ' dnl_argmax'); print('FAIL', tag, 'dnl_argmax', m['dnl_argmax'], 'want', want['dnl_argmax'])
    if m['monotonic'] is not True:
        fails.append(tag + ' monotonic'); print('FAIL', tag, 'monotonic', m['monotonic'])
    return m


def main():
    ideal = D.Design(os.path.join(ROOT, 'designs/golden/ideal.yaml'))
    faulty = D.Design(os.path.join(ROOT, 'designs/golden/faulty.yaml'))
    zero = dict(off=0, gain=0, bow=0, dstep=0)
    typ = D.full_cond()

    # 1. static, both profiles, ideal and faulty, avdd reference and external reference
    static_case(ideal, zero, typ, 'static_buf')
    m = static_case(faulty, FAULTY, typ, 'static_buf')
    # hand values for the faulty DAC: the carry step is (1 + 0.7) LSB plus the bow slope; gain 0.5 % on top of the bow
    static_case(faulty, FAULTY, typ, 'static_core')
    static_case(faulty, FAULTY, D.full_cond(ref_sel=1, vrefh=2.0), 'static_buf')     # LSB = 2.0/4096
    static_case(faulty, FAULTY, D.full_cond(avdd=3.0), 'static_buf')                 # LSB follows avdd

    # 2. settling: first-order lag tau -> t = tau * ln(|dV| / 0.5 LSB)   (dV from the model)
    lsb = 3.3 / 4096
    for test, c0, c1 in (('settle_up', 128, 3967), ('settle_down', 3967, 128)):
        r = R.run_step(faulty, test, typ, SPEC)
        dv = abs(model(c1, 3.3, FAULTY) - model(c0, 3.3, FAULTY))
        expect('faulty %s t_settle_us' % test, r['metrics']['t_settle_us'], 2.0 * np.log(dv / (0.5 * lsb)), 0.02)
        assert r['metrics']['settled_in_window']

    # 3. wake-up: from 0 V to V(2048)
    r = R.run_wake(faulty, typ, SPEC)
    expect('faulty wake t_settle_us', r['metrics']['t_settle_us'], 2.0 * np.log(model(2048, 3.3, FAULTY) / (0.5 * lsb)), 0.02)

    # 4. glitch: ideal DAC, simultaneous edges -> no glitch; with 100 ns skew the code sits at 0 for 100 ns, the lag
    #    pulls the output down by about V(2047) * 100ns / tau
    r = R.run_step(ideal, 'glitch', typ, SPEC)
    expect('ideal glitch peak (skew 0)', r['metrics']['glitch_peak_LSB'], 0.0, 0.01)
    r = R.run_step(faulty, 'glitch', typ, SPEC, skew=100e-9)
    v2047 = model(2047, 3.3, FAULTY)
    want = v2047 * (1 - np.exp(-100e-9 / 2e-6)) / lsb          # exact first-order droop during the 100 ns at code 0
    expect('faulty glitch peak, 100 ns skew (LSB)', r['metrics']['glitch_peak_LSB'], want, 0.03 * want)

    # 5. noise: thermal noise of rn on node z with 10 pF: S = 4kTR / (1 + (f/fp)^2), fp = 1/(2 pi R C)
    r = R.run_noise(faulty, typ, SPEC)
    T = 27 + 273.15; fp = 1 / (2 * np.pi * 10e3 * 10e-12)
    want = np.sqrt(4 * K_B * T * 10e3 * fp * (np.arctan(1e5 / fp) - np.arctan(10 / fp))) * 1e6
    expect('faulty noise 10Hz-100kHz uVrms (bench integral)', r['metrics']['noise_uVrms'], want, 0.01 * want)
    expect('faulty noise uVrms (ngspice onoise_total)', r['metrics']['noise_uVrms_ngspice'], want, 0.01 * want)

    # 6. supply current: 200 uA enabled, 1 nA disabled
    r = R.run_idd(faulty, typ, SPEC)
    expect('idd enabled avdd uA', r['metrics']['enabled']['i_avdd_uA'], 200.001, 1e-3)
    expect('idd disabled avdd uA', r['metrics']['disabled']['i_avdd_uA'], 0.001, 1e-4)

    print('\n%d failure(s)' % len(fails))
    sys.exit(1 if fails else 0)


if __name__ == '__main__':
    main()
