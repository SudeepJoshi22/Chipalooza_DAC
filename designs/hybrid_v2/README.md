# hybrid12 v2: faster and cleaner, same principle

**The main design of this repository since 29 December 2026.** A 12-bit voltage-output DAC in Sky130 for Chipalooza Challenge #4. The principle is that of
v1 (`designs/hybrid`): 63 equal current cells + 2 binary cells + 4-bit R-2R ladder, then a x2 amplifier. The amplifier, the reference servo and the digital
timing are new. How the cells and the ladder work, with a worked example: [designs/hybrid/README.md](../hybrid/README.md).

**Status:** schematic complete, no layout yet. Every number is from simulation. A wide set of corner simulations is partly done (22 of 85 jobs):
see [log/NEXT.md](log/NEXT.md) for the results so far and what is not known yet. Further experiments happen on branch `explore-hybrid-v2`.

![v1 against v2](img/v1_v2.png)

## v1 against v2
Complete DAC, transistor level, before layout, tt 27 C 3.3 V, 100 kohm || 30 pF, unless a row says otherwise.

| | Limit | v1 | v2 | |
|---|---|---|---|---|
| Settling, full scale, up / down | 20 us | 3.66 / 3.08 us | **0.81 / 0.78 us** | 4 times faster |
| Settling, slowest corner simulated | 20 us | not run | 1.03 / 1.06 us | ff, 110 C, high R and C; before the latches, which add 0.007 us |
| Codes lost at the top (DNL < -0.5) | | 9 | **0** | |
| DNL, all 4096 codes, no mismatch | +-1 LSB | -0.95 | **-0.04** | monotonic |
| DNL, last 64 codes, worst of 6 corners | +-1 LSB | not run | **-0.09** | sf, 110 C, 3.0 V; no lost codes |
| DNL with mismatch, 3 sigma, ss -40 C 3.0 V | +-1 LSB | -0.70 / +0.76 | -0.71 / +0.66 | same cells, so the same |
| INL with mismatch, 3 sigma, ss -40 C 3.0 V | +-4 LSB | -1.96 / +1.46 | -1.64 / +1.62 | about the same |
| Offset, 3 sigma, tt | +-10 mV | -7.7 / +8.2 mV | **-5.9 / +5.4 mV** | |
| Gain error, 3 sigma, tt | +-1 % | -0.55 / +0.52 % | **-0.33 / +0.22 %** | |
| Glitch 2047 to 2048 | 10 LSB | 1.26 LSB | **0.02 LSB** | also at ss -40 C and ff 110 C |
| Steps with a blinking cell (digital path) | | not run | **0 of 126** | same in 6 more corners |
| Noise at code 2048 | 50 uV | 33.9 uV | 31.2 uV | |
| Supply current, on / off | | 340 / 0.007 uA | 338 / 0.009 uA | |
| Wake-up | 20 us | **5.3 us** | 8.8 us | worse |
| Area estimate, expected | 0.12 mm2 in the older v2 proposal | 0.145 mm2 | 0.151 mm2 | estimate, no layout |

Mismatch rows: 40 simulated chips per condition; all 80 v2 chips are monotonic.

## What changed, and why
| Block | v1 | v2 | Effect |
|---|---|---|---|
| Amplifier output | constant 60 uA sink | class AB: both output transistors are driven (`ota_ab`, `amp2`) | fast in both directions; the top codes work |
| Compensation | 7.3 pF, first stage 10 uA | 2 x 1.5 pF, 20 uA, feedback capacitor 0.9 pF | 4 times faster slewing at the same total current |
| Amplifier input pair | | 80/2 x 3 | less offset |
| Reference servo | 20/2 input pair | 80/2 input pair, half the current | less gain error, 20 uA saved, slower wake-up |
| Column order | every row left to right | snake: every second row backwards | columns do not all switch when a new row starts |
| Digital timing | none | self-timed latches (`hd_edge`, `hd_strobe`, `hd_lat`) | all cells switch together: no blinking cell at any of the 126 steps |

Unchanged: the current cell, its size and the ladder. They set DNL and INL, and both already had margin.

## How fast can it be used?
The core settles in 0.05 to 0.18 us; the amplifier was the limit and still is. Full-scale steps settle in 0.8 us (slowest corner 1.06 us): about **1.2 million full-scale updates
per second** typical, 0.9 million in the slowest corner (v1: about 270 000). DNL is a static property and does not change with the
amplifier's speed.

## What it costs
- Wake-up is slower (limit 20 us).
- More devices to lay out: 926 devices and gates (v1: 649), most of the extra ones small logic gates. Area +4 %.
- About 8 ns extra delay in the latches; it does not matter against 800 ns settling.
- Noise is only slightly better. The spec is measured at mid-scale; **near full scale it is 49 uV typical and up to 60 uV hot**, v1 was no better
  (52 uV typical). The proposal defines the 50 uV limit at code 2048, so both pass it; see open decision 2.

## The self-timed latches
A code change makes the decoder outputs wobble for a few ns. v2 hides that: `hd_edge` notices any change of an input bit, `hd_strobe` then closes 20
latches (7 rows, 7 columns, 6 small bits) and opens them again about 5 ns later, when the decoders are quiet. All cells then switch at the same moment.
It needs no clock pin. When nothing changes the latches are open, so the DAC cannot get stuck on an old code.

## Read more
| File | Content |
|---|---|
| `log/LESSONS.md` | every question asked, the answer, and the failed ideas |
| `log/EXPERIMENTS.md` | all runs in tables; exact changes in `log/plans/`, raw data in `log/experiments.jsonl` |
| `log/NEXT.md` | results so far, what is left to run, and ideas not tried yet |
| `log/digbench.txt` | all 126 steps of the digital path at 7 corners |
| `log/final_results.txt` | checks of the version before the latches |
| `img/*.png` | the sheets as pictures |

## Run it
```bash
scripts/gui.sh designs/hybrid_v2/hybrid12.sch                          # open the schematic
bash designs/hybrid_v2/run_final.sh                                    # basic checks, about 2 hours, 3 simulators at a time
bash designs/hybrid_v2/run_pvt.sh                                      # corners, external reference, 400 mismatch chips: many hours
python3 designs/hybrid_v2/tools/summary.py                             # collect them into log/final_results.txt
scripts/dk.sh designs/hybrid_v2 "python3 lab.py log/plans/05_combine_again.py"    # repeat one block experiment
```
`gen_netlist.py` holds all sizes (table `V2`), `gen_sch.py` draws the sheets from it, and `designs/hybrid/compare_ref.py` proves that both are the same
circuit (926 devices and gates). `lab.py` is the fast block bench: real amplifier, servo, bias and ladder, with the cell array merged.

## Not done
- No layout, so no wiring capacitance or resistance. The latches rely on gate delays; repeat `tools/digbench.py` after layout.
- Corners: the block bench covers 12; the complete DAC only those in `log/final_results.txt`.
- 40 mismatch chips per condition, not 200.
- Settling and glitch have not been simulated together with mismatch.
- The latches came last. Settling, glitch and the digital path were simulated with them; the all-code sweep, mismatch, noise, current and wake-up rows are from
  the version just before (commit 648a6bb). The analog circuit is the same, so these rows should not change; the wide set repeats most of them.

## Decisions
Made by the user on 29 December 2026: v2 is the main design.

Still open:
1. **Split:** v2 has 6+2+4. 7+1+4 would give 0.44 instead of 0.62 LSB DNL at 3 sigma (model), but needs 127 cells instead of 63.
2. **Noise:** +32 uA in the reference branch lowers the noise near full scale from 49 to 42 uV (variant `n1`, plan 20). Not included.
3. The open points of v1 (ibias direction, `tst` pins, output when disabled): `designs/hybrid/DESIGN.md` section 7. Its point 1 (top codes) is solved in v2.
