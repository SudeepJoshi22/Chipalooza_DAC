# Design exploration (2026-11-18): candidate C, current-steering

Status: reading notes plus first-pass analysis. **Nothing here was simulated.** The spec in
`proposal/rdac12_proposal.tex` is architecture-neutral; this note checks whether current steering (C) can meet it.

## Sources and what could / could not be read
| source | status |
|---|---|
| A. D. Mercer (Analog Devices), "Current Steering Digital-to-Analog Converters", ADI university tutorial, https://wiki.analog.com/university/courses/tutorials/cmos-dac-chapter (revision 21 Jan 2021) | **Read in full.** Its equations are images and were not readable; only the surrounding text is used below. |
| DOI 10.1109/ICAPC61546.2023.00090 (12-bit current-steering DAC, ICAPC 2023) | **NOT read.** The DOI redirects to IEEE Xplore document 10497956, which served an empty page to the fetch tool; a web search did not find it either. No claim below comes from this paper. |

**Needed from the user for the paper:** title, abstract and, if possible, the architecture figure and results table
(process node, supply, segmentation such as "6 unary + 6 binary", unit-cell size, INL/DNL, area, output type).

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
1. **Segmentation and matching (back of envelope).** With 6 unary MSBs (63 cells, each 64 LSB) and 6 binary LSBs
   (unit cell = 1 LSB, relative mismatch sigma_u): the largest binary carry error is about sqrt(63) x sigma_u LSB,
   so DNL <= 0.5 LSB at 3 sigma needs sigma_u about 2% or better. Each unary cell has relative mismatch sigma_u/8
   (area x64), error about 8 x sigma_u LSB per cell, INL about 0.6 LSB sigma at mid-scale for sigma_u = 2%
   (3 sigma about 1.9 LSB), before gradients and output-impedance effects. So +-4 LSB INL looks plausible
   *if* a unit cell with about 2% current matching is affordable. The cell area for 2% in Sky130 is unknown:
   it needs the PDK's MOS mismatch (A_VT) for the chosen device and overdrive. **First task if C is pursued.**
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
1. Get the paper's abstract/figures from the user; record its segmentation, process, supply, area, INL/DNL here.
2. Monte Carlo a Sky130 unit current cell (PDK MOS mismatch on): sigma(I)/I versus W x L and overdrive, for 1.8 V and 5 V devices.
3. Estimate unit-cell area for sigma_u of 2%, hence the C area; compare with A and B (estimates in `model/area.py`; buffers dominate).
4. Decide the I-to-V approach and the reference servo; re-check the spec rows above.
