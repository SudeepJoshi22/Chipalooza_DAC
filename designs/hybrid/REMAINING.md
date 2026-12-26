# Paper design (hybrid12): simulations done and still to run

Stopped on 2026-12-26 for a restart. Continue with `bash designs/hybrid/run_remaining.sh` (finished runs are skipped;
at most 4 simulators, about 4 GB in total, roughly 1 to 1.5 hours). Stopped sweeps start again from code 0.

| Run | State | Result |
|---|---|---|
| Noise, typical | done | 33.9 uV rms |
| Supply current, typical | done | 340 uA on, 0.007 uA off |
| Settling, typical | done | 3.68 us up, 3.12 us down |
| Wake-up, typical | done | 5.35 us |
| Mismatch, 40 chips, ss -40 C 3.0 V | done (quick tool, not yet validated) | DNL -0.73/+0.74, INL +-1.65 at 3 sigma |
| Full sweep, ss -40 C 3.0 V | running when this was written | |
| Full sweep, typical | to run | |
| Full sweep, ss 110 C 3.0 V | to run | |
| Full sweep, ff 110 C 3.6 V | to run | |
| Full sweep of mismatch chip 1, ss -40 C 3.0 V | to run | validates the quick tool; it gave DNL -0.184/+0.417, INL -0.426/+0.973 |
| Mismatch, 40 chips, typical | to run | |
| Glitch, typical | to run | |

After that: final comparison with `designs/hybrid66` (on hold) and the user's choice of architecture.

