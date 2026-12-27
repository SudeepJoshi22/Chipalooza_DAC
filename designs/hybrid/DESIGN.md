# hybrid12: design brief

12-bit DAC for Chipalooza #4, candidate C of the proposal, chosen on 2026-12-27 (`docs/design_selection.md`): current-steering cells plus a small R-2R ladder.
The schematic is `hybrid12.sch`. The exact netlist is `hybrid12_ref.spice`.

**Status: the main design.** Drawn in xschem (`hybrid12.sch`), same circuit as the reference netlist, simulated before layout.
Open it with `scripts/gui.sh designs/hybrid/hybrid12.sch`. Results: `RESULTS.md`. Why this design: `docs/design_selection.md`.
Sizes, topology and limits are the user's decisions; section 7 lists what is still open.

## 1. What the circuit does

One unit current cell gives Iu = 0.504 uA (at 3.3 V). A code switches between 0 and 256 unit currents into a resistor
R = 12.8 kohm, so the core swings from 0 to vref/2. The output amplifier doubles that to 0..vref.

| Code bits | Made by | Size |
|---|---|---|
| d11..d6 | 63 equal ("unary") cells, one more switches on per step of 64 codes | 4 units each |
| d5, d4 | 2 binary cells | 2 units, 1 unit |
| d3..d0 | 4 cells of 1 unit, divided by the R-2R ladder | 1/2, 1/4, 1/8, 1/16 unit at the output |

The idea comes from Wang, Zhang, Shi, "A 4.7-mW 12-bit 100-MS/s Hybrid DAC" (IEEE, 2018). Its results are post-layout
simulations, not silicon.

| | Paper (55 nm) | Here (Sky130) | Why |
|---|---|---|---|
| Split | 5 unary + 3 binary + 4 ladder | 6 + 2 + 4 | smaller hand-over steps, so DNL holds with the larger Sky130 mismatch |
| Unit current | 5 uA | 0.5 uA | about 50 kS/s here, not 100 MS/s |
| Current cell | cascoded PMOS + switch pair + 4 extra devices against charge injection | cascoded PMOS + switch pair | the extra devices only matter at high speed |
| Latch and clock | yes | no | the accepted pinout has no clock |
| Reference | bandgap + V/I | servo from avdd or vrefh | the output must follow the reference pin |
| Output | current into a load | x2 amplifier | the spec asks for a buffered 0.1 V to avdd - 0.1 V output |

## 2. Files

| File | Use |
|---|---|
| `hybrid12.sch` | the schematic (12 sheets, pictures in `img/`), drawn by `gen_sch.py` |
| `hybrid12_schematic.pdf` | original overview drawing; still shows the old 2/77.5 unit resistor |
| `gen_netlist.py` | all sizes (tables `DEV` and `S`); writes the reference netlist |
| `hybrid12_ref.spice`, `hybrid12_ref.yaml` | reference netlist; runs in the bench before anything is drawn |
| `hybrid12.yaml` | bench config for the drawn schematic |
| `tools/loopgain.py` | phase margin of the servo and the amplifier inside the full DAC |
| `tools/opmc.py` | quick mismatch check, about 25 to 40 s per chip. Validated below the top codes, see `RESULTS.md` |
| `tools/draw_sheets.py` | redraws the PDF after a size change |

## 3. Cells and pin order

| Cell | Pins, in this order | Inside | Sheet |
|---|---|---|---|
| `cs_cell` (param `nu=1`) | avdd vbp vcp sw swb out dump | XS1 XS2 XC XA XB | 2 |
| `r2r4` | n0 n1 n2 n3 n4 avss | 13 unit resistors | 2 |
| `hd_ucell` | avdd avss vbp vcp r0 c r1 core | a21oi_1, inv_1, cs_cell nu=4 | 2 |
| `hd_ref` | avdd avss vrefh selav_b selex selex_b en pb nb vbnc vbpc vcp vbp fb | reference switch, divider, ota_ref, cs_cell nu=64, 4 R | 3 |
| `ota_buf`, `ota_ref` | avdd avss inp inn out pb nb vbnc vbpc en | same circuit, two size sets | 4, 5 |
| `amp2` | avdd avss in out pb nb vbnc vbpc en enb | ota_buf, output stage, bias gating, feedback | 4 |
| `hd_bias` | avdd avss ibias en enb nb pb vbnc vbpc vcp | mirrors and cascode voltages | 5 |
| `hd_ls` | avdd avss dvdd d q qb | lsbuflv2hv_1, inv_2, inv_2 | 6 |
| `hd_dec3` | avdd avss a b c t1..t7 | 7 gates + 7 buf_4 | 6 |
| `hd_array` | avdd avss vbp vcp b11 b11b .. b0 b0b core | 2 hd_dec3, 63 hd_ucell, 6 cs_cell, r2r4 | 1, 2, 6 |
| `hybrid12` | proposal v3 pinout | everything | 1 |

## 4. Drawing rules

- Use real wires inside cells, as in `r2r12/gen_sch.py`. Net labels only for buses and supplies. Draw with a script, one
  `.sch` and `.sym` per cell, and open each in the GUI for the user to look at.
- Keep the instance and net names of the reference netlist (XARR, XU1..XU63, XB5..XB0, XLAD, XC, XA, XB, core, fb ...).
  The tools look them up. Draw XU1..XU63 as 63 instances, not as one vector instance.
- Transistors: `sky130_fd_pr/pfet_g5v0d10v5` and `nfet_g5v0d10v5`, nf=1, multiplicity in `mult`. The netlist line must end
  up with both `mult=` and `m=`; `mult` alone does not multiply the device in ngspice.
- `cs_cell` weight: symbol parameter `nu`, all five devices `mult=nu`. Do not call it `m` or `M`: ngspice reads that as a
  multiplier of the whole cell.
- Bodies: all PMOS on avdd, except X1 and X2 of the two OTAs, which sit on `tail`. All NMOS on avss.
- Resistors: `res_high_po`, body pin on avss. 2 R, 4 R and 8 R are chains of unit resistors, never one long one.
- Logic: hvl cells with VGND = VNB = avss, VPB = VPWR = avdd, as in `designs/rdac3v_8bit` and `designs/series_r`.
- tst[2:0] and dvss stay unconnected inside.

## 5. Changing the design

1. Change the size in `gen_netlist.py`, then `python3 gen_netlist.py hybrid12_ref.spice`.
2. Redraw with `scripts/dk.sh designs/hybrid 'python3 gen_sch.py && bash render.sh'`. This overwrites the sheets, so edits made by
   hand in xschem are lost; for those, change the reference netlist to match instead.
3. `scripts/bench.sh netlist designs/hybrid/hybrid12.yaml`
4. `python3 designs/hybrid/compare_ref.py designs/hybrid/net/hybrid12.spice designs/hybrid/hybrid12_ref.spice` must say SAME CIRCUIT.
5. `bash designs/hybrid/run_final.sh` runs the checks (about an hour or more).

| Cell | Check | Expected |
|---|---|---|
| `cs_cell` | vbp 1.551 V, vcp 1.025 V, out swept 0 to 1.65 V | 0.504 uA per unit, x1 3.12 V, x2 2.33 V |
| `r2r4` | 1 uA into n0, n1, n2, n3, n4 in turn | core moves by R x 1, 1/2, 1/4, 1/8, 1/16; R = 12.8 kohm |
| `hd_dec3` | all 8 inputs | t<j> high when the number is j or more |
| `hd_array` | codes 0, 64, 128 .. 4032 | 0, 1, 2 .. 63 unary cells on |
| `hd_bias` | ibias 10 uA | nb 1.28, pb 2.01, vbnc 1.71, vbpc 1.58, vcp 1.03 V |
| `hd_ref` | ref_sel 0, 3.3 V | vr = fb = 1.65 V, vbp 1.55 V; servo phase margin 60 deg or more |
| `amp2` | in 0.825 V | out 1.65 V, tail 1.84, f1 = f2 0.64, y1 1.98, z2 2.82, vo1 2.27 V; phase margin 60 deg or more |

## 6. Why the sizes are what they are

| Device | Size (um) | Reason |
|---|---|---|
| Cell source XS1 + XS2 | 2.4/20 twice in series | mismatch at a fixed current depends on total length only: L = 40 um gives 0.385 % per unit. Width sets the headroom |
| Cell cascode XC | 2/1 | hides the output voltage from the source device |
| Cell switches XA, XB | 1/0.5 | in series with a current, so their resistance does not matter |
| Unit resistor | 2.85/111 | same R everywhere, so only matching counts. 2.85 um is one of the listed precision-resistor widths |
| Mirror unit NMOS, PMOS | 14/16, 28/4 | long, for low noise and offset at 10 uA |
| Amplifier input pair | 80/2 m2 | low noise and offset (sigma 2.3 mV at the output) |
| Servo input pair | 20/2 m2 | smaller on purpose: 40/2 gave only 50 to 58 deg phase margin |
| Output stage | PMOS 20/0.5 m5, NMOS sink 14/8 m3 (30 uA) | drives 100 kohm and 30 pF, reaches 14 mV below avdd |
| Compensation | MiM 30x30 m4 (about 7.2 pF), 1/4 um res_high_po in series | 75 to 84 deg in the full DAC |

## 7. Decisions

Made by the user on 2026-12-26: half-scale core with x2 amplifier; 6+2+4 split with 96 um2 unit cells; Iu = 0.5 uA; new
two-stage amplifier.
Made by the user on 2026-12-27: this design is the one for the challenge; unit resistor 2.85/111 (was 2/77.5, same resistance).

**Still open. The netlist holds a placeholder for each; ask the user.**

1. **Top codes.** The output stops about 9 mV below avdd, which squeezes the last 10 to 27 codes (`RESULTS.md`). The circuit is
   unchanged for now; the review should state it. Changing the output stage is open.
2. **ibias direction.** Assumed: the harness pushes 10 uA into the pin. If it pulls current out, `hd_bias` needs a PMOS input.
3. **Noise.** Simulated 33 uV rms against 20 typical and 50 maximum in the proposal. Accept it, or spend current and area.
4. **Reference branch.** 64 units into 4 R. With 16 units into 16 R the noise was 48 uV; 64 costs 24 uA more and about 17 %
   more cell area.
5. **Decoder supply.** The decoder runs at 3.3 V behind 15 level shifters, which keeps the bits aligned. The alternative is a
   1.8 V decoder with one shifter per cell.
6. **tst[2:0]** are unused. They could route vbp or fb to out_unbuf for debugging.
7. **ena = 0** leaves `out` pulled to ground through the feedback resistors (about 102 kohm). Fine, or should it float?
8. **All sizes in section 6** other than the unit cell were chosen while sizing, not by the user.

## 8. What was simulated, and what was not

Whole DAC: `RESULTS.md`. Loop checks from the original sizing, not repeated on the final version: servo phase margin 65 deg typical and
60 worst of 6 conditions; output amplifier INL 0.23 LSB in the worst corner.

**Not done:** 200 mismatch chips (40 so far); settling, glitch and noise of the whole DAC at the corners; `vrefh` below 3.3 V except
servo stability at 1.0 V; anything after layout.

## 9. Simulation notes

- A run needs about 0.9 GB of memory. Watch IIC_MEM and the number of parallel jobs. One 4096-code sweep takes
  45 to 90 minutes in one job; the last 100 codes and hot fast corners are much slower.
- The patch adds one dummy event-driven instance to every static deck (`WARM_START` in `bench/dacbench/deck.py`). With
  `ngbehavior=hsa`, ngspice otherwise solves every sweep point from scratch: 7.7 s per code instead of about 0.2 s. Results
  agree to 9 digits, and both bench self-tests pass here.
- Sweeps with `buf_byp = 1` and mismatch are slow: above code 2400 single codes took up to 30 s. The likely cause is that the
  inner nodes of the switched-off amplifier float. A pull-up on y1 did not cure it. For core linearity, probe `xdut.core`
  with the amplifier on.
- Resistor matching measured from these models: res_high_po 2.1 to 2.2 %*um, res_xhigh_po 4.25 %*um. The 3.55 and 3.47 in
  the older notes do not match this library.

## 10. Risks

- The 5 V PMOS mismatch number in the PDK (12 mV*um) is marked as an estimate. With 1.5 times more mismatch the behavioural
  model gives DNL 0.99 LSB at 3 sigma, right at the limit.
- The models vary only the threshold voltage between devices, not the current factor, and know nothing about gradients
  across the array. The layout must scatter the 63 cells.
- Area: `tools/area.py` gives 0.085 mm2 of device footprints, so about 0.12 to 0.19 mm2 with routing (the older 0.08 to 0.09 was too
  low). The Sky130 slot is not published; it is probably close to 0.14 mm2. See `docs/design_selection.md`.
