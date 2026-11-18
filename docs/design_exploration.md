# Design exploration (2026-11-18): candidate C, current-steering

Status: reading notes plus first-pass analysis. **Nothing here was simulated.** The spec in
`proposal/rdac12_proposal.tex` is architecture-neutral; this note checks whether current steering (C) can meet it.

## Sources and what could / could not be read
| source | status |
|---|---|
| A. D. Mercer (Analog Devices), "Current Steering Digital-to-Analog Converters", ADI university tutorial, https://wiki.analog.com/university/courses/tutorials/cmos-dac-chapter (revision 21 Jan 2021) | **Read in full.** Its equations are images and were not readable; only the surrounding text is used below. |
| DOI 10.1109/ICAPC61546.2023.00090: S. Li, L. Zhang, X. Qin, Q. Han, "Design of a 12-bit segmented current-steering DAC" (ICAPC 2023) | The fetch tool got an empty page from IEEE Xplore (document 10497956), so the user **pasted the first part of the text** (abstract, Introduction, Related Works, start of Methods, ending at the Fig. 2 caption). **The results are not in the pasted part.** |

**Still needed for the paper:** the rest of the text, especially the results (INL/DNL numbers, area, power, layout figure),
the circuit schematic of the unit cell, and the technology node (see the note below).

## What the pasted part of the paper says
- 12-bit DAC, **200 MS/s**, in a TSMC CMOS process. The node number was lost in the copy (the PDF's font encoding
  turned "TSMC ... um CMOS" into symbols and the number vanished), so it is **not known**.
- Segmentation **5+3+4**: top 5 bits thermometer-coded, middle 3 bits thermometer-coded (a second, separate thermometer
  code), lowest 4 bits binary. In unit-LSB weights that is 31 cells of 128, 7 cells of 16 and binary cells of 1, 2, 4, 8
  (31x128 + 7x16 + 15 = 4095, checked).
- Layout optimised with a **random-walk** placement of the current sources to improve INL and DNL. The abstract says
  both "were improved" but the pasted text gives **no numbers**.
- Described structure: a bank of current sources plus switches; the output current becomes a voltage in a **load resistor**;
  the current is described as proportional to a reference voltage and a resistor value, i.e. the reference-over-resistor
  idea we listed as the way to make gain ratiometric.
- **Inconsistencies in the text itself:** the abstract and title say 12-bit, but the Introduction says "10-bit segmented
  current-steering DAC", and the Related Works paragraph describes a plain binary-weighted scheme while the Methods
  and abstract describe a segmented one. The paper is a high-speed design for an MCU, not a DC reference DAC. Treat its
  segmentation as one data point, and wait for the results before drawing conclusions.
- Not in the pasted part: process node, supply voltage, unit-cell size, matching achieved, INL/DNL, SFDR, area, power.

## What the ADI tutorial says that matters for us
- 8 to 16 bit current-steering DACs are "almost universally" segmented: the MSBs are unit-weighted and
  thermometer-coded (4 to 8 bits, 5 or 6 most common), intermediate bits are often thermometer too, LSBs are binary.
- Its Table 1 (untrimmed, DNL/INL normalised to a 14-bit LSB) shows segmentation and process matter a lot:
  5-4-3 (0.6 um): DNL +4.0, INL -3.6; 5-4-5 (0.18 um): DNL -2.6, INL +3.0; 6-8 (0.18 um): DNL -0.7, INL -1.2;
  8-2 (0.35 um): DNL -1.6, INL -3.6; 8-6 (0.5 um): DNL +0.15, INL +0.3. Divide by 4 for 12-bit LSBs.
  These are high-speed, carefully laid-out parts, not Sky130 5 V devices.
- Matching: Pelgrom statistics, larger overdrive (it quotes about 450 mV at 0.35 um/3.3 V) to reduce VT-variation
  effect, layout with current sources kept together, gradient cancellation (diagonal or common-centroid grouping of
  an 8x8 matrix into 8 sources, dummies at the edge), random switching order.
- For more than 4 to 5 binary bits, use a sub-DAC splitter or thermometer intermediate bits so the lower bits keep enough INL/DNL.
- Self-calibration is common at higher resolution (foreground, static digital storage); the extra circuitry is idle in normal operation.
- Finite output impedance: each switched-on cell's switch resistance loads the output, so output impedance
  falls as more cells turn on and the output becomes nonlinear. The tutorial gives the required switch resistance
  (equations not readable here); cascodes and saturated switches reduce the effect.
- Cross-checks with our own findings:
  - Segmented voltage DACs are monotonic if each segment is and the two buffer offsets are below 1 LSB. Our Monte Carlo
    agrees: fixed (non-leapfrog) buffers lost monotonicity at 0.5 to 1 mV offset; leapfrog relaxes this (candidate A).
  - Voltage-mode R-2R: switches swing ground to Vref and the reference sees a varying load. This is the same switch-on-resistance
    problem we hit (plain ladder non-monotonic until legs trimmed), and a 4-bit string plus 12-bit R-2R was the classic
    AD7546 answer (candidate B).

## Not relevant to a DC / slow DAC (our spec: 50 kS/s)
Clock-tree delay matching, data-dependent clock loading, switch gate-drive crossing point, return-to-zero, quad
switching, data-pattern noise shaping (tutorial Sec 2.5 to 2.10). These exist to protect SFDR at tens to hundreds of MS/s.
They would only matter if a dynamic spec (SFDR, THD) is added later.

## Candidate C against our spec (first pass, my own analysis, to be verified)
1. **Segmentation and matching (back of envelope, corrected 2026-11-18).** Let every 1-LSB unit element have relative
   current mismatch sigma_u (bigger cells are built from units, so they average). Switching a cell of weight Wc while
   the lower segments (total weight Wl) switch off gives a carry error of sqrt(Wc + Wl) x sigma_u LSB. INL at mid-scale
   is about sqrt(4096)/2 = 32 x sigma_u LSB sigma, whatever the segmentation (a random walk of the whole array).

   | top thermometer bits | largest cell | worst carry DNL sigma | sigma_u needed for DNL <= 0.5 LSB at 3 sigma |
   |---|---|---|---|
   | 12 binary (no segmentation) | 2048 | 64 x sigma_u | 0.26 % |
   | 5 (paper's 5+3+4, and 5+7) | 128 | 16 x sigma_u | 1.04 % |
   | 6 (6+6) | 64 | 11.3 x sigma_u | 1.48 % |
   | 7 | 32 | 7.9 x sigma_u | 2.10 % |
   | paper's 3-bit ISB vs 4 binary bits | 16 | 5.6 x sigma_u | 2.99 % |

   My first version of this note said "about 2%" for 6+6; that used the binary-only carry (7.9 x sigma_u) and missed the
   larger binary-to-unary carry (11.3 x sigma_u), so **about 1.5% is the right figure for 6+6**. At sigma_u = 1.5% the
   mid-scale INL is about 0.5 LSB sigma (3 sigma about 1.4 LSB), before gradients and output-impedance effects, so
   +-4 LSB INL is plausible and DNL is the tighter constraint. The cell area for 1 to 1.5% current matching in Sky130
   is unknown: it needs the PDK's MOS mismatch (A_VT) for the chosen device and overdrive. **First task if C is pursued.**
   The paper's 5+3+4 split is more demanding than 6+6 on this measure (1.04%), and its advantage is fewer cells
   (31 + 7 + 4 against 63 + 6), not better matching.
2. **Current to voltage.** The output must be a voltage. A resistive load from PMOS sources to ground needs headroom
   (switch + cascode + source Vdsat), so the output cannot reach avdd - 0.1 V. That conflicts with the spec's linear
   range of 0.1 V to avdd - 0.1 V. Options: (a) accept a reduced range for C (spec decision), (b) a transimpedance
   stage (more area, offset, and an amplifier in the signal path), (c) a different unit-cell topology. Not decided.
3. **Reference and gain accuracy.** A and B are ratiometric to vrefh. In C, current is set by a bias (the harness
   gives a 10 uA current and one bandgap-referenced voltage). Gain then depends on the bias and the absolute
   resistor value (process spread, tens of percent), which cannot meet gain error +-1 % FS. A servo that forces
   Vref across an on-chip resistor makes the unit current Vref/R and the output ratiometric again (gain set by a
   resistor ratio), at the cost of a loop amplifier and its offset.
4. **Glitch and monotonicity.** Thermometer MSBs minimise the major-carry glitch and DNL; this is the main strength of C.
   Our glitch spec (10 LSB peak at 2047 to 2048) should be easy if the MSB carry is thermometer-coded.
5. **Output impedance.** The tutorial's finite-Zout nonlinearity applies. With a 100 kohm load the cell's output
   resistance must be far larger; cascodes cost headroom (see item 2).
6. **Calibration.** Possible (tutorial Sec 2.3) but adds a state machine, storage and a master reference; probably
   out of scope for the schedule. Prefer area for matching.
7. **Area.** Not estimated. 63 unary cells plus 6 binary cells, switches, thermometer decoder (about 63 outputs from 6 bits),
   bias network, level shifters and the I-to-V stage. Needs the unit cell first.

## Effect on the proposal spec
- If C is chosen, the **linear output range** and **gain error** rows are the two most at risk (items 2 and 3).
  Decide at the schematic gate whether to specify C's range as 0.1 V to about avdd - 0.6 V, or choose A/B.
- DNL, glitch and (if matching is affordable) INL are the places C is likely *better* than A/B.
- Settling is dominated by the output load and the I-to-V stage, not by the segmentation.

## Next steps (not started; simulation paused by request)
1. Get the rest of the paper (results, schematic, process node) from the user; record process, supply, area, INL/DNL here.
2. Monte Carlo a Sky130 unit current cell (PDK MOS mismatch on): sigma(I)/I versus W x L and overdrive, for 1.8 V and 5 V devices.
3. Estimate unit-cell area for sigma_u of 2%, hence the C area; compare with A and B (estimates in `model/area.py`; buffers dominate).
4. Decide the I-to-V approach and the reference servo; re-check the spec rows above.
