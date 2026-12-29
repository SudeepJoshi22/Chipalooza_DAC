#!/usr/bin/env python3
"""Fast block bench for design exploration: real bias, reference servo, ladder and output amplifier; the 256-unit cell array is
three merged cs_cell instances (always on / switching / always off) with ideal gate edges. ~50 devices, so a run takes seconds,
not minutes. Not covered: decoder timing (glitch) and cell mismatch; those are checked on the complete DAC.

  python3 lab.py <name> '<overrides as a python dict>' [tests]      tests: settle,loop,top,noise,idd  (default all)
Options via environment: CORNER TEMP AVDD.   Every result is appended to log/experiments.jsonl.
"""
import ast, json, os, re, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.join(H, '..', '..', 'bench')]
import gen_netlist as g
from dacbench import deck as D
LIB = os.path.expandvars('$PDK_ROOT/sky130A/libs.tech/combined/sky130.lib.spice')


def block(S):
    L = g.cs_cell(g.dev(S)) + g.r2r4() + g.bias(S) + g.hd_ref(S) + g.amp2(S)
    return '\n'.join(L) + """
XBIAS avdd avss ibias en enb nb pb vbnc vbpc vcp hd_bias
XREF avdd avss vrefh enb 0 avdd en pb nb vbnc vbpc vcp vbp fb hd_ref
XA1 avdd vbp vcp 0 avdd core avss cs_cell nu={non}
XA2 avdd vbp vcp sw swb core avss cs_cell nu={nsw}
XA3 avdd vbp vcp avdd 0 core avss cs_cell nu={256-non-nsw}
XLAD core n1 n2 n3 n4 avss r2r4
XAMP avdd avss core out pb nb vbnc vbpc en enb amp2
"""


def deck(S, c, non, nsw, body, ctl, mc=0, sw='dc 0'):
    v = c['avdd']
    return '\n'.join(['* lab', '.lib %s %s%s' % (LIB, c['corner'], '_mm' if mc else '')] + (['.option seed=%d' % mc] if mc else []) + [
        '.temp %g' % c['temp'], '.option reltol=1e-5 vntol=1e-9', '.param non=%d nsw=%d' % (non, nsw), 'Vavdd avdd 0 dc %g ac %d' % (v, 'noise v(out)' in ctl), 'Vavss avss 0 0',
        'Vvrefh vrefh 0 %g' % v, 'Ven en 0 %g' % v, 'Venb enb 0 0', 'Vibs ibsup 0 %g' % v, 'Iib ibsup ibias 1e-05',
        'Rload out 0 %g noisy=0' % S.get('_rl', 1e5), 'Cload out 0 %g' % S.get('_cl', 3e-11), 'Vsw sw 0 ' + sw.replace('VDD', '%g' % v), 'Esw swb 0 avdd sw 1']) + '\n' + (block(S) if nsw else re.sub(r'(?m)^XA2 .*$', '', block(S))) + body + '\n.control\nset wr_singlescale\nset wr_vecnames\n' + ctl + '\n.endc\n.end\n'


TRACK = 'Bx 0 core I=v(k)*i(Vsns)/non\nVk k 0 0\nVsns corea core 0'           # extra current = k x the array's own unit current


def run(txt, want=None):
    with tempfile.TemporaryDirectory(prefix='lab_') as w:
        open(w + '/.spiceinit', 'w').write(D.SPICEINIT % 1); open(w + '/d.spice', 'w').write(txt)
        p = subprocess.run(['ngspice', '-b', 'd.spice'], cwd=w, capture_output=True, text=True, timeout=1500); o = p.stdout + p.stderr
        if want is None: return o
        if not os.path.exists(w + '/a.txt'): open(H + '/log/last_error.log', 'w').write(txt + '\n=====\n' + o); raise RuntimeError(o[-700:])
        return np.loadtxt(w + '/a.txt', skiprows=1)


def val(o, n): return float(re.findall(r'^%s = ([-+\d.eE]+)' % re.escape(n), o, re.M)[-1])


def settle(S, c):
    LSB = c['avdd'] / 4096; T = (1, 21, 41)
    a = run(deck(S, c, 8, 240, '.tran 10n 41u 0 10n', 'save v(out) v(core) v(vbp)\nrun\nwrdata a.txt v(out) v(core) v(vbp)', sw='PWL(0 VDD %gu VDD %gu 0 %gu 0 %gu VDD)' % (T[0], T[0] + .001, T[1], T[1] + .001)), 1)
    t, r = a[:, 0] * 1e6, {}
    for n, i in (('up', 0), ('down', 1)):
        m = (t >= T[i]) & (t < T[i + 1] - .01); x, v = t[m] - T[i], a[m, 1]; f = v[-1]
        ts = lambda e: float(x[np.where(abs(v - f) > e)[0][-1]])
        r[n] = round(ts(LSB / 2), 3); r[n + '_4lsb'] = round(ts(4 * LSB), 3)
        r['over_' + n] = round(float((v.max() - f) if n == 'up' else (f - v.min())) / LSB, 1)
        y = 2 * a[m, 2]; r['core_' + n] = round(float(x[np.where(abs(y - y[-1]) > LSB / 2)[0][-1]]), 3)
    return r


def loop(S, c):
    r = {}
    for n, non in (('low', 8), ('mid', 128), ('high', 248)):
        t = deck(S, c, non, 0, '', 'ac dec 20 0.01 200Meg\nwrdata a.txt vdb(xamp.fb) cph(xamp.fb)')
        t = re.sub(r'(?m)^(XOTA avdd avss) fb ', r'Llg fb lgi 1T\nClg lgi lga 1T\nVlg lga 0 AC 1\n\1 lgi ', t)
        a = run(t, 1); f, G, ph = a[:, 0], a[:, 1], np.unwrap(a[:, 2]) * 180 / np.pi; i = np.where((G[:-1] > 0) & (G[1:] <= 0))[0][0]; x = G[i] / (G[i] - G[i + 1])
        k = np.where(abs(ph - ph[0]) >= 180)[0]; r[n] = dict(A0=round(float(G[0])), fc_MHz=round(10 ** float(np.log10(f[i]) + x * np.log10(f[i + 1] / f[i])) / 1e6, 2),
                                                             PM=round(float(180 - abs(ph[i] + x * (ph[i + 1] - ph[i]) - ph[0]))), GM=round(-float(G[k[0]])) if len(k) else None)
    return r


def servo(S, c):
    """loop gain of the reference servo, broken at its feedback input"""
    t = deck(S, c, 128, 0, '', 'ac dec 20 0.01 200Meg\nwrdata a.txt vdb(fb) cph(fb)')
    t = re.sub(r'(?m)^(XO avdd avss) fb ', r'Llg fb lgi 1T\nClg lgi lga 1T\nVlg lga 0 AC 1\n\1 lgi ', t)
    a = run(t, 1); f, G, ph = a[:, 0], a[:, 1], np.unwrap(a[:, 2]) * 180 / np.pi; i = np.where((G[:-1] > 0) & (G[1:] <= 0))[0][-1]
    return dict(A0=round(float(G[0])), fc_MHz=round(float(f[i]) / 1e6, 2), PM=round(float(180 - abs(ph[i] - ph[0]))))


def top(S, c):
    """top codes 4064..4095 through the real output stage; reference = straight line through codes 128 and 3967 of the core"""
    t = deck(S, c, 254, 0, TRACK, 'dc Vk 0 1.9375 0.0625\nwrdata a.txt v(out) v(core)')
    a = run(t.replace('XA1 avdd vbp vcp 0 avdd core', 'XA1 avdd vbp vcp 0 avdd corea'), 1); LSB = c['avdd'] / 4096; e = (a[:, 1] - 2 * a[:, 2]) / LSB; d = np.diff(a[:, 1]) / LSB - 1
    return dict(vtop=round(float(a[-1, 1]), 5), short_mV=round(float(2 * a[-1, 2] - a[-1, 1]) * 1e3, 2), squeezed=int((d < -.5).sum()), minDNL=round(float(d.min()), 3))


def lin(S, c):
    """INL and DNL added by amplifier + finite cell output resistance (no mismatch): core current swept over codes 32..4064; line through 128 and 3967"""
    t = deck(S, c, 128, 0, TRACK, 'dc Vk -126 126 1\nwrdata a.txt v(out) v(core)')
    a = run(t.replace('XA1 avdd vbp vcp 0 avdd core', 'XA1 avdd vbp vcp 0 avdd corea'), 1); n = (128 + a[:, 0]) * 16; LSB = c['avdd'] / 4096; e = (a[:, 1] - 2 * a[:, 2]) / LSB; i, j = 6, 246
    e = e - e[i] - (e[j] - e[i]) * (n - n[i]) / (n[j] - n[i]); m = (n >= 128) & (n <= 3968)
    return dict(inl_min=round(float(e[m].min()), 3), inl_max=round(float(e[m].max()), 3), at=int(n[m][np.argmax(abs(e[m]))]))


def noise(S, c):
    r = {}
    for n, non in (('mid', 128), ('high', 248)):
        o = run(deck(S, c, non, 0, '', 'noise v(out) Vavdd dec 20 10 100k\nsetplot noise2\necho total = $&onoise_total')); r[n] = round(val(o, 'total') * 1e6, 2)
    return r


def idd(S, c):
    o = run(deck(S, c, 128, 0, '', 'op\nprint i(vavdd) v(out) v(core) i(Venb)\nprint @m.xamp.xo1.msky130_fd_pr__pfet_g5v0d10v5[id]')); I = -val(o, 'i(vavdd)') * 1e6; r = dict(total=round(I, 1), iop=round(abs(val(o, '@m.xamp.xo1.msky130_fd_pr__pfet_g5v0d10v5[id]')) * 1e6, 1), err_mV=round((val(o, 'v(out)') - 2 * val(o, 'v(core)')) * 1e3, 3))
    x = deck(S, c, 128, 0, '', 'op\nprint i(vavdd)').replace('Ven en 0 %g' % c['avdd'], 'Ven en 0 0').replace('Venb enb 0 0', 'Venb enb 0 %g' % c['avdd'])
    r['off_uA'] = round(-val(run(x), 'i(vavdd)') * 1e6, 4); return r


def nbreak(S, c, non=128, n=14):
    """which devices make the output noise (uV rms, 10 Hz - 100 kHz), at mid code"""
    o = run(deck(S, c, non, 0, '', 'noise v(out) Vavdd dec 10 10 100k 1\nsetplot noise2\nprint all')); d = {}
    for k, x in re.findall(r'^onoise_total[._]([\w.]+) = ([-+\d.eE]+)', o, re.M):
        m = re.sub(r'\.?(msky|rhead|rbody|rsky).*', '', k); 
        if k.count('.') and not re.search(r'(1overf|_id|_rd|_rs|_therm|thermal|_igs|_igd|_igb|_corl|_fcor)$', k): d[m] = max(d.get(m, 0), float(x))
    return dict(sorted(((k, round(v * 1e6, 2)) for k, v in d.items()), key=lambda q: -q[1])[:n]) or o[-1500:]


NMC = int(os.environ.get('NMC', 30))
def mc(S, c, n=None):
    """device mismatch, n chips: offset at code 128 (mV) and gain error 128..3967 (%), one sigma"""
    def one(s):
        v = c['avdd']; o = run(deck(S, c, 8, 240, '', 'op\nprint v(out)\nalter vsw dc=%g\nop\nprint v(out) v(core) v(xref.vr) v(fb)' % v, mc=s))
        x = [float(q) for q in re.findall(r'^v\(out\) = ([-+\d.eE]+)', o, re.M)]; return x[1], x[0], 2 * val(o, 'v(core)'), val(o, 'v(fb)') - val(o, 'v(xref.vr)')
    with ThreadPoolExecutor(3) as ex: a = np.array(list(ex.map(one, range(1, (n or NMC) + 1))))
    F = c['avdd']; off = a[:, 0] - F * 8 / 256; gain = ((a[:, 1] - a[:, 0]) / (F * 240 / 256) - 1) * 100
    s = lambda q: round(float(q.std(ddof=1)), 3); return dict(n=len(a), offset_mean=round(float(off.mean()) * 1e3, 2), offset_sig=s(off * 1e3), amp_sig_mV=s((a[:, 0] - a[:, 2]) * 1e3), servo_sig_mV=s(a[:, 3] * 1e3), gain_mean=round(float(gain.mean()), 3), gain_sig=s(gain))


TESTS = dict(settle=settle, loop=loop, top=top, noise=noise, idd=idd, nbreak=nbreak, servo=servo, lin=lin, mc=mc)


def experiment(name, ov, tests=None, c=None, j=3, why=''):
    S = dict(g.S); bad = [k for k in ov if k not in S and k[0] != '_']; assert not bad, bad; S.update(ov)
    c = c or dict(corner=os.environ.get('CORNER', 'tt'), temp=float(os.environ.get('TEMP', 27)), avdd=float(os.environ.get('AVDD', 3.3)))
    def one(t):
        try: return TESTS[t](S, c)
        except Exception as e: return dict(error=str(e)[-300:])
    ts = tests or ['settle', 'loop', 'top', 'noise', 'idd']
    with ThreadPoolExecutor(j) as ex: r = dict(zip(ts, ex.map(one, ts)))
    rec = dict(time=time.strftime('%Y-%m-%d %H:%M'), name=name, why=why, cond=c, change=ov, result=r)
    open(H + '/log/experiments.jsonl', 'a').write(json.dumps(rec) + '\n'); print('\n'.join(['%s %s %g %g' % (name, c['corner'], c['temp'], c['avdd'])] + ['    %s %s' % kv for kv in r.items()]), flush=True); return rec


def batch(path):
    """run the experiments of a plan file: BASE = dict(...), EXPS = [(name, why, dict(changes on top of BASE)), ...], optional TESTS, CONDS"""
    ns = {}; exec(open(path).read(), ns); ov = lambda d: dict(ns.get('BASE', {}), **d)
    conds = ns.get('CONDS', [('tt', 27, 3.3)])
    jobs = [(n, w, ov(d), dict(corner=k[0], temp=float(k[1]), avdd=float(k[2]))) for n, w, d in ns['EXPS'] for k in conds]
    with ThreadPoolExecutor(int(os.environ.get("JOBS", 3))) as ex: list(ex.map(lambda q: experiment(q[0], q[2], ns.get('TESTS'), q[3], j=2, why=q[1]), jobs))


if __name__ == '__main__':
    if sys.argv[1].endswith('.py'): batch(sys.argv[1])
    else: experiment(sys.argv[1], ast.literal_eval(sys.argv[2]) if len(sys.argv) > 2 else {}, sys.argv[3].split(',') if len(sys.argv) > 3 else None, why=os.environ.get('WHY', ''))
