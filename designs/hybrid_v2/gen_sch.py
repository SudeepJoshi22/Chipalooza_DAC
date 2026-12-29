#!/usr/bin/env python3
"""Draws hybrid12 v2 as xschem sheets. Sheets that did not change in structure are drawn by the v1 script with the v2 sizes;
new here: ota_ab (first stage with class-AB level shift), amp2, and the hazard-free digital part: hd_dec3, hd_filt, hd_bdrv, hd_array.
Only the chosen 6+2+4 split can be drawn; the 7+1+4 candidate exists as a netlist (make_cand.py).
Run:  scripts/dk.sh designs/hybrid_v2 'python3 gen_sch.py'      It overwrites the .sch/.sym files, also hand edits."""
import importlib.util, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import gen_netlist as G
G.S = G.V2; S = G.V2; G.DEV = dict(G.DEV, **({'src': S['src']} if S['src'] else {}))
_s = importlib.util.spec_from_file_location('v1sch', H + '/../hybrid/gen_sch.py'); V = importlib.util.module_from_spec(_s); _s.loader.exec_module(V)
Sheet, symbol, P, N = V.Sheet, V.symbol, V.P, V.N


def ota_ab():
    g = lambda x: S['ab_' + x]; nw, nl = S['nmir']; pw, pl = S['pmir']
    symbol('ota_ab', 'avdd avss inp inn vgp vgn pb nb vbnc vbpc en enb', dict(inn=('l', -40, 'in'), inp=('l', 40, 'in'), vgp=('r', -40, 'out'), vgn=('r', 40, 'out'), avdd=('t', -60, 'inout'), pb=('t', 0, 'in'), vbpc=('t', 60, 'in'),
           avss=('b', -100, 'inout'), nb=('b', -50, 'in'), vbnc=('b', 0, 'in'), en=('b', 50, 'in'), enb=('b', 100, 'in')), 130, 80)
    s = Sheet('ota_ab', 'Output amplifier, first stage: folded cascode; AN + AP keep the two output gates apart (class AB)'); T, L = -500, 600
    t = s.fet('0', P, -20, -400, pw, pl, g('tail_m'), bulk='source'); a = s.fet('1', P, -180, -200, *g('in'), m=g('in_m'), bulk='source'); b = s.fet('2', P, 180, -200, *g('in'), m=g('in_m'), flip=1, bulk='source')
    M = {}
    for n1, n2, ty, y, wl, m, bk in (('7', '8', P, -400, g('pmir'), 1, 'source'), ('9', '10', P, -240, g('pcas'), 1, 'label'), ('5', '6', N, 200, g('ncas'), 1, 'label'), ('3', '4', N, 460, (nw, nl), g('sink_m'), 'source')):
        M[n1] = s.fet(n1, ty, 620, y, *wl, m=m, flip=1, bulk=bk); M[n2] = s.fet(n2, ty, 980, y, *wl, m=m, bulk=bk); s.wire(M[n1]['G'], M[n2]['G'])
    xl, xr = 600, 1000
    s.wire((0, T), (2540, T)); s.port(0, T, 'avdd', 'io', 1); s.wire((480, L), (2540, L)); s.port(480, L, 'avss', 'io', 1)
    for q in (t, M['7'], M['8']): s.wire(q['S'], (q['S'][0], T))
    for q in (M['3'], M['4']): s.wire(q['S'], (q['S'][0], L))
    s.wire(t['D'], (0, -300)); s.wire(a['S'], (-160, -300), (160, -300), b['S']); s.named(60, -300, 'tail')
    s.wire((-400, -200), a['G']); s.port(-400, -200, 'inp'); s.wire(b['G'], (260, -200), (260, -60), (-400, -60)); s.port(-400, -60, 'inn')
    s.wire(a['D'], (-160, 300), (xl, 300)); s.wire(b['D'], (160, 350), (xr, 350)); s.named(-60, 300, 'f1'); s.named(260, 350, 'f2')
    for u, d in (('7', '9'), ('8', '10')): s.wire(M[u]['D'], M[d]['S'])
    s.wire(M['9']['D'], M['5']['D']); s.wire(M['5']['S'], M['3']['D']); s.wire(M['6']['S'], M['4']['D']); s.named(xl, -330, 'z1'); s.named(xr, -330, 'z2')
    s.wire((xl, -120), (440, -120), (440, -320), (800, -320), (800, -400)); s.named(520, -120, 'y1')
    for y, n in ((-240, 'vbpc'), (200, 'vbnc'), (460, 'nb')): s.wire((800, y), (800, y - 30)); s.lab((800, y - 30), n)
    # floating level shift between the output gates
    an = s.fet('AN', N, 980, 0, *g('man')); ap = s.fet('AP', P, 1320, 0, *g('map'), flip=1)
    s.wire(M['10']['D'], (xr, -110), an['D']); s.wire((xr, -110), (1560, -110)); s.wire((1300, -110), ap['S']); s.port(1560, -110, 'vgp', 'o')
    s.wire(an['S'], (xr, 110), M['6']['D']); s.wire((xr, 110), (1560, 110)); s.wire(ap['D'], (1300, 110)); s.port(1560, 110, 'vgn', 'o'); s.lab(an['G'], 'vabn', left=True); s.lab(ap['G'], 'vabp')
    # gate bias of AN: two NMOS diodes; of AP: two PMOS diodes; 5 uA each
    q3 = s.fet('N3', P, 1800, -400, pw / 2, pl, bulk='source'); q2 = s.fet('N2', N, 1800, 0, *g('man')); q1 = s.fet('N1', N, 1800, 200, *g('dn'), bulk='source')
    s.wire(q3['S'], (1820, T)); s.wire(q3['D'], q2['D']); s.wire(q2['S'], q1['D']); s.wire(q1['S'], (1820, L)); s.lab(q3['G'], 'pb', left=True)
    s.wire(q2['G'], (1740, 0), (1740, -80), (1820, -80)); s.named(1820, -200, 'vabn'); s.wire(q1['G'], (1740, 200), (1740, 120), (1820, 120)); s.named(1820, 100, 'dn')
    r1 = s.fet('P1', P, 2100, -400, *g('dp'), bulk='source'); r2 = s.fet('P2', P, 2100, -200, *g('map')); r3 = s.fet('P3', N, 2100, 460, nw / 2, nl, bulk='source')
    s.wire(r1['S'], (2120, T)); s.wire(r1['D'], r2['S']); s.wire(r2['D'], r3['D']); s.wire(r3['S'], (2120, L)); s.lab(r3['G'], 'nb', left=True)
    s.wire(r1['G'], (2040, -400), (2040, -320), (2120, -320)); s.named(2120, -290, 'dp'); s.wire(r2['G'], (2040, -200), (2040, -120), (2120, -120)); s.named(2120, 100, 'vabp')
    # power-down
    for n, ty, x, y, w, gate, net in (('E1', P, 2300, -400, 4, 'en', 'vgp'), ('E4', P, 2520, -400, 4, 'en', 'vabp'), ('E2', N, 2300, 460, 2, 'enb', 'vgn'), ('E3', N, 2520, 460, 2, 'enb', 'vabn')):
        q = s.fet(n, ty, x, y, w, 0.5, bulk='source'); s.wire(q['S'], (x + 20, T if ty == P else L)); s.lab(q['G'], gate, left=True); e = (x + 20, -300 if ty == P else 360); s.wire(q['D'], e); s.lab(e, net)
    s.text(1700, -640, 'gate bias of AN and AP', 0.3); s.text(2280, -640, 'power-down switches', 0.3)
    s.lab(t['G'], 'pb', left=True); s.pinlist(-400, 200, ['pb', 'nb', 'vbnc', 'vbpc', 'en', 'enb']); s.save((-540, -700, 2720, 680))


def amp2():
    symbol('amp2', 'avdd avss in out pb nb vbnc vbpc en enb', {'in': ('l', 0, 'in'), 'out': ('r', 0, 'out'), 'avdd': ('t', -80, 'inout'), 'pb': ('t', 0, 'in'), 'vbpc': ('t', 80, 'in'), 'avss': ('b', -100, 'inout'),
           'nb': ('b', -50, 'in'), 'vbnc': ('b', 0, 'in'), 'en': ('b', 50, 'in'), 'enb': ('b', 100, 'in')}, 130, 100)
    s = Sheet('amp2', 'Output amplifier, gain 2: folded cascode + class-AB output stage')
    cap = lambda n, x, y, wl, m=1, rot=0: s.put('sky130_fd_pr/cap_mim_m3_1.sym', x, y, n, 'model=cap_mim_m3_1 W=%g L=%g MF=%d spiceprefix=X' % (*wl, m), rot=rot)
    O = s.put('ota_ab.sym', 0, 0, 'xOTA'); s.wire((-360, -40), O['inn']); s.port(-360, -40, 'in')
    p = s.fet('O1', P, 900, -40, *S['ab_op'], m=S['ab_op_m'], bulk='source'); n = s.fet('O2', N, 900, 440, *S['ab_on'], m=S['ab_on_m'], bulk='source')
    s.wire(O['vgp'], p['G']); s.named(300, -40, 'vgp'); s.wire(O['vgn'], (320, 40), (320, 440), n['G']); s.named(400, 440, 'vgn')
    s.wire(p['S'], (920, -240)); s.port(920, -240, 'avdd', 'io', 1); s.wire(p['D'], (920, 200)); s.wire((920, 200), n['D']); s.wire(n['S'], (920, 800)); s.wire((480, 200), (1500, 200)); s.port(1500, 200, 'out', 'o')
    c = cap('CP', 480, 30, S['ab_cc'], S['ab_cc_m']); s.wire((480, -40), c['c0']); r = s.rv('RP', 480, 120, *S['ab_rzp']); s.wire(c['c1'], r['M']); s.named(480, 75, 'zp'); s.wire(r['P'], (480, 200))
    c = cap('CN', 640, 370, S['ab_cc'], S['ab_cc_m'], rot=2); r = s.put('sky130_fd_pr/res_high_po.sym', 640, 270, 'RN', 'W=%g L=%g model=res_high_po spiceprefix=X mult=1' % S['ab_rzn'], rot=0); s.lab(r['B'], 'avss', left=True)
    s.wire((640, 200), r['P']); s.wire(r['M'], c['c1']); s.named(640, 320, 'zn'); s.wire(c['c0'], (640, 440))
    e = s.chain('F2', 1180, 200, S['nfb']); s.wire(e, (1180, 500)); e = s.chain('F1', 1180, 500, S['nfb']); s.wire(e, (1180, 800))
    c = cap('CF', 1360, 320, (S['cff'], S['cff'])); s.wire((1360, 200), c['c0']); s.wire(c['c1'], (1360, 490), (1180, 490)); s.wire((1180, 490), (-260, 490), (-260, 40), O['inp']); s.named(-100, 490, 'fb')
    s.wire((640, 800), (1180, 800)); s.port(640, 800, 'avss', 'io', 1)
    for k, q in (('avdd', 'avdd'), ('pb', 'pba'), ('vbpc', 'vbpc'), ('avss', 'avss'), ('nb', 'nba'), ('vbnc', 'vbnc'), ('en', 'en'), ('enb', 'enb')): s.lab(O[k], q, left=k in ('avdd', 'avss'))
    s.text(-360, 900, 'bias gating: amplifier off when en = 0', 0.3)
    i, o = s.tg('GNn', 'GNp', 0, 1100, 2, 4, 1, 'en', 'enb'); s.wire((-360, 1100), i); s.port(-360, 1100, 'nb'); q = s.fet('GN0', N, 180, 1220, 2, 0.5, bulk='source')
    s.wire(o, (320, 1100)); s.lab((320, 1100), 'nba'); s.wire(q['D'], (200, 1100)); s.lab(q['G'], 'enb', left=True); s.lab(q['S'], 'avss')
    i, o = s.tg('GPn', 'GPp', 840, 1100, 2, 4, 1, 'en', 'enb'); s.wire((520, 1100), i); s.port(520, 1100, 'pb'); q = s.fet('GP0', P, 1020, 980, 4, 0.5, bulk='source')
    s.wire(o, (1160, 1100)); s.lab((1160, 1100), 'pba'); s.wire(q['D'], (1040, 1100)); s.lab(q['G'], 'en', left=True); s.lab(q['S'], 'avdd')
    s.pinlist(-360, 560, ['vbnc', 'vbpc', 'en', 'enb']); s.save((-500, -360, 1640, 1310))


def delay(s, n, steps, y, x0=0, port=True):
    """delay line: `steps` groups of G.ND buffers; the net after group k is n_t<k>. Returns the x of the end."""
    x = x0; last = (x0 - 160, y)
    if port: s.port(*last, n)
    else: s.lab(last, n, left=True)
    for k in range(1, steps + 1):
        for i in range(G.ND):
            g = s.gate('xD%s%d_%d' % (n, k, i), 'buf_1', x, y); s.wire(last, g['A']); last = g['X']; nm = '%s_t%d' % (n, k) if i == G.ND - 1 else '%s_t%d_%d' % (n, k, i)
            e = (x + 110, y); s.wire(last, e); s.named(x + 70, y, nm); last = e; x += 170
    return last


def logic(s, name, kind, x, y, ins, out, buf=None, port=True):
    """one gate with labelled inputs; optional output buffer and port"""
    g = s.gate(name, kind, x, y)
    for p, n in ins.items(): e = (x - 130, g[p][1]); s.wire(e, g[p]); s.lab(e, n, left=True)
    o = g['Y'] if 'Y' in g else g['X']
    if buf:
        b = s.gate(buf[0], buf[1], x + 260, y); s.wire(o, b['A']); s.named(x + 150, y, out); e = (x + 420, y); s.wire(b['X'], e); s.port(*e, buf[2], 'o')
    else:
        e = (x + 130, y); s.wire(o, e); (s.port(*e, out, 'o') if port else s.lab(e, out))
    return g


def hd_dec3():
    symbol('hd_dec3', 'avdd avss a b c ' + ' '.join('t%d' % j for j in range(1, 8)), dict({'t%d' % j: ('r', 40 * (j - 4), 'out') for j in range(1, 8)}, a=('l', -40, 'in'), b=('l', 0, 'in'),
           c=('l', 40, 'in'), avdd=('t', 0, 'inout'), avss=('b', 0, 'inout')), 80, 150)
    s = Sheet('hd_dec3', '3 bits to 7 lines: t<j> high when (a b c) >= j.  Make before break: no line drops out while the bits change')
    s.text(-160, -90, 'delay lines: a leads and lags the most, c switches in the middle', 0.3)
    delay(s, 'a', 4, 0); delay(s, 'b', 3, 140); e = delay(s, 'c', 2, 280); g = s.gate('xDcx', 'buf_1', e[0] + 60, 280); s.wire(e, g['A']); q = (e[0] + 170, 280); s.wire(g['X'], q); s.lab(q, 'c_m')
    s.text(-160, 380, '_or: rises early, falls late      _and: rises late, falls early', 0.3)
    for name, kind, x, y, i1, i2, o in (('xSa_o', 'or2_1', 0, 480, 'a', 'a_t4', 'a_or'), ('xSa_a', 'and2_1', 0, 600, 'a', 'a_t4', 'a_and'), ('xSb_o', 'or2_1', 0, 720, 'b_t1', 'b_t3', 'b_or'), ('xSb_a', 'and2_1', 0, 840, 'b_t1', 'b_t3', 'b_and')):
        logic(s, name, kind, x, y, dict(A=i1, B=i2), o, port=False)
    for j, (kind, ins) in enumerate((('or3_1', dict(A='a_or', B='b_or', C='c_m')), ('or2_1', dict(A='a_or', B='b_or')), ('a21o_1', dict(A1='b_and', A2='c_m', B1='a_or')), ('buf_1', dict(A='a_t2')),
                                     ('o21a_1', dict(A1='b_or', A2='c_m', B1='a_and')), ('and2_1', dict(A='a_and', B='b_and')), ('and3_1', dict(A='a_and', B='b_and', C='c_m'))), 1):
        logic(s, 'xG%d' % j, kind, 760, 360 + 140 * j, ins, 'x%d' % j, buf=('xB%d' % j, 'buf_4', 't%d' % j))
    s.pinlist(-160, 1000, ['avdd', 'avss']); s.save((-320, -200, 2200, 1440))


def hd_filt():
    symbol('hd_filt', 'avdd avss x q', dict(x=('l', 0, 'in'), q=('r', 0, 'out'), avdd=('t', 0, 'inout'), avss=('b', 0, 'inout')), 60, 40)
    s = Sheet('hd_filt', 'Pulse filter: majority of x now, 1 and 2 steps ago'); delay(s, 'x', 2, 0)
    logic(s, 'xA', 'and2_1', 0, 180, dict(A='x', B='x_t1'), 'y', port=False); logic(s, 'xO', 'or2_1', 0, 340, dict(A='x', B='x_t1'), 'z', port=False); logic(s, 'xM', 'a21o_1', 520, 260, dict(A1='z', A2='x_t2', B1='y'), 'q')
    s.pinlist(-160, 480, ['avdd', 'avss']); s.save((-320, -120, 1180, 620))


def hd_bdrv():
    symbol('hd_bdrv', 'avdd avss b sw swb', dict(b=('l', 0, 'in'), sw=('r', -30, 'out'), swb=('r', 30, 'out'), avdd=('t', 0, 'inout'), avss=('b', 0, 'inout')), 70, 50)
    s = Sheet('hd_bdrv', 'Driver of a binary cell: same delay as the path decoder + unary cell'); e = delay(s, 'b', 2, 0)
    a = s.gate('xB1', 'buf_1', e[0] + 60, 0); b = s.gate('xB2', 'buf_4', e[0] + 230, 0); s.wire(e, a['A']); s.wire(a['X'], b['A']); s.named(e[0] + 140, 0, 'x'); g = s.gate('xG', 'a21oi_1', e[0] + 460, 0); q = (e[0] + 340, g['A1'][1])
    s.wire(b['X'], (e[0] + 320, 0), (e[0] + 320, q[1]), g['A1']); s.named(e[0] + 340, q[1], 'y'); s.lab(g['A2'], 'avdd', left=True); s.lab(g['B1'], 'avss', left=True)
    i = s.gate('xI', 'inv_1', e[0] + 700, 100); x = e[0] + 600; s.wire(g['Y'], (x, 0), (x + 260, 0)); s.port(x + 260, 0, 'sw', 'o'); s.wire((x, 0), (x, 100), i['A']); s.wire(i['Y'], (x + 260, 100)); s.port(x + 260, 100, 'swb', 'o')
    s.pinlist(-160, 140, ['avdd', 'avss']); s.save((-320, -120, x + 420, 260))


def hd_array():
    bits = ['b%d%s' % (i, z) for i in range(11, -1, -1) for z in ('', 'b')]
    symbol('hd_array', 'avdd avss vbp vcp ' + ' '.join(bits) + ' core', dict({b: ('l', -880 + 160 * (k // 2) + (-20, 20)[k % 2], 'in') for k, b in enumerate(bits)}, avdd=('t', -80, 'inout'), vbp=('t', 0, 'in'),
           vcp=('t', 80, 'in'), avss=('b', 0, 'inout'), core=('r', 0, 'out')), 150, 960)
    s = Sheet('hd_array', 'Current-cell array: 63 unary cells in snake order (d11..d6), binary cells (d5..d0), 4-bit R-2R ladder'); X = lambda j: 320 * j; Y = lambda i: 360 * i
    for i in range(8):
        J = 8 if i < 7 else 7; y = Y(i)
        for r, dy, dx, up in (('avdd', -140, -35, -80), ('vbp', -125, 0, -80), ('vcp', -110, 35, -80), ('avss', 120, 0, 80)):
            s.wire((140, y + dy), (X(J) + dx, y + dy)); s.lab((140, y + dy), r, left=True)
            for j in range(1, J + 1): s.wire((X(j) + dx, y + dy), (X(j) + dx, y + up))
        for j in range(1, J + 1):
            x = X(j); u = s.put('hd_ucell.sym', x, y, 'xU%d' % (8 * i + j)); xc = x - 130 if i % 2 == 0 or j == 8 else x - 148
            s.wire((x - 105, y - 180), (x - 105, y - 30), u['r0']); s.wire((x - 105, y + 180), (x - 105, y + 30), u['r1']); s.wire((xc, y), u['c']); s.wire(u['core'], (x + 110, y))
    R = s.put('hd_dec3.sym', -760, Y(4) - 180, 'xR'); xend = X(8) - 105
    for k, net in ((0, 'avdd'), (8, 'avss')): s.wire((140, Y(k) - 180), (xend if k == 0 else X(7) - 105, Y(k) - 180)); s.lab((140, Y(k) - 180), net, left=True)
    for j in range(1, 8):
        a = R['t%d' % j]; ch = -600 + 50 * min(j, 8 - j); s.wire(a, (ch, a[1]), (ch, Y(j) - 180), (xend, Y(j) - 180)); s.named(-300, Y(j) - 180, 'r%d' % j)
    # column lines: c<j> for the even rows, inverted and in reverse order (cb) for the odd rows
    K = s.put('hd_dec3.sym', -760, -520, 'xK', flip=1, rot=2)
    for j in range(1, 8):
        a = K['t%d' % j]; s.wire(a, (X(j) - 130, a[1]), (X(j) - 130, Y(6))); s.named(X(j) - 130, -300, 'c%d' % j)
        s.wire((X(j) - 148, -240), (X(j) - 148, Y(7) if j <= 7 else Y(5))); s.lab((X(j) - 148, -240), 'cb%d' % (8 - j), left=True)
        v = s.gate('xIC%d' % j, 'inv_2', 320 * j, -760); s.lab(v['A'], 'c%d' % j, left=True); s.lab(v['Y'], 'cb%d' % j)
    s.wire((X(8) - 130, -260), (X(8) - 130, Y(6))); s.lab((X(8) - 130, -260), 'avss')
    for p, n in zip('abc', ('b11', 'b10', 'b9')): s.wire((-980, R[p][1]), R[p]); s.port(-980, R[p][1], n)
    for d in (R, K): s.lab(d['avdd'], 'avdd'); s.lab(d['avss'], 'avss')
    s.text(-1700, -1130, 'column code: XOR with the lowest row bit makes every second row count backwards', 0.35)
    for k, (p, n) in enumerate(zip('abc', ('b8', 'b7', 'b6'))):
        y = -1000 + 130 * k; g = s.gate('xX%d' % k, 'xor2_1', -1500, y); f = s.put('hd_filt.sym', -1280, y, 'xF%d' % k); s.wire(g['X'], f['x']); s.named(-1400, y, 'x%d' % k)
        s.wire((-1700, g['A'][1]), g['A']); s.port(-1700, g['A'][1], n); s.lab(g['B'], 'b9', left=True); s.lab(f['avdd'], 'avdd'); s.lab(f['avss'], 'avss'); s.lab(f['q'], 'k%d' % k); s.lab(K[p], 'k%d' % k, left=True)
    yb = Y(7) + 260; xr = X(8) + 220
    for j in range(1, 9): s.wire((X(j) + 110, 0), (X(j) + 110, yb))
    s.wire((X(1) + 110, yb), (xr, yb), (xr, 20), (4800, 20)); s.port(4800, 20, 'core', 'o'); s.named(xr + 60, 20, 'core')
    xc = 3650; D = s.put('r2r4.sym', 4420, 1000, 'xLAD'); s.lab(D['avss'], 'avss'); xd = xc + 300; s.wire((xd, 20), (xd, D['n0'][1]), D['n0'])
    for k, (b, nu) in enumerate(((5, 2), (4, 1), (3, 1), (2, 1), (1, 1), (0, 1))):
        c = s.put('cs_cell.sym', xc, 200 + 300 * k, 'xB%d' % b, 'nu=%d' % nu); d = s.put('hd_bdrv.sym', xc - 300, 200 + 300 * k, 'xD%d' % b); s.wire((xc - 520, d['b'][1]), d['b']); s.port(xc - 520, d['b'][1], 'b%d' % b); s.lab(d['avdd'], 'avdd'); s.lab(d['avss'], 'avss')
        for p, q, n in (('sw', 'sw', 's%d'), ('swb', 'swb', 's%db')): s.wire(d[q], c[p]); s.named(xc - 170, c[p][1], n % b)
        for p in ('avdd', 'vbp', 'vcp'): q = (c[p][0], c[p][1]); s.lab(q, p, left=p == 'avdd') if p != 'vbp' else (s.wire(q, (q[0], q[1] - 30)), s.lab((q[0], q[1] - 30), p))
        s.lab(c['dump'], 'avss')
        if b > 3: s.wire(c['out'], (xd, c['out'][1]))
        else: ch = xd + 60 * (4 - b); n = D['n%d' % (4 - b)]; s.wire(c['out'], (ch, c['out'][1]), (ch, n[1]), n)
    s.pinlist(-980, 1700, ['avdd', 'avss', 'vbp', 'vcp']); s.text(-980, 1880, 'not used inside:', 0.3); s.pinlist(-980, 1950, ['b%db' % i for i in range(11, -1, -1)])
    s.save((-1900, -1220, 4960, yb + 100))


if __name__ == '__main__':
    os.chdir(H); V.hd_ls(); V.cs_cell(); V.r2r4(); hd_dec3(); hd_filt(); hd_bdrv(); V.hd_ucell(); V.ota('ota_ref', 'r'); ota_ab(); V.hd_ref(); amp2(); V.hd_bias(); hd_array(); V.hybrid12(); print('done')
