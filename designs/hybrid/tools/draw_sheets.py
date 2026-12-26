#!/usr/bin/env python3
"""Draws the six schematic sheets (hybrid12_schematic.pdf). Sizes come from gen_netlist.py; node voltages are typed in here.

  python3 designs/hybrid/tools/draw_sheets.py /tmp/sheets && rsvg-convert -f pdf -o designs/hybrid/hybrid12_schematic.pdf /tmp/sheets/sheet?.svg
"""
import sys, os
from xml.sax.saxutils import escape
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from gen_netlist import S as SZ, DEV
BLK, NET, VOL, GRY, FIL = '#111', '#0b4fa0', '#a04a00', '#555', '#f3f6fa'
def wl(t, m=1): return '%g/%g' % t + (' m%d' % m if m != 1 else '')

class Sheet:
    def __init__(s, n, title, sub):
        s.o = []; s.n = n
        s.o.append('<rect width="1400" height="990" fill="white"/><rect x="18" y="18" width="1364" height="954" fill="none" stroke="#999"/>')
        s.T(40, 52, title, 22, b=True); s.T(40, 76, sub, 13, c=GRY)
        s.T(1360, 960, 'hybrid12 reference schematic, sheet %d of 6' % n, 11, 'end', GRY)
    def L(s, *p, w=1.6, c=BLK, d=None):
        s.o.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="%g"%s stroke-linejoin="round"/>' % (' '.join('%g,%g' % q for q in p), c, w, ' stroke-dasharray="%s"' % d if d else ''))
    def dot(s, x, y): s.o.append('<circle cx="%g" cy="%g" r="3.4" fill="%s"/>' % (x, y, BLK))
    def T(s, x, y, t, z=13, a='start', c=BLK, b=False, m=False):
        s.o.append('<text x="%g" y="%g" font-size="%g" text-anchor="%s" fill="%s" font-family="%s"%s>%s</text>' % (x, y, z, a, c, 'DejaVu Sans Mono' if m else 'DejaVu Sans', (' font-weight="bold"' if b else '') + (' xml:space="preserve"' if m else ''), escape(t)))
    def N(s, x, y, t, a='start', z=13): s.T(x, y, t, z, a, NET, True, True)
    def V(s, x, y, t, a='start'): s.T(x, y, t, 11, a, VOL)
    def vdd(s, x, y, t='avdd'): s.L((x - 13, y), (x + 13, y), w=2.4); s.N(x, y - 6, t, 'middle', 11)
    def gnd(s, x, y):
        for k, w in enumerate((13, 8, 3)): s.L((x - w, y + 5 * k), (x + w, y + 5 * k), w=1.8)
        s.N(x + 17, y + 9, 'avss', 'start', 10)
    def mos(s, x, y, t, name, size, g='L', gl=None, stub=0):
        k = -1 if g == 'L' else 1; ch = x + k * 15; gt = x + k * 21; ge = x + k * (44 + stub)
        s.L((ch, y - 17), (ch, y + 17), w=2.6); s.L((gt, y - 14), (gt, y + 14), w=1.8)
        if t == 'p':
            s.o.append('<circle cx="%g" cy="%g" r="4" fill="white" stroke="%s" stroke-width="1.5"/>' % (gt + k * 5, y, BLK)); s.L((gt + k * 9, y), (ge, y))
        else: s.L((gt, y), (ge, y))
        s.L((x, y - 34), (x, y - 12), (ch, y - 12)); s.L((x, y + 34), (x, y + 12), (ch, y + 12))
        if t == 'p': a = [(ch - k * 1, y - 12), (ch - k * 9, y - 16.5), (ch - k * 9, y - 7.5)]
        else: a = [(x - 0, y + 12), (x + k * 8, y + 7.5), (x + k * 8, y + 16.5)]
        s.o.append('<polygon points="%s" fill="%s"/>' % (' '.join('%g,%g' % q for q in a), BLK))
        an = 'start' if g == 'L' else 'end'; lx = x - k * 9
        s.T(lx, y - 1, name, 13, an, b=True); s.T(lx, y + 13, size, 11.5, an, GRY)
        if gl: s.N(ge + k * 4, y + 4, gl, 'end' if g == 'L' else 'start')
        return (ge, y), (x, y - 34), (x, y + 34)
    def rv(s, x, y0, y1, name, val, side='R'):
        m = (y0 + y1) / 2; s.L((x, y0), (x, m - 24)); s.L((x, m + 24), (x, y1))
        s.o.append('<rect x="%g" y="%g" width="16" height="48" fill="white" stroke="%s" stroke-width="1.6"/>' % (x - 8, m - 24, BLK))
        k = 1 if side == 'R' else -1; an = 'start' if side == 'R' else 'end'
        s.T(x + k * 15, m - 2, name, 13, an, b=True); s.T(x + k * 15, m + 13, val, 11.5, an, GRY)
    def rh(s, x0, x1, y, name, val):
        m = (x0 + x1) / 2; s.L((x0, y), (m - 24, y)); s.L((m + 24, y), (x1, y))
        s.o.append('<rect x="%g" y="%g" width="48" height="16" fill="white" stroke="%s" stroke-width="1.6"/>' % (m - 24, y - 8, BLK))
        s.T(m, y - 13, name, 13, 'middle', b=True); s.T(m, y + 23, val, 11.5, 'middle', GRY)
    def ch(s, x0, x1, y, name, val):
        m = (x0 + x1) / 2; s.L((x0, y), (m - 4, y)); s.L((m + 4, y), (x1, y)); s.L((m - 4, y - 13), (m - 4, y + 13), w=2.4); s.L((m + 4, y - 13), (m + 4, y + 13), w=2.4)
        s.T(m, y - 18, name, 13, 'middle', b=True); s.T(m, y + 27, val, 11.5, 'middle', GRY)
    def tg(s, x0, x1, y, name, val, en, enb):
        m = (x0 + x1) / 2; s.L((x0, y), (m - 18, y)); s.L((m + 18, y), (x1, y))
        s.o.append('<path d="M%g %g L%g %g L%g %g Z M%g %g L%g %g L%g %g Z" fill="white" stroke="%s" stroke-width="1.6"/>' % (m - 18, y - 12, m + 18, y, m - 18, y + 12, m + 18, y - 12, m - 18, y, m + 18, y + 12, BLK))
        s.o.append('<circle cx="%g" cy="%g" r="3.5" fill="white" stroke="%s"/>' % (m, y - 10, BLK)); s.L((m, y - 14), (m, y - 24)); s.L((m, y + 6), (m, y + 24))
        s.N(m, y - 28, enb, 'middle', 11); s.N(m, y + 35, en, 'middle', 11); s.T(m, y + 51, name, 12, 'middle', b=True); s.T(m, y + 65, val, 11, 'middle', GRY)
    def pin(s, x, y, t, d='in'):
        f = 1 if d == 'in' else -1
        if d == 'in': s.o.append('<path d="M%g %g h-16 l0 -7 l0 14 l0 -7" fill="none"/><polygon points="%g,%g %g,%g %g,%g %g,%g %g,%g" fill="%s" stroke="%s" stroke-width="1.4"/>' % (x, y, x, y, x - 8, y - 7, x - 22, y - 7, x - 22, y + 7, x - 8, y + 7, '#e7eefb', NET)); s.N(x - 27, y + 4, t, 'end')
        else: s.o.append('<polygon points="%g,%g %g,%g %g,%g %g,%g %g,%g" fill="%s" stroke="%s" stroke-width="1.4"/>' % (x, y - 7, x + 14, y - 7, x + 22, y, x + 14, y + 7, x, y + 7, '#e7eefb', NET)); s.N(x + 27, y + 4, t)
    def box(s, x, y, w, h, t, lines=(), f=FIL, z=14):
        s.o.append('<rect x="%g" y="%g" width="%g" height="%g" fill="%s" stroke="%s" stroke-width="1.6" rx="3"/>' % (x, y, w, h, f, BLK)); s.T(x + 10, y + 20, t, z, b=True)
        for k, l in enumerate(lines): s.T(x + 10, y + 39 + 17 * k, l, 12, c='#333')
    def arrow(s, *p, c=BLK, w=1.6):
        s.L(*p, w=w, c=c); (x0, y0), (x1, y1) = p[-2], p[-1]; import math
        a = math.atan2(y1 - y0, x1 - x0); q = [(x1, y1)] + [(x1 - 9 * math.cos(a + e), y1 - 9 * math.sin(a + e)) for e in (0.42, -0.42)]
        s.o.append('<polygon points="%s" fill="%s"/>' % (' '.join('%g,%g' % t for t in q), c))
    def hop(s, x, y, x2):
        """horizontal wire from the running point to x2 that jumps over a vertical wire at x"""
        s.o.append('<path d="M%g %g A7 7 0 0 1 %g %g" fill="none" stroke="%s" stroke-width="1.6"/>' % (x - 7, y, x + 7, y, BLK)); s.L((x + 7, y), (x2, y))
    def save(s, d):
        p = os.path.join(d, 'sheet%d.svg' % s.n)
        open(p, 'w').write('<svg xmlns="http://www.w3.org/2000/svg" width="1400" height="990" viewBox="0 0 1400 990">' + '\n'.join(s.o) + '</svg>\n'); return p

R = wl(DEV['runit']); OUT = []

# ------------------------------------------------------------------ 1 top level
s = Sheet(1, 'Top level: hybrid12', '12-bit DAC, Sky130. 6 bits unary + 2 bits binary current cells, 4 LSBs through an R-2R ladder, half-scale core, x2 output amplifier.'); OUT.append(s)
s.box(210, 130, 190, 92, 'XLS0..11  hd_ls', ['12 level shifters', '1.8 V in, 3.3 V out', 'd<k> to b<k>, b<k>b'])
s.pin(150, 176, 'd[11:0]'); s.arrow((150, 176), (210, 176))
s.box(210, 270, 190, 92, 'XLS_*  hd_ls', ['3 level shifters', 'ena, ref_sel, buf_byp', 'to en, rs, byp + inverses'])
for k, p in enumerate(('ena', 'ref_sel', 'buf_byp')): s.pin(150, 292 + 26 * k, p); s.arrow((150, 292 + 26 * k), (210, 292 + 26 * k))
s.box(210, 410, 190, 108, 'enable logic (sheet 6)', ['selav_b, selex, selex_b', 'aen, aen_b (amplifier on)', 'ten, ten_b (test path on)'])
s.arrow((305, 362), (305, 410)); s.N(313, 391, 'en rs byp', z=11)
s.box(210, 700, 190, 100, 'XBIAS  hd_bias', ['mirrors ibias', 'nb, pb: 10 uA mirror lines', 'vbnc, vbpc, vcp: cascodes'])
s.pin(150, 750, 'ibias'); s.arrow((150, 750), (210, 750)); s.T(98, 772, '10 uA pushed into the pin', 11, 'middle', GRY)
s.o.append('<rect x="500" y="110" width="430" height="440" fill="none" stroke="%s" stroke-width="1.8" rx="3"/>' % BLK); s.T(512, 132, 'XARR  hd_array', 14, b=True)
s.box(520, 148, 120, 78, 'XR, XK', ['hd_dec3 x2', 'row and column'], '#fff')
s.box(690, 148, 220, 78, 'XU1..63  hd_ucell', ['63 unary cells', '4 units each = 64 LSB'], '#fff'); s.arrow((640, 187), (690, 187)); s.N(665, 180, 'r, c', 'middle', 11)
s.box(690, 246, 220, 60, 'XB5, XB4  cs_cell', ['2 units and 1 unit (32, 16 LSB)'], '#fff')
s.box(690, 326, 220, 60, 'XB3..XB0  cs_cell', ['1 unit each (8, 4, 2, 1 LSB)'], '#fff')
s.box(690, 430, 220, 96, 'XLAD  r2r4', ['13 equal resistors, 12.8 kohm', 'divides the 4 LSB currents', 'by 2, 4, 8, 16'], '#fff')
s.arrow((800, 386), (800, 430)); s.N(808, 413, 'n1..n4', z=11)
s.L((910, 187), (958, 187)); s.L((910, 276), (958, 276)); s.L((910, 478), (958, 478)); s.L((958, 187), (958, 478)); s.dot(958, 276); s.dot(958, 300)
s.arrow((400, 176), (500, 176)); s.N(450, 169, 'b[11:0]', 'middle', 11); s.N(450, 192, 'b[11:0]b', 'middle', 11)
s.arrow((958, 300), (1050, 300)); s.N(1003, 293, 'core', 'middle'); s.V(1003, 277, '0 to vref/2', 'middle')
s.box(1050, 230, 200, 140, 'XAMP  amp2  (sheet 4)', ['folded cascode +', 'class-A output stage', 'gain x2 (4 + 4 units)', 'powered by aen'])
s.arrow((1250, 300), (1300, 300)); s.pin(1300, 300, 'out', 'out'); s.V(1312, 322, '0 to vref', 'middle')
s.L((1003, 300), (1003, 470)); s.dot(1003, 300); s.tg(1050, 1250, 470, 'test switch XTn, XTp', '5/0.5 and 10/0.5', 'ten', 'ten_b'); s.L((1003, 470), (1050, 470)); s.L((1250, 470), (1262, 470)); s.pin(1262, 470, 'out_unbuf', 'out')
s.box(500, 640, 430, 170, 'XREF  hd_ref  (sheet 3)', ['selects avdd (ref_sel = 0) or vrefh (ref_sel = 1)', 'divides it by 2 (vr), servo amplifier sets vbp', 'so that 64 unit currents x 4 R = vref/2', 'unit current = vref / (512 R) = 0.504 uA at 3.3 V'])
s.pin(478, 780, 'vrefh'); s.arrow((478, 780), (500, 780))
s.arrow((400, 715), (500, 715)); s.N(450, 708, 'nb pb', 'middle', 11); s.N(450, 731, 'vbnc vbpc', 'middle', 11)
s.arrow((600, 640), (600, 550)); s.N(608, 600, 'vbp'); s.V(608, 617, '1.55 V')
s.L((305, 800), (305, 860), (700, 860), (700, 810)); s.N(420, 853, 'vcp', z=12); s.V(452, 853, '1.03 V'); s.arrow((965, 860), (965, 600), (820, 600), (820, 550)); s.L((700, 860), (965, 860)); s.dot(700, 860); s.N(828, 592, 'vcp', z=12)
s.arrow((1150, 190), (1150, 230)); s.N(1150, 182, 'nb pb vbnc vbpc aen', 'middle', 11)
s.T(1080, 660, 'Not connected inside: tst[2:0], dvss.', 12, c=GRY); s.T(1080, 678, 'No clock, no latch: the output', 12, c=GRY); s.T(1080, 696, 'follows the d pins directly.', 12, c=GRY)
s.T(40, 940, 'Transfer: v(core) = vref/2 x code/4096,  v(out) = vref x code/4096.   Orange numbers: simulated node voltages at tt, 27 C, 3.3 V, code 2048.', 12, c=GRY)

# ------------------------------------------------------------------ 2 cells + ladder
s = Sheet(2, 'Current cell, unary cell and R-2R ladder', 'cs_cell, hd_ucell, r2r4. Every transistor size is per unit; a cell with weight nu has m = nu on all five devices.'); OUT.append(s)
s.T(60, 120, 'cs_cell (parameter nu)', 15, b=True); s.vdd(260, 160); s.L((260, 160), (260, 176))
a = s.mos(260, 210, 'p', 'XS1', wl(DEV['src']), 'L'); b = s.mos(260, 300, 'p', 'XS2', wl(DEV['src']), 'L'); c = s.mos(260, 390, 'p', 'XC', wl(DEV['casc']), 'L', 'vcp', 50)
s.L((216, 210), (166, 210), (166, 300), (216, 300)); s.dot(166, 255); s.L((166, 255), (140, 255)); s.N(136, 259, 'vbp', 'end')
s.L((260, 244), (260, 266)); s.N(268, 259, 'x1', z=12); s.V(292, 259, '3.12 V'); s.L((260, 334), (260, 356)); s.N(268, 349, 'x2', z=12); s.V(292, 349, '2.33 V')
s.L((260, 424), (260, 470)); s.N(268, 455, 'p', z=12); s.L((180, 470), (350, 470)); s.dot(260, 470); s.L((180, 470), (180, 486)); s.L((350, 470), (350, 486))
s.mos(180, 520, 'p', 'XA', wl(DEV['sw']), 'L', 'sw', 10); s.mos(350, 520, 'p', 'XB', wl(DEV['sw']), 'R', 'swb', 10)
s.arrow((180, 554), (180, 600)); s.N(180, 618, 'out', 'middle'); s.arrow((350, 554), (350, 600)); s.N(350, 618, 'dump', 'middle')
s.T(60, 655, 'All bodies on avdd. sw low sends the current to out,', 12, c=GRY); s.T(60, 672, 'swb low sends it to dump (= avss). 0.504 uA per unit.', 12, c=GRY)
s.T(60, 689, 'XS1 + XS2 in series = one source device, L = 40 um.', 12, c=GRY)
s.T(520, 120, 'hd_ucell (unary cell k of 63)', 15, b=True)
s.box(640, 170, 120, 84, 'XG', ['a21oi_1', 'hvl cell']); s.box(830, 180, 90, 62, 'XI', ['inv_1'])
for y, n, t in ((190, 'r0', 'A1'), (212, 'c', 'A2'), (234, 'r1', 'B1')): s.L((590, y), (640, y)); s.N(584, y + 4, n, 'end')
s.L((760, 212), (830, 212)); s.N(795, 204, 'swn', 'middle', 12); s.dot(795, 212); s.L((920, 212), (960, 212)); s.N(945, 204, 'swp', 'middle', 12)
s.box(1010, 170, 190, 110, 'XC  cs_cell', ['nu = 4', 'sw = swn, swb = swp', 'out = core, dump = avss']); s.arrow((960, 212), (1010, 212)); s.L((795, 212), (795, 262), (985, 262)); s.arrow((985, 262), (1010, 262))
s.arrow((1200, 225), (1250, 225)); s.N(1256, 229, 'core')
s.T(520, 300, 'On when r1 OR (r0 AND c). As the code rises cells are only added, never swapped, so the largest hand-over is one cell (64 LSB).', 12, c=GRY)
s.T(520, 317, 'Cell k = 8i + j (i = 0..7, j = 1..8): r0 = r<i> (avdd for i = 0), r1 = r<i+1> (avss for i = 7), c = c<j> (avss for j = 8).', 12, c=GRY)
s.T(520, 334, 'swn comes before the inverter: turning on, XA closes before XB opens; turning off, both are open for one inverter delay.', 12, c=GRY)
s.T(520, 400, 'r2r4: ladder and who feeds each node', 15, b=True)
X = [600, 760, 920, 1080, 1240]; Y = 640
feeds = [('core = n0', '63 x 4 units', 'XB5 2, XB4 1', '1'), ('n1', 'XB3 (b3)', '1 unit', '1/2'), ('n2', 'XB2 (b2)', '1 unit', '1/4'), ('n3', 'XB1 (b1)', '1 unit', '1/8'), ('n4', 'XB0 (b0)', '1 unit', '1/16')]
for k, x in enumerate(X):
    n, f1, f2, w = feeds[k]; s.arrow((x, 500), (x, Y - 4)); s.T(x, 458, f1, 12, 'middle', b=True); s.T(x, 474, f2, 12, 'middle'); s.T(x, 490, 'weight ' + w, 11, 'middle', GRY); s.dot(x, Y); s.N(x + 7, Y - 12, n) if k else s.N(x - 8, Y - 12, 'core', 'end')
    if k < 4: s.rh(x, X[k + 1], Y, 'XRS%d_0' % k, 'R')
    s.rv(x, Y, Y + 125, 'XRL%d_0, _1' % k if k < 4 else 'XRT_0', '2 R' if k < 4 else 'R'); s.gnd(x, Y + 125)
s.T(520, 815, 'R = one unit resistor, res_high_po %s um = 12.78 kohm. 2 R is two units in series, never one long resistor.' % R, 12, c=GRY)
s.T(520, 832, 'Seen from core the ladder is exactly R, so v(core) = R x (sum of weighted currents).', 12, c=GRY)
s.T(520, 849, 'Total 256 LSB-units: 63x4 + 2 + 1 + (1/2 + 1/4 + 1/8 + 1/16) = 255.94 at code 4095.', 12, c=GRY)

# ------------------------------------------------------------------ 3 reference
s = Sheet(3, 'Reference and servo: hd_ref', 'Copies half of the selected reference onto a resistor through 64 unit cells; the same gate line vbp then drives every cell of the array.'); OUT.append(s)
s.vdd(260, 140); s.L((260, 140), (260, 166)); s.mos(260, 200, 'p', 'XSA', '20/0.5 m4', 'L', 'selav_b', 10); s.L((260, 234), (260, 330)); s.pin(110, 330, 'vrefh'); s.tg(110, 260, 330, 'XSXn, XSXp', '20/0.5 m4 each', 'selex', 'selex_b')
s.dot(260, 330); s.N(270, 326, 'vtop'); s.V(270, 342, '3.30 V'); s.rv(260, 330, 500, 'XRD2_0..7', '8 R'); s.dot(260, 500); s.rv(260, 500, 670, 'XRD1_0..7', '8 R'); s.gnd(260, 670)
s.L((260, 500), (430, 500)); s.N(330, 492, 'vr'); s.V(356, 492, '1.65 V')
s.o.append('<polygon points="430,470 430,590 550,530" fill="%s" stroke="%s" stroke-width="1.8"/>' % (FIL, BLK)); s.T(440, 505, '\u2212', 18, b=True); s.T(440, 566, '+', 16, b=True); s.T(462, 527, 'XO', 13, b=True); s.T(462, 542, 'ota_ref', 11, c=GRY); s.N(425, 482, 'inn', 'end', 10); s.N(425, 578, 'inp', 'end', 10)
s.L((550, 530), (640, 530), (640, 200)); s.N(560, 522, 'vbp'); s.V(560, 548, '1.55 V'); s.dot(640, 300); s.dot(640, 200); s.L((640, 200), (640, 140)); s.arrow((640, 140), (640, 112), (980, 112)); s.N(988, 116, 'vbp to all current cells')
s.T(800, 146, '', 12); s.vdd(780, 158); s.L((780, 158), (780, 166)); s.mos(780, 200, 'p', 'XS1', wl(DEV['src'], SZ['mref']), 'L', None, 96); s.mos(780, 300, 'p', 'XS2', wl(DEV['src'], SZ['mref']), 'L', None, 96); s.L((780, 234), (780, 266)); s.L((780, 334), (780, 366))
s.mos(780, 400, 'p', 'XC', wl(DEV['casc'], SZ['mref']), 'L', 'vcp', 10); s.L((780, 434), (780, 460)); s.L((780, 460), (930, 460)); s.dot(780, 460); s.L((780, 460), (780, 466)); s.L((930, 460), (930, 466))
s.mos(780, 500, 'p', 'XA', wl(DEV['sw'], SZ['mref']), 'L', 'avss', 10); s.mos(930, 500, 'p', 'XB (off)', wl(DEV['sw'], SZ['mref']), 'R', 'avdd', 10); s.L((930, 534), (930, 560)); s.gnd(930, 560)
s.L((780, 534), (780, 620)); s.dot(780, 620); s.N(790, 616, 'fb'); s.V(790, 634, '1.65 V'); s.rv(780, 620, 760, 'XRF_0..3', '4 R'); s.gnd(780, 760)
s.L((780, 620), (390, 620), (390, 560), (430, 560))
s.o.append('<rect x="668" y="130" width="362" height="462" fill="none" stroke="#888" stroke-dasharray="6 4"/>'); s.T(1022, 610, 'XC: cs_cell with nu = 64', 12, 'end', GRY)
s.box(1070, 180, 290, 236, 'How it sets the current', ['fb is forced to vr = vref/2.', '64 units x Iu x 4 R = vref/2', 'Iu = vref / (512 R) = 0.504 uA', '', 'Array full scale: 256 x Iu x R', '= vref/2. R cancels, so only', 'the matching between resistors', 'matters, not their absolute value.', '', 'Loop: fb up, vbp up, current down.'], '#fff')
s.box(1070, 440, 290, 168, 'Servo loop, simulated', ['tt 27 C 3.3 V: 1.10 MHz, 65 deg', 'ff -40 C 3.6 V: 1.55 MHz, 60 deg', 'ss 110 C 3.0 V: 0.82 MHz, 68 deg', 'vrefh = 1.0 V: 0.71 MHz, 71 deg', '', 'No extra compensation capacitor: the', 'gates of all cells on vbp are the load.'], '#fff')
s.T(60, 860, 'When en = 0 the OTA pulls vbp to avdd, so every current cell is off. Divider and R_ref use the same unit resistor as the ladder (R = %s um).' % R, 12, c=GRY)
s.T(60, 878, 'Bias pins pb, nb, vbnc, vbpc, en go into XO; its transistor schematic is sheet 5.', 12, c=GRY)

# ------------------------------------------------------------------ 4 amplifier
s = Sheet(4, 'Output amplifier: amp2 (gain x2)', 'PMOS-input folded cascode (XOTA = ota_buf), class-A output stage, Miller compensation, resistive feedback.'); OUT.append(s)
s.L((180, 130), (1130, 130), w=2.4); s.N(180, 122, 'avdd')
s.L((330, 130), (330, 176)); s.mos(330, 210, 'p', 'X0', wl(SZ['pmir'], SZ['b_tail_m']), 'L', 'pba', 6); s.V(339, 238, '10 uA')
s.L((330, 244), (330, 290)); s.N(340, 276, 'tail', z=12); s.V(382, 276, '1.84 V'); s.L((250, 290), (410, 290)); s.dot(330, 290); s.L((250, 290), (250, 316)); s.L((410, 290), (410, 316))
s.mos(250, 350, 'p', 'X1', wl(SZ['b_in'], SZ['b_in_m']), 'L', 'fb', 10); s.mos(410, 350, 'p', 'X2', wl(SZ['b_in'], SZ['b_in_m']), 'R', None, 6); s.pin(500, 350, '', 'in'); s.L((460, 350), (478, 350)); s.N(506, 354, 'in'); s.V(506, 370, '0.825 V')
s.T(330, 385, 'bodies of X1, X2 on tail', 11, 'middle', GRY)
xa, xb = 640, 800; mid = 720
for x in (xa, xb): s.L((x, 130), (x, 176))
s.mos(xa, 210, 'p', 'X7', wl(SZ['b_pmir']), 'R', None, 36); s.mos(xb, 210, 'p', 'X8', wl(SZ['b_pmir']), 'L', None, 36); s.dot(mid, 210)
s.L((mid, 210), (mid, 262), (647, 262)); s.o.append('<path d="M647 262 A7 7 0 0 0 633 262" fill="none" stroke="#111" stroke-width="1.6"/>'); s.L((633, 262), (572, 262), (572, 420), (xa, 420)); s.dot(xa, 420)
s.L((xa, 244), (xa, 296)); s.L((xb, 244), (xb, 296)); s.N(xb + 8, 262, 'z2', z=12); s.V(xb + 30, 262, '2.82 V'); s.N(xa - 8, 283, 'z1', 'end', 12)
s.mos(xa, 330, 'p', 'X9', wl(SZ['b_pcas']), 'R', None, 36); s.mos(xb, 330, 'p', 'X10', wl(SZ['b_pcas']), 'L', None, 36); s.dot(mid, 330); s.L((mid, 330), (mid, 352)); s.N(mid, 366, 'vbpc', 'middle'); s.V(mid, 380, '1.58 V', 'middle')
s.L((xa, 364), (xa, 476)); s.L((xb, 364), (xb, 476)); s.N(xa + 8, 416, 'y1', z=12); s.V(xa + 30, 416, '1.98 V')
s.mos(xa, 510, 'n', 'X5', wl(SZ['b_ncas']), 'R', None, 36); s.mos(xb, 510, 'n', 'X6', wl(SZ['b_ncas']), 'L', None, 36); s.dot(mid, 510); s.L((mid, 510), (mid, 488)); s.N(mid, 481, 'vbnc', 'middle'); s.V(mid, 467, '1.71 V', 'middle')
s.L((xa, 544), (xa, 646)); s.L((xb, 544), (xb, 646)); s.mos(xa, 680, 'n', 'X3', wl(SZ['nmir'], SZ['b_sink_m']), 'R', None, 36); s.mos(xb, 680, 'n', 'X4', wl(SZ['nmir'], SZ['b_sink_m']), 'L', None, 36); s.dot(mid, 680); s.L((mid, 680), (mid, 664)); s.N(mid, 658, 'nba', 'middle'); s.V(mid, 644, '1.28 V', 'middle')
for x in (xa, xb): s.L((x, 714), (x, 740)); s.gnd(x, 740); s.V(x + (12 if x == xb else -12), 712, '10 uA', 'start' if x == xb else 'end')
s.L((250, 384), (250, 580), (403, 580)); s.hop(410, 580, xa); s.dot(xa, 580); s.N(480, 573, 'f1', z=12); s.V(502, 573, '0.64 V')
s.L((410, 384), (410, 612), (xa - 7, 612)); s.hop(xa, 612, xb); s.dot(xb, 612); s.N(480, 605, 'f2', z=12)
xo = 1040; s.L((xo, 130), (xo, 346)); s.mos(xo, 380, 'p', 'XO1', wl(SZ['o_p'], SZ['o_p_m']), 'L', None, 0); s.L((xb, 420), (900, 420)); s.dot(xb, 420); s.L((900, 420), (940, 420), (940, 380), (996, 380)); s.N(812, 413, 'vo1', z=12); s.V(812, 436, '2.27 V'); s.dot(870, 420)
s.L((940, 130), (940, 176)); s.mos(940, 210, 'p', 'XE', '4/0.5', 'L', 'en', 0); s.L((940, 244), (940, 380)); s.dot(940, 380); s.T(949, 237, 'pull-up, off', 10.5, c=GRY)
s.L((xo, 414), (xo, 646)); s.mos(xo, 680, 'n', 'XO2', wl(SZ['o_sink'], SZ['o_sink_m']), 'L', 'nba', 0); s.L((xo, 714), (xo, 740)); s.gnd(xo, 740); s.V(xo + 12, 712, '30 uA')
s.L((870, 420), (870, 540), (880, 540)); s.ch(880, 944, 540, 'XCC', 'mim %gx%g m%d' % (*SZ['cc'], SZ['cc_m'])); s.L((944, 540), (966, 540)); s.rh(966, xo, 540, 'XRZ', '%s hipo' % wl(SZ['rz'])); s.dot(xo, 540); s.N(950, 533, 'zc', 'middle', 11)
s.L((xo, 470), (1290, 470)); s.dot(xo, 470); s.pin(1290, 470, 'out', 'out'); s.V(1296, 492, '1.65 V'); s.dot(1190, 470); s.rv(1190, 470, 600, 'XRF2_0..3', '4 R'); s.dot(1190, 600); s.L((1190, 600), (1150, 600)); s.N(1144, 604, 'fb', 'end'); s.rv(1190, 600, 740, 'XRF1_0..3', '4 R'); s.gnd(1190, 740)
s.o.append('<rect x="60" y="640" width="515" height="270" fill="none" stroke="#888" stroke-dasharray="6 4"/>'); s.T(70, 660, 'Local bias gating (amplifier fully off when en = 0)', 12.5, b=True)
s.N(84, 764, 'nb', 'end'); s.tg(90, 200, 760, 'XGNn, XGNp', '2/0.5, 4/0.5', 'en', 'enb'); s.L((200, 760), (288, 760)); s.N(293, 764, 'nba'); s.L((265, 760), (265, 792)); s.dot(265, 760); s.mos(265, 826, 'n', 'XGN0', '2/0.5', 'R', 'enb', 0); s.gnd(265, 860)
s.N(362, 764, 'pb', 'end'); s.tg(368, 470, 760, 'XGPn, XGPp', '2/0.5, 4/0.5', 'en', 'enb'); s.L((470, 760), (520, 760)); s.N(525, 764, 'pba'); s.L((495, 760), (495, 750)); s.dot(495, 760); s.vdd(495, 682); s.mos(495, 716, 'p', 'XGP0', '4/0.5', 'R', 'en', 0)
s.T(600, 830, 'Loop in the full DAC: 0.5 to 0.9 MHz, phase margin 75 to 84 deg. Offset sigma 2.3 mV, gain sigma 0.056 % (60 seeds).', 12, c=GRY)
s.T(600, 848, 'Linear to 0.23 LSB worst corner. Output range with the load to mid-supply: 0.075 V to avdd - 0.014 V.', 12, c=GRY)
s.T(600, 884, 'Port names inside ota_buf: inp = fb, inn = in, out = vo1, pb = pba, nb = nba.', 12, c=GRY); s.T(600, 866, 'R = unit resistor %s um (12.78 kohm). All other PMOS bodies on avdd, NMOS bodies on avss.' % R, 12, c=GRY)

# ------------------------------------------------------------------ 5 servo OTA + bias
s = Sheet(5, 'Servo amplifier ota_ref and bias generator hd_bias', 'ota_ref is the same circuit as ota_buf on sheet 4 with the sizes in the table. nb and pb each carry a 10 uA mirror unit.'); OUT.append(s)
s.T(60, 118, 'Folded-cascode OTA: one circuit, two size sets', 15, b=True)
rows = [('device', 'job', 'ota_buf (output amp)', 'ota_ref (servo)'), ('X0', 'tail source, PMOS, gate pb', wl(SZ['pmir'], SZ['b_tail_m']) + ', 10 uA', wl(SZ['pmir'], SZ['r_tail_m']) + ', 20 uA'),
        ('X1, X2', 'input pair, PMOS, body = tail', wl(SZ['b_in'], SZ['b_in_m']), wl(SZ['r_in'], SZ['r_in_m'])), ('X3, X4', 'folding sinks, NMOS, gate nb', wl(SZ['nmir'], SZ['b_sink_m']) + ', 10 uA each', wl(SZ['nmir'], SZ['r_sink_m']) + ', 20 uA each'),
        ('X5, X6', 'NMOS cascodes, gate vbnc', wl(SZ['b_ncas']), wl(SZ['r_ncas'])), ('X7, X8', 'PMOS mirror, gate y1', wl(SZ['b_pmir']), wl(SZ['r_pmir'])), ('X9, X10', 'PMOS cascodes, gate vbpc', wl(SZ['b_pcas']), wl(SZ['r_pcas'])),
        ('XE', 'output to avdd when en = 0, PMOS', '4/0.5', '4/0.5'), ('out goes to', '', 'vo1 (gate of XO1)', 'vbp (all cells)'), ('inp / inn', '', 'fb / core', 'fb / vr')]
for k, r in enumerate(rows):
    y = 150 + 24 * k
    for x, t in zip((64, 190, 480, 720), r): s.T(x, y, t, 12.5, b=(k == 0 or x == 64), c=BLK if k == 0 or x == 64 else '#333')
    s.L((60, y + 7), (960, y + 7), w=0.7, c='#bbb')
s.T(990, 150, 'Connections (d g s b)', 12.5, b=True)
for k, t in enumerate(('X0  tail pb  avdd avdd', 'X1  f1  inp tail tail', 'X2  f2  inn tail tail', 'X3  f1  nb  avss avss', 'X4  f2  nb  avss avss', 'X5  y1  vbnc f1  avss', 'X6  out vbnc f2  avss', 'X7  z1  y1  avdd avdd', 'X8  z2  y1  avdd avdd', 'X9  y1  vbpc z1  avdd', 'X10 out vbpc z2  avdd', 'XE  out en  avdd avdd')): s.T(990, 172 + 18 * k, t, 12, m=True, c='#333')
s.T(60, 430, 'hd_bias', 15, b=True); T0, B0 = 480, 870
s.L((440, T0), (1200, T0), w=2.4); s.N(440, T0 - 8, 'avdd')
s.pin(110, 620, 'ibias'); s.V(60, 645, '10 uA in'); s.L((110, 620), (200, 620)); s.L((150, 620), (150, 696)); s.dot(150, 620); s.mos(150, 730, 'n', 'XB0', wl(SZ['nmir']), 'R', None, 0); s.L((194, 730), (200, 730), (200, 665), (150, 665)); s.dot(150, 665); s.L((150, 764), (150, B0)); s.gnd(150, B0)
s.tg(200, 340, 620, 'XE1, XE2', '5/0.5 each', 'en', 'enb'); s.L((340, 620), (372, 620), (372, 792)); s.N(344, 612, 'nb'); s.V(368, 612, '1.28 V')
s.L((290, 792), (870, 792)); s.dot(372, 792); s.mos(290, 826, 'n', 'XE3', '2/0.5', 'L', 'enb', 0); s.L((290, 860), (290, B0)); s.gnd(290, B0)
cols = [(480, 'XB1', wl(SZ['nmir']), 'XP1', wl(SZ['pmir']), 'pb', '2.01 V'), (730, 'XB2', '7/16', 'XP2', wl(SZ['d_bpc']), 'vbpc', '1.58 V'), (930, 'XB3', '7/16', 'XP3', wl(SZ['d_vcp']), 'vcp', '1.03 V')]
for x, nn, ns, pn, ps, lab, v in cols:
    s.L((x, T0), (x, 521)); s.mos(x, 555, 'p', pn, ps, 'L'); s.L((x - 44, 555), (x - 60, 555), (x - 60, 620), (x, 620)); s.dot(x, 620); s.L((x, 589), (x, 691)); s.mos(x, 725, 'n', nn, ns, 'L'); s.L((x - 44, 725), (x - 60, 725), (x - 60, 792)); s.dot(x - 60, 792)
    s.L((x, 759), (x, B0)) ; s.gnd(x, B0); w = 100 if lab == 'pb' else 40; s.L((x, 640), (x + w, 640)); s.dot(x, 640); s.N(x + w + 5, 644, lab); s.V(x + w + 5, 660, v)
s.L((565, T0), (565, 521)); s.mos(565, 555, 'p', 'XE4', '2/0.5', 'R', 'en', 0); s.L((565, 589), (565, 640)); s.dot(565, 640)
x = 1140; s.L((x, T0), (x, 521)); s.mos(x, 555, 'p', 'XP4', '14/4', 'L', 'pb', 0); s.L((x, 589), (x, 691)); s.mos(x, 725, 'n', 'XB4', wl(SZ['d_bnc']), 'L'); s.L((x - 44, 725), (x - 60, 725), (x - 60, 660), (x, 660)); s.dot(x, 660); s.L((x, 759), (x, B0)); s.gnd(x, B0); s.L((x, 640), (x + 40, 640)); s.dot(x, 640); s.N(x + 45, 644, 'vbnc'); s.V(x + 45, 660, '1.71 V')
s.T(60, 922, 'Branch currents: XB1 and XP1 10 uA; XB2, XB3, XP4 5 uA. XP2, XP3, XB4 are long thin diodes that make the cascode voltages.', 12, c=GRY)
s.T(60, 940, 'ibias direction assumed: the harness pushes 10 uA into the pin (8 to 12 uA allowed).', 12, c=GRY)

# ------------------------------------------------------------------ 6 logic
s = Sheet(6, 'Logic: level shifter, decoder, enable logic', 'All gates are sky130_fd_sc_hvl cells on avdd / avss (3.3 V). Power pins: VGND = VNB = avss, VPB = VPWR = avdd.'); OUT.append(s)
s.T(60, 120, 'hd_ls (15 used)', 15, b=True)
s.box(170, 145, 170, 66, 'XL', ['lsbuflv2hv_1']); s.box(400, 145, 110, 66, 'XI1', ['inv_2']); s.box(590, 145, 110, 66, 'XI2', ['inv_2'])
s.L((120, 178), (170, 178)); s.N(114, 182, 'd', 'end'); s.L((340, 178), (400, 178)); s.N(370, 170, 'x', 'middle', 12); s.L((510, 178), (590, 178)); s.dot(550, 178); s.L((550, 178), (550, 235)); s.N(550, 250, 'qb', 'middle'); s.L((700, 178), (750, 178)); s.N(756, 182, 'q'); s.T(170, 230, 'LVPWR = dvdd (1.8 V)', 11, c=GRY)
s.T(60, 300, 'hd_dec3 (2 used): 3 bits to 7 thermometer lines', 15, b=True)
dec = [('t1', 'or3_1', 'a, b, c', 'a + b + c'), ('t2', 'or2_1', 'a, b', 'a + b'), ('t3', 'a21o_1', 'b, c, a', 'b c + a'), ('t4', 'buf_1', 'a', 'a'), ('t5', 'o21a_1', 'b, c, a', '(b + c) a'), ('t6', 'and2_1', 'a, b', 'a b'), ('t7', 'and3_1', 'a, b, c', 'a b c')]
for x, t in zip((64, 150, 270, 400, 520), ('line', 'gate XG<j>', 'inputs in order', 'function', 'output')): s.T(x, 328, t, 12.5, b=True)
for k, (t, g, i, f) in enumerate(dec):
    y = 352 + 24 * k; s.L((60, y - 17), (640, y - 17), w=0.7, c='#bbb')
    for x, q in zip((64, 150, 270, 400, 520), (t, g, i, f, 'x%d to buf_4 to %s' % (k + 1, t))): s.T(x, y, q, 12.5, m=(x in (150, 270)), c='#333')
s.T(60, 554, 'a = MSB. t<j> is 1 when the 3-bit number is j or more.', 12, c=GRY); s.T(60, 536, 'XR: a b c = b11 b10 b9 gives row lines r1..r7.   XK: a b c = b8 b7 b6 gives column lines c1..c7.', 12, c=GRY)
s.T(60, 592, 'Enable logic in hybrid12', 15, b=True)
en = [('selav_b', 'nand2_1(en, rsb)', 'low when the reference is avdd (ref_sel = 0)'), ('selex_b', 'nand2_1(en, rs)', 'low when the reference is vrefh'), ('selex', 'inv_2(selex_b)', ''), ('aen_b', 'nand2_1(en, bypb)', 'low when the amplifier is on'), ('aen', 'inv_2(aen_b)', ''), ('ten_b', 'nand2_1(en, byp)', 'low when core is routed to out_unbuf'), ('ten', 'inv_2(ten_b)', '')]
for k, (o, g, w) in enumerate(en):
    y = 620 + 24 * k; s.N(64, y, o); s.T(150, y, '= ' + g, 12.5, m=True, c='#333'); s.T(350, y, w, 12, c=GRY); s.L((60, y + 7), (700, y + 7), w=0.7, c='#bbb')
s.T(60, 815, 'en, rs, byp come from ena, ref_sel, buf_byp through hd_ls; enb, rsb, bypb are the inverted outputs.', 12, c=GRY)
s.T(780, 300, 'Which unary cell sits where (cell number k)', 15, b=True); gx, gy, cw, chh = 850, 350, 58, 44
for j in range(1, 9): s.N(gx + (j - .5) * cw, gy - 8, 'c%d' % j if j < 8 else 'avss', 'middle', 11)
for i in range(8):
    s.N(gx - 8, gy + i * chh + 27, 'i=%d' % i, 'end', 11)
    for j in range(1, 9):
        k = 8 * i + j; x, y = gx + (j - 1) * cw, gy + i * chh
        s.o.append('<rect x="%g" y="%g" width="%g" height="%g" fill="%s" stroke="#888"/>' % (x, y, cw, chh, '#fff' if k < 64 else '#ddd')); s.T(x + cw / 2, y + 27, str(k) if k < 64 else 'none', 13 if k < 64 else 11, 'middle')
s.T(850, 728, 'Schematic order only. The layout should scatter the', 12, c=GRY); s.T(850, 745, 'cells to cancel gradients; the netlist does not change.', 12, c=GRY)
if __name__ == '__main__':
    d = sys.argv[1]; os.makedirs(d, exist_ok=True); print('\n'.join(q.save(d) for q in OUT))
