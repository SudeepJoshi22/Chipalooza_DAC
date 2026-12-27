# hybrid66: 6-bit resistor string + 6-bit R-2R

**Status 2026-12-27: complete, not chosen.** The user chose the current-steering design in `designs/hybrid`
(`docs/design_selection.md`). This one stays here as the comparison design.

| Schematic | What it is |
|---|---|
| `hybrid66` | the complete DAC: core `hybrid66_nobuf`, reference select, output buffer (size S), bias, all proposal pins |
| `hybrid66_nobuf` | the core: nothing between string and ladder. String 64 x 500 ohm, ladder R = 100 kohm |
| `hybrid66_buf` | alternative core with two inner buffers (size M), ladder 20 kohm. Stopped, no full sweep |

## How it works
`d11..d6` pick segment k of the string, taps k and k+1. Even taps always go to bus `a`, odd taps to bus `b`.
The R-2R divides the step between the buses with `d5..d0`. On odd segments (`d6` = 1) the ladder swaps `a` and `b`,
so only one tap changes from one segment to the next.
Example: code 1000 = 15 x 64 + 40, so taps 15 and 16, plus 40/64 of the step: 0.8057 V.

## Run
```
scripts/gui.sh designs/hybrid66/hybrid66.sch
scripts/bench.sh netlist designs/hybrid66/hybrid66.yaml
scripts/bench.sh settle designs/hybrid66/hybrid66.yaml --dir up
IIC_MEM=7g scripts/bench.sh static designs/hybrid66/hybrid66_nobuf.yaml --profile static_core --chunks 6 -j 6
```
About 1.1 GB per ngspice run. A full sweep of the complete DAC is very slow, so its curve is the core sweep combined with the
buffer's DC error (`buffer_check.py`, `buffered_curve.py`); 18 direct points (`full_points.py`) agree within 0.004 LSB.
`gen_sch.py` overwrites the sheets, so do not rerun it after editing by hand. `calibrate.py` finds resistor lengths from
the PDK model, `check_nets.py` lists floating nets, `render.sh` makes `img/*.png`.

## Decisions (user, 2026-12-26)
6+6 split; string 0.2 % and ladder 0.5 % mismatch as targets; ladder 100 kohm; leg switches 4 x the 8-bit switch; own buffer
size S at the output; reference switch 100 x; `ena` = 0 turns off the buffer only.

## Results: transistor level, no mismatch
| LSB | INL, buffered | INL, core | DNL | gain |
|---|---|---|---|---|
| limit | +-4 | +-3 | +-1 | +-1 % |
| tt, 27 C, 3.3 V, all codes | -0.38 / +0.45 | -0.32 / +0.47 | -0.38 / +0.24 | -0.25 % |
| ss, -40 C, 3.0 V, all codes | -0.65 / +0.65 | -0.59 / +0.71 | -0.65 / +0.37 | -0.26 % |
| ss, 110 C, 3.0 V, 18 codes | -0.32 / +0.29 | | -0.51 / +0.23 | -0.33 % |
| ff, 110 C, 3.6 V, 18 codes | -0.29 / +0.13 | | -0.27 / +0.16 | -0.24 % |

| Typical unless noted | Result | Limit |
|---|---|---|
| Settling, full scale up / down | 1.90 / 3.58 us, about 100 mV undershoot going down | 20 us |
| Noise | 16.1 uV rms | 50 uV |
| Glitch | 5.96 LSB (6.51 at ss -40 C 3.0 V) | 10 LSB |
| Wake-up | 1.96 us | 20 us |
| Supply current | 166 uA on, 103 uA off (the string stays on) | none in v3 |

## Results: with mismatch
Resistor mismatch measured from the PDK (300 copies): string segment 0.136 %, ladder unit **0.70 %**, so the ladder misses its
0.5 % target. Buffer offset sigma 0.9-1.5 mV (40 copies, transistor level). DNL below is from the network model, not
transistor level: 3 sigma, ss, -40 C, 3.0 V.

| Leg switch | ladder 0.70 % (as drawn) | ladder 0.5 % |
|---|---|---|
| 4 x (as drawn) | **-1.16, fails** | -1.03 |
| 8 x | -0.79 | -0.67 |

Core INL is about 1.5-1.6 LSB at 3 sigma. Not simulated: mismatch of the whole DAC at transistor level, layout parasitics.

## Needed before this design could be used
1. Leg switches 8 x instead of 4 x, to meet DNL.
2. A series switch on `out_unbuf`: it is wired straight to the pin, and each pF there adds about 0.9 us of settling.
3. The 103 uA drawn when disabled: switch the string off, or state it in the review.

## Own buffer (`buffers/own/`, tt, 27 C, ideal bias, 60 mismatch copies)
Input pair offset = A / sqrt(W L), A = 17.7 (5 V PMOS), 12.5 (5 V NMOS), 9.1 (native NMOS) mV um.

| Size | gate area | offset sigma 0.35-3.15 V |
|---|---|---|
| S (output buffer) | 0.002 mm2 | 0.7-0.9 mV |
| M (inner buffers of `hybrid66_buf`) | 0.007 mm2 | 0.5-0.7 mV |
| L | 0.014 mm2 | 0.4-0.55 mV |

Without a series resistor M rings; 4 pF + 10 kohm settles a 100 mV step in 0.2 us. PDK trap: parallel devices need
`mult=` (mismatch) and `m=` (current); xschem writes both, a hand-written deck must too.

## Sources
- Loading, buffers and non-monotonicity in segmented string DACs: patent US 8,188,899.
- Switch resistance in R-2R and dummy-switch compensation: patent US 6,633,246.
- Offset step where complementary input pairs hand over: TI SLYT759, SBOA181 (search summaries, not read in full).
