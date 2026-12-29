# What to do next (state of 29 December 2026, 12:20)

Work on this list happens on branch `explore-hybrid-v2`. `main` holds v2 as the main design.

## 1. The wide simulation set: 22 of 85 jobs done, stopped on request
To continue (finished jobs are skipped; the logs in `results/pvt/` say which are finished):
```bash
git checkout explore-hybrid-v2
mkdir -p designs/hybrid_v2/results/pvt && cp -n designs/hybrid_v2/log/pvt/*.log designs/hybrid_v2/results/pvt/   # only needed in a new clone
bash designs/hybrid_v2/run_pvt.sh 3                    # 3 simulators at a time, up to 1.8 GB each
python3 designs/hybrid_v2/tools/summary_pvt.py         # collects everything into log/pvt_results.txt (works at any time)
```
The computer must stay awake: on 29 December it slept for about 45 minutes and the simulations stood still.

**Done, no mismatch** (`pvt_results.txt`; logs in `log/pvt/`; limits in brackets):
- Last 64 codes at 6 corners: DNL -0.087 LSB at worst (+-1), monotonic, no lost codes.
- Every 63rd code at the same 6 corners: INL -0.04 / +0.11 LSB (+-4), offset -0.13 mV (+-10), gain error -0.071 % (+-1).
- External reference 1.0 V and 3.0 V, tt: INL -0.13 LSB at worst, gain error -0.05 %; 129 codes around mid-scale at 1.0 V monotonic. Here 1 LSB = reference / 4096.
- Glitch at tt, ss -40 C, ff 110 C, and with the bits 1 and 3 ns apart: at most 0.03 LSB (10). Settling at tt: 0.81 / 0.78 us (20).

**Not known yet for the version with latches (63 jobs):** external reference 2.0 V, 1.0 V at ss -40 C, settling and noise at 1.0 V; settling, wake-up, noise and
current at the corners; bias current 8 and 12 uA; load to mid-supply; 125 C; wake-up at code 4000; 200 mismatch chips at tt and 200 at ss -40 C.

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
