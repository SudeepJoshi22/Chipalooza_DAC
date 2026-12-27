#!/usr/bin/env python3
"""Draws the diagrams of designs/hybrid/README.md (img/arch_*.svg).   usage: draw_readme.py outdir [png]"""
import sys
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Polygon
plt.rcParams.update({'font.family': 'DejaVu Sans', 'svg.fonttype': 'path', 'svg.hashsalt': 'hybrid12'})
INK, MUT, LINE = '#1f2933', '#5b6770', '#52606d'
BLUE, ORNG, GRN, GRY, PUR = ('#dbeafe', '#2563eb'), ('#ffedd5', '#c2570c'), ('#dcfce7', '#15803d'), ('#f1f5f9', '#64748b'), ('#ede9fe', '#6d28d9')


def fig(w, h, title):
    f, a = plt.subplots(figsize=(w / 10, h / 10)); f.subplots_adjust(0, 0, 1, 1); a.set_xlim(0, w); a.set_ylim(0, h); a.axis('off')
    f.patch.set_facecolor('white'); a.text(2, h - 3.2, title, fontsize=13, weight='bold', color=INK, va='center'); return f, a


def box(a, x, y, w, h, t, c, sub=None, z=10.5):
    a.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0,rounding_size=1', fc=c[0], ec=c[1], lw=1.5, zorder=2))
    a.text(x + w / 2, y + h / 2 + (1.9 if sub else 0), t, ha='center', va='center', fontsize=z, weight='bold', color=INK, zorder=3)
    if sub: a.text(x + w / 2, y + h / 2 - 1.9, sub, ha='center', va='center', fontsize=8.5, color=MUT, zorder=3, linespacing=1.3)


def wire(a, *p, arrow=False, c=LINE, lw=1.5, ls='-'):
    if arrow: a.annotate('', p[-1], p[-2], arrowprops=dict(arrowstyle='-|>', color=c, lw=lw, shrinkA=0, shrinkB=0, ls=ls), zorder=1); p = p[:-1]
    if len(p) > 1: a.plot(*zip(*p), color=c, lw=lw, ls=ls, zorder=1, solid_joinstyle='round')


def dot(a, x, y): a.add_patch(Circle((x, y), .55, color=LINE, zorder=4))
def T(a, x, y, t, z=9, c=INK, ha='center', **k): a.text(x, y, t, fontsize=z, color=c, ha=ha, va='center', linespacing=1.35, zorder=5, **k)
def gnd(a, x, y):
    for k, w in enumerate((1.8, 1.1, .4)): a.plot([x - w, x + w], [y - .8 * k] * 2, color=LINE, lw=1.5)


def res(a, x, y0, y1, t, side=1):
    """vertical resistor from y0 (top) to y1 (bottom)"""
    m = (y0 + y1) / 2; wire(a, (x, y0), (x, m + 2.6)); wire(a, (x, m - 2.6), (x, y1))
    a.add_patch(FancyBboxPatch((x - 1, m - 2.6), 2, 5.2, boxstyle='square,pad=0', fc='white', ec=INK, lw=1.4, zorder=2)); T(a, x + 2 * side, m, t, 9, ha='left' if side > 0 else 'right')


def resh(a, x0, x1, y, t):
    m = (x0 + x1) / 2; wire(a, (x0, y), (m - 2.6, y)); wire(a, (m + 2.6, y), (x1, y))
    a.add_patch(FancyBboxPatch((m - 2.6, y - 1), 5.2, 2, boxstyle='square,pad=0', fc='white', ec=INK, lw=1.4, zorder=2)); T(a, m, y + 2.5, t, 9)


def overview():
    f, a = fig(120, 62, 'From code to voltage')
    T(a, 5, 40, 'd11..d0', 10, weight='bold'); wire(a, (9.5, 40), (14, 40), arrow=True)
    box(a, 14, 33, 13, 14, 'Level\nshifters', GRY, None); T(a, 20.5, 31, '1.8 V to 3.3 V', 8.5, MUT)
    box(a, 34, 45, 15, 9, 'Decoder', GRY, 'row + column'); wire(a, (27, 44), (30.5, 44), (30.5, 49.5), (34, 49.5), arrow=True); T(a, 30, 52, 'd11..d6', 8.5, MUT)
    box(a, 57, 45, 21, 9, '63 equal cells', BLUE, '64 LSB each'); wire(a, (49, 49.5), (57, 49.5), arrow=True)
    box(a, 57, 33.5, 21, 8, '2 binary cells', BLUE, '32 and 16 LSB'); wire(a, (27, 37.5), (57, 37.5), arrow=True); T(a, 42, 39.2, 'd5, d4', 8.5, MUT)
    box(a, 57, 22, 21, 8, '4 small cells', BLUE, '1 unit each'); wire(a, (27, 34.5), (30.5, 34.5), (30.5, 26), (57, 26), arrow=True); T(a, 42, 27.7, 'd3..d0', 8.5, MUT)
    box(a, 86, 24, 12, 20, 'R-2R\nladder', ORNG, None)
    wire(a, (78, 49.5), (92, 49.5), (92, 44), arrow=True); wire(a, (78, 37.5), (86, 37.5), arrow=True); wire(a, (78, 26), (86, 26), arrow=True); T(a, 85, 51.3, 'currents', 8.5, MUT)
    a.add_patch(Polygon([(104, 40), (104, 28), (113, 34)], fc=GRN[0], ec=GRN[1], lw=1.5, zorder=2)); T(a, 106.9, 34, 'x2', 10.5, weight='bold')
    wire(a, (98, 34), (104, 34), arrow=True); wire(a, (113, 34), (118, 34), arrow=True); T(a, 115.7, 36.5, 'out', 10, weight='bold')
    T(a, 104, 22.5, 'core voltage\n0 to vref/2', 8.5, MUT); T(a, 114.5, 29.5, '0 to vref', 8.5, MUT)
    box(a, 14, 6, 17, 9, 'Bias', GRY, '10 uA in'); T(a, 5, 10.5, 'ibias', 10, weight='bold'); wire(a, (8, 10.5), (14, 10.5), arrow=True)
    box(a, 45, 6, 24, 9, 'Reference servo', PUR, 'sets the cell current'); T(a, 38, 18, 'avdd or vrefh', 9, weight='bold'); wire(a, (38, 16.5), (38, 12.5), (45, 12.5), arrow=True); wire(a, (31, 8.5), (45, 8.5), arrow=True)
    wire(a, (69, 10.5), (82, 10.5), (82, 18.5), (67.5, 18.5), (67.5, 22), arrow=True, c=PUR[1]); T(a, 83.5, 14, 'one bias voltage\nfor all cells', 8.5, PUR[1], ha='left')
    return f


def example():
    f, a = fig(120, 47, 'Worked example: code 1000 at vref = 3.3 V')
    T(a, 2, 37.5, '1000  =  15 x 64  +  32  +  0 x 16  +  8  +  0  +  0  +  0', 12, ha='left', weight='bold')
    x0, y0, s = 3, 6, 3.05
    for k in range(64):
        x, y = x0 + (k % 8) * s, y0 + (7 - k // 8) * s; on = k < 15
        if k == 63: continue
        a.add_patch(FancyBboxPatch((x, y), 2.5, 2.5, boxstyle='round,pad=0,rounding_size=.4', fc=BLUE[1] if on else 'white', ec=BLUE[1] if on else '#cbd5e1', lw=1))
    T(a, 15, 32.6, '63 equal cells: 15 on', 9.5); T(a, 15, 3.2, '15 x 64 = 960 LSB', 9.5, BLUE[1], weight='bold')
    rows = [('d5', '32 LSB', 1), ('d4', '16 LSB', 0), ('d3', '8 LSB', 1), ('d2', '4 LSB', 0), ('d1', '2 LSB', 0), ('d0', '1 LSB', 0)]
    for i, (n, w, on) in enumerate(rows):
        y = 27 - i * 4; a.add_patch(FancyBboxPatch((40, y), 3, 3, boxstyle='round,pad=0,rounding_size=.4', fc=BLUE[1] if on else 'white', ec=BLUE[1] if on else '#cbd5e1', lw=1)); T(a, 38, y + 1.5, n, 9.5, ha='right'); T(a, 44.5, y + 1.5, w, 9.5, INK if on else MUT, ha='left')
    T(a, 43, 32.6, 'smaller cells', 9.5); T(a, 43, 3.2, '32 + 8 = 40 LSB', 9.5, BLUE[1], weight='bold')
    wire(a, (54, 18), (60, 18), arrow=True)
    box(a, 60, 11, 16, 14, 'Current', BLUE, '62.5 units x 0.504 uA\n= 31.5 uA'); wire(a, (76, 18), (81, 18), arrow=True)
    box(a, 81, 11, 16, 14, 'Core', ORNG, '31.5 uA x 12.8 kohm\n= 0.403 V'); wire(a, (97, 18), (102, 18), arrow=True)
    box(a, 102, 11, 15, 14, 'Output', GRN, 'x 2\n= 0.806 V')
    T(a, 88.5, 6, 'check: 1000 / 4096 x 3.3 V = 0.806 V', 9.5, MUT)
    return f


def fet(a, x, y, n, sub):
    box(a, x - 7, y - 2.7, 14, 5.4, n, BLUE, None, 9.5); T(a, x + 8.2, y, sub, 8.5, MUT, ha='left')


def cell_ladder():
    f, a = fig(120, 58, 'One current cell, and the ladder that makes the small steps')
    x = 20; T(a, x, 50.5, 'avdd', 9.5, weight='bold'); a.plot([x - 3, x + 3], [49, 49], color=LINE, lw=2)
    wire(a, (x, 49), (x, 19.5)); fet(a, x, 43, 'current source', 'long device: good matching'); fet(a, x, 33.5, 'cascode', 'hides the output voltage'); dot(a, x, 24)
    wire(a, (12, 19.5), (12, 24), (28, 24), (28, 19.5)); wire(a, (x, 24), (x, 19.5), c='white', lw=3)
    box(a, 7, 14, 10, 5.4, 'switch', BLUE, None, 9.5); box(a, 23, 14, 10, 5.4, 'switch', BLUE, None, 9.5)
    wire(a, (12, 14), (12, 8), arrow=True); wire(a, (28, 14), (28, 9)); gnd(a, 28, 9); T(a, 12, 5.8, 'to the ladder\nwhen the bit is 1', 8.5); T(a, 31, 5.2, 'to ground when 0', 8.5)
    T(a, 38, 26.5, 'the current never stops,\nit only changes path', 8.5, MUT, ha='left')
    y = 25; X = [61, 73.5, 86, 98.5, 111]; names = ['63 cells,\nd5, d4', 'd3', 'd2', 'd1', 'd0']; wt = ['x 1', 'x 1/2', 'x 1/4', 'x 1/8', 'x 1/16']
    for k, xx in enumerate(X):
        wire(a, (xx, 39), (xx, y), arrow=True, c=BLUE[1]); T(a, xx, 42.5, names[k], 9.5, BLUE[1], weight='bold'); T(a, xx + 1.2, 34, wt[k], 9, ha='left', weight='bold')
        dot(a, xx, y); res(a, xx, y, 11, '2R' if k < 4 else 'R'); gnd(a, xx, 11)
        if k < 4: resh(a, xx, X[k + 1], y, 'R')
    wire(a, (61, y), (54, y), arrow=True, c=ORNG[1]); T(a, 53, 20.5, 'core\nvoltage', 9.5, ORNG[1], weight='bold')
    T(a, 86, 5, 'R = 12.8 kohm. Each step to the right halves what a cell adds to the core voltage.', 8.5, MUT)
    return f


def reference():
    f, a = fig(120, 54, 'Why the resistor value cancels')
    T(a, 12, 45, 'vref', 10, weight='bold'); res(a, 12, 43, 31, '8 R'); res(a, 12, 27, 15, '8 R'); wire(a, (12, 31), (12, 27)); dot(a, 12, 29); gnd(a, 12, 15); T(a, 20, 31, 'vref/2', 9.5, PUR[1], weight='bold')
    wire(a, (12, 29), (30, 29)); a.add_patch(Polygon([(30, 33), (30, 19), (41, 26)], fc=PUR[0], ec=PUR[1], lw=1.5, zorder=2)); T(a, 33.7, 26, 'servo', 9.5, weight='bold')
    wire(a, (41, 26), (47, 26), (47, 38), (52, 38), arrow=True, c=PUR[1]); box(a, 52, 33, 17, 10, '64 units', BLUE, 'copy of the cells')
    wire(a, (60.5, 33), (60.5, 24)); res(a, 60.5, 24, 10, '4 R'); gnd(a, 60.5, 10); dot(a, 60.5, 24); wire(a, (60.5, 24), (51, 24), (51, 13), (26, 13), (26, 23), (30, 23), arrow=True); T(a, 38, 10.8, 'feedback: this node is held at vref/2', 8.5, MUT)
    wire(a, (47, 38), (47, 47), (90, 47), (90, 43), arrow=True, c=PUR[1]); dot(a, 47, 38); T(a, 72, 49, 'same bias voltage', 8.5, PUR[1])
    box(a, 81, 33, 18, 10, 'up to 256 units', BLUE, 'the DAC cells'); wire(a, (90, 33), (90, 24)); res(a, 90, 24, 10, 'R'); gnd(a, 90, 10); dot(a, 90, 24); wire(a, (90, 24), (101, 24), arrow=True, c=ORNG[1]); T(a, 109, 24, 'core voltage', 9.5, ORNG[1], weight='bold')
    T(a, 60, 4.2, '64 units x 4 R  =  256 units x R  =  vref/2.   If R is 10 % high, the servo makes the current 10 % lower.', 10, weight='bold')
    return f


if __name__ == '__main__':
    out = sys.argv[1]; ext = sys.argv[2] if len(sys.argv) > 2 else 'svg'
    for n in ('overview', 'example', 'cell_ladder', 'reference'): globals()[n]().savefig('%s/arch_%s.%s' % (out, n, ext), dpi=130, metadata={'Date': None} if ext == 'svg' else None)
