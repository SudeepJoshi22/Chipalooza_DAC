# r2r12: plain 12-bit voltage-mode R-2R DAC (sky130) with a full measurement flow

A deliberately simple DAC used to learn the flow: schematic -> netlist -> simulate every DAC
parameter -> analyse. Everything runs inside the IIC-OSIC-TOOLS Docker image.

## Tools
| tool | used for |
|---|---|
| **xschem** | schematic (`r2r12.sch`, `r2r12.sym`); `xschem -n` writes the SPICE netlist |
| **ngspice** | DC sweep, transient, AC, noise, Monte Carlo |
| **sky130A PDK** | `res_xhigh_po` (2000 ohm/sq, per-instance mismatch), `nfet/pfet_g5v0d10v5` (5 V devices) |
| **python (numpy, matplotlib)** | schematic generator, testbench generator, INL/DNL analysis |

## The circuit
```
 n0 -R- n1 -R- ... -R- n11 = out        vout = vref * code / 4096
 |      |             |
 2R     2R            2R                 one 2R leg per bit (2R = two unit resistors in series)
 |      |             |
 SPDT   SPDT          SPDT               leg -> vref (bit=1) or vss (bit=0): two transmission gates
 + termination: 2R from n0 to vss        + one inverter per bit makes the complement bit
```
37 unit resistors (xhrpoly W=1 um, L=9.5 um, ~20 kohm) and 72 FETs. One 3.3 V supply, 3.3 V logic.
Schematic style: by default signal connections are real wires (`--style wires`); net-name labels are used only for the
supply rails, bulk ties, the ladder-node names and the I/O pins. `--style labels` gives the old all-labels version.
`--leg_dL` shortens every *switched* leg resistor by that length to absorb the switch on-resistance (see "Lessons").

## Run everything
```bash
scripts/dk.sh r2r12 './run_all.sh 0.24'      # generate -> netlist -> 4 simulations -> analysis (about 7 min)
scripts/dk.sh r2r12 './mc.sh 8'              # Monte Carlo, 8 seeds in parallel
```
Outputs land in `r2r12/sim/`: `*_metrics.json`, `*.png`.

Step by step (all inside the container; `scripts/dk.sh r2r12 '<cmd>'` wraps one command):
```bash
python3 gen_sch.py --leg_dL 0.24 --out .                    # writes r2r12.sch + r2r12.sym
PDK=sky130A xschem --no_x --rcfile $PDK_ROOT/sky130A/libs.tech/xschem/xschemrc \
      --tcl "set top_is_subckt 1" -n -s -q -o net r2r12.sch   # writes net/r2r12.spice (exit code 10 is normal)
python3 tb.py static --tag static                           # writes sim/static.spice
ngspice -b sim/static.spice                                 # writes sim/static.txt
python3 analyze.py static sim/static
```

## Drawing / editing the schematic by hand
Start a GUI shell (`./start_x.sh` or `./start_vnc.sh` in `~/iic-osic-tools`), then:
`PDK=sky130A xschem r2r12.sch`. Keys: `Insert` place part, `w` wire, `q` edit properties, `N` netlist, `Ctrl+S` save.
Net names come from label pins, not from wire properties (two labels on one wire = two names, one net is silently lost).
Headless picture: `xvfb-run -a xschem ... --tcl "after 3000 {xschem zoom_full; xschem print png r2r12.png 2400 1000; exit}" r2r12.sch`.

## How each DAC parameter is measured
| parameter | testbench | how it is computed (`analyze.py`) |
|---|---|---|
| transfer curve, offset, gain error | `tb.py static`: `.dc` over code 0..4095, bits made by behavioural sources | least-squares line: intercept = offset, slope/ideal-1 = gain error |
| INL (endpoint, best fit) | same | deviation from the line through code 0 and 4095 / from the LSQ line, in LSB |
| DNL, monotonicity, missing codes | same | (V[k+1]-V[k])/LSB - 1; monotonic if all steps > 0; missing code if DNL <= -1 |
| major-carry DNL per bit | same | DNL at codes 2^b-1 -> 2^b (tells which bit's weight is wrong) |
| supply current / power vs code | same (`i(Vref)`) | min / max / mean power |
| mismatch statistics | `tb.py static --mc SEED` (`mc_mm_switch=1`), `mc.sh` | mean/std/worst INL, DNL, % monotonic, % INL<=4 LSB |
| temperature drift | `tb.py static --temp T` | compare offset/gain/INL between runs |
| process corner | `tb.py static --corner ss` (tt ff ss sf fs) | same |
| settling time | `tb.py tran` (code step, 200 ps edges) | last time |vout - final| > 0.5 LSB |
| glitch peak / area | same, bit skew `--skew` (falling bits first, worst case) | excursion outside the two end levels |
| output impedance | `tb.py ac`: 1 A AC test current into `out` | |v(out)| at low frequency |
| bandwidth | same, AC on vref | -3 dB of vref -> out |
| supply rejection | same, AC on vdd | vdd -> out in dB |
| noise | same, `.noise v(out) Vref` | density at 1 kHz, integrated rms vs 1 LSB |
Not covered yet: THD/SFDR (needs a long sine transient + FFT), layout parasitics (needs Magic extraction), the
1.8 V -> 3.3 V level shifters, and an output buffer.

## Lessons from the first runs
1. With ideal, perfectly matched resistors the plain ladder with real 5 V transmission gates is **not monotonic**
   (DNL -33 LSB at the MSB carry, 41 missing codes): the switch on-resistance (hundreds of ohms) adds to every
   2R leg, the node attenuation is no longer 1/2, and the error doubles with every bit.
2. The fix is to shorten each switched leg by the nominal Ron (`--leg_dL ~0.24 um`). The best trim differs a little
   per bit (0.236 for bit 11, 0.25 for bit 10), because Ron is not identical in every leg. That residual and the
   resistor mismatch are what limit a plain 12-bit R-2R.

Add `--raw` to any `tb.py` command to also write ngspice raw files for the waveform viewer `gaw`.
