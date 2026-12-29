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
Statistical model fed with the transistor-level mismatch (`scripts/split_model.txt`), checked against the 40-chip runs:
- **INL depends only on the total cell area**, not on the split. Half the area: 1.4 times the INL.
- **DNL improves with every extra unary bit**: 3 sigma 0.88 (5+3), 0.62 (6+2), 0.44 (7+1), 0.29 (8+0) LSB at equal area.
- 7+1 doubles the number of cells to place and wire (127 instead of 63).

## 13. Bench mistakes made on the way (and corrected)
- An AC source left on the supply for the noise test spoiled the loop-gain test (plans 03b, 04). Repeated in plan 05.
- A fixed test current drove the output into the supply in the high-resistance corners. Now it follows the DAC's own unit current (plan 18).
- "Supply current when off" from a DC solution gave impossible values (-15 uA, +23 uA). In a real switch-off it is 0.008 uA in every corner (`scripts/powerdown.txt`).
