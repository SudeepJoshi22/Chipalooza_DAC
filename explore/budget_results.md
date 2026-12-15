# Error budget of A, B, C (behavioural sweeps, 2026-12-13)

Each sweep varies ONE error with the other random errors at 0; 100 Monte Carlo chips per point; pass = mean +- 3 sigma
inside the v3 limit (bench rule). So each value is the most of that error the spec tolerates if it were alone; real
budgets are smaller because errors add. Reproduce: `scripts/dk.sh . 'bash explore/run_budget_sweeps.sh'` (about 2 h),
then `python3 explore/summarize_sweeps.py`. LSB = 0.806 mV. Core INL limit +-3 LSB, buffered +-4 LSB.

## A and B (shared coarse string + leapfrog buffers)
| error alone | passes up to | first fail |
|---|---|---|
| inner buffer offset sigma | 0.5 mV (core INL +-2.3) | 1 mV: -4.5 .. +3.8 |
| coarse unit mismatch sigma | 0.3 % (+-2.3) | 0.5 %: +-3.9 |
| coarse gradient (end to end) | 0.5 % (-2.6) | 1 %: -5.1 |
| A fine-string mismatch sigma | >= 3 % (+-0.4) | - |
| B R-2R mismatch sigma | 1 % (DNL -0.59) | 3 %: 14/100 chips with missing codes |
| B leg switch resistance (R = 20 k) | >= 1 kohm (DNL -0.49) | - |

- Offset and string mismatch add as RSS: 0.5 mV + 0.3 % together give about 3.2 LSB, over the core limit. A shared
  budget is roughly 0.35 mV + 0.2 % (hand estimate, not simulated).
- A and B have identical INL; they differ only in the fine stage (string tolerant to >= 3 %, R-2R needs <= 1 %).
- Split with the placeholder errors (1 mV, 0.3 %): 7+5 best (core INL about +-4.1), 6+6 +-4.5, 5+7 +-5.5; all fail.

## C (current steering, full scale = avdd)
| error alone | passes up to | first fail |
|---|---|---|
| unit current mismatch sigma (per 1-LSB unit) | 1.5 % (INL +-1.5) | 3 %: 2/100 chips really non-monotonic |
| gradient | 0.5 % | 1 % |
| cell output resistance per 1-LSB unit | >= 30 Gohm (INL 1.4) | 10 Gohm: 4.2 |
| headroom near avdd | fails at every value (0.05 V: INL 60 LSB) | - |

- Most "non-monotonic" C chips are clipping, not missing codes: full scale is 4095/4096 x 3.3 V, 0.8 mV below the
  rail, so a little positive gain clips codes 4094/4095 at avdd (1.5 %: 2/2 failures are clipping; 3 %: 16 of 18).
- Headroom is the structural C issue: current cells need voltage across them while the output must reach the rail.
  Open decision: lower full scale (reference below avdd) or another topology.

## Output buffer bandwidth (same buffer in all)
| GBW | 100 kHz | 300 kHz | 1 MHz | 3 MHz |
|---|---|---|---|---|
| settling (spec 5 typ / 20 max us) | 14.2 us | 4.7 us | 1.4 us | 0.48 us |

Glitch is 0 here: switches and logic are ideal until `logic.delay` / skew are set.

## What decides the architecture
- A/B: can Sky130 buffers reach about 0.35 mV offset sigma, and resistor units about 0.2 % sigma at acceptable area?
  Next simulations: buffer offset Monte Carlo (lpopamp, follower_amp), resistor matching versus size.
- C: unit matching about 1.5 % and >= 30 Gohm per LSB unit look reachable; output range versus headroom needs a decision
  first. Next simulation: one current cell (headroom, r_out, matching at about 81 nA per LSB).
