# Findings so far (2026-11-17)

Numbers come from `model/` (Python Monte Carlo) and ngspice runs on the sky130A PDK
inside IIC-OSIC-TOOLS. Measured = from a layout/netlist in `ref/`; modelled = from the PDK model.

## Mismatch (modelled, sky130A `res_xhigh_po`)
sigma(R) = 3.47 %.um / sqrt(W*L), 2000 ohm/sq. (`res_high_po`: 3.55 %.um, 317 ohm/sq.)
Per-instance mismatch is ON only if `.param mc_mm_switch=1` is set AFTER the `.lib` line.

## Fine section: R-2R vs fine string (`model/sweep1.py`, coarse ideal, offsets 0)
| unit sigma | R-2R DNL p99 | R-2R yield DNL<=0.5 | fine-string DNL p99 |
|---|---|---|---|
| 1 %   | 0.71 LSB | 91.5 % | 0.04 LSB |
| 2 %   | 1.40 LSB | 67.5 % | 0.07 LSB |
| 3.5 % | 2.43 LSB | 33.0 % | 0.13 LSB |
The fine string stayed monotonic in every run; R-2R did not.

## Area (measured from layouts in `ref/`)
- `lpopamp`: 444 x 182 um = 0.081 mm^2 (3 of them would be 0.24 mm^2)
- `follower_amp`: 22 x 63 um = 0.0014 mm^2
- 8-bit string DAC (`rdac3v_8bit`, no output buffer): 84.6 x 156 um = 0.0132 mm^2 (~24 um^2 per TG incl. routing)
- coarse 64-R string at 0.3 % matching: ~0.011 mm^2 (`model/area.py`)

## Buffers (ngspice Monte Carlo, transistor mismatch on)
- `follower_amp`: systematic offset 0.7 mV (0 V) -> 9 mV (2.5 V), fails above ~2.8 V; random offset sigma ~13-15 mV
  (~17 LSB at 12 bit, 24 runs). Not usable as an inner buffer.
- `lpopamp` nominal: -57 uV offset at 1.65 V, 266 uA. Mismatch Monte Carlo NOT finished
  (a 10-way parallel run died; nominal .op alone takes ~3.5 min -> use .nodeset from `allv.txt`).

## Open
- offset sigma of lpopamp; a smaller accurate buffer is the real gap
- R-2R-only 12-bit DAC infra: see `r2r12/` (in progress)

## Simulator setup bug found 2026-11-19
ngspice reads `.spiceinit` from the folder of the input file; the container's `~/.spiceinit` is not applied. Without
`set enable_noisy_r` the sky130 poly resistors are noiseless in `.noise`. Fixed: `tb.py` writes `sim/.spiceinit`;
`buffers/*/.spiceinit` added. Corrected R-2R noise: 18.2 nV/rtHz white, 44.7 uV rms total with 2 pF (= kT/C).
