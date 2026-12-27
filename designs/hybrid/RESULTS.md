# Paper design (hybrid12): results, and comparison with hybrid66

2026-12-27. Transistor level, schematic only (no layout parasitics). Rerun with `bash designs/hybrid/run_remaining.sh`
(finished runs are skipped). **The architecture is not chosen yet; that is the user's decision.**

## Final version: unit resistor 2.85/111, run from the drawn schematic (`run_final.sh`)
| Typical, 27 C, 3.3 V | |
|---|---|
| Settling up / down, wake-up | 3.66 / 3.08 us, 5.33 us |
| Glitch, noise | 1.26 LSB, 33.9 uV rms |
| Supply current on / off | 340 / 0.007 uA |
| All 4096 codes | monotonic, INL -0.00 / +0.04, DNL -0.04 / +0.01 up to code 4060 (codes 4033..4035 re-run: the sweep had a 0.1 LSB solver error there) and -0.95 at the top codes, 9 codes squeezed |

| Mismatch, 40 chips, mean +- 3 sigma | tt 27 C 3.3 V | ss -40 C 3.0 V |
|---|---|---|
| DNL below the top codes, LSB | -0.59 / +0.64 | -0.70 / +0.76 |
| INL buffered, LSB | -1.65 / +1.23 | -1.96 / +1.46 |
| Offset, mV | -7.7 / +8.2 | -7.7 / +8.2 |
| Gain, % | -0.55 / +0.52 | -0.60 / +0.56 |

Everything below was run with the earlier 2/77.5 resistor (same resistance).

## Full 4096-code sweeps (buffered output, 100 kohm || 30 pF)
| Condition | INL, codes 128..3967 | DNL to code 4060 | DNL, all codes | squeezed codes (DNL < -0.5) |
|---|---|---|---|---|
| tt 27 C 3.3 V | -0.00 / +0.04 | -0.04 / +0.00 | -0.95 | 10 |
| ss -40 C 3.0 V | -0.00 / +0.01 | -0.01 / +0.00 | -0.94 | 10 |
| ss 110 C 3.0 V | -0.04 / +0.04 | -0.23 / +0.00 | -0.92 | 17 |
| ff 110 C 3.6 V (51 codes only) | -0.12 / +0.02 | not swept | -0.96 | 10 |
| ss -40 C 3.0 V, mismatch chip 1 | -0.41 / +0.98 | -0.18 / +0.42 | -0.98 | 27 |

All full sweeps are monotonic; offset is below 0.15 mV and gain within -0.07 % without mismatch.

**Top codes:** the output stops rising about 9 mV below avdd, so the last 10 to 27 codes are squeezed together. DNL stays inside
+-1 and the curve stays monotonic, but with almost no margin. Top codes 4060..4095 at ss -40 C 3.0 V with mismatch:
hybrid12, 6 chips: -0.12 to -0.97; hybrid66, 4 chips: -0.24 to -0.37.

## Mismatch, 40 chips, mean +- 3 sigma (`tools/opmc.py`)
| | tt 27 C 3.3 V | ss -40 C 3.0 V | limit |
|---|---|---|---|
| DNL below the top codes | -0.61 / +0.62 | -0.73 / +0.74 | +-1 LSB |
| INL, buffered | +-1.39 | +-1.65 | +-4 LSB |
| Offset | -6.6 / +7.6 | -6.6 / +7.6 | +-10 mV |
| Gain | -0.55 / +0.44 | -0.60 / +0.49 | +-1 % |

The tool is validated below the top codes: for chip 1 it gave DNL -0.184/+0.417, INL -0.426/+0.973, and the full sweep gave
-0.184/+0.418 and -0.414/+0.984. It cannot see the squeezed top codes.

## Against hybrid66 (typical unless noted)
| | limit | hybrid12 | hybrid66 as drawn |
|---|---|---|---|
| DNL, 3 sigma, ss -40 C 3.0 V | +-1 LSB | +-0.74, top codes to -0.98 | -1.16, fails (network model); -0.79 with 8 x leg switches |
| Settling up / down | 20 us | 3.68 / 3.12 | 1.90 / 3.58 |
| Wake-up | 20 us | 5.35 | 1.96 |
| Glitch 2047 to 2048 | 10 LSB | 1.29 | 5.96 |
| Noise | 50 uV rms | 33.9 | 16.1 |
| Supply current on / off | none in v3 | 340 / 0.007 uA | 166 / 103 uA |
