# r2r12 first results (nominal, no mismatch, tt, 27 C, vref = vdd = 3.3 V, leg_dL = 0.24 um)

| parameter | untrimmed legs | trimmed legs (0.24 um) |
|---|---|---|
| monotonic / missing codes | NO / 41 | yes / 0 |
| DNL min / max | -33.2 / +0.10 LSB | -0.69 / +1.41 LSB |
| INL endpoint (max) | 23.8 LSB | 9.2 LSB |
| INL best fit (max) | 17.7 LSB | 6.5 LSB |
| offset | +4.1 mV (+5.1 LSB) | -5.1 mV (-6.3 LSB) |
| gain error | -0.58 % | -0.02 % |
| power (max over codes) | 0.77 mW | 0.78 mW |
| settling, 2047->2048 (to 0.5 LSB) | | 41 ns |
| glitch, 2047->2048, 100 ps skew | | 5.6 LSB peak |
| settling, 0->4095 | | 364 ns |
| Zout | | 20.1 kohm |
| vref -> out bandwidth (2 pF load) | | 4 MHz |
| vdd -> out | | -47 dB |
| noise (corrected 2026-11-19) | | 20 nV/rtHz at 1 kHz, 18.2 nV/rtHz white (= sqrt(4kTR) at 20 kohm); 5.8 uV rms 10 Hz-100 kHz; 44.7 uV rms 10 Hz-100 MHz (= sqrt(kT/C), 2 pF) |

Not done: Monte Carlo (mc.sh written, not run), temperature and corner sweeps, THD/SFDR, level shifters, buffer.
Plots: `r2r12_schematic.png`, `r2r12_static.png`.

Note: these numbers were produced with the all-labels schematic. The wired schematic (current default) was checked against it on 64 codes:
max difference 62 uV (0.08 LSB), mean 10 uV, from one pfet's drain/source swap in the symbol rotation. A full rerun is pending.

Correction 2026-11-19: earlier noise numbers (9.3 nV/rtHz, 5.8 uV over 10 Hz-100 MHz) were wrong. ngspice reads .spiceinit
from the folder of the input file, so `set enable_noisy_r` was never applied and the poly resistors were noiseless.
`tb.py` now writes `sim/.spiceinit`. DC and transient results are not affected (they do not use noise).
