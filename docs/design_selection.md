# Design selection: current-steering DAC (candidate C)

**Decision (2026-12-27):** the block goes to the schematic review as `designs/hybrid` (top sheet `hybrid12.sch`), a
current-steering DAC. The string + R-2R design `designs/hybrid66` stays in the repository for comparison.

**Update (2026-12-29):** the improved version `designs/hybrid_v2`, with the same architecture, is now the main design. This report compares version 1.

All results are ngspice simulations with the Sky130 models, before layout. Limits are from the accepted proposal
(`proposal/rdac12_proposal.tex`, v3). 1 LSB = 0.806 mV at 3.3 V.

## Summary
- As drawn, the chosen design meets every limit that was simulated. The other complete design does not: its DNL with
  mismatch is -1.16 LSB against a limit of -1.
- The price is about twice the noise (34 against 16 uV) and twice the supply current (340 against 166 uA).
- Known weakness: the last 10 codes at the top of the range are squeezed together (10 to 27 in the cases simulated), and DNL there
  comes as close as -0.98 LSB to the limit.

## The candidates
| Candidate in the proposal | What was done | Outcome |
|---|---|---|
| A: 64-resistor string, two buffers, 64-resistor fine string | behavioural model | not built. Needs inner buffers with about 0.35 mV offset sigma; the best own buffer reached 0.4 to 0.55 mV |
| B: 64-resistor string + 6-bit R-2R | complete schematic without the inner buffers, `hybrid66` | works; fails DNL with mismatch as drawn |
| C: current-steering | complete schematic, `hybrid12` | **chosen** |

With inner buffers, B needs the same offset as A. `hybrid66` avoids that by driving the ladder straight from a low-resistance
string, which costs 103 uA. Sources: `explore/budget_results.md`, `designs/hybrid66/README.md`.

## The two complete designs
**`hybrid66`:** d11..d6 pick one of 64 string segments and d5..d0 divide it with an R-2R ladder. An own amplifier buffers the output.

**`hybrid12`:** d11..d6 switch 63 equal current cells, d5 and d4 switch two smaller cells, d3..d0 go through a 4-bit R-2R ladder.
The currents make a voltage of 0 to half the reference, and an amplifier doubles it. A servo loop sets the cell current from the
reference. The idea is from Wang, Zhang and Shi, "A 4.7-mW 12-bit 100-MS/s Hybrid DAC" (IEEE, 2018), a 55 nm design, resized for
Sky130 and for a slow DAC.

## Comparison
Typical, 27 C, 3.3 V, 100 kohm || 30 pF, unless noted. `hybrid12` is the final version with 2.85/111 resistors, except rows marked *,
which were run before that change (2/77.5, same resistance).

| | Limit | `hybrid12`, chosen | `hybrid66`, as drawn |
|---|---|---|---|
| DNL, 3 sigma, ss -40 C 3.0 V | +-1 LSB | -0.70 / +0.76 below the top codes | **-1.16, fails** (network model) |
| DNL of the top codes with mismatch, same corner * | +-1 LSB | -0.98 worst of 7 chips | -0.37 worst of 4 chips |
| INL without mismatch, worst simulated corner * | +-4 LSB | 0.12 LSB | 0.65 LSB |
| INL, 3 sigma, ss -40 C 3.0 V | +-4 LSB | -1.96 / +1.46 | not simulated for the complete DAC |
| Offset, 3 sigma | +-10 mV | -7.7 / +8.2 | about +-4.5 |
| Gain, 3 sigma | +-1 % | -0.60 / +0.56 | not simulated |
| Settling up / down | 20 us | 3.66 / 3.08 | 1.90 / 3.58 |
| Wake-up | 20 us | 5.33 | 1.96 |
| Glitch 2047 to 2048 | 10 LSB | **1.26** | 5.96 |
| Noise | 50 uV rms | 33.9 | **16.1** |
| Supply current on / off | none in v3 | 340 / **0.007** uA | **166** / 103 uA |
| `out_unbuf` only connected in test mode | asked for in v3 | yes | no, wired to the pin |

The mismatch rows of `hybrid12` come from `tools/opmc.py`, 40 chips, mean +- 3 sigma. It solves the transistor-level DAC at two codes
and adds up the measured cell currents. A full 4096-code sweep of one chip agreed within 0.02 LSB (`designs/hybrid/RESULTS.md`).

Full 4096-code sweep of the final version, typical: monotonic, INL -0.00 / +0.04, DNL -0.04 / +0.01 up to code 4060 (codes 4033..4035 re-run: the sweep had a 0.1 LSB solver error there) and -0.95 at the top codes, 9 codes squeezed.

## Why C
1. It passes as drawn. `hybrid66` first needs leg switches of twice the size, which its model puts at -0.79 LSB, plus a
   switch on `out_unbuf` and a decision about its 103 uA when disabled.
2. Its DNL rests on 63 equal cells that are only ever added, so the output cannot step back between them.
3. Lower glitch, almost no overshoot after a full-scale step (0.6 against about 125 LSB), and a real off state.

`hybrid66` would be the better choice where noise and supply current matter most.

## Unit resistor
Changed from 2/77.5 to **2.85/111 um**, one of the listed widths for precision resistors (0.35, 0.69, 1.41, 2.85, 5.73 um). The
resistance is the same within 0.03 % from -40 to 110 C. All 41 unit resistors use it. The reason is the layout rule.
It did **not** improve the gain spread as expected: sigma was 0.18 % before and 0.19 % after (40 chips each, no real difference). So
resistor matching does not limit the gain; offset of the reference servo is the likely cause, not checked.

## Known weaknesses and open points
1. **Top codes.** The output stops about 9 mV below avdd: code 4095 gives 3.290 V instead of 3.299 V. The curve stays
   monotonic in simulation, but on silicon noise can hide or reverse steps this small. The proposal's linear range ends at avdd - 0.1 V, which is
   not affected, but its DNL row covers all codes. State this in the review; a change of the output stage is open.
2. **Mismatch runs:** 40 chips so far, the proposal promises 200. Offset has the least margin: -7.7 / +8.2 mV against 10 mV.
3. **PDK matching data:** the PDK marks its 5 V PMOS mismatch number as an estimate. With 1.5 times more mismatch the behavioural
   model gives a DNL of 0.99 LSB, right at the limit.
4. **Corners:** ff 110 C 3.6 V was checked at 51 codes, not all. Settling, glitch and noise of the whole DAC were compared at typical only.
5. **Layout:** gradients, wiring resistance and parasitics are not in any number here. The 63 cells must be scattered.
6. **Area: borderline.** `designs/hybrid/tools/area.py` counts 0.085 mm2 of device footprints; with wiring, wells and guard rings that
   becomes about 0.12 (tight) to 0.19 mm2 (loose), 0.14 expected. The Sky130 slot size is not published (checked 2026-12-27). Slots of the
   sister chips: IHP 537 x 273 um = 0.147 mm2, GF180 1274 x 413 um = 0.526 mm2. The pad list in the Sky130 harness repository gives a
   core close to the IHP one, so a slot of roughly 530 x 260 um = 0.14 mm2 (estimate). Resistors of 1.41/54.3 would save about 0.02 mm2.
7. `ibias` direction, decoder supply, `tst` pins and others: `designs/hybrid/DESIGN.md`, section 7.
