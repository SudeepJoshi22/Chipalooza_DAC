# Paper design (hybrid12): simulations done and still to run

Stopped on 2026-12-26 for a restart. Continue with `bash designs/hybrid/run_remaining.sh` (finished runs are skipped;
at most 4 simulators, about 4 GB in total, roughly 1 to 1.5 hours). Stopped sweeps start again from code 0.

| Run | State | Result |
|---|---|---|
| Noise, typical | done | 33.9 uV rms |
| Supply current, typical | done | 340 uA on, 0.007 uA off |
| Settling, typical | done | 3.68 us up, 3.12 us down |
| Wake-up, typical | done | 5.35 us |
| Mismatch, 40 chips, ss -40 C 3.0 V | done (quick tool, not yet validated; see "Top codes") | DNL -0.73/+0.74, INL +-1.65 at 3 sigma |
| Full sweep, ss -40 C 3.0 V | done | monotonic; INL -0.00/+0.01 (codes 128..3967), DNL -0.94/+0.00, offset 0.003 mV, gain -0.04 % |
| Full sweep, typical | to run | |
| Full sweep, ss 110 C 3.0 V | to run | |
| Full sweep, ff 110 C 3.6 V | to run | |
| Full sweep of mismatch chip 1, ss -40 C 3.0 V | to run | validates the quick tool; it gave DNL -0.184/+0.417, INL -0.426/+0.973 |
| Mismatch, 40 chips, typical | to run | |
| Glitch, typical | to run | |

After that: final comparison with `designs/hybrid66` (on hold) and the user's choice of architecture.

**Top codes:** the DNL of -0.94 comes only from the last ~10 codes. At ss -40 C 3.0 V the output stops rising at about 2.991 V, so
codes 4086..4095 are squeezed together (code 4095 is 9.4 LSB low). Below code 4080 the DNL is within -0.01 LSB. It passes +-1 by only 0.06 LSB.
The quick mismatch tool computes these codes by superposition and does not see this, so its DNL holds only below the top codes.
