# What the exploration taught us

One entry per question, in the order the work was done (29 Dec 2026). Every run is in [EXPERIMENTS.md](EXPERIMENTS.md); the exact
circuit changes are in `plans/`. All numbers are transistor-level simulations before layout, typical corner unless stated.

## 1. What limits the speed: the core or the amplifier?
**The amplifier.** With the amplifier removed, the core is within 4 LSB of its final value after 0.05 to 0.18 us (`scripts/core_floor.txt`).
v1 needs 3.7 us. Its first stage has 10 uA to charge about 7 pF of compensation capacitance: 10 uA / 7 pF = 1.4 V/us, so a
3.1 V step takes 2.2 us before the fine settling even starts.

## 2. Class-AB output stage
In v1 the output NMOS is a constant 60 uA sink. In class AB both output transistors are driven: at rest about 40 uA, during a step much more.
The strong output stage allows 2.4 times less compensation capacitance (3.0 instead of 7.3 pF); together with twice the tail current (20 uA)
the output slews about 5 times faster.
First try: 1.1 / 1.2 us. Final: 0.80 / 0.77 us, at the supply current of v1.

## 3. The top codes were a transistor-size problem
v1 loses 9 to 18 codes at the top because the output PMOS cannot pull the last millivolts to the supply (at the top it must still feed the
60 uA sink). A 4 times wider PMOS, with a sink that turns itself down in class AB, removes the squeeze: 0 lost codes in every corner.

## 4. Phase margin: four small steps
Start 33 degrees. Feedback capacitor across the upper resistor +10 (it cancels the pole of the 25 kohm feedback node), larger zero resistors +5,
smaller input pair +6, larger compensation caps +10 (but slower). Final 63 to 71 degrees typical, 57 worst corner.

## 5. Fast is not free: small input transistors have large offset
The quickest variant had a small input pair: offset sigma 4.3 mV, so 3 sigma = 13 mV, outside the +-10 mV limit.
Four times the area halves the random offset. Final: 80/2 x3, sigma 1.75 mV (v1: 2.75 mV).

## 6. Gain error comes from the reference servo
A larger servo input pair (80/2 instead of 20/2) lowers the gain spread from 0.17 % to 0.125 % (1 sigma).

## 7. Less current made the servo better
At full current the servo with the large pair had only 44 degrees of phase margin and its ringing delayed the output. Half the current: 63 degrees,
faster output settling, 20 uA saved. **Cost:** wake-up 8.8 us instead of 5.2 us, because the servo charges the bias line of the whole array (limit 20 us).

## 8. Filtering the bias line does not work (failed idea)
Most noise near full scale comes from the reference block and passes through one line, so a resistor + the array's gate capacitance looks like a free filter.
Two surprises: (a) that capacitance is also what keeps the servo stable, without it the servo oscillates; (b) once stable, the noise was
*higher* (44 instead of 33 uV) for any resistor from 0.3 to 5 Mohm. The resistor adds its own noise; the total is sqrt(kT/C), which depends
only on C. 70 pF is not enough. Lower noise needs more current or more capacitance, not a trick.

## 9. The noise specification hides the worst case
The bench measures at code 2048 (31 uV). Near full scale it is 49 uV (v1: 52), because the reference noise scales with the code.
32 uA more in the reference branch (128 units instead of 64) gives 42 uV: an option, not used.

## 10. Hot gain
At 110 C the threshold voltages drop and one cascode lost its headroom: loop gain only 45 dB. Lower cascode bias and a longer output NMOS
brought it back. The amplifier's own INL in the worst corner is now below 0.3 LSB (v1: 0.85 LSB at 110 C, not noticed before).

## 11. More current does not make it faster
Variants with 40 uA tail and 1.5 times the output current (+70 uA) were not faster: they overshoot by 80 to 100 LSB and need time to recover.

## 12. Split of the current cells
Statistical model (not transistor level) fed with the transistor-level mismatch (`scripts/split_model.txt`), checked against the 40-chip runs:
- **INL depends only on the total cell area**, not on the split. Half the area: 1.4 times the INL.
- **DNL improves with every extra unary bit**: 3 sigma 0.88 (5+3), 0.62 (6+2), 0.44 (7+1), 0.29 (8+0) LSB at equal area.
- 7+1 doubles the number of cells to place and wire (127 instead of 63).

## 13. Bench mistakes made on the way (and corrected)
- An AC source left on the supply for the noise test spoiled the loop-gain test (plans 03b, 04). Repeated in plan 05.
- A fixed test current drove the output into the supply in the high-resistance corners. Now it follows the DAC's own unit current (plan 18).
- "Supply current when off" from a DC solution gave impossible values (-15 uA, +23 uA). In a real switch-off it is 0.008 uA in every corner (`scripts/powerdown.txt`).

## 14. A faster amplifier shows the core's glitches
v2's first version had a glitch of 4.3 LSB at 2047 to 2048 where v1 had 1.3 (limit 10). The amplifier did not cause it: v1's core has the same
disturbance, its slow amplifier hid it. `tools/blink.py` records every cell switch in 20 ps steps and showed the cause: at a carry, one **row line drops
for 0.4 ns**, and 15 cells (960 LSB) switch off and on again. The decoder is logically correct before and after, but not in between. This is
called a hazard: two gates that should hand over a line do it at slightly different times.

## 15. Four attempts at the glitch (complete DAC, 2047 to 2048 / 2048 to 2047, LSB)
| Attempt | up / down | What we learned |
|---|---|---|
| Original decoder (A6) | 4.29 / 5.51 | |
| + binary cells delayed to match the 63 cells (A6m) | 3.69 / not run | helps little: timing between groups was not the main cause |
| + snake order (A6s) | 2.84 / 8.27 | better up, worse down: a hidden hazard only moved |
| + hazard-free decoders (A6f) | **0.04 / 0.10** | the cause itself is gone |

- **Snake order:** every second row counts backwards, so at a row change the columns stay put. Before, all 7 columns had to clear at the moment a row was added.
- **Hazard-free decoder ("make before break"):** each input bit gets an early and a late copy. Lines that must stay on see the new reason to be on
  before the old reason disappears.
- The first safe version was clean at 2047 to 2048 but still blinked at 1535 to 1536 and 639 to 640. The XOR gates of the snake order make
  their own short pulses, so a pulse filter (`hd_filt`) went behind each XOR.
- **My first filter had a flaw that my own check missed.** It delayed falling edges one step more than rising ones, which used up the decoder's
  margin: 639 to 640 still showed 2.05 LSB. The quick check had tested the decoders alone, with ideal inputs. `scripts/path_check.py` now tests the
  complete path from the input bits to all 63 cells, with random gate delays (+-30 %), over all 126 steps:

| Design | Steps with a blinking cell, 40 delay sets | |
|---|---|---|
| v1 | 62 of 126 | up to 62 cells affected, at 2047 to 2048 |
| v2, first filter | 48 of 126 | 1 cell, in up to 29 of 40 sets |
| v2, majority filter (final) | 5 of 126 | 1 cell, in 1 of 40 sets |

- The final filter takes the majority of three delayed copies, delays both edges equally and needs 2 gates less.
- It is not perfect: with 200 sets per step, 27 steps show 1 or 2 blinking cells in at most 5 of the 200 sets. The layout must keep the delay lines short and similar.
- **The simulator had the last word.** At 639 to 640 the final circuit still blinks for 0.5 ns (1.28 LSB, before 2.05). The logic check calls this
  step almost clean because it gives rising and falling edges the same delay; real gates do not. Use it to find problems, not to prove there are none.
- **Bit skew at the input is a separate problem.** 0.25 ns between rising and falling bits is harmless (0.18 LSB); 1 ns gives 14 LSB in v2 and 13 in
  v1. No decoder can fix that, only a register or well-aligned inputs.
- **Check every step, not only the famous one, and check the whole path, not only the block you changed.**

## 16. 7+1+4 or 6+2+4?
7+1+4 has the better 3-sigma DNL (0.44 instead of 0.62 LSB in the model). It also needs 127 cells instead of 63 and 2 % more area. The other reason
for it, a smaller glitch, disappeared with the hazard-free decoder. v2 therefore keeps 6+2+4: DNL already has margin, and the layout is due in
February. The 7+1+4 netlist is kept (`cand/B7f`).

## 17. Load
v2 is stable with 5 to 100 pF (phase margin 44 degrees at 100 pF); at 200 pF it is 35 degrees and the output rings. With 10 kohm instead of
100 kohm it still works but 6 top codes are squeezed.

## 18. The real cause of the blinking, and the latch that ended it
Testing 8 steps had shown one bad one. A bench with only the digital path (`tools/digbench.py`) can run all 126 steps, and it reproduces the complete
DAC (-144 against -143 LSB ns at 639 to 640). It showed **24 of 126 steps with a blinking cell** in the version with the hazard-free decoders.
Following the edges through the gates gave the cause: the level shifters pass a rising edge 0.5 ns later than a falling one. In every second row the
XOR inverts the bit, so the two errors add up to 0.76 ns, more than the decoder's margin.

Instead of more margin, the final version uses self-timed latches (README):

| All 126 steps, tt 27 C | Steps with a blinking cell | Error area, median / worst (LSB ns) |
|---|---|---|
| Hazard-free decoders | 24 | 80 / 216 |
| Self-timed latches | **0** | 8 / 24 |
| Self-timed latches, rising bits 1 ns late | **0** | 9 / 24 |

- **Do not trust a sample of 8 when 126 can be tested.** Building the smaller bench took less time than arguing about the one bad step.
- Fixing timing at one place (the last gate before the cells) beats making every path before it perfect.
- The latches replaced the hazard-free decoders, the pulse filters and the matched delays of sections 15 and 16.

The same map at the corners (`log/digbench.txt`): **0 blinking cells at all 126 steps in all 7 conditions** (tt, ss and ff cold and hot with the supplies at
their limits, sf, fs); worst error area 28 LSB ns. On the complete DAC the glitch is at most 0.03 LSB, also with the bits 3 ns apart.

## 19. When the simulator does not find the starting point
With the latches ngspice found no DC solution at ss -40 C, and a code sweep became 13 times slower. Four things were tried:
1. Starting hints for the latch signal: no effect. 2. A loose solve first: works at code 0 only. 3. Calculated levels for all 469 gates: not enough.
4. **Solving once with buffers in place of the open latches and using all voltages as first guess: always works** (`bench/dacbench/twin.py`).

The code sweep stayed slow for another reason: each solver iteration moves the logic about one gate forward, and the delay lines are about 40 gates long. DC runs
therefore use `hybrid12_dc.spice`: the same analog circuit without the timing cells. Checked: same switch pattern at all 4096 codes
(`tools/dc_equiv.py`), and the output differs by 0.0000 LSB from the real circuit at 3 codes, both at tt 27 C and at ss -40 C.

It was a solver problem and not a circuit problem: the solution has the latches open, and a transient check of the complete DAC shows the latch signal flat after a step.

With mismatch switched on, the two netlists cannot be compared chip by chip: the same seed gives different random numbers when the number of devices changes
(seed 5, code 128: 1.4 LSB apart). Only the statistics over many chips are comparable.
