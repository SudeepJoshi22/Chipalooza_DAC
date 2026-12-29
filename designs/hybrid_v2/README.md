# hybrid12 v2: faster and cleaner, same principle

An exploration on branch `explore-hybrid-v2` (29 Dec 2026). The principle is that of the main design v1 (`designs/hybrid`): 63 equal current
cells + 2 binary cells + 4-bit R-2R ladder, then a x2 amplifier. The amplifier, the reference servo and the digital decoder are new.

**Nothing here is adopted.** `main` still holds v1. Whether v2 replaces it is your decision (list at the end).

![v1 against v2](img/v1_v2.png)

## v1 against v2
Complete DAC, transistor level, before layout, tt 27 C 3.3 V, 100 kohm || 30 pF, unless a row says otherwise.

@@TABLE@@

## What changed, and why
| Block | v1 | v2 | Effect |
|---|---|---|---|
| Amplifier output | constant 60 uA sink | class AB: both output transistors are driven (`ota_ab`, `amp2`) | fast in both directions; the top codes work |
| Compensation | 7.3 pF, first stage 10 uA | 2 x 1.5 pF, 20 uA, feedback capacitor 0.9 pF | 4 times faster slewing at the same total current |
| Amplifier input pair | | 80/2 x 3 | less offset |
| Reference servo | 20/2 input pair | 80/2 input pair, half the current | less gain error, 20 uA saved, slower wake-up |
| Column order | every row left to right | snake: every second row backwards | columns do not all switch when a new row starts |
| Decoder (`hd_dec3`) | plain gates | make before break, pulse filter (`hd_filt`) | no cell blinks at a carry: the glitch is gone |
| Binary cells | driven directly | driver `hd_bdrv` with the delay of the big cells | all bits switch together |

Unchanged: the current cell, its size and the ladder. They set DNL and INL, and both already had margin.

## How fast can it be used?
The core settles in 0.05 to 0.18 us; the amplifier was the limit and still is. Full-scale steps settle in 0.8 us (worst corner simulated 1.05 us on
the block bench), so about **1 million updates per second** (v1: about 270 000). DNL is a static property and does not change with the
amplifier's speed.

## What it costs
- Wake-up is slower (limit 20 us).
- The amplifier has more transistors, and there are 167 more devices and gates in total (830 instead of 663 in the first v2). Area +2 %.
- Noise is only slightly better. The spec is measured at mid-scale; **near full scale it is 49 uV typical and up to 60 uV hot**, v1 was no better
  (52 uV typical). The proposal defines the 50 uV limit at code 2048, so both pass it; see decision 3.

## Read more
| File | Content |
|---|---|
| `log/LESSONS.md` | every question asked, the answer, and the failed ideas |
| `log/EXPERIMENTS.md` | all runs in tables; exact changes in `log/plans/`, raw data in `log/experiments.jsonl` |
| `log/final_results.txt` | final checks of the drawn schematic |
| `img/*.png` | the sheets as pictures |

## Run it
```bash
scripts/gui.sh designs/hybrid_v2/hybrid12.sch                          # open the schematic
bash designs/hybrid_v2/run_final.sh                                    # all final checks, about 2 hours, 3 simulators at a time
python3 designs/hybrid_v2/tools/summary.py                             # collect them into log/final_results.txt
scripts/dk.sh designs/hybrid_v2 "python3 lab.py log/plans/05_combine_again.py"    # repeat one block experiment
```
`gen_netlist.py` holds all sizes (table `V2`), `gen_sch.py` draws the sheets from it, and `designs/hybrid/compare_ref.py` proves that both are the same
circuit (830 devices and gates). `lab.py` is the fast block bench: real amplifier, servo, bias and ladder, with the cell array merged.

## Not done
- No layout, so no wiring capacitance or resistance. The hazard-free decoder relies on gate delays; repeat `blink.py` after layout.
- Corners: the block bench covers 12; the complete DAC only those in `log/final_results.txt`.
- 40 mismatch chips per condition, not 200.
- Settling and glitch have not been simulated together with mismatch.

## Decisions for you
1. **Adopt v2 as the main design?** My recommendation is yes. The cost is a more complex amplifier to lay out by the review week of 8 February.
2. **Split:** keep 6+2+4 (recommended) or take 7+1+4: model DNL 0.44 instead of 0.62 LSB at 3 sigma, but 127 cells to place.
3. **Noise:** +32 uA in the reference branch lowers the noise near full scale from 49 to 42 uV (variant `n1`, plan 20). Not included.
4. **Register at the input:** there is no clock pin, so the harness must change all 12 bits together. @@SKEW@@
5. The open points of v1 (ibias direction, `tst` pins, output when disabled) are unchanged: `designs/hybrid/DESIGN.md` section 7.
