#!/usr/bin/env python3
"""Draws hybrid12 v2 as xschem sheets. Sheets that did not change in structure are drawn by the v1 script with the v2 sizes;
new here: ota_ab (first stage with class-AB level shift), amp2, and for the 7+1+4 split hd_array, hd_dec4, hd_ucell.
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


if __name__ == '__main__':
    os.chdir(H); V.hd_ls(); V.cs_cell(); V.r2r4(); V.hd_dec3(); V.hd_ucell(); V.ota('ota_ref', 'r'); ota_ab(); V.hd_ref(); amp2(); V.hd_bias(); V.hd_array(); V.hybrid12(); print('done')
