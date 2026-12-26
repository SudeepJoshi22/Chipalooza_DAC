# hybrid66: 6-bit resistor string + 6-bit R-2R

> **On hold since 2026-12-26, and this page is out of date:** it predates the complete DAC (`hybrid66.sch`) and its corner
> results. The measured ladder mismatch is 0.70 % (not 0.5 %) and the string 0.136 %.

Two versions of the same core, drawn with wires, no output buffer yet.

| | `hybrid66_nobuf` | `hybrid66_buf` |
|---|---|---|
| Between string and ladder | nothing | two own buffers (`buf_inner`, size M) |
| String | 64 x 500 ohm (103 uA) | 64 x 4 x 4.1 kohm (3 uA) |
| Tap switch | 20 x the 8-bit `passtrans` | 1 x |
| Ladder R | 100 kohm | 20 kohm, each 2R leg 2.19 kohm shorter to absorb its switch |
| Extra pin | none | `ibias`, 10 uA into the pin (direction is an assumption) |

## How it works
`d11..d6` pick segment k of the string, taps k and k+1. Even taps always go to bus `a`, odd taps to bus `b`.
The R-2R divides the step between the buses with `d5..d0`. On odd segments (`d6` = 1) the ladder swaps `a` and `b`,
so only one tap changes from one segment to the next.
Example: code 1000 = 15 x 64 + 40, so taps 15 and 16, plus 40/64 of the step: 0.8057 V.

## Run
```
scripts/gui.sh designs/hybrid66/hybrid66_nobuf.sch
scripts/bench.sh netlist designs/hybrid66/hybrid66_nobuf.yaml
IIC_MEM=7g scripts/bench.sh static designs/hybrid66/hybrid66_nobuf.yaml --profile static_core --chunks 6 -j 6
```
Use `static_core` (no load): a core cannot drive the 100 kohm load. About 1.1 GB per ngspice run.
`gen_sch.py` drew the sheets and overwrites them, so do not rerun it after editing by hand. `calibrate.py` finds
resistor lengths from the PDK model, `check_nets.py` lists floating nets, `render.sh` makes `img/*.png`.

## Decisions (user, 2026-12-26)
6+6 split; string 0.2 % per segment; ladder units 1 %; leg switches 4 x; 20k ladder with shortened legs; build both
versions; core only. The no-buffer version uses 100k because that option was specified with it: with 20k
the model passes only 46 % of chips.

## Evidence (`hybrid/split_model.py`, resistor network with the measured switch curve, 100-200 chips)
Pass = core INL <= 3 and DNL <= 1 LSB. Not modelled: gradients, noise, drift, headroom.

| Split (buffered, offset 0.35 mV, string 0.2 %, R-2R 1 %, R 50k) | nominal DNL | pass |
|---|---|---|
| 8+4 | -0.15 | 100 % |
| 7+5 | -0.32 | 100 % |
| 6+6 | -0.69 | 90 % |
| 5+7 | -1.39 | 18 % |

| 6+6 as built | INL p99 | pass |
|---|---|---|
| no buffer, 500 ohm segments, 100k | 2.0 | 100 % |
| own buffer sigma 0.5 / 0.7 mV, 20k shortened legs | 2.7 / 3.4 | 75 / 73 % |

With 0.5 % ladder units (4 x the area) the buffered version passes 96 / 93 %.

## Transistor-level result (`static_core`, all 4096 codes, tt, 27 C, 3.3 V, no mismatch)
| | INL | DNL | monotonic | model said |
|---|---|---|---|---|
| no buffer | -0.32 / +0.47 | -0.38 / +0.24 | yes | INL 0.48, DNL -0.37 / +0.24 |
| own buffers | sweep running; 13 codes checked: code 1 is +8 LSB, code 4095 is -2.6 LSB | | | |

Corners, mismatch, settling and noise are not simulated at transistor level yet.

## Own buffer (`buffers/own/`, tt, 27 C, ideal bias, 60 mismatch copies)
Input pair offset = A / sqrt(W L), A = 17.7 (5 V PMOS), 12.5 (5 V NMOS), 9.1 (native NMOS) mV um.

| Size | gate area | offset sigma 0.35-3.15 V |
|---|---|---|
| S | 0.002 mm2 | 0.7-0.9 mV |
| M (used) | 0.007 mm2 | 0.5-0.7 mV |
| L | 0.014 mm2 | 0.4-0.55 mV |

Without a series resistor M rings; 4 pF + 10 kohm settles a 100 mV step in 0.2 us. PDK trap: parallel devices need
`mult=` (mismatch) and `m=` (current); xschem writes both, a hand-written deck must too.

## Sources
- Loading, buffers and non-monotonicity in segmented string DACs: patent US 8,188,899.
- Switch resistance in R-2R and dummy-switch compensation: patent US 6,633,246.
- Offset step where complementary input pairs hand over: TI SLYT759, SBOA181 (search summaries, not read in full).
