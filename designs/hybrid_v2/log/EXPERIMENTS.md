# All block-bench experiments

Written by `log/make_table.py` from `log/experiments.jsonl` (151 runs). Newest last. Do not edit by hand.

Bench: real bias, servo, ladder and amplifier; the current-cell array is lumped (see `lab.py`). Typical corner, 27 C, 3.3 V, unless the name says otherwise.
PM = phase margin in degrees at low / mid / high code. "invalid" = a mistake in the bench, explained in the raw log and in `LESSONS.md`; repeated in a later plan.

## Plan 01_first

Base circuit and exact changes: `log/plans/01_first.py`

| Run | Question | settle up / down (us) | overshoot (LSB) | amp loop: MHz, PM low/mid/high | loop gain (dB) | top codes squeezed | noise mid / high (uV) | Iavdd (uA) |
|---|---|---|---|---|---|---|---|---|
| v1 |  | 3.67 / 3.08 | 0 / 0 | failed | failed | failed | failed | failed |
| v1 |  | 3.67 / 3.08 | 0 / 0 | 0.9, 74/78/84 | 88/111/85 | 10 | failed | 355 |
| v1 | baseline: the block bench must give the numbers of the complete DAC | 3.67 / 3.08 | 0 / 0 | 0.9, 74/78/84 | 88/111/85 | 10 | failed | 355 |
| ab1 | first class-AB output stage, + input = pin inp | 1.12 / 1.24 | 88 / 75 | 5.7, 37/33/46 | 78/95/77 | 4 | failed | 409 |

## Plan 02_stability

Base circuit and exact changes: `log/plans/02_stability.py`

| Run | Question | settle up / down (us) | overshoot (LSB) | amp loop: MHz, PM low/mid/high | loop gain (dB) |
|---|---|---|---|---|---|
| cc2 | compensation capacitors doubled | 1.50 / 1.57 | 54 / 25 | 3.4, 60/57/65 | 78/95/77 |
| cff15 | same, 0.45 pF | 0.94 / 0.92 | 75 / 31 | 6.4, 51/48/60 | 78/95/77 |
| cff10 | small capacitor (0.2 pF) across the upper feedback resistor cancels the pole of the 25 kohm feedback node | 0.96 / 1.05 | 84 / 58 | 5.8, 46/43/54 | 78/95/77 |
| in40_cff10 | input pair half as wide (less gm, less input capacitance) | 0.94 / 0.91 | 61 / 38 | 5.3, 52/49/59 | 77/94/76 |
| cc2_cff10 | both | 1.42 / 1.50 | 50 / 16 | 3.4, 65/63/70 | 78/95/77 |
| rz8_cff10 | zero resistor doubled | 0.96 / 0.97 | 82 / 51 | 5.8, 50/48/58 | 78/95/77 |
| iq2_cff10 | output stage twice the quiescent current | 0.98 / 0.94 | 72 / 48 | 6.0, 55/52/66 | 77/99/78 |

## Plan 03a_base

Base circuit and exact changes: `log/plans/03a_base.py`

| Run | Question | noise mid / high (uV) | sigma offset (mV) / gain (%) |
|---|---|---|---|
| v1 | baseline: noise sources and mismatch spread | 33.9 / 51.7 | 2.76 / 0.170 |

## Plan 03b_combine

Base circuit and exact changes: `log/plans/03b_combine.py`

| Run | Question | settle up / down (us) | overshoot (LSB) | amp loop: MHz, PM low/mid/high | loop gain (dB) | top codes squeezed | Iavdd (uA) |
|---|---|---|---|---|---|---|---|
| c1 | half input pair + zero resistor + feedback cap | 0.93 / 0.82 | 53 / 23 | invalid | invalid | 4 | 409 |
| c2 | c1 with twice the output quiescent current | 0.83 / 0.80 | 40 / 14 | invalid | invalid | 4 | 472 |
| c3 | c1 with PMOS output device 4x wider (top codes) | 0.90 / 0.82 | 67 / 19 | invalid | invalid | 0 | 420 |
| c4 | c1 with only 20 uA tail: how much speed is lost | 0.82 / 0.81 | 1 / 6 | invalid | invalid | 4 | 388 |

## Plan 04_why_pm

Base circuit and exact changes: `log/plans/04_why_pm.py`

| Run | Question | amp loop: MHz, PM low/mid/high | loop gain (dB) |
|---|---|---|---|
| in40_rz4_cff12 | same | invalid | invalid |
| in80_rz8_cff12 | same | invalid | invalid |
| in40_rz8_cff10 | which of the three combined changes costs phase margin | invalid | invalid |
| in40_rz4_cff14 | same | invalid | invalid |
| in40_rz6_cff10 | same | invalid | invalid |
| in40_rz8_cff0 | same | invalid | invalid |

## Plan 05_combine_again

Base circuit and exact changes: `log/plans/05_combine_again.py`

| Run | Question | settle up / down (us) | overshoot (LSB) | amp loop: MHz, PM low/mid/high | loop gain (dB) |
|---|---|---|---|---|---|
| d3 | 20 uA tail (repeat of c4, wide PMOS) | 0.75 / 0.81 | 0 / 3 | 3.4, 72/71/75 | 77/93/82 |
| d2 | twice the output quiescent current | 0.91 / 0.79 | 57 / 10 | 5.8, 69/68/72 | 76/98/84 |
| d1 | repeat of c3 with the bench fixed (wide PMOS) | 0.90 / 0.82 | 67 / 19 | 5.6, 61/60/64 | 77/95/84 |
| d5 | 20 uA tail, bigger zero resistor | 0.79 / 0.80 | 0 / 1 | 3.4, 74/74/77 | 77/93/82 |
| d4 | 20 uA tail, twice the output current | 0.78 / 0.80 | 0 / 0 | 3.5, 78/77/79 | 75/96/82 |
| d6 | 20 uA tail, 0.7 pF feedback cap | 0.92 / 0.90 | 0 / 0 | 3.8, 78/77/81 | 77/93/82 |

## Plan 06_noise_filter

Base circuit and exact changes: `log/plans/06_noise_filter.py`

| Run | Question | settle up / down (us) | overshoot (LSB) | noise mid / high (uV) |
|---|---|---|---|---|
| rf300k | same | 19.98 / 0.81 | 9 / 4 | 44.2 / 76.5 |
| rf100k | resistor between servo and array bias line; array gate capacitance is the filter capacitor | 19.98 / 0.81 | 12 / 3 | 43.4 / 74.8 |
| d3 | before | 0.75 / 0.81 | 0 / 3 | 33.1 / 51.3 |
| rf1M | same | 19.97 / 0.82 | 10 / 3 | 44.3 / 76.8 |
| rf3M | same | 19.98 / 0.81 | 4 / 3 | 44.2 / 76.6 |

## Plan 07_servo_comp

Base circuit and exact changes: `log/plans/07_servo_comp.py`

| Run | Question | settle up / down (us) | overshoot (LSB) | servo PM | noise mid / high (uV) |
|---|---|---|---|---|---|
| rf1M_t1 | 1 Mohm filter, servo current halved, 2 pF compensation | 0.76 / 0.81 | 0 / 3 | 9 | 44.3 / 76.8 |
| rf1M_t1_4p | same with 4 pF | 0.76 / 0.81 | 0 / 3 | 16 | 44.3 / 76.8 |
| d3 | servo loop margin without filter (as in v1) | 0.75 / 0.81 | 0 / 3 | 67 | 33.1 / 51.3 |
| rf1M_t1_4p_rz | same with 4 pF and a 5 kohm zero resistor | 0.76 / 0.81 | 0 / 3 | 27 | 44.3 / 76.8 |
| rf300k_t1_4p_rz | less filtering | 0.76 / 0.81 | 0 / 3 | 28 | 44.2 / 76.5 |
| rf5M_t1_4p_rz | more filtering | 0.76 / 0.81 | 0 / 3 | 27 | 44.1 / 76.4 |

## Plan 08_spread

Base circuit and exact changes: `log/plans/08_spread.py`

| Run | Question | sigma offset (mV) / gain (%) |
|---|---|---|
| d3 | offset and gain spread of the fast amplifier, same servo as v1 | 4.33 / 0.174 |
| in80x2m4 | amp input pair 80/2 x4 | 1.78 / 0.175 |
| in80x2m2 | amp input pair of v1 (80/2 x2): 4x the area of d3 | 2.38 / 0.175 |
| r_all | servo: wide input, sinks and mirror 4x area | 4.33 / 0.117 |
| r_in80m2 | servo input pair 80/2 x2 instead of 20/2 x2 | 4.33 / 0.129 |

## Plan 09_big_input

Base circuit and exact changes: `log/plans/09_big_input.py`

| Run | Question | settle up / down (us) | overshoot (LSB) | amp loop: MHz, PM low/mid/high | loop gain (dB) | servo PM | noise mid / high (uV) |
|---|---|---|---|---|---|---|---|
| e2 | feedback capacitor 0.7 pF | 1.08 / 0.91 | 6 / 30 | 3.7, 70/69/74 | 78/93/81 | 44 | 30.8 / 47.9 |
| e1 | big amp input 80/2 x4, big servo input | 0.98 / 1.06 | 33 / 64 | 3.4, 64/63/68 | 78/93/81 | 44 | 30.8 / 47.9 |
| e3 | feedback capacitor 1.2 pF | 1.10 / 0.98 | 0 / 0 | 4.5, 69/66/74 | 78/93/81 | 44 | 30.8 / 47.9 |
| e4 | input 80/2 x3 | 1.07 / 0.80 | 1 / 9 | 3.6, 73/72/77 | 78/93/81 | 44 | 31.0 / 48.0 |
| e6 | e2 with half the servo current | 0.84 / 0.91 | 4 / 30 | 3.7, 70/68/74 | 78/93/81 | 63 | 31.1 / 48.8 |
| e5 | input 80/2 x4, 30 uA tail | 0.79 / 0.90 | 18 / 84 | 4.8, 51/49/59 | 73/83/72 | 44 | 30.3 / 47.6 |

## Plan 09b_offset_rest

Base circuit and exact changes: `log/plans/09b_offset_rest.py`

| Run | Question | sigma offset (mV) / gain (%) |
|---|---|---|
| m_servo_half | servo at half current: spread | 1.78 / 0.122 |
| m_pmir | amp mirror 24/16 instead of 24/8 | 1.72 / 0.118 |

## Plan 10_corners_e6

Base circuit and exact changes: `log/plans/10_corners_e6.py`

| Run | Question | settle up / down (us) | overshoot (LSB) | amp loop: MHz, PM low/mid/high | loop gain (dB) | servo PM | top codes squeezed | Iavdd (uA) |
|---|---|---|---|---|---|---|---|---|
| e6 | first check over process, temperature and supply | 0.84 / 0.91 | 4 / 30 | 3.7, 70/68/74 | 78/93/81 | 63 | 0 | 379 |
| e6 (ss, -40 C, 3 V) | first check over process, temperature and supply | 0.76 / 0.88 | 3 / 54 | 4.3, 66/66/72 | 88/101/90 | 60 | 0 | 346 |
| e6 (ss, 110 C, 3 V) | first check over process, temperature and supply | 0.82 / 0.94 | 5 / 39 | 3.1, 70/66/74 | 53/69/52 | 66 | 0 | 347 |
| e6 (ff, -40 C, 3.6 V) | first check over process, temperature and supply | 0.95 / 0.90 | 3 / 30 | 4.4, 71/71/76 | 87/100/92 | 57 | 0 | 412 |
| e6 (ff, 110 C, 3.6 V) | first check over process, temperature and supply | 1.00 / 1.01 | 24 / 28 | 3.1, 73/69/75 | 45/63/53 | 64 | 0 | 403 |
| e6 (sf, 27 C, 3 V) | first check over process, temperature and supply | 0.79 / 0.87 | 5 / 45 | 3.6, 68/66/73 | 69/79/66 | 63 | 0 | 348 |
| e6 (fs, 27 C, 3 V) | first check over process, temperature and supply | 0.77 / 0.87 | 5 / 31 | 3.7, 70/68/74 | 80/96/84 | 63 | 0 | 356 |

## Plan 11_v1_corners

Base circuit and exact changes: `log/plans/11_v1_corners.py`

| Run | Question | settle up / down (us) | overshoot (LSB) | amp loop: MHz, PM low/mid/high | loop gain (dB) | servo PM | top codes squeezed | Iavdd (uA) |
|---|---|---|---|---|---|---|---|---|
| v1 (ff, 110 C, 3.6 V) | same corners for v1, to compare | 4.20 / 3.61 | 0 / 0 | 0.8, 75/78/84 | 68/106/82 | 68 | 11 | 364 |
| v1 (ss, 110 C, 3 V) | same corners for v1, to compare | 4.32 / 3.17 | 0 / 0 | 0.8, 74/77/85 | 77/107/76 | 69 | 18 | 328 |
| v1 (ss, -40 C, 3 V) | same corners for v1, to compare | 3.24 / 2.72 | 0 / 0 | 1.0, 75/77/83 | 90/111/85 | 64 | 10 | 341 |
| v1 (ff, -40 C, 3.6 V) | same corners for v1, to compare | 3.44 / 3.13 | 0 / 0 | 1.0, 75/78/82 | 91/112/91 | 62 | 5 | 380 |

## Plan 12_hot_gain

Base circuit and exact changes: `log/plans/12_hot_gain.py`

| Run | Question | settle up / down (us) | overshoot (LSB) | amp loop: MHz, PM low/mid/high | loop gain (dB) | Iavdd (uA) |
|---|---|---|---|---|---|---|
| g1 (ss, -40 C, 3 V) | lower NMOS cascode bias: wider bias diode | 0.90 / 0.84 | 4 / 60 | 4.1, 66/67/73 | 83/98/89 | 350 |
| g2 (ff, 110 C, 3.6 V) | wider diode and wider amp cascode | 1.20 / 1.02 | 21 / 20 | 3.1, 73/70/75 | 65/81/67 | 407 |
| g1 (ff, 110 C, 3.6 V) | lower NMOS cascode bias: wider bias diode | 0.99 / 1.02 | 22 / 20 | 3.1, 73/70/75 | 61/74/60 | 407 |
| g2 (ss, -40 C, 3 V) | wider diode and wider amp cascode | 0.92 / 0.84 | 4 / 62 | 4.2, 67/67/73 | 85/101/91 | 351 |
| g3 (ff, 110 C, 3.6 V) | output NMOS half as wide, same current: higher gate voltage | 0.99 / 1.05 | 25 / 29 | 3.2, 73/68/74 | 49/67/56 | 399 |
| g3 (ss, -40 C, 3 V) | output NMOS half as wide, same current: higher gate voltage | 0.76 / 0.91 | 3 / 61 | 4.3, 64/66/73 | 86/102/90 | 351 |
| g4 (ff, 110 C, 3.6 V) | g2 + g3 | 1.20 / 1.06 | 23 / 24 | 3.1, 73/68/75 | 63/85/73 | 402 |
| g4 (ss, -40 C, 3 V) | g2 + g3 | 0.92 / 0.93 | 4 / 66 | 4.2, 65/67/73 | 82/101/91 | 355 |
| g5 (ff, 110 C, 3.6 V) | g1 + output NMOS 10/0.7 x2 | 1.00 / 1.03 | 30 / 24 | 3.1, 74/65/72 | 62/88/75 | 390 |
| g5 (ss, -40 C, 3 V) | g1 + output NMOS 10/0.7 x2 | 0.89 / 0.95 | 4 / 70 | 4.3, 64/64/70 | 83/103/92 | 348 |

## Plan 13_current

Base circuit and exact changes: `log/plans/13_current.py`

| Run | Question | settle up / down (us) | overshoot (LSB) | amp loop: MHz, PM low/mid/high | loop gain (dB) | amp INL (LSB) | Iavdd (uA) |
|---|---|---|---|---|---|---|---|
| v1 (ff, 110 C, 3.6 V) | amplifier linearity of v1 | 4.20 / 3.61 | 0 / 0 | 0.8, 75/78/84 | 68/106/82 | -0.85 / +0.03 | 364 |
| v1 | amplifier linearity of v1 | 3.67 / 3.08 | 0 / 0 | 0.9, 74/78/84 | 88/111/85 | -0.01 / +0.00 | 355 |
| g5 | start point | 1.01 / 0.99 | 6 / 45 | 3.7, 68/64/71 | 76/99/88 | -0.01 / +0.00 | 374 |
| h1 | output quiescent current 2/3 | 1.02 / 1.09 | 7 / 55 | 3.6, 63/60/68 | 77/98/88 | -0.01 / +0.00 | 348 |
| g5 (ff, 110 C, 3.6 V) | start point | 1.00 / 1.03 | 30 / 24 | 3.1, 74/65/72 | 62/88/75 | -0.24 / +0.06 | 390 |
| h1 (ff, 110 C, 3.6 V) | output quiescent current 2/3 | 1.14 / 1.15 | 34 / 34 | 3.0, 68/61/69 | 61/84/73 | -0.23 / +0.08 | 363 |
| h2 | output quiescent current 1/2 | 1.03 / 1.13 | 8 / 61 | 3.5, 59/57/65 | 78/97/88 | -0.01 / +0.00 | 334 |
| h2 (ff, 110 C, 3.6 V) | output quiescent current 1/2 | 1.15 / 1.16 | 36 / 40 | 3.0, 63/58/67 | 60/80/71 | -0.24 / +0.10 | 349 |
| h3 | h1 with NMOS output one device (half gm) | 1.02 / 1.11 | 7 / 55 | 3.6, 61/58/68 | 74/99/89 | -0.01 / +0.00 | 348 |
| h3 (ff, 110 C, 3.6 V) | h1 with NMOS output one device (half gm) | 1.14 / 1.19 | 36 / 34 | 3.0, 70/59/68 | 60/86/78 | -0.31 / +0.04 | 360 |

## Plan 14_tune

Base circuit and exact changes: `log/plans/14_tune.py`

| Run | Question | settle up / down (us) | overshoot (LSB) | amp loop: MHz, PM low/mid/high | loop gain (dB) | servo PM |
|---|---|---|---|---|---|---|
| i2 | amp tail 30 uA | 0.79 / 1.12 | 22 / 103 | 4.5, 44/42/53 | 72/88/77 | 63 |
| i1 (ff, 110 C, 3.6 V) | servo mirror back to 24/4: faster mirror pole | 1.01 / 1.15 | 34 / 34 | 3.0, 68/61/69 | 61/84/73 | 69 |
| i1 | servo mirror back to 24/4: faster mirror pole | 0.83 / 1.09 | 8 / 55 | 3.6, 63/60/68 | 77/98/88 | 68 |
| i2 (ff, 110 C, 3.6 V) | amp tail 30 uA | 0.85 / 1.16 | 41 / 81 | 3.9, 50/44/54 | 49/70/62 | 67 |
| i3 (ff, 110 C, 3.6 V) | compensation caps 25x25 instead of 30x30 | 0.88 / 1.01 | 64 / 63 | 4.2, 58/47/57 | 61/84/73 | 67 |
| i3 | compensation caps 25x25 instead of 30x30 | 0.79 / 0.98 | 27 / 87 | 4.9, 51/46/56 | 77/98/88 | 63 |
| i4 (ff, 110 C, 3.6 V) | 1 pF servo compensation | 1.18 / 1.14 | 34 / 34 | 3.0, 68/61/69 | 61/84/73 | 53 |
| i4 | 1 pF servo compensation | 1.12 / 1.09 | 7 / 55 | 3.6, 63/60/68 | 77/98/88 | 52 |
| i5 | amp input 80/2 x3 | 0.99 / 0.97 | 1 / 33 | 3.5, 66/63/70 | 77/98/88 | 63 |
| i6 | zero resistors 1/12 | 1.01 / 0.99 | 4 / 50 | 3.6, 65/63/70 | 77/98/88 | 63 |
| i5 (ff, 110 C, 3.6 V) | amp input 80/2 x3 | 1.06 / 1.09 | 8 / 19 | 3.0, 70/64/71 | 61/84/73 | 67 |
| i6 (ff, 110 C, 3.6 V) | zero resistors 1/12 | 1.11 / 1.14 | 26 / 30 | 3.1, 69/64/71 | 61/84/73 | 67 |

## Plan 15_combined

Base circuit and exact changes: `log/plans/15_combined.py`

| Run | Question | settle up / down (us) | overshoot (LSB) | amp loop: MHz, PM low/mid/high | loop gain (dB) |
|---|---|---|---|---|---|
| j2 | j1 with 27x27 compensation caps | 0.80 / 0.91 | 1 / 46 | 4.2, 62/58/66 | 77/98/88 |
| j1 (ff, 110 C, 3.6 V) | i1 + i5 + i6 together | 0.93 / 1.00 | 2 / 15 | 3.0, 71/67/73 | 61/84/73 |
| j1 | i1 + i5 + i6 together | 0.81 / 0.96 | 0 / 27 | 3.5, 68/66/73 | 77/98/88 |
| j2 (ff, 110 C, 3.6 V) | j1 with 27x27 compensation caps | 0.89 / 0.95 | 16 / 28 | 3.6, 66/59/67 | 61/84/73 |
| j3 | j1 with 25x25 caps and 1/16 zero resistors | 0.73 / 0.83 | 2 / 56 | 4.8, 58/54/63 | 77/98/88 |
| j3 (ff, 110 C, 3.6 V) | j1 with 25x25 caps and 1/16 zero resistors | 0.80 / 0.85 | 20 / 35 | 4.1, 64/55/64 | 61/84/73 |
| j4 | j3 with cff 0.9 pF | 0.72 / 0.76 | 0 / 24 | 5.2, 58/52/61 | 77/98/88 |
| j4 (ff, 110 C, 3.6 V) | j3 with cff 0.9 pF | 0.75 / 0.79 | 0 / 8 | 4.5, 65/54/63 | 61/84/73 |

## Plan 16_margin

Base circuit and exact changes: `log/plans/16_margin.py`

| Run | Question | settle up / down (us) | overshoot (LSB) | amp loop: MHz, PM low/mid/high | loop gain (dB) |
|---|---|---|---|---|---|
| k1 | j4 with 27x27 caps | 0.79 / 0.77 | 0 / 13 | 4.6, 64/59/68 | 77/98/88 |
| k3 | j4 with PMOS output 20/0.5 x14 (less gate capacitance) | 0.71 / 0.76 | 0 / 26 | 5.3, 58/52/62 | 77/98/86 |
| k2 | j4 with 1.5x output current | 0.72 / 0.67 | 0 / 15 | 5.5, 65/56/66 | 76/99/87 |
| k5 | k1 + k4 | 0.80 / 0.76 | 0 / 5 | 4.7, 67/63/71 | 77/98/88 |
| k4 | j4 with 1/22 zero resistors | 0.72 / 0.73 | 0 / 16 | 5.3, 61/55/64 | 77/98/88 |

## Plan 17_corners_k5

Base circuit and exact changes: `log/plans/17_corners_k5.py`

| Run | Question | settle up / down (us) | overshoot (LSB) | amp loop: MHz, PM low/mid/high | loop gain (dB) | servo PM | top codes squeezed | amp INL (LSB) | Iavdd (uA) |
|---|---|---|---|---|---|---|---|---|---|
| k5 (ss_hh, 110 C, 3 V) | corners, including resistor/capacitor corners (hh = high R high C, ll = low) | 0.98 / 0.92 | 0 / 0 | 3.7, 73/65/76 | 67/90/75 | 69 | invalid | invalid | 300 |
| k5 (ss_hh, -40 C, 3 V) | corners, including resistor/capacitor corners (hh = high R high C, ll = low) | 0.95 / 0.84 | 0 / 0 | 5.3, 66/65/73 | 84/102/92 | 60 | invalid | invalid | 304 |
| k5 (ff_ll, -40 C, 3.6 V) | corners, including resistor/capacitor corners (hh = high R high C, ll = low) | 0.78 / 0.69 | 1 / 26 | 5.9, 63/61/68 | 82/101/93 | 68 | invalid | invalid | 412 |
| k5 (ff_ll, 110 C, 3.6 V) | corners, including resistor/capacitor corners (hh = high R high C, ll = low) | 0.72 / 0.82 | 0 / 17 | 4.2, 67/60/68 | 61/83/73 | 73 | invalid | invalid | 397 |
| k5 (ss_ll, 110 C, 3 V) | corners, including resistor/capacitor corners (hh = high R high C, ll = low) | 0.66 / 0.78 | 0 / 37 | 4.0, 63/57/68 | 67/90/74 | 74 | invalid | invalid | 348 |
| k5 (ff_hh, 110 C, 3.6 V) | corners, including resistor/capacitor corners (hh = high R high C, ll = low) | 1.04 / 1.05 | 0 / 0 | 3.9, 76/68/76 | 61/84/73 | 67 | invalid | invalid | 339 |
| k5 (sf, 110 C, 3 V) | corners, including resistor/capacitor corners (hh = high R high C, ll = low) | 0.82 / 0.80 | 0 / 11 | 3.8, 68/61/72 | 62/79/62 | 70 | 0 | -0.18 / +0.26 | 318 |
| k5 (fs, -40 C, 3 V) | corners, including resistor/capacitor corners (hh = high R high C, ll = low) | 0.74 / 0.68 | 0 / 7 | 5.6, 66/63/71 | 81/101/91 | 65 | 0 | -0.00 / +0.00 | 332 |
| k5 | corners, including resistor/capacitor corners (hh = high R high C, ll = low) | 0.80 / 0.76 | 0 / 5 | 4.7, 67/63/71 | 77/98/88 | 68 | 0 | -0.01 / +0.00 | 348 |

## Plan 17b_mc_k5

Base circuit and exact changes: `log/plans/17b_mc_k5.py`

| Run | Question | noise mid / high (uV) | sigma offset (mV) / gain (%) |
|---|---|---|---|
| k5 | offset and gain spread, noise | 31.4 / 49.2 | 1.75 / 0.139 |
| k5_pm8 | servo mirror 24/8 | 31.2 / 48.9 | 1.75 / 0.125 |

## Plan 18_lin_again

Base circuit and exact changes: `log/plans/18_lin_again.py`

| Run | Question | top codes squeezed | amp INL (LSB) |
|---|---|---|---|
| k5 (ss_hh, 110 C, 3 V) | repeat with a test current that follows the corner | 0 | -0.02 / +0.01 |
| k5 (ss_hh, -40 C, 3 V) | repeat with a test current that follows the corner | 0 | -0.00 / +0.00 |
| k5 | repeat with a test current that follows the corner | 0 | -0.01 / +0.00 |
| k5 (ss_ll, 110 C, 3 V) | repeat with a test current that follows the corner | 0 | -0.02 / +0.01 |
| k5 (ff_ll, 110 C, 3.6 V) | repeat with a test current that follows the corner | 0 | -0.04 / +0.01 |
| k5 (ff_ll, -40 C, 3.6 V) | repeat with a test current that follows the corner | 0 | -0.00 / +0.00 |
| k5 (ff_hh, 110 C, 3.6 V) | repeat with a test current that follows the corner | 0 | -0.04 / +0.01 |

## Plan 19_load

Base circuit and exact changes: `log/plans/19_load.py`

| Run | Question | settle up / down (us) | overshoot (LSB) | amp loop: MHz, PM low/mid/high | loop gain (dB) | top codes squeezed |
|---|---|---|---|---|---|---|
| v2_cl30p | specified load 100 kohm, 30 pF | 0.79 / 0.77 | 0 / 5 | 4.7, 67/63/71 | 77/98/88 | 0 |
| v2_cl5p | load 5 pF instead of 30 pF | 0.82 / 0.82 | 0 / 0 | 5.3, 86/83/88 | 77/98/88 | 0 |
| v2_cl60p | load 60 pF | 0.76 / 1.01 | 0 / 36 | 3.9, 55/52/59 | 77/98/88 | 0 |
| v2_cl100p | load 100 pF | 0.90 / 1.36 | 1 / 58 | 3.2, 47/44/50 | 77/98/88 | 0 |
| v2_rl10k | load 10 kohm, 30 pF | 0.85 / 0.78 | 0 / 3 | 5.5, 69/73/87 | 76/96/82 | 6 |
| v2_cl200p | load 200 pF | 1.27 / 2.25 | 8 / 83 | 2.3, 36/35/39 | 77/98/88 | 0 |

## Plan 20_tradeoffs

Base circuit and exact changes: `log/plans/20_tradeoffs.py`

| Run | Question | settle up / down (us) | overshoot (LSB) | amp loop: MHz, PM low/mid/high | loop gain (dB) | noise mid / high (uV) | Iavdd (uA) |
|---|---|---|---|---|---|---|---|
| n2 | reference divider 2 x 4R instead of 2 x 8R: +16 uA | 0.81 / 0.76 | 0 / 5 | 4.7, 67/63/71 | 77/98/88 | 30.6 / 47.2 | 364 |
| n3 | feedback resistors 2R + 2R instead of 4R + 4R, feedback cap doubled: +16 uA | 0.86 / 0.85 | 0 / 0 | 5.1, 69/65/76 | 77/97/87 | 29.9 / 48.0 | 360 |
| n1 | reference branch 128 units x 2R: less reference noise, +32 uA | 0.80 / 0.76 | 0 / 5 | 4.7, 67/63/71 | 77/98/88 | 28.5 / 42.2 | 380 |
| s1 | fast version: 40 uA tail, 1.5x output current | 1.12 / 0.84 | 102 / 1 | 7.4, 68/58/69 | 76/103/90 | 30.3 / 48.3 | 420 |
| n4 | n1 + n2 + n3 | 0.86 / 0.84 | 0 / 0 | 5.1, 69/65/76 | 77/97/87 | 26.2 / 39.2 | 408 |
| s2 | s1 with smaller caps and input x2 | 1.00 / 0.81 | 84 / 0 | 8.0, 65/55/64 | 75/102/89 | 30.6 / 48.5 | 420 |
| p1 | low-power: output current 1/2 | 0.79 / 0.91 | 0 / 18 | 4.2, 55/53/65 | 79/95/88 | 31.2 / 48.9 | 320 |

## Plan 21_final_corners

Base circuit and exact changes: `log/plans/21_final_corners.py`

| Run | Question | settle up / down (us) | overshoot (LSB) | amp loop: MHz, PM low/mid/high | loop gain (dB) | servo PM | top codes squeezed | amp INL (LSB) | noise mid / high (uV) | Iavdd (uA) |
|---|---|---|---|---|---|---|---|---|---|---|
| v2 | final v2 sizes, all corners | 0.79 / 0.77 | 0 / 5 | 4.7, 67/63/71 | 77/98/88 | 66 | 0 | -0.01 / +0.00 | 31.2 / 48.9 | 348 |
| v2 (ss, -40 C, 3 V) | final v2 sizes, all corners | 0.74 / 0.68 | 0 / 18 | 5.5, 62/61/69 | 84/102/92 | 63 | 0 | -0.00 / +0.00 | 27.4 / 43.1 | 325 |
| v2 (ss, 110 C, 3 V) | final v2 sizes, all corners | 0.81 / 0.81 | 0 / 11 | 3.8, 68/61/73 | 67/90/75 | 71 | 0 | -0.02 / +0.01 | 35.2 / 54.5 | 319 |
| v2 (ff, -40 C, 3.6 V) | final v2 sizes, all corners | 0.80 / 0.77 | 0 / 0 | 5.8, 68/64/72 | 82/101/93 | 60 | 0 | -0.00 / +0.00 | 28.2 / 44.6 | 375 |
| v2 (ff, 110 C, 3.6 V) | final v2 sizes, all corners | 0.87 / 0.87 | 0 / 0 | 4.0, 72/64/73 | 61/84/73 | 67 | 0 | -0.04 / +0.01 | 36.0 / 56.1 | 363 |
| v2 (sf, 110 C, 3 V) | final v2 sizes, all corners | 0.81 / 0.80 | 0 / 11 | 3.8, 68/61/72 | 62/79/62 | 68 | 0 | -0.04 / +0.07 | 35.4 / 54.8 | 318 |
| v2 (fs, -40 C, 3 V) | final v2 sizes, all corners | 0.73 / 0.68 | 0 / 7 | 5.6, 66/63/71 | 81/101/91 | 63 | 0 | -0.01 / +0.00 | 27.6 / 43.5 | 332 |
| v2 (ss_hh, -40 C, 3 V) | final v2 sizes, all corners | 0.96 / 0.85 | 0 / 0 | 5.3, 66/65/73 | 84/102/92 | 58 | 0 | -0.00 / +0.00 | 29.3 / 46.4 | 304 |
| v2 (ss_hh, 110 C, 3 V) | final v2 sizes, all corners | 0.97 / 0.92 | 0 / 0 | 3.7, 73/65/76 | 67/90/75 | 67 | 0 | -0.02 / +0.01 | 37.5 / 58.5 | 300 |
| v2 (ff_ll, -40 C, 3.6 V) | final v2 sizes, all corners | 0.82 / 0.69 | 1 / 26 | 5.9, 63/61/68 | 82/101/93 | 66 | 0 | -0.00 / +0.00 | 26.0 / 40.9 | 412 |
| v2 (ff_hh, 110 C, 3.6 V) | final v2 sizes, all corners | 1.03 / 1.04 | 0 / 0 | 3.9, 76/68/76 | 61/84/73 | 65 | 0 | -0.04 / +0.01 | 38.4 / 60.2 | 339 |
| v2 (ss_ll, 110 C, 3 V) | final v2 sizes, all corners | 0.66 / 0.78 | 0 / 37 | 4.0, 63/57/68 | 67/90/74 | 72 | 0 | -0.02 / +0.01 | 32.7 / 50.2 | 348 |
