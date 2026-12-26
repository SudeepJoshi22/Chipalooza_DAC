#!/usr/bin/env python3
"""Draws the current-steering DAC (hybrid12) as wired xschem sheets, one per cell. Every size comes from gen_netlist.py
(tables DEV and S); instance, net and pin names are those of hybrid12_ref.spice.   Check with compare_ref.py.
Run:  scripts/dk.sh designs/hybrid 'python3 gen_sch.py'      It overwrites the .sch/.sym files, also hand edits."""
import importlib.util, os, sys
import gen_netlist as G
H = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('h66', H + '/../hybrid66/gen_sch.py'); B = importlib.util.module_from_spec(_s); _s.loader.exec_module(B)
S, DEV = G.S, G.DEV; P, N = 'pfet_g5v0d10v5', 'nfet_g5v0d10v5'
VERSION = 'v {xschem version=3.4.8 file_version=1.2}'


class Sheet(B.Sheet):
    def put(s, sym, x, y, name, props='', flip=0, rot=0):
        s.b.append('C {%s} %g %g %d %d {name=%s%s}' % (sym, x, y, rot, flip, name, ' ' + props if props else ''))
        out = {}
        for k, (a, b) in B.pins_of(sym).items():
            if flip: a = -a
            for _ in range(rot): a, b = -b, a
            out[k] = (x + a, y + b)
        return out

    def fet(s, name, model, x, y, W, L, m=1, flip=0, bulk='label'):
        """bulk: label = avdd/avss label beside the device, source = tied to source, '' = left to the caller"""
        p = s.put('sky130_fd_pr/%s.sym' % model, x, y, name, 'L=%g W=%g nf=1 mult=%s model=%s spiceprefix=X\n' % (L, W, m, model) +
                  'ad="\'int((nf+1)/2) * W/nf * 0.29\'" pd="\'2*int((nf+1)/2) * (W/nf + 0.29)\'"\n'
                  'as="\'int((nf+2)/2) * W/nf * 0.29\'" ps="\'2*int((nf+2)/2) * (W/nf + 0.29)\'"\nnrd=0 nrs=0 sa=0 sb=0 sd=0', flip=flip)
        if bulk == 'source': s.wire(p['B'], p['S'])
        elif bulk == 'label':
            q = (p['B'][0] + (-90 if flip else 90), p['B'][1]); s.wire(p['B'], q); s.lab(q, 'avdd' if model == P else 'avss', left=bool(flip))
        return p

    def rv(s, name, x, y, W, L):                                     # vertical resistor, first terminal on top
        p = s.put('sky130_fd_pr/res_high_po.sym', x, y, name, 'W=%g L=%g model=res_high_po spiceprefix=X mult=1' % (W, L), rot=2)
        s.lab(p['B'], 'avss'); return p

    def chain(s, name, x, y, n):                                     # n unit resistors downwards from (x, y); returns the end
        for k in range(n):
            r = s.rv('R%s_%d' % (name, k), x, y + 30, *DEV['runit']); y += 60
        return (x, y)

    def gate(s, name, kind, x, y):
        return s.put('sky130_stdcells/%s.sym' % kind, x, y, name, 'VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__')

    def tg(s, n, p_, x, y, wn, wp, m, en, enb):
        """pass gate, signal left (sources) to right (drains); returns (left contact, right contact)"""
        a = s.fet(p_, P, x, y - 80, wp, 0.5, m, flip=1); b = s.fet(n, N, x, y + 80, wn, 0.5, m, flip=1)
        s.wire(a['D'], b['D']); xx = x - 160
        s.wire(a['S'], (x - 20, y - 140), (xx, y - 140), (xx, y + 140), (x - 20, y + 140), b['S'])
        s.lab(a['G'], enb); s.lab(b['G'], en); return (xx, y), (x - 20, y)

    def pinlist(s, x, y, names, kind='i'):
        for i, n in enumerate(names): s.port(x, y + 40 * i, n, 'io' if n[:2] in ('av', 'dv') else kind, 1 if n[:2] in ('av', 'dv') else 0)


def symbol(name, order, sides, w, h, params=''):
    """box symbol whose pins are written in the given order (= netlist order). sides: pin -> (side, offset, direction)"""
    b = [VERSION, 'G {}', 'K {type=subcircuit\nformat="@name @pinlist @symname%s"\ntemplate="name=x1%s"}' % (
        ''.join(' %s=@%s' % (k, k) for k in params.split()), ''.join(' %s=1' % k for k in params.split())), 'V {}', 'S {}', 'E {}',
        'P 4 5 %g %g %g %g %g %g %g %g %g %g {}' % (-w, -h, w, -h, w, h, -w, h, -w, -h),
        'T {@symname} 0 %g 0 0 %g %g {hcenter=true vcenter=true}' % ((20, 0.2, 0.2) if w <= 60 else (0, 0.3, 0.3)), 'T {@name} %g %g 0 0 0.2 0.2 {}' % (w + 6, h - 2)]
    if params: b.append('T {%s=@%s} 0 22 0 0 0.2 0.2 {hcenter=true vcenter=true}' % (params, params))
    for n in order.split():
        side, o, d = sides[n]
        x, y = {'l': (-w - 20, o), 'r': (w + 20, o), 't': (o, -h - 20), 'b': (o, h + 20)}[side]
        i, j = {'l': (-w, o), 'r': (w, o), 't': (o, -h), 'b': (o, h)}[side]
        b.append('B 5 %g %g %g %g {name=%s dir=%s }' % (x - 2.5, y - 2.5, x + 2.5, y + 2.5, n, d)); b.append('L 4 %g %g %g %g {}' % (x, y, i, j))
        b.append({'l': 'T {%s} %g %g 0 0 0.2 0.2 {}' % (n, -w + 5, o - 6), 'r': 'T {%s} %g %g 0 1 0.2 0.2 {}' % (n, w - 5, o - 6),
                  't': 'T {%s} %g %g 0 0 0.2 0.2 {hcenter=true}' % (n, o, -h + 5), 'b': 'T {%s} %g %g 0 0 0.2 0.2 {hcenter=true}' % (n, o, h - 18)}[side])
    open(name + '.sym', 'w').write('\n'.join(b) + '\n')


def cs_cell():
    symbol('cs_cell', 'avdd vbp vcp sw swb out dump', dict(avdd=('t', -50, 'inout'), vbp=('t', 0, 'in'), vcp=('t', 50, 'in'), sw=('l', -30, 'in'), swb=('l', 30, 'in'),
           out=('r', -30, 'out'), dump=('r', 30, 'inout')), 80, 70, 'nu')
    s = Sheet('cs_cell', 'Current cell, weight nu: source pair, cascode, switch pair'); m = '"\'nu\'"'
    a = s.fet('S1', P, 0, 0, *DEV['src'], m=m, bulk='source'); b = s.fet('S2', P, 0, 160, *DEV['src'], m=m); c = s.fet('C', P, 0, 320, *DEV['casc'], m=m)
    A = s.fet('A', P, -120, 480, *DEV['sw'], m=m, bulk=''); Z = s.fet('B', P, 160, 480, *DEV['sw'], m=m, flip=1, bulk='')
    s.wire((20, -100), a['S']); s.port(20, -100, 'avdd', 'io', 1); s.wire(a['D'], b['S']); s.named(20, 80, 'x1'); s.wire(b['D'], c['S']); s.named(20, 240, 'x2')
    s.wire((-240, 0), a['G']); s.port(-240, 0, 'vbp'); s.wire((-80, 0), (-80, 160), b['G']); s.wire((-240, 320), c['G']); s.port(-240, 320, 'vcp')
    s.wire(c['D'], (20, 410)); s.wire(A['S'], (-100, 410), (140, 410), Z['S']); s.named(60, 410, 'p')
    s.wire(A['B'], Z['B']); s.lab((20, 480), 'avdd')
    s.wire((-240, 480), A['G']); s.port(-240, 480, 'sw'); s.wire(Z['G'], (260, 480)); s.port(260, 480, 'swb', 'i', 1)
    s.wire(A['D'], (-100, 580)); s.port(-100, 580, 'out', 'o'); s.wire(Z['D'], (140, 580)); s.port(140, 580, 'dump', 'io')
    s.text(220, 0, 'S1 + S2 = one source device, twice the length', 0.25); s.text(220, 390, 'sw low: current to out.  swb low: current to dump', 0.25)
    s.save((-400, -220, 900, 660))


def r2r4():
    symbol('r2r4', 'n0 n1 n2 n3 n4 avss', dict({'n%d' % k: ('l', -120 + 60 * k, 'inout') for k in range(5)}, avss=('b', 0, 'inout')), 100, 160)
    s = Sheet('r2r4', 'R-2R ladder: current into n0..n4 counts 1, 1/2, 1/4, 1/8, 1/16 at n0')
    for k in range(5):
        x = 360 * k; s.port(x, -140, 'n%d' % k, 'io', 1); s.wire((x, -140), (x, 60))
        e = s.chain('L%d' % k if k < 4 else 'T', x, 60, 2 if k < 4 else 1); s.wire(e, (x, 260))
        if k < 4:
            r = s.put('sky130_fd_pr/res_high_po.sym', x + 180, 0, 'RS%d_0' % k, 'W=%g L=%g model=res_high_po spiceprefix=X mult=1' % DEV['runit'], rot=1)
            s.lab(r['B'], 'avss'); s.wire((x, 0), r['M']); s.wire(r['P'], (x + 360, 0))
    s.wire((0, 260), (1440, 260)); s.port(0, 260, 'avss', 'io', 1)
    s.text(0, 290, 'all 13 resistors are the same unit, 12.78 kohm; 2 R is two units in series', 0.25); s.save((-160, -270, 1640, 360))


def hd_ls():
    symbol('hd_ls', 'avdd avss dvdd d q qb', dict(avdd=('t', -30, 'inout'), dvdd=('t', 30, 'inout'), avss=('b', 0, 'inout'), d=('l', 0, 'in'), q=('r', -20, 'out'), qb=('r', 20, 'out')), 60, 40)
    s = Sheet('hd_ls', 'Level shifter 1.8 V to 3.3 V, both polarities')
    l = s.put('lsbuflv2hv_1.sym', 0, 0, 'xL', 'LVPWR=dvdd VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__')
    a = s.gate('xI1', 'inv_2', 200, 0); b = s.gate('xI2', 'inv_2', 420, 0)
    s.wire((-160, 0), l['A']); s.port(-160, 0, 'd'); s.wire(l['X'], a['A']); s.named(90, 0, 'x'); s.wire(a['Y'], b['A']); s.wire(b['Y'], (560, 0)); s.port(560, 0, 'q', 'o')
    s.wire((310, 0), (310, 100), (560, 100)); s.port(560, 100, 'qb', 'o'); s.pinlist(-160, 100, ['avdd', 'dvdd', 'avss']); s.save((-300, -180, 700, 230))


def hd_dec3():
    symbol('hd_dec3', 'avdd avss a b c ' + ' '.join('t%d' % j for j in range(1, 8)), dict({'t%d' % j: ('r', 40 * (j - 4), 'out') for j in range(1, 8)}, a=('l', -40, 'in'), b=('l', 0, 'in'),
           c=('l', 40, 'in'), avdd=('t', 0, 'inout'), avss=('b', 0, 'inout')), 80, 150)
    s = Sheet('hd_dec3', '3 bits to 7 lines: t<j> high when (a b c) >= j'); X = dict(a=0, b=40, c=80); last = {}
    for j, (kind, pins) in enumerate([('or3_1', 'A=a B=b C=c'), ('or2_1', 'A=a B=b'), ('a21o_1', 'A1=b A2=c B1=a'), ('buf_1', 'A=a'), ('o21a_1', 'A1=b A2=c B1=a'), ('and2_1', 'A=a B=b'), ('and3_1', 'A=a B=b C=c')], 1):
        y = 160 * j; g = s.gate('xG%d' % j, kind, 280, y); q = s.gate('xB%d' % j, 'buf_4', 480, y)
        for e in pins.split(): k, n = e.split('='); s.wire((X[n], g[k][1]), g[k]); last[n] = g[k][1]
        o = g.get('X'); s.wire(o, q['A']); s.named(400, y, 'x%d' % j); s.wire(q['X'], (620, y)); s.port(620, y, 't%d' % j, 'o')
    for n, y in (('a', 0), ('b', 30), ('c', 60)): s.port(-120, y, n); s.wire((-120, y), (X[n], y), (X[n], last[n]))
    s.pinlist(-120, 1200, ['avdd', 'avss']); s.save((-240, -120, 760, 1290))


def hd_ucell():
    symbol('hd_ucell', 'avdd avss vbp vcp r0 c r1 core', dict(avdd=('t', -35, 'inout'), vbp=('t', 0, 'in'), vcp=('t', 35, 'in'), avss=('b', 0, 'inout'), r0=('l', -30, 'in'), c=('l', 0, 'in'),
           r1=('l', 30, 'in'), core=('r', 0, 'out')), 60, 60)
    s = Sheet('hd_ucell', 'Unary cell (64 LSB): on when r1 OR (r0 AND c)')
    g = s.gate('xG', 'a21oi_1', 0, 0); i = s.gate('xI', 'inv_1', 280, 60); c = s.put('cs_cell.sym', 580, 30, 'xC', 'nu=4')
    for k, n in (('A1', 'r0'), ('A2', 'c'), ('B1', 'r1')): s.wire((-200, g[k][1]), g[k]); s.port(-200, g[k][1], n)
    s.wire(g['Y'], c['sw']); s.named(120, 0, 'swn'); s.wire((180, 0), (180, 60), i['A']); s.wire(i['Y'], c['swb']); s.named(380, 60, 'swp')
    for k, y in (('avdd', -140), ('vbp', -180), ('vcp', -220)): s.wire(c[k], (c[k][0], y), (-200, y)); s.port(-200, y, k, 'io' if k == 'avdd' else 'i', 1 if k == 'avdd' else 0)
    s.wire(c['out'], (800, 0)); s.port(800, 0, 'core', 'o'); s.wire(c['dump'], (720, 60), (720, 180), (-200, 180)); s.port(-200, 180, 'avss', 'io', 1)
    s.save((-340, -350, 940, 250))


def ota(name, k):
    g = lambda x: S['%s_%s' % (k, x)]; nw, nl = S['nmir']; pw, pl = S['pmir']
    symbol(name, 'avdd avss inp inn out pb nb vbnc vbpc en', dict(inn=('l', -40, 'in'), inp=('l', 40, 'in'), out=('r', 0, 'out'), avdd=('t', -60, 'inout'), pb=('t', 0, 'in'), vbpc=('t', 60, 'in'),
           avss=('b', -75, 'inout'), nb=('b', -25, 'in'), vbnc=('b', 25, 'in'), en=('b', 75, 'in')), 110, 80)
    s = Sheet(name, 'Folded-cascode amplifier, PMOS input (%s)' % ('output amplifier, first stage' if k == 'b' else 'reference servo'))
    t = s.fet('0', P, -20, -400, pw, pl, g('tail_m'), bulk='source'); a = s.fet('1', P, -180, -200, *g('in'), m=g('in_m'), bulk='source'); b = s.fet('2', P, 180, -200, *g('in'), m=g('in_m'), flip=1, bulk='source')
    M = {}
    for n1, n2, ty, y, wl, m, bk in (('7', '8', P, -400, g('pmir'), 1, 'source'), ('9', '10', P, -240, g('pcas'), 1, 'label'), ('5', '6', N, 0, g('ncas'), 1, 'label'), ('3', '4', N, 260, (nw, nl), g('sink_m'), 'source')):
        M[n1] = s.fet(n1, ty, 620, y, *wl, m=m, flip=1, bulk=bk); M[n2] = s.fet(n2, ty, 980, y, *wl, m=m, bulk=bk); s.wire(M[n1]['G'], M[n2]['G'])
    e = s.fet('E', P, 1260, -300, 4, 0.5, bulk='source'); xl, xr, xe = 600, 1000, 1280
    s.wire((0, -500), (xe, -500)); s.port(0, -500, 'avdd', 'io', 1); s.wire((480, 400), (xr, 400)); s.port(480, 400, 'avss', 'io', 1)
    for q in (t, M['7'], M['8'], e): s.wire(q['S'], (q['S'][0], -500))
    for q in (M['3'], M['4']): s.wire(q['S'], (q['S'][0], 400))
    s.wire(t['D'], (0, -300)); s.wire(a['S'], (-160, -300), (160, -300), b['S']); s.named(60, -300, 'tail')
    s.wire((-400, -200), a['G']); s.port(-400, -200, 'inp'); s.wire(b['G'], (260, -200), (260, -60), (-400, -60)); s.port(-400, -60, 'inn')
    s.wire(a['D'], (-160, 100), (xl, 100)); s.wire(b['D'], (160, 150), (xr, 150)); s.named(-60, 100, 'f1'); s.named(260, 150, 'f2')
    for u, d in (('7', '9'), ('8', '10'), ('9', '5'), ('10', '6')): s.wire(M[u]['D'], M[d]['S' if d in ('9', '10') else 'D'])
    s.wire(M['5']['S'], M['3']['D']); s.wire(M['6']['S'], M['4']['D']); s.named(xl, -330, 'z1'); s.named(xr, -330, 'z2')
    s.wire((xl, -120), (440, -120), (440, -320), (800, -320), (800, -400)); s.named(520, -120, 'y1')
    for y, n in ((-240, 'vbpc'), (0, 'vbnc'), (260, 'nb')): s.wire((800, y), (800, y - 30)); s.lab((800, y - 30), n)
    s.wire((xr, -120), (1420, -120)); s.port(1420, -120, 'out', 'o'); s.wire(e['D'], (xe, -120)); s.lab(e['G'], 'en', left=True); s.lab(t['G'], 'pb', left=True)
    s.pinlist(-400, 200, ['pb', 'nb', 'vbnc', 'vbpc', 'en']); s.save((-540, -620, 1540, 470))


def hd_ref():
    symbol('hd_ref', 'avdd avss vrefh selav_b selex selex_b en pb nb vbnc vbpc vcp vbp fb', dict(vrefh=('l', -80, 'inout'), selav_b=('l', -40, 'in'), selex=('l', 0, 'in'), selex_b=('l', 40, 'in'), en=('l', 80, 'in'),
           vbp=('r', -40, 'out'), fb=('r', 40, 'out'), avdd=('t', -80, 'inout'), pb=('t', 0, 'in'), vbpc=('t', 80, 'in'), avss=('b', -90, 'inout'), nb=('b', -30, 'in'), vbnc=('b', 30, 'in'), vcp=('b', 90, 'in')), 150, 120)
    s = Sheet('hd_ref', 'Reference: select avdd or vrefh, halve it, servo sets vbp so that %d units x %d R = vref/2' % (S['mref'], S['nref']))
    i, o = s.tg('SXn', 'SXp', -400, -200, 20, 20, 4, 'selex', 'selex_b'); s.wire((-720, -200), i); s.port(-720, -200, 'vrefh', 'io', 1)
    a = s.fet('SA', P, -120, -400, 20, 0.5, 4, bulk='source'); s.wire(a['S'], (-100, -500)); s.port(-100, -500, 'avdd', 'io', 1); s.lab(a['G'], 'selav_b', left=True)
    s.wire(o, (-100, -200)); s.wire(a['D'], (-100, -160)); s.named(-240, -200, 'vtop')
    e = s.chain('D2', -100, -160, S['ndiv']); s.wire(e, (-100, 360)); e = s.chain('D1', -100, 360, S['ndiv']); s.wire(e, (-100, 920))
    O = s.put('ota_ref.sym', 300, 380, 'xO'); s.wire((-100, 340), O['inn']); s.named(60, 340, 'vr')
    c = s.put('cs_cell.sym', 940, 200, 'xC', 'nu=%d' % S['mref']); s.wire(O['out'], (540, 380), (540, 40), (1300, 40)); s.wire(c['vbp'], (940, 40)); s.port(1300, 40, 'vbp', 'o')
    s.lab(c['avdd'], 'avdd', left=True); s.lab(c['vcp'], 'vcp'); s.lab(c['sw'], 'avss', left=True); s.lab(c['swb'], 'avdd', left=True); s.lab(c['dump'], 'avss')
    s.wire(c['out'], (1160, 170), (1160, 560), (1160, 600)); s.wire((1300, 560), (100, 560), (100, 420), O['inp']); s.port(1300, 560, 'fb', 'o'); s.named(700, 560, 'fb')
    e = s.chain('F', 1160, 600, S['nref']); s.wire(e, (1160, 920)); s.wire((-240, 920), (1160, 920)); s.port(-240, 920, 'avss', 'io', 1)
    for k in ('avdd', 'pb', 'vbpc'): s.lab(O[k], k, left=k == 'avdd')
    for k in ('avss', 'nb', 'vbnc', 'en'): s.lab(O[k], k, left=k == 'avss')
    s.pinlist(-720, 100, ['selav_b', 'selex', 'selex_b', 'en', 'pb', 'nb', 'vbnc', 'vbpc', 'vcp']); s.save((-880, -620, 1440, 990))


def amp2():
    symbol('amp2', 'avdd avss in out pb nb vbnc vbpc en enb', {'in': ('l', 0, 'in'), 'out': ('r', 0, 'out'), 'avdd': ('t', -80, 'inout'), 'pb': ('t', 0, 'in'), 'vbpc': ('t', 80, 'in'), 'avss': ('b', -100, 'inout'),
           'nb': ('b', -50, 'in'), 'vbnc': ('b', 0, 'in'), 'en': ('b', 50, 'in'), 'enb': ('b', 100, 'in')}, 130, 100)
    s = Sheet('amp2', 'Output amplifier, gain 2: folded cascode, class-A output stage, Miller compensation')
    O = s.put('ota_buf.sym', 0, 0, 'xOTA'); s.wire((-360, -40), O['inn']); s.port(-360, -40, 'in')
    p = s.fet('O1', P, 760, 0, *S['o_p'], m=S['o_p_m'], bulk='source'); n = s.fet('O2', N, 760, 320, *S['o_sink'], m=S['o_sink_m'], bulk='source')
    s.wire(O['out'], p['G']); s.named(260, 0, 'vo1'); s.wire((780, -240), p['S']); s.port(780, -240, 'avdd', 'io', 1); s.wire(p['D'], (780, 220), n['D']); s.wire(n['S'], (780, 800)); s.lab(n['G'], 'nba', left=True)
    c = s.put('sky130_fd_pr/cap_mim_m3_1.sym', 480, 70, 'CC', 'model=cap_mim_m3_1 W=%g L=%g MF=%d spiceprefix=X' % (*S['cc'], S['cc_m'])); s.wire((480, 0), c['c0'])
    r = s.rv('RZ', 480, 160, *S['rz']); s.wire(c['c1'], r['M']); s.named(480, 115, 'zc'); s.wire(r['P'], (480, 220), (1260, 220)); s.port(1260, 220, 'out', 'o')
    e = s.chain('F2', 1080, 220, S['nfb']); s.wire(e, (1080, 500)); e = s.chain('F1', 1080, 500, S['nfb']); s.wire(e, (1080, 800)); s.wire((1080, 480), (-220, 480), (-220, 40), O['inp']); s.named(300, 480, 'fb')
    s.wire((640, 800), (1080, 800)); s.port(640, 800, 'avss', 'io', 1)
    for k, q in (('avdd', 'avdd'), ('pb', 'pba'), ('vbpc', 'vbpc'), ('avss', 'avss'), ('nb', 'nba'), ('vbnc', 'vbnc'), ('en', 'en')): s.lab(O[k], q, left=k in ('avdd', 'avss'))
    s.text(-360, 900, 'bias gating: amplifier off when en = 0', 0.3)
    i, o = s.tg('GNn', 'GNp', 0, 1100, 2, 4, 1, 'en', 'enb'); s.wire((-360, 1100), i); s.port(-360, 1100, 'nb'); q = s.fet('GN0', N, 180, 1220, 2, 0.5, bulk='source')
    s.wire(o, (320, 1100)); s.lab((320, 1100), 'nba'); s.wire(q['D'], (200, 1100)); s.lab(q['G'], 'enb', left=True); s.lab(q['S'], 'avss')
    i, o = s.tg('GPn', 'GPp', 840, 1100, 2, 4, 1, 'en', 'enb'); s.wire((520, 1100), i); s.port(520, 1100, 'pb'); q = s.fet('GP0', P, 1020, 980, 4, 0.5, bulk='source')
    s.wire(o, (1160, 1100)); s.lab((1160, 1100), 'pba'); s.wire(q['D'], (1040, 1100)); s.lab(q['G'], 'en', left=True); s.lab(q['S'], 'avdd')
    s.pinlist(-360, 200, ['vbnc', 'vbpc', 'en', 'enb']); s.save((-500, -360, 1400, 1310))


def hd_bias():
    symbol('hd_bias', 'avdd avss ibias en enb nb pb vbnc vbpc vcp', dict(ibias=('l', 0, 'in'), avdd=('t', 0, 'inout'), avss=('b', -50, 'inout'), en=('b', 0, 'in'), enb=('b', 50, 'in'),
           **{n: ('r', 40 * (i - 2), 'out') for i, n in enumerate(('nb', 'pb', 'vbnc', 'vbpc', 'vcp'))}), 100, 110)
    s = Sheet('hd_bias', 'Bias: ibias (10 uA into the pin) to mirror lines nb, pb and cascode voltages'); nw, nl = S['nmir']; pw, pl = S['pmir']; T, L = -400, 480
    x1, xe, x2, x3, x4 = 760, 1000, 1240, 1520, 1800; xo = 2100
    f = lambda n, ty, x, y, w, l: s.fet(n, ty, x, y, w, l, bulk='source')
    b0 = f('B0', N, 0, 300, nw, nl); e3 = f('E3', N, 520, 300, 2, 0.5); b1 = f('B1', N, x1, 300, nw, nl); b2 = f('B2', N, x2, 300, nw / 2, nl); b3 = f('B3', N, x3, 300, nw / 2, nl); b4 = f('B4', N, x4, 300, *S['d_bnc'])
    p1 = f('P1', P, x1, -200, pw, pl); e4 = f('E4', P, xe, -200, 2, 0.5); p2 = f('P2', P, x2, -200, *S['d_bpc']); p3 = f('P3', P, x3, -200, *S['d_vcp']); p4 = f('P4', P, x4, -200, pw / 2, pl)
    s.wire((x1 - 120, T), (x4 + 20, T)); s.port(x1 - 120, T, 'avdd', 'io', 1); s.wire((-60, L), (x4 + 20, L)); s.port(-60, L, 'avss', 'io', 1)
    for q in (p1, e4, p2, p3, p4): s.wire(q['S'], (q['S'][0], T))
    for q in (b0, e3, b1, b2, b3, b4): s.wire(q['S'], (q['S'][0], L))
    i, o = s.tg('E1', 'E2', 340, 100, 5, 5, 1, 'en', 'enb'); s.wire((-200, 100), i); s.port(-200, 100, 'ibias'); s.wire(b0['D'], (20, 100)); s.wire(b0['G'], (-60, 300), (-60, 200), (20, 200))
    s.wire(o, (640, 100), (640, 420), (xo, 420)); s.port(xo, 420, 'nb', 'o'); s.wire(e3['D'], (540, 100)); s.lab(e3['G'], 'enb', left=True); s.lab(e4['G'], 'en', left=True)
    for q in (b1, b2, b3): s.wire(q['G'], (q['G'][0], 420))
    for u, d in ((p1, b1), (p2, b2), (p3, b3), (p4, b4)): s.wire(u['D'], d['D'])
    for q in (p1, p2, p3): x = q['D'][0]; s.wire(q['G'], (x - 80, -200), (x - 80, -110), (x, -110))
    x = b4['D'][0]; s.wire(b4['G'], (x - 80, 300), (x - 80, 220), (x, 220))
    s.wire((x1 + 20, -60), (xo, -60)); s.port(xo, -60, 'pb', 'o'); s.wire(e4['D'], (xe + 20, -60)); s.wire(p4['G'], (x4 - 60, -200), (x4 - 60, -60))
    for x, y, n in ((x2 + 20, 20, 'vbpc'), (x3 + 20, 80, 'vcp'), (x4 + 20, 140, 'vbnc')): s.wire((x, y), (xo, y)); s.port(xo, y, n, 'o')
    s.pinlist(-200, -200, ['en', 'enb']); s.save((-340, -520, 2240, 560))


def hd_array():
    bits = ['b%d%s' % (i, z) for i in range(11, -1, -1) for z in ('', 'b')]
    symbol('hd_array', 'avdd avss vbp vcp ' + ' '.join(bits) + ' core', dict({b: ('l', -880 + 160 * (k // 2) + (-20, 20)[k % 2], 'in') for k, b in enumerate(bits)}, avdd=('t', -80, 'inout'), vbp=('t', 0, 'in'),
           vcp=('t', 80, 'in'), avss=('b', 0, 'inout'), core=('r', 0, 'out')), 150, 960)
    s = Sheet('hd_array', 'Current-cell array: 63 unary cells (d11..d6), binary cells (d5..d0), 4-bit R-2R ladder'); X = lambda j: 320 * j; Y = lambda i: 360 * i
    for i in range(8):
        J = 8 if i < 7 else 7; y = Y(i)
        for r, dy, dx, up in (('avdd', -140, -35, -80), ('vbp', -125, 0, -80), ('vcp', -110, 35, -80), ('avss', 120, 0, 80)):
            s.wire((140, y + dy), (X(J) + dx, y + dy)); s.lab((140, y + dy), r, left=True)
            for j in range(1, J + 1): s.wire((X(j) + dx, y + dy), (X(j) + dx, y + up))
        for j in range(1, J + 1):
            x = X(j); u = s.put('hd_ucell.sym', x, y, 'xU%d' % (8 * i + j))
            s.wire((x - 105, y - 180), (x - 105, y - 30), u['r0']); s.wire((x - 105, y + 180), (x - 105, y + 30), u['r1']); s.wire((x - 130, y), u['c']); s.wire(u['core'], (x + 110, y))
    # row lines: r<i> is the lower line of row i-1 and the upper line of row i
    R = s.put('hd_dec3.sym', -760, Y(4) - 180, 'xR'); xend = X(8) - 105
    for k, net in ((0, 'avdd'), (8, 'avss')): s.wire((140, Y(k) - 180), (xend if k == 0 else X(7) - 105, Y(k) - 180)); s.lab((140, Y(k) - 180), net, left=True)
    for j in range(1, 8):
        a = R['t%d' % j]; ch = -600 + 50 * min(j, 8 - j); s.wire(a, (ch, a[1]), (ch, Y(j) - 180), (xend, Y(j) - 180)); s.named(-300, Y(j) - 180, 'r%d' % j)
    # column lines
    K = s.put('hd_dec3.sym', -760, -520, 'xK', flip=1, rot=2)
    for j in range(1, 8): a = K['t%d' % j]; s.wire(a, (X(j) - 130, a[1]), (X(j) - 130, Y(7))); s.named(X(j) - 130, -300, 'c%d' % j)
    s.wire((X(8) - 130, -260), (X(8) - 130, Y(6))); s.lab((X(8) - 130, -260), 'avss')
    for d, b in ((R, 'b11 b10 b9'), (K, 'b8 b7 b6')):
        for p, n in zip('abc', b.split()): s.wire((-980, d[p][1]), d[p]); s.port(-980, d[p][1], n)
        s.lab(d['avdd'], 'avdd'); s.lab(d['avss'], 'avss')
    yb = Y(7) + 260; xr = X(8) + 220
    for j in range(1, 9): s.wire((X(j) + 110, 0), (X(j) + 110, yb))
    s.wire((X(1) + 110, yb), (xr, yb), (xr, 20), (4800, 20)); s.port(4800, 20, 'core', 'o'); s.named(xr + 60, 20, 'core')
    # binary cells and ladder
    xc = 3500; D = s.put('r2r4.sym', 4320, 1000, 'xLAD'); s.lab(D['avss'], 'avss'); xd = xc + 300; s.wire((xd, 20), (xd, D['n0'][1]), D['n0'])
    for k, (b, nu) in enumerate(((5, 2), (4, 1), (3, 1), (2, 1), (1, 1), (0, 1))):
        c = s.put('cs_cell.sym', xc, 200 + 300 * k, 'xB%d' % b, 'nu=%d' % nu)
        for p, n in (('sw', 'b%db' % b), ('swb', 'b%d' % b)): s.wire((xc - 240, c[p][1]), c[p]); s.port(xc - 240, c[p][1], n)
        for p in ('avdd', 'vbp', 'vcp'): q = (c[p][0], c[p][1]); s.lab(q, p, left=p == 'avdd') if p != 'vbp' else (s.wire(q, (q[0], q[1] - 30)), s.lab((q[0], q[1] - 30), p))
        s.lab(c['dump'], 'avss')
        if b > 3: s.wire(c['out'], (xd, c['out'][1]))
        else: ch = xd + 60 * (4 - b); n = D['n%d' % (4 - b)]; s.wire(c['out'], (ch, c['out'][1]), (ch, n[1]), n)
    s.pinlist(-980, 1700, ['avdd', 'avss', 'vbp', 'vcp']); s.text(-980, 1880, 'not used inside:', 0.3); s.pinlist(-980, 1950, ['b%db' % i for i in range(11, 5, -1)])
    s.text(-1120, -790, 'one more unary cell turns on every 64 codes; cells are only added, never swapped', 0.4)
    s.save((-1140, -860, 4960, yb + 100))


def hybrid12():
    s = Sheet('hybrid12', '12-bit DAC: 63 unary + 2 binary current cells + 4-bit R-2R, half-scale core, x2 output amplifier')
    def ls(name, y, net):
        q = s.put('hd_ls.sym', 0, y, name); s.lab(q['avdd'], 'avdd', left=True); s.lab(q['dvdd'], 'dvdd'); s.lab(q['avss'], 'avss'); s.wire((-240, y), q['d']); s.port(-240, y, net); return q
    A = s.put('hd_array.sym', 760, 880, 'xARR')
    for k, i in enumerate(range(11, -1, -1)):
        q = ls('xLS%d' % i, 160 * k, 'd%d' % i)
        for p, n in (('q', 'b%d' % i), ('qb', 'b%db' % i)): s.wire(q[p], A[n]); s.named(320, q[p][1], n)
    for p in ('avdd', 'vcp', 'avss'): s.lab(A[p], p, left=p == 'avdd')
    R = s.put('hd_ref.sym', 760, -560, 'xREF'); s.wire(R['vbp'], (1040, -600), (1040, -220), (760, -220), A['vbp']); s.named(1040, -420, 'vbp'); s.wire(R['fb'], (980, -520)); s.lab((980, -520), 'fb')
    s.wire((-240, -640), R['vrefh']); s.port(-240, -640, 'vrefh', 'io', 1)
    for p in ('selav_b', 'selex', 'selex_b', 'en'): s.lab(R[p], p, left=True)
    for p in ('avdd', 'pb', 'vbpc', 'avss', 'nb', 'vbnc', 'vcp'): s.lab(R[p], p, left=p in ('avdd', 'avss'))
    Z = s.put('hd_bias.sym', 0, -420, 'xBIAS'); s.wire((-240, -420), Z['ibias']); s.port(-240, -420, 'ibias')
    for p in ('nb', 'pb', 'vbnc', 'vbpc', 'vcp'): s.wire(Z[p], (180, Z[p][1])); s.lab((180, Z[p][1]), p)
    for p in ('avdd', 'avss', 'en', 'enb'): s.lab(Z[p], p, left=p == 'avss')
    M = s.put('amp2.sym', 1640, 880, 'xAMP'); s.wire(A['core'], M['in']); s.named(1060, 880, 'core'); s.wire(M['out'], (2060, 880)); s.port(2060, 880, 'out', 'o')
    for p, n in (('avdd', 'avdd'), ('pb', 'pb'), ('vbpc', 'vbpc'), ('avss', 'avss'), ('nb', 'nb'), ('vbnc', 'vbnc'), ('en', 'aen'), ('enb', 'aen_b')): s.lab(M[p], n, left=p in ('avdd', 'avss'))
    i, o = s.tg('Tn', 'Tp', 1660, 1300, 5, 10, 1, 'ten', 'ten_b'); s.wire((1200, 880), (1200, 1300), i); s.wire(o, (2060, 1300)); s.port(2060, 1300, 'out_unbuf', 'o'); s.text(1440, 1470, 'test switch, on when buf_byp = 1 and ena = 1', 0.25)
    # enable logic: rails en, rs, rsb, byp, bypb
    E = [ls('xLS_ena', 2100, 'ena'), ls('xLS_ref_sel', 2260, 'ref_sel'), ls('xLS_buf_byp', 2420, 'buf_byp')]
    X = dict(en=240, rs=300, rsb=360, byp=420, bypb=480); at = dict(en=E[0]['q'], rs=E[1]['q'], rsb=E[1]['qb'], byp=E[2]['q'], bypb=E[2]['qb']); span = {n: [p[1]] for n, p in at.items()}
    for n, p in at.items(): s.wire(p, (X[n], p[1]))
    s.wire(E[0]['qb'], (140, 2120)); s.lab((140, 2120), 'enb')
    for k, (b, o1, inv, o2) in enumerate((('rsb', 'selav_b', None, None), ('rs', 'selex_b', 'xI2', 'selex'), ('bypb', 'aen_b', 'xI3', 'aen'), ('byp', 'ten_b', 'xI4', 'ten'))):
        y = 2080 + 120 * k; g = s.gate('xN%d' % (k + 1), 'nand2_1', 700, y)
        for p, n in (('A', 'en'), ('B', b)): s.wire((X[n], g[p][1]), g[p]); span[n].append(g[p][1])
        s.wire(g['Y'], (860, y))
        if inv: v = s.gate(inv, 'inv_2', 960, y); s.wire((860, y), v['A']); s.named(800, y, o1); s.wire(v['Y'], (1100, y)); s.lab((1100, y), o2)
        else: s.lab((860, y), o1)
    for n, v in span.items(): s.wire((X[n], min(v)), (X[n], max(v))); s.named((at[n][0] + 240) / 2 + 20, at[n][1], n)
    s.text(1300, 2060, 'selav_b: reference = avdd    selex: reference = vrefh', 0.25); s.text(1300, 2100, 'aen: output amplifier on    ten: core to out_unbuf', 0.25)
    s.pinlist(-240, -1000, ['avdd', 'avss', 'dvdd', 'dvss']); s.pinlist(1300, -1000, ['tst0', 'tst1', 'tst2']); s.text(1330, -870, 'tst0..tst2 and dvss: not connected inside', 0.25)
    s.save((-420, -1140, 2240, 2560))


if __name__ == '__main__':
    os.chdir(H); hd_ls(); cs_cell(); r2r4(); hd_dec3(); hd_ucell(); ota('ota_ref', 'r'); ota('ota_buf', 'b'); hd_ref(); amp2(); hd_bias(); hd_array(); hybrid12(); print('done')
