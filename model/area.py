"""Area estimate (um^2) for the two 6+6 leapfrog candidates in sky130, xhrpoly resistors."""
from arch import A_R, RSH
import math

TG = 24.0          # um^2 per transmission gate incl. routing, calibrated on rdac3v_8bit
                   # (13,222 um^2 = 256 small R + 510 TG + level shifters + decode)
FOLLOWER = 1406.0  # um^2  follower_amp (sky130_ef_ip__samplehold), measured from GDS
LPOPAMP = 80668.0  # um^2  lpopamp 444 x 182 um, measured from GDS
OVERHEAD = 1.25    # routing, guard rings, dummies, bias, level shifters, decoders

def res_fp(a, R):
    """footprint of one xhrpoly resistor with body area a=W*L (um^2) and value R (ohm)"""
    n = R / RSH                       # squares
    W = math.sqrt(a / n); L = a / W
    return (W + 0.8) * (L + 2.4), W, L

def area(arch, a_c, a_f, Rc=20e3, Rf=20e3, buf_um2=FOLLOWER, n_buf=3):
    fp_c, Wc, Lc = res_fp(a_c, Rc)
    fp_f, Wf, Lf = res_fp(a_f, Rf)
    coarse_res = 64 * fp_c
    coarse_sw  = (33 + 32) * TG                       # A mux on even taps, B mux on odd taps
    if arch == 'r2r':
        fine_res = 19 * fp_f                          # 5 series + 14 (7 legs x 2 units)
        fine_sw  = 7 * 2 * TG                         # each leg switches between A and B
    else:
        fine_res = 64 * fp_f
        fine_sw  = (64 + 63) * TG                     # 64:1 mux tree
    core = coarse_res + coarse_sw + fine_res + fine_sw
    tot = (core + n_buf * buf_um2) * OVERHEAD
    return dict(coarse_res=coarse_res, coarse_sw=coarse_sw, fine_res=fine_res, fine_sw=fine_sw,
                buffers=n_buf * buf_um2, total_mm2=tot / 1e6, Wc=Wc, Lc=Lc)

if __name__ == "__main__":
    print("coarse unit-resistor area -> sigma and string area (R=20k, 64 units, xhrpoly)")
    for s in [0.01, 0.005, 0.003, 0.002, 0.001]:
        a = (A_R / s) ** 2; fp, W, L = res_fp(a, 20e3)
        print(f"  sigma {s*100:.1f}%  W*L={a:7.0f} um2  (W={W:.1f} L={L:.1f})  footprint {fp:7.0f} um2  x64 = {64*fp/1e6:.4f} mm2")
