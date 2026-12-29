# What to do next (state of 29 December 2026, 10:30)

Work on this list happens on branch `explore-hybrid-v2`. `main` holds v2 as the main design.

## 1. Running when this was written: finish it first
The wide simulation set: corners, external reference, bias current, load, 125 C, and 200 mismatch chips at two conditions (about 100 jobs, several hours).
It is safe to interrupt: finished jobs are skipped, only the jobs in progress start again.
```bash
git checkout explore-hybrid-v2
bash designs/hybrid_v2/run_pvt.sh 3                    # 3 simulators at a time, up to 1.8 GB each
python3 designs/hybrid_v2/tools/summary_pvt.py         # collects everything into log/pvt_results.txt (works at any time)
```
The raw results are in `results/pvt/`, which git ignores. They exist only on this computer until `summary_pvt.py` has run and its output is committed.

**Not known until these jobs are done**, for the version with latches: settling, wake-up and noise at the corners, the last 64 codes at the corners,
the external reference below 3.3 V, bias current of 8 and 12 uA, load to mid-supply, 125 C, and 200 instead of 40 mismatch chips.

## 2. Experiments not started
| Idea | Why | First step |
|---|---|---|
| Wire capacitance on the logic | the latches rely on gate delays; the layout adds 10 to 50 fF per net | `CW=30 python3 tools/digbench.py`, all corners |
| Mismatch in the latch timing | is the 5 ns hold time long enough on every chip? | `MC=1 ... 20 python3 tools/digbench.py` |
| Shorter delay lines | 144 buffers sit in the 12 `hd_edge` blocks; fewer save area | `h_n` and `h_taps` in `gen_netlist.py`, then digbench at ss and ff |
| Larger input skew | works at 3 ns; where does it fail? | `SKEW_NS=4 ... 8 tools/glitch.py` |
| Supply noise (PSRR) | the reference is the supply, so its noise reaches the output; not in the proposal, but users will ask | AC run in `lab.py` |
| Faster wake-up | 8.8 us, the servo is slow; a start-up kick could halve it | servo current in `lab.py`, test `servo` |
| Noise near full scale | 49 uV typical, 60 uV hot | variant `n1` (plan 20): 42 uV for 32 uA more |
| Small steps | only full-scale steps are simulated; 1/4 scale and 1-code steps show the real update rate | `tools/glitch.py` with other codes |
| Switching order of the 63 cells | gradients across the chip add INL; the models have none | statistical model with a gradient, needed for the layout plan |
| 7+1+4 split with latches | 3 sigma DNL 0.44 instead of 0.62 LSB (model), but 127 cells | `hold` supports the 6+2+4 split only so far |

## 3. Known limits of what was simulated
- Before layout: no wire resistance or capacitance anywhere.
- The bench assumes that the harness pushes 10 uA into `ibias` (open question to the organisers).
- DC sweeps and mismatch runs use `hybrid12_dc.spice`, without the timing cells (equivalence: `tools/dc_equiv.py`, LESSONS 19).
