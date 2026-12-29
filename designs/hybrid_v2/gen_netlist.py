#!/usr/bin/env python3
"""Reference netlist of the hybrid DAC (subcircuit hybrid12, proposal v3 pinout). All sizes are in DEV and S below.

  python3 gen_netlist.py hybrid12_ref.spice

The drawn xschem schematic must match this netlist (netgen). Change a size here and in the schematic together.
"""
import re
P = 'sky130_fd_pr__pfet_g5v0d10v5'
N = 'sky130_fd_pr__nfet_g5v0d10v5'
RH = 'sky130_fd_pr__res_high_po'

DEV = dict(
    src=(2.4, 20.0),      # one of the two series source devices of a unit cell
    casc=(2.0, 1.0),      # cascode per unit
    sw=(1.0, 0.5),        # each switch per unit
    runit=(2.85, 111.0),  # unit resistor R (res_high_po), same R as 2/77.5; width from the DRC list (user, 2026-12-27)
)


def mos(name, d, g, s, b, typ, w, l, m=1):
    ad = 0.29 * w; pd = 2 * (w + 0.29)          # one contacted finger: 0.29 um diffusion
    return 'X%s %s %s %s %s %s w=%g l=%g nf=1 ad=%.4g as=%.4g pd=%.4g ps=%.4g mult=%s m=%s' % (
        name, d, g, s, b, typ, w, l, ad, ad, pd, pd, m, m)


def cs_cell(dev=DEV):
    """.subckt cs_cell: weight M units. PMOS source stack, cascode, switch pair. sw low = current to out."""
    L = ['.subckt cs_cell avdd vbp vcp sw swb out dump nu=1',
         mos('S1', 'x1', 'vbp', 'avdd', 'avdd', P, *dev['src'], m='{nu}'),
         mos('S2', 'x2', 'vbp', 'x1', 'avdd', P, *dev['src'], m='{nu}'),
         mos('C', 'p', 'vcp', 'x2', 'avdd', P, *dev['casc'], m='{nu}'),
         mos('A', 'out', 'sw', 'p', 'avdd', P, *dev['sw'], m='{nu}'),
         mos('B', 'dump', 'swb', 'p', 'avdd', P, *dev['sw'], m='{nu}'),
         '.ends cs_cell']
    return L


def runit(name, a, b, dev=DEV, n=1, sub='avss'):
    """n unit resistors in series between a and b"""
    L = []
    prev = a
    for k in range(n):
        nx = b if k == n - 1 else '%s_%d' % (name, k)
        L.append('XR%s_%d %s %s %s %s w=%g l=%g mult=1 m=1' % (name, k, prev, nx, sub, RH, *dev['runit']))
        prev = nx
    return L


def r2r4(dev=DEV):
    """paper Fig. 3: n0 = core output (MSB section current), n1..n4 take one Iu each: weights 1, 1/2, 1/4, 1/8, 1/16"""
    L = ['.subckt r2r4 n0 n1 n2 n3 n4 avss']
    for k in range(4):
        L += runit('L%d' % k, 'n%d' % k, 'avss', dev, 2)         # 2R leg
        L += runit('S%d' % k, 'n%d' % k, 'n%d' % (k + 1), dev, 1)
    L += runit('T', 'n4', 'avss', dev, 1)
    L.append('.ends r2r4')
    return L


S = dict(
    # ---- NMOS mirror unit: 10 uA at 14/16 (Vov about 0.5 V: low gm, so low noise and offset from the sinks)
    nmir=(14.0, 16.0),
    # ---- PMOS mirror unit: 10 uA at 28/4 (Vov about 0.3 V)
    pmir=(28.0, 4.0),
    # ---- cascode-bias diodes
    d_bnc=(1.0, 6.5), d_bpc=(3.0, 5.0), d_vcp=(1.0, 5.0),
    # ---- output amplifier first stage (tail 10 uA)
    b_in=(80.0, 2.0), b_in_m=2, b_tail_m=1, b_sink_m=1,
    b_ncas=(10.0, 1.0), b_pcas=(20.0, 1.0), b_pmir=(24.0, 8.0),
    # ---- output stage
    o_p=(20.0, 0.5), o_p_m=5, o_sink=(14.0, 8.0), o_sink_m=3, cc=(30.0, 30.0), cc_m=4, rz=(1.0, 4.0),
    # ---- servo OTA (tail 20 uA)
    r_in=(20.0, 2.0), r_in_m=2, r_tail_m=2, r_sink_m=2,
    r_ncas=(10.0, 1.0), r_pcas=(20.0, 1.0), r_pmir=(24.0, 4.0),
    # feedback network: n unit resistors each
    nfb=4, ndiv=8, nref=4, mref=64,
    safe=0,                                     # v2: 1 = make-before-break decoders: no line can drop out for a moment (glitch)
    hold=0,                                     # v2: 1 = self-timed latches on all row, column and binary lines (replaces safe and bmatch)
    h_n=12, h_taps=(4, 13, 22),                 # buffers in the per-bit delay line; taps of the pulse stretcher
    snake=0,                                    # v2: 1 = every second row counts its columns backwards: no column line moves when a row fills up (glitch)
    bmatch=0,                                   # v2: 1 = binary bits pass the same gates as the unary cells (glitch)
    split=6, src=None,                          # v2: number of unary bits (6 or 7); src = (W, L) of the cell source devices, None = DEV
    # ---- v2: output amplifier type. 'a' = v1 (class A), 'ab' = folded cascode + class-AB output (ota_ab)
    amp='a', cff=0.0,
    r_cc=0, r_cc_m=1, r_rz=0,                   # v2: servo compensation, MiM side (um) from fb to the gate of the reference branch
    rfilt=0,                                    # v2: resistor (ohm, ideal while exploring) between servo output and array bias line, 0 = none
    ab_in=(80.0, 1.0), ab_in_m=2, ab_tail_m=4, ab_sink_m=3, ab_ncas=(10.0, 1.0), ab_pcas=(20.0, 1.0), ab_pmir=(24.0, 8.0),
    ab_man=(2.0, 1.0), ab_map=(6.0, 1.0),       # floating level shift between the two output gates, 5 uA each
    ab_dn=(3.3, 0.5), ab_dp=(8.0, 0.5),         # diodes that copy the output devices: Iq = 5 uA x (output W / diode W)
    ab_op=(20.0, 0.5), ab_op_m=5, ab_on=(20.0, 0.5), ab_on_m=2,
    ab_cc=(30.0, 30.0), ab_cc_m=1, ab_rzp=(1.0, 4.0), ab_rzn=(1.0, 4.0),
)


# ---- the improved design: changes on top of the v1 table above (found in log/, plan 16 'k5' and 17b 'k5_pm8')
V2 = dict(S, amp='ab', split=6, snake=1, hold=1,                                         # 6+2+4, snake order, self-timed latches
          ab_in=(80.0, 2.0), ab_in_m=3, ab_tail_m=2, ab_sink_m=2, ab_ncas=(20.0, 1.0),       # first stage: 20 uA tail, large input pair for low offset
          ab_op_m=20, ab_on=(10.0, 0.7), ab_dp=(48.0, 0.5), ab_dn=(2.5, 0.7),                # output devices and the diodes that set their quiescent current
          ab_cc=(27.0, 27.0), ab_rzp=(1.0, 22.0), ab_rzn=(1.0, 22.0), cff=21.0,              # compensation
          r_in=(80.0, 2.0), r_pmir=(24.0, 8.0), r_tail_m=1, r_sink_m=1,                      # servo: larger pair, half the current
          d_bnc=(1.6, 6.5))                                                                  # lower NMOS cascode bias: gain at 110 C


def bias(S=S):
    nw, nl = S['nmir']; pw, pl = S['pmir']
    return ['.subckt hd_bias avdd avss ibias en enb nb pb vbnc vbpc vcp',
            '* ibias pushed into the pin by the harness (10 uA); diode always on, mirrors gated by en',
            mos('B0', 'ibias', 'ibias', 'avss', 'avss', N, nw, nl),
            mos('E1', 'nb', 'en', 'ibias', 'avss', N, 5, 0.5), mos('E2', 'nb', 'enb', 'ibias', 'avdd', P, 5, 0.5),
            mos('E3', 'nb', 'enb', 'avss', 'avss', N, 2, 0.5),
            mos('B1', 'pb', 'nb', 'avss', 'avss', N, nw, nl), mos('P1', 'pb', 'pb', 'avdd', 'avdd', P, pw, pl),
            mos('E4', 'pb', 'en', 'avdd', 'avdd', P, 2, 0.5),
            mos('B2', 'vbpc', 'nb', 'avss', 'avss', N, nw / 2, nl), mos('P2', 'vbpc', 'vbpc', 'avdd', 'avdd', P, *S['d_bpc']),
            mos('B3', 'vcp', 'nb', 'avss', 'avss', N, nw / 2, nl), mos('P3', 'vcp', 'vcp', 'avdd', 'avdd', P, *S['d_vcp']),
            mos('P4', 'vbnc', 'pb', 'avdd', 'avdd', P, pw / 2, pl), mos('B4', 'vbnc', 'vbnc', 'avss', 'avss', N, *S['d_bnc']),
            '.ends hd_bias']


def ota(name, k, S=S):
    """PMOS-input folded cascode, single ended. k = prefix of the sizes ('b' output amp, 'r' servo).
    out rises when inp rises. Off state: out pulled to avdd by ME (gate en)."""
    nw, nl = S['nmir']; pw, pl = S['pmir']
    g = lambda x: S['%s_%s' % (k, x)]
    return ['.subckt %s avdd avss inp inn out pb nb vbnc vbpc en' % name,
            mos('0', 'tail', 'pb', 'avdd', 'avdd', P, pw, pl, g('tail_m')),
            mos('1', 'f1', 'inp', 'tail', 'tail', P, *g('in'), m=g('in_m')),
            mos('2', 'f2', 'inn', 'tail', 'tail', P, *g('in'), m=g('in_m')),
            mos('3', 'f1', 'nb', 'avss', 'avss', N, nw, nl, g('sink_m')),
            mos('4', 'f2', 'nb', 'avss', 'avss', N, nw, nl, g('sink_m')),
            mos('5', 'y1', 'vbnc', 'f1', 'avss', N, *g('ncas')), mos('6', 'out', 'vbnc', 'f2', 'avss', N, *g('ncas')),
            mos('7', 'z1', 'y1', 'avdd', 'avdd', P, *g('pmir')), mos('8', 'z2', 'y1', 'avdd', 'avdd', P, *g('pmir')),
            mos('9', 'y1', 'vbpc', 'z1', 'avdd', P, *g('pcas')), mos('10', 'out', 'vbpc', 'z2', 'avdd', P, *g('pcas')),
            mos('E', 'out', 'en', 'avdd', 'avdd', P, 4, 0.5),
            '.ends %s' % name]


SUP = 'avss avss avdd avdd'


def hvl(name, cell, ins, out):
    """sky130_fd_sc_hvl cell; port order <inputs> VGND VNB VPB VPWR <out>"""
    return 'X%s %s %s %s sky130_fd_sc_hvl__%s' % (name, ' '.join(ins), SUP, out, cell)


def tg(name, a, b, en, enb, wn, wp, m=1):
    return [mos(name + 'n', a, en, b, 'avss', N, wn, 0.5, m), mos(name + 'p', a, enb, b, 'avdd', P, wp, 0.5, m)]


def hd_ls():
    """1.8 V -> 3.3 V level shifter with both polarities: q = d, qb = not d"""
    return ['.subckt hd_ls avdd avss dvdd d q qb',
            'XL d dvdd avss avss avdd avdd x sky130_fd_sc_hvl__lsbuflv2hv_1',
            hvl('I1', 'inv_2', ['x'], 'qb'), hvl('I2', 'inv_2', ['qb'], 'q'), '.ends hd_ls']


def hd_dec3():
    """3-bit binary to 7-line thermometer: t<j> = 1 when (a b c) >= j ; a = MSB"""
    L = ['.subckt hd_dec3 avdd avss a b c t1 t2 t3 t4 t5 t6 t7',
         hvl('G1', 'or3_1', ['a', 'b', 'c'], 'x1'), hvl('G2', 'or2_1', ['a', 'b'], 'x2'),
         hvl('G3', 'a21o_1', ['b', 'c', 'a'], 'x3'), hvl('G4', 'buf_1', ['a'], 'x4'),
         hvl('G5', 'o21a_1', ['b', 'c', 'a'], 'x5'), hvl('G6', 'and2_1', ['a', 'b'], 'x6'),
         hvl('G7', 'and3_1', ['a', 'b', 'c'], 'x7')]
    L += [hvl('B%d' % j, 'buf_4', ['x%d' % j], 't%d' % j) for j in range(1, 8)]
    return L + ['.ends hd_dec3']


ND = 3                                                              # buffers (buf_1) per delay step


def taps(n, steps):
    """delay line on input n: nets n_t1 .. n_t<steps>, one step = ND buffers"""
    L = []; prev = n
    for s in range(1, steps + 1):
        for i in range(ND): nx = '%s_t%d' % (n, s) if i == ND - 1 else '%s_t%d_%d' % (n, s, i); L.append(hvl('D%s%d_%d' % (n, s, i), 'buf_1', [prev], nx)); prev = nx
    return L


def orand(n, early, late):
    """n_or rises early and falls late, n_and rises late and falls early"""
    return [hvl('S%s_o' % n, 'or2_1', [early, late], n + '_or'), hvl('S%s_a' % n, 'and2_1', [early, late], n + '_and')]


def hd_dec3_safe():
    """hd_dec3, make before break. Edge order in delay steps: a_or/a_and 0 and 4, b_or/b_and 1 and 3, c in the middle. In every step v -> v+1 or back the
    signal that takes over arrives before the old one lets go, so a line that must stay high (low) never drops (rises)."""
    L = ['.subckt hd_dec3 avdd avss a b c t1 t2 t3 t4 t5 t6 t7'] + taps('a', 4) + taps('b', 3) + taps('c', 2) + [hvl('Dcx', 'buf_1', ['c_t2'], 'c_m')] + orand('a', 'a', 'a_t4') + [hvl('Sb_o', 'or2_1', ['b_t1', 'b_t3'], 'b_or'), hvl('Sb_a', 'and2_1', ['b_t1', 'b_t3'], 'b_and')]
    L += [hvl('G1', 'or3_1', ['a_or', 'b_or', 'c_m'], 'x1'), hvl('G2', 'or2_1', ['a_or', 'b_or'], 'x2'), hvl('G3', 'a21o_1', ['b_and', 'c_m', 'a_or'], 'x3'), hvl('G4', 'buf_1', ['a_t2'], 'x4'),
          hvl('G5', 'o21a_1', ['b_or', 'c_m', 'a_and'], 'x5'), hvl('G6', 'and2_1', ['a_and', 'b_and'], 'x6'), hvl('G7', 'and3_1', ['a_and', 'b_and', 'c_m'], 'x7')]
    return L + [hvl('B%d' % j, 'buf_4', ['x%d' % j], 't%d' % j) for j in range(1, 8)] + ['.ends hd_dec3']


def hd_dec4_safe():
    L = ['.subckt hd_dec4 avdd avss a b c d ' + ' '.join('t%d' % j for j in range(1, 16)), 'XD avdd avss b c d ' + ' '.join('u%d' % j for j in range(1, 8)) + ' hd_dec3'] + taps('a', 7) + orand('a', 'a', 'a_t7')
    for j in range(1, 8): L += [hvl('O%d' % j, 'or2_1', ['a_or', 'u%d' % j], 'x%d' % j), hvl('A%d' % j, 'and2_1', ['a_and', 'u%d' % j], 'x%d' % (8 + j))]
    L.append(hvl('M', 'buf_1', ['a_t2'], 'x8'))
    return L + [hvl('B%d' % j, 'buf_4', ['x%d' % j], 't%d' % j) for j in range(1, 16)] + ['.ends hd_dec4']


def hd_dec4():
    """4-bit binary to 15-line thermometer, from the 3-bit decoder: a = MSB. t<j> = a OR u<j>, t8 = a, t<8+j> = a AND u<j>"""
    L = ['.subckt hd_dec4 avdd avss a b c d ' + ' '.join('t%d' % j for j in range(1, 16)), 'XD avdd avss b c d ' + ' '.join('u%d' % j for j in range(1, 8)) + ' hd_dec3',
         hvl('M1', 'buf_1', ['a'], 'a1'), hvl('M2', 'buf_4', ['a1'], 'a2')]
    for j in range(1, 8): L += [hvl('O%d' % j, 'or2_1', ['a2', 'u%d' % j], 'x%d' % j), hvl('A%d' % j, 'and2_1', ['a2', 'u%d' % j], 'x%d' % (8 + j))]
    L.append(hvl('M', 'buf_1', ['a2'], 'x8'))
    return L + [hvl('B%d' % j, 'buf_4', ['x%d' % j], 't%d' % j) for j in range(1, 16)] + ['.ends hd_dec4']


def hd_ucell(nu=4):
    """unary cell: on when r1 OR (r0 AND c). swn = NOT(...) drives the 'on' switch directly."""
    return ['.subckt hd_ucell avdd avss vbp vcp r0 c r1 core',
            hvl('G', 'a21oi_1', ['r0', 'c', 'r1'], 'swn'), hvl('I', 'inv_1', ['swn'], 'swp'),
            'XC avdd vbp vcp swn swp core avss cs_cell nu=%d' % nu, '.ends hd_ucell']


def hd_array():
    L = ['.subckt hd_array avdd avss vbp vcp ' + ' '.join('b%d b%db' % (i, i) for i in range(11, -1, -1)) + ' core',
         'XR avdd avss b11 b10 b9 ' + ' '.join('r%d' % j for j in range(1, 8)) + ' hd_dec3',
         'XK avdd avss b8 b7 b6 ' + ' '.join('c%d' % j for j in range(1, 8)) + ' hd_dec3']
    # cell k = 8*i + j (i = 0..7 row, j = 1..8 column): on when row value > i, or row value = i and column value >= j
    for k in range(1, 64):
        i, j = (k - 1) // 8, (k - 1) % 8 + 1
        r0 = 'avdd' if i == 0 else 'r%d' % i
        r1 = 'avss' if i == 7 else 'r%d' % (i + 1)
        c = 'avss' if j == 8 else 'c%d' % j
        L.append('XU%d avdd avss vbp vcp %s %s %s core hd_ucell' % (k, r0, c, r1))
    for b, nu, node in ((5, 2, 'core'), (4, 1, 'core'), (3, 1, 'n1'), (2, 1, 'n2'), (1, 1, 'n3'), (0, 1, 'n4')):
        L.append('XB%d avdd vbp vcp b%db b%d %s avss cs_cell nu=%d' % (b, b, b, node, nu))
    L += ['XLAD core n1 n2 n3 n4 avss r2r4', '.ends hd_array']
    return L


def hd_array7():
    """7 unary + 1 binary bit: 16 rows x 8 columns, 127 cells of 2 units; b4 = one 1-unit cell; 4 LSBs through the ladder"""
    L = ['.subckt hd_array avdd avss vbp vcp ' + ' '.join('b%d b%db' % (i, i) for i in range(11, -1, -1)) + ' core',
         'XR avdd avss b11 b10 b9 b8 ' + ' '.join('r%d' % j for j in range(1, 16)) + ' hd_dec4',
         'XK avdd avss b7 b6 b5 ' + ' '.join('c%d' % j for j in range(1, 8)) + ' hd_dec3']
    for k in range(1, 128):
        i, j = (k - 1) // 8, (k - 1) % 8 + 1
        L.append('XU%d avdd avss vbp vcp %s %s %s core hd_ucell' % (k, 'avdd' if i == 0 else 'r%d' % i, 'avss' if j == 8 else 'c%d' % j, 'avss' if i == 15 else 'r%d' % (i + 1)))
    for b, nu, node in ((4, 1, 'core'), (3, 1, 'n1'), (2, 1, 'n2'), (1, 1, 'n3'), (0, 1, 'n4')):
        L.append('XB%d avdd vbp vcp b%db b%d %s avss cs_cell nu=%d' % (b, b, b, node, nu))
    return L + ['XLAD core n1 n2 n3 n4 avss r2r4', '.ends hd_array']


def array(S):
    L = (hd_dec4_safe() if S['safe'] else hd_dec4()) + hd_ucell(2) + hd_array7() if S['split'] == 7 else hd_ucell() + hd_array()
    if S['snake']: L = snake(L, S)
    if S['hold']: return hold(L, S)
    return match_binary(L, S) if S['bmatch'] else L


def dev(S):
    return dict(DEV, src=S['src']) if S.get('src') else DEV


def snake(L, S):
    """column code XOR row LSB; odd rows use the inverted column lines in reverse order. Row handover changes one row line only."""
    lsb, cols = ('b8', 'b7 b6 b5') if S['split'] == 7 else ('b9', 'b8 b7 b6'); out = []
    for l in L:
        w = l.split()
        if w[0] == 'XK':
            f = S['safe']; out += [hvl('X%d' % k, 'xor2_1', [b, lsb], ('x%d' if f else 'k%d') % k) for k, b in enumerate(cols.split())]
            if f: out += ['XF%d avdd avss x%d k%d hd_filt' % (k, k, k) for k in range(3)]
            out.append(l.replace(cols, 'k0 k1 k2'))
            out += [hvl('IC%d' % j, 'inv_2', ['c%d' % j], 'cb%d' % j) for j in range(1, 8)]
        elif w[0].startswith('XU'):
            k = int(w[0][2:]); i, j = (k - 1) // 8, (k - 1) % 8 + 1; out.append(l.replace(' c%d ' % j, ' cb%d ' % (8 - j)) if i % 2 and j < 8 else l)
        else: out.append(l)
    return hd_filt() + out if S['safe'] else out


def hd_filt():
    """majority of x now, one and two delay steps ago: removes pulses shorter than one step and delays both edges equally (one step)"""
    return ['.subckt hd_filt avdd avss x q'] + taps('x', 2) + [hvl('A', 'and2_1', ['x', 'x_t1'], 'y'), hvl('O', 'or2_1', ['x', 'x_t1'], 'z'), hvl('M', 'a21o_1', ['z', 'x_t2', 'y'], 'q'), '.ends hd_filt']


def chain(n, k, tag):
    """k buffers in a row on net n: nets n_1 .. n_k"""
    return [hvl('%s%d' % (tag, i), 'buf_1', [n if i == 1 else '%s_%d' % (n, i - 1)], '%s_%d' % (n, i)) for i in range(1, k + 1)]


def hold(L, S):
    """Self-timed latches. hd_edge delays a bit and gives a pulse at each edge. hd_strobe joins the 12 pulses and stretches them: g is low from the first
    edge until the decoders are quiet. hd_lat keeps a line while g is low. All 20 lines (7 rows, 7 columns, 6 binary) change together when g rises."""
    n = S['h_n']; t1, t2, t3 = S['h_taps']; e = ['e%d' % i for i in range(12)]
    out = ['.subckt hd_edge avdd avss b q e'] + chain('b', n - 1, 'D') + [hvl('DQ', 'buf_1', ['b_%d' % (n - 1)], 'q'), hvl('X', 'xor2_1', ['b', 'q'], 'e'), '.ends hd_edge',
           '.subckt hd_strobe avdd avss ' + ' '.join(e) + ' g']
    out += [hvl('N%d' % k, 'nor3_1', e[3 * k:3 * k + 3], 'n%d' % k) for k in range(4)] + [hvl('A0', 'nand2_1', ['n0', 'n1'], 'a0'), hvl('A1', 'nand2_1', ['n2', 'n3'], 'a1'), hvl('O', 'or2_1', ['a0', 'a1'], 'p')]
    out += chain('p', t3, 'S') + [hvl('T', 'or3_1', ['p_%d' % t1, 'p_%d' % t2, 'p_%d' % t3], 'st'), hvl('G', 'nor3_1', ['a0', 'a1', 'st'], 'g0'), hvl('B1', 'buf_2', ['g0'], 'g1'), hvl('B2', 'buf_8', ['g1'], 'g'), '.ends hd_strobe']
    out += ['.subckt hd_lat avdd avss d g q', hvl('L', 'dlxtp_1', ['d', 'g'], 'x'), hvl('B', 'buf_4', ['x'], 'q'), '.ends hd_lat',
            '.subckt hd_latc avdd avss d g q qb', hvl('L', 'dlxtp_1', ['d', 'g'], 'x'), hvl('B', 'buf_4', ['x'], 'q'), hvl('I', 'inv_4', ['x'], 'qb'), '.ends hd_latc',
            '.subckt hd_bdrv avdd avss b g sw swb', hvl('D1', 'buf_1', ['b'], 'b1'), hvl('D2', 'buf_1', ['b1'], 'b2'), 'XL avdd avss b2 g y hd_lat', hvl('G', 'a21oi_1', ['y', 'avdd', 'avss'], 'sw'), hvl('I', 'inv_1', ['sw'], 'swb'), '.ends hd_bdrv']
    rw = lambda l: re.sub(r'\bb(\d+)\b', r'q\1', l); inarr = False
    for l in L:
        w = l.split()
        if l.startswith('.subckt hd_array'):
            inarr = True; out += [l] + ['XE%d avdd avss b%d q%d e%d hd_edge' % (i, i, i, i) for i in range(12)] + ['XS avdd avss ' + ' '.join(e) + ' g hd_strobe']; continue
        if l.startswith('.ends'): inarr = False
        if not inarr: out.append(l); continue
        if w[0] == 'XR': out.append(rw(re.sub(r'\br(\d)\b', r'dr\1', l))); out += ['XLR%d avdd avss dr%d g r%d hd_lat' % (j, j, j) for j in range(1, 8)]
        elif w[0] == 'XK': out.append(re.sub(r'\bc(\d)\b', r'dc\1', l)); out += ['XLC%d avdd avss dc%d g c%d cb%d hd_latc' % (j, j, j, j) for j in range(1, 8)]
        elif w[0].startswith('XIC'): pass
        elif w[0][:2] == 'XX': out.append(rw(l))
        elif w[0][:2] == 'XB' and w[-2] == 'cs_cell': b = w[0][2:]; out += ['XD%s avdd avss q%s g s%s s%sb hd_bdrv' % (b, b, b, b), l.replace(' b%sb b%s ' % (b, b), ' s%s s%sb ' % (b, b))]; assert ' s%s ' % b in out[-1]
        else: out.append(l)
    return out


def match_binary(L, S):
    """same gate chain for the binary bits as for the unary cells: buf_1, buf_4 (decoder) and a21oi, inv (cell)"""
    out = ['.subckt hd_bdrv avdd avss b sw swb'] + (taps('b', 2) if S['safe'] else []) + [hvl('B1', 'buf_1', ['b_t2' if S['safe'] else 'b'], 'x'), hvl('B2', 'buf_4', ['x'], 'y'), hvl('G', 'a21oi_1', ['y', 'avdd', 'avss'], 'sw'), hvl('I', 'inv_1', ['sw'], 'swb'), '.ends hd_bdrv']
    for l in L:
        w = l.split()
        if w[0].startswith('XB') and w[-2] == 'cs_cell': b = w[0][2:]; out += ['XD%s avdd avss b%s s%s s%sb hd_bdrv' % (b, b, b, b), l.replace(' b%sb b%s ' % (b, b), ' s%s s%sb ' % (b, b))]
        else: out.append(l)
    return out


def hd_ref(S=S):
    """reference select, divide by two, servo: forces 64 unit currents x 4 R = Vref/2"""
    L = ota('ota_ref', 'r', S)
    L += ['.subckt hd_ref avdd avss vrefh selav_b selex selex_b en pb nb vbnc vbpc vcp vbp fb',
          mos('SA', 'vtop', 'selav_b', 'avdd', 'avdd', P, 20, 0.5, 4)] + tg('SX', 'vtop', 'vrefh', 'selex', 'selex_b', 20, 20, 4)
    L += runit('D2', 'vtop', 'vr', DEV, S['ndiv']) + runit('D1', 'vr', 'avss', DEV, S['ndiv'])
    L += ['XO avdd avss fb vr vbp pb nb vbnc vbpc en ota_ref',
          'XC avdd %s vcp avss avdd fb avss cs_cell nu=%d' % ('vbs' if S['rfilt'] else 'vbp', S['mref'])]
    if S['rfilt']: L = [l.replace('XO avdd avss fb vr vbp ', 'XO avdd avss fb vr vbs ') for l in L] + ['RFILT vbs vbp %g' % S['rfilt']]
    if S['r_cc']: L += [cap('CC', 'vbs' if S['rfilt'] else 'vbp', 'zc' if S['r_rz'] else 'fb', (S['r_cc'], S['r_cc']), S['r_cc_m'])] + (['XRZ zc fb avss %s w=1 l=%g mult=1 m=1' % (RH, S['r_rz'])] if S['r_rz'] else [])
    L += runit('F', 'fb', 'avss', DEV, S['nref']) + ['.ends hd_ref']
    return L


def ota_ab(S=S):
    """PMOS-input folded cascode; the output branch ends in two gate nodes vgp / vgn held apart by MAN + MAP (class AB)."""
    nw, nl = S['nmir']; pw, pl = S['pmir']; g = lambda x: S['ab_' + x]; h = pw / 2
    return ['.subckt ota_ab avdd avss inp inn vgp vgn pb nb vbnc vbpc en enb',
            mos('0', 'tail', 'pb', 'avdd', 'avdd', P, pw, pl, g('tail_m')),
            mos('1', 'f1', 'inp', 'tail', 'tail', P, *g('in'), m=g('in_m')),
            mos('2', 'f2', 'inn', 'tail', 'tail', P, *g('in'), m=g('in_m')),
            mos('3', 'f1', 'nb', 'avss', 'avss', N, nw, nl, g('sink_m')),
            mos('4', 'f2', 'nb', 'avss', 'avss', N, nw, nl, g('sink_m')),
            mos('5', 'y1', 'vbnc', 'f1', 'avss', N, *g('ncas')), mos('6', 'vgn', 'vbnc', 'f2', 'avss', N, *g('ncas')),
            mos('7', 'z1', 'y1', 'avdd', 'avdd', P, *g('pmir')), mos('8', 'z2', 'y1', 'avdd', 'avdd', P, *g('pmir')),
            mos('9', 'y1', 'vbpc', 'z1', 'avdd', P, *g('pcas')), mos('10', 'vgp', 'vbpc', 'z2', 'avdd', P, *g('pcas')),
            mos('AN', 'vgp', 'vabn', 'vgn', 'avss', N, *g('man')), mos('AP', 'vgn', 'vabp', 'vgp', 'avdd', P, *g('map')),
            # bias of MAN: two stacked NMOS diodes fed with 5 uA; bias of MAP: two stacked PMOS diodes
            mos('N1', 'dn', 'dn', 'avss', 'avss', N, *g('dn')), mos('N2', 'vabn', 'vabn', 'dn', 'avss', N, *g('man')),
            mos('N3', 'vabn', 'pb', 'avdd', 'avdd', P, h, pl),
            mos('P1', 'dp', 'dp', 'avdd', 'avdd', P, *g('dp')), mos('P2', 'vabp', 'vabp', 'dp', 'avdd', P, *g('map')),
            mos('P3', 'vabp', 'nb', 'avss', 'avss', N, nw / 2, nl),
            # power-down: both output devices off, MAN and MAP off
            mos('E1', 'vgp', 'en', 'avdd', 'avdd', P, 4, 0.5), mos('E2', 'vgn', 'enb', 'avss', 'avss', N, 2, 0.5),
            mos('E3', 'vabn', 'enb', 'avss', 'avss', N, 2, 0.5), mos('E4', 'vabp', 'en', 'avdd', 'avdd', P, 4, 0.5),
            '.ends ota_ab']


def cap(name, a, b, wl, m):
    return 'X%s %s %s sky130_fd_pr__cap_mim_m3_1 w=%g l=%g mult=%d m=%d' % (name, a, b, wl[0], wl[1], m, m)


def amp2_ab(S=S):
    L = ota_ab(S)
    L += ['.subckt amp2 avdd avss in out pb nb vbnc vbpc en enb']
    L += tg('GN', 'nba', 'nb', 'en', 'enb', 2, 4) + [mos('GN0', 'nba', 'enb', 'avss', 'avss', N, 2, 0.5)]
    L += tg('GP', 'pba', 'pb', 'en', 'enb', 2, 4) + [mos('GP0', 'pba', 'en', 'avdd', 'avdd', P, 4, 0.5)]
    L += ['XOTA avdd avss in fb vgp vgn pba nba vbnc vbpc en enb ota_ab'.replace(' in fb ', ' %s ' % S.get('ab_pol', 'fb in')),
          mos('O1', 'out', 'vgp', 'avdd', 'avdd', P, *S['ab_op'], m=S['ab_op_m']),
          mos('O2', 'out', 'vgn', 'avss', 'avss', N, *S['ab_on'], m=S['ab_on_m']),
          cap('CP', 'vgp', 'zp', S['ab_cc'], S['ab_cc_m']), 'XRP zp out avss %s w=%g l=%g mult=1 m=1' % (RH, *S['ab_rzp']),
          cap('CN', 'vgn', 'zn', S['ab_cc'], S['ab_cc_m']), 'XRN zn out avss %s w=%g l=%g mult=1 m=1' % (RH, *S['ab_rzn'])]
    L += runit('F2', 'out', 'fb', DEV, S['nfb']) + runit('F1', 'fb', 'avss', DEV, S['nfb'])
    if S['cff']: L.append(cap('CF', 'out', 'fb', (S['cff'], S['cff']), 1))
    return L + ['.ends amp2']


def amp2(S=S):
    if S['amp'] == 'ab': return amp2_ab(S)
    L = ota('ota_buf', 'b', S)
    L += ['.subckt amp2 avdd avss in out pb nb vbnc vbpc en enb',
          '* local gating of the bias lines so the whole amplifier is off in bypass and power-down']
    L += tg('GN', 'nba', 'nb', 'en', 'enb', 2, 4) + [mos('GN0', 'nba', 'enb', 'avss', 'avss', N, 2, 0.5)]
    L += tg('GP', 'pba', 'pb', 'en', 'enb', 2, 4) + [mos('GP0', 'pba', 'en', 'avdd', 'avdd', P, 4, 0.5)]
    L += ['XOTA avdd avss fb in vo1 pba nba vbnc vbpc en ota_buf',
          mos('O1', 'out', 'vo1', 'avdd', 'avdd', P, *S['o_p'], m=S['o_p_m']),
          mos('O2', 'out', 'nba', 'avss', 'avss', N, *S['o_sink'], m=S['o_sink_m']),
          'XCC vo1 zc sky130_fd_pr__cap_mim_m3_1 w=%g l=%g mult=%d m=%d' % (S['cc'][0], S['cc'][1], S['cc_m'], S['cc_m']),
          'XRZ zc out avss %s w=%g l=%g mult=1 m=1' % (RH, *S['rz'])]
    L += runit('F2', 'out', 'fb', DEV, S['nfb']) + runit('F1', 'fb', 'avss', DEV, S['nfb'])
    return L + ['.ends amp2']


PINS = ('avdd avss dvdd dvss vrefh ibias ena ref_sel buf_byp tst0 tst1 tst2 '
        + ' '.join('d%d' % i for i in range(11, -1, -1)) + ' out out_unbuf')


def top(S=S, name='hybrid12', probes=()):
    L = ['.subckt %s %s%s' % (name, PINS, ''.join(' ' + p for p in probes))]
    for i in range(12):
        L.append('XLS%d avdd avss dvdd d%d b%d b%db hd_ls' % (i, i, i, i))
    for n, q in (('ena', 'en'), ('ref_sel', 'rs'), ('buf_byp', 'byp')):
        L.append('XLS_%s avdd avss dvdd %s %s %sb hd_ls' % (n, n, q, q))
    # enable logic, 3.3 V
    L += [hvl('N1', 'nand2_1', ['en', 'rsb'], 'selav_b'),
          hvl('N2', 'nand2_1', ['en', 'rs'], 'selex_b'), hvl('I2', 'inv_2', ['selex_b'], 'selex'),
          hvl('N3', 'nand2_1', ['en', 'bypb'], 'aen_b'), hvl('I3', 'inv_2', ['aen_b'], 'aen'),
          hvl('N4', 'nand2_1', ['en', 'byp'], 'ten_b'), hvl('I4', 'inv_2', ['ten_b'], 'ten')]
    L += ['XBIAS avdd avss ibias en enb nb pb vbnc vbpc vcp hd_bias',
          'XREF avdd avss vrefh selav_b selex selex_b en pb nb vbnc vbpc vcp vbp fb hd_ref',
          'XARR avdd avss vbp vcp ' + ' '.join('b%d b%db' % (i, i) for i in range(11, -1, -1)) + ' core hd_array',
          'XAMP avdd avss core out pb nb vbnc vbpc aen aen_b amp2']
    L += tg('T', 'out_unbuf', 'core', 'ten', 'ten_b', 5, 10)
    L += ['.ends %s' % name]
    return L


def netlist(S=S, name='hybrid12', probes=()):
    L = cs_cell(dev(S)) + r2r4() + bias(S) + hd_ls() + (hd_dec3_safe() if S['safe'] else hd_dec3()) + array(S) + hd_ref(S) + amp2(S) + top(S, name, probes)
    return '\n'.join(L) + '\n'


if __name__ == '__main__':
    import sys
    open(sys.argv[1], 'w').write(netlist(V2))
    # for DC sweeps: same analog circuit and truth table, without the latches and delay lines (they do nothing at DC but cost 20 s per code)
    open(sys.argv[1].replace('_ref', '_dc'), 'w').write(netlist(dict(V2, hold=0)))
