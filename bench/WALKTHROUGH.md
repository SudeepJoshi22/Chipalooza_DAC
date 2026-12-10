# Bench walkthrough: what every `scripts/bench.sh` command does, end to end

Use this together with the code: every step names the file and line that does it. Line numbers were taken on
2026-12-10 and drift as the code changes. If a number no longer fits, search for the function name.

```
scripts/bench.sh -> scripts/dk.sh (+ scripts/env.sh) -> docker -> bench/bench.py -> dacbench/{deck,run,metrics,report}.py -> ngspice
```

The quickest way to review one run is to open the three files in its results folder, in this order:
1. `deck.spice`: exactly what ngspice simulated.
2. `data.txt`: what ngspice produced.
3. `metrics.json`: what the bench concluded.

Then trace the step between `data.txt` and `metrics.json` through `run.py` and `metrics.py` with the references below.

---

## Part A: The common path (every command)

| Step | What happens | File:line |
|---|---|---|
| A1 | `bench.sh` passes its arguments to `dk.sh` as `python3 bench/bench.py <args>` | `scripts/bench.sh` |
| A2 | `dk.sh` reads the pinned image from `env.sh` and runs `docker run --rm --user you -v repo:/foss/designs <image> --skip bash -lc "..."`; returns the command's exit code | `scripts/dk.sh`, `scripts/env.sh` |
| A3 | `main()` parses the options | `bench/bench.py:90` |
| A4 | Test condition: `DEFAULT_COND` (tt, 27 C, avdd 3.3, dvdd 1.8, ref_sel 0, ena 1, ibias 10 uA) updated with your flags | `bench.py:27` `cond_from`, `deck.py:21`, `deck.py:116` `full_cond` |
| A5 | Load the design YAML: read the netlist's `.subckt` line for the pin order, map each pin through `port_map`, validate | `deck.py:36` `Design`, `:72` `_read_ports`, `:79` `_map_ports` |
| A6 | Load `spec_v3.yaml`: `sim_options`, `profiles`, `tests`, `rows` | `run.py:11`, `bench/spec_v3.yaml` |
| A7 | Turn the command into a list of jobs (test, condition) | `bench.py:136-150` |
| A8 | Run the jobs `-j` at a time, one thread each, each starting its own ngspice | `bench.py:72` `batch` |
| A9 | Pick the function for the test (`run_static`, `run_step`, ...) and apply `--load` | `bench.py:48` `one`, `:38` `apply_load` |
| A10 | Merge the profile's conditions (e.g. the 100 kohm load) and choose the output node | `run.py:79` `_prof_cond`, `:70` `_node` |
| A11 | Job folder `results/<test>/<corner>_<temp>C_<avdd>V[_mcNNN]/`: delete any old one, write `.spiceinit` and `deck.spice` (the `sim_options` line goes in after `.lib`) | `run.py:34` `Job`, `:41` `prepare`, `:23` `_cond_tag`, `deck.py:24` `SPICEINIT` |
| A12 | Deck lines shared by every test: `.lib ... <corner>[_mm]`, `.option seed`, `.temp`, `.include <your netlist>`, supply / reference / control sources, the ibias source (own supply), `Xdut ...` | `deck.py:126` `_common` (`_mm` at `:130`, ibias at `:153`/`:155`) |
| A13 | Load: `Rload ... noisy=0` (to ground or to avdd/2) and `Cload` | `deck.py:162` `_load` |
| A14 | `ngspice -b deck.spice` in the job folder; console output goes to `ngspice.log`; if `data.txt` is missing, raise an error with the end of the log | `run.py:51` `simulate` |
| A15 | Read `data.txt`: a header line of vector names, then columns | `run.py:15` `read_wrdata` |
| A16 | Compute the metrics (per test, Part B), then save `metrics.json` (with the exact condition) and `plot.png` | `run.py:63` `save` |
| A17 | Rebuild `results/report.md` from all the `metrics.json` files | `bench.py:153`, `report.py:31` `build` |

---

## Part B: Each command

### `netlist`: schematic -> SPICE
- **Tool:** xschem in batch mode:
  `xschem --no_x --rcfile <sky130 xschemrc> --tcl "set top_is_subckt 1" -n -s -q -o <net dir> -N <file> <sch>`.
- **Check:** it fails if the netlist is missing or contains `IS MISSING` (a symbol xschem could not load).
- **Files:** `bench.py:118-131`; the YAML keys `schematic:` and `netlist:`.

### `static`: transfer curve -> DNL, INL, offset, gain, monotonicity, linear range
**Deck** (`deck.py:203` `static_deck`, bits at `:197` `bit_sources_dc`):
1. `Vcode code 0 0` is a dummy voltage equal to the code.
2. 12 behavioural sources turn it into bits:
   `Bdk = Vlogic*(floor((code+0.25)/2^k) - 2*floor((code+0.25)/2^(k+1)))`.
   Example: code 6 = 110b, so d0 = 0, d1 = Vlogic, d2 = Vlogic. The +0.25 guards against a value like
   2047.9999999 being rounded the wrong way.
3. `.dc Vcode 0 4095 1` solves 4096 separate DC operating points (`:207`).
4. `wrdata` writes `v(code)`, `v(out)` and the supply currents to `data.txt` (`:188` `_control`).

**Profiles** (`spec_v3.yaml` -> `profiles`):
- `static_buf`: node `out`, 100 kohm + 30 pF, `ena=1`, `buf_byp=0`. INL and gain over 128..3967, offset at 128,
  linear margin 0.1 V.
- `static_core`: node `out_unbuf` (or `out` if the design has no `out_unbuf`), no load, `buf_byp=1`. Range 0..4095,
  offset at 0.

**Partial-sweep guard** (`run.py:98` `run_static`): if not all 4096 codes, or not the spec's endpoint codes, were
simulated, the run is marked `partial_sweep` and the report leaves it out.

**Math** (`metrics.py:37` `static`):

| Quantity | Formula | Line |
|---|---|---|
| Endpoint LSB | `(V(3967) - V(128)) / 3839` | 63 |
| INL | `(V(k) - [V(128) + lsb_ep*(k-128)]) / lsb_ep` | 65 |
| Gain error | `lsb_ep over the gain range / LSB_ideal - 1` | 72 |
| Offset | `V(128) - 128*LSB_ideal` (without an offset code: the endpoint line at code 0) | 75 / 79 |
| DNL | `(V(k+1) - V(k)) / lsb_ep - 1`, only where consecutive codes were simulated | 95 |
| Monotonic | every step > 0 (complete sweep); a partial sweep can still prove `False` | 103 |
| Major-carry DNL | DNL at codes 2^b - 1, i.e. 0->1, 1->2, 3->4 ... 2047->2048 | after 105 |
| Linear range | INL recomputed over codes ceil(0.1/LSB) .. floor((Vref-0.1)/LSB) | after 118 |

Supply currents are flipped to "drawn = positive" (`run.py:86`). Plot: `run.py:133`.

### `settle`: settling time (`settle_up` 128 -> 3967, `settle_down` 3967 -> 128)
**Deck** (`deck.py:218` `step_deck`):
1. Each bit is a `PWL` waveform (`deck.py:214` `_pwl`): it holds the start-code level, then ramps to the end-code
   level at t0 = 1 us over trise = 1 ns.
2. `.tran tmax tstop 0 tmax` runs 60 us with at most 5 ns per time step (`:227`).
3. There is **no `uic`**: ngspice first solves the DC operating point at the start code, so every internal node
   (buffer and level-shifter states) starts at its true value.

Parameters: `spec_v3.yaml` -> `tests.settle_up` / `tests.settle_down`.

**Math** (`metrics.py:131` `settling`, called at `run.py:164`):
1. **Final value** = mean of the last 5 % of the record, the last 3 us (`:139`).
2. **Was it really settled?** If the output still moves by more than +-0.25 LSB within that tail,
   `settled_in_window = False` (`:140`). The report then marks the row as failed rather than trusting it.
3. **Last time outside the band:** find the last sample after t0 that is more than 0.5 LSB = 0.403 mV away from the
   final value (`:142`).
4. Interpolate between that sample and the next one to get the exact crossing time, then subtract t0 (`:151`).

Worked example: the output last leaves the +-0.403 mV band at 5.42 us, so the settling time = 5.42 - 1.00 = 4.42 us
(r2r12's actual result: 30 pF times its output resistance).

### `glitch`: major-carry glitch, 2047 -> 2048
**Deck:** the same `step_deck`, with `from: 2047`, `to: 2048` and a 20 us record at 0.5 ns resolution
(`spec_v3.yaml` -> `tests.glitch`).

**Why this transition:** 2047 = 0111 1111 1111 and 2048 = 1000 0000 0000, so all 12 bits change at once. If the MSB
switches a little late, the DAC briefly sees code 0 and the output dips; if it switches early, the DAC briefly sees
4095 and the output spikes.

**`skew`** (`deck.py:225`): falling bits switch at t0, rising bits at t0 + skew.
- `skew: 0` (default, an INTERPRETATION line): every edge is simultaneous, so only the circuit's own internal timing
  makes a glitch (level-shifter delays, switch speed, charge injection).
- `--skew 100e-12`: forces a worst-case misalignment.

**Math** (`metrics.py:157` `glitch`, called at `run.py:166`):
1. `v_before` = the output just before the edge, at 0.999*t0 (`run.py:163`); `v_after` = the settled final value.
2. **Envelope** = [min(v_before, v_after), max(v_before, v_after)] (`:163`). For an ideal 1-LSB step, the output
   should only ever move inside this 0.806 mV window.
3. **Excursion** = how far the output goes outside the envelope at each moment (above the top or below the bottom,
   otherwise 0) (`:167`), counted only after t0 (`:168`).
4. **Peak** = the largest excursion / LSB: the spec number, limit 10 LSB. **Area** = the integral of the excursion
   (V*s), reported for information.

Worked example: before the edge 1.649994 V, after it 1.650800 V. If the output momentarily dips to 1.645000 V, the
excursion = 1.649994 - 1.645000 = 4.99 mV, so the peak = 4.99 / 0.806 = 6.2 LSB, a pass.

The step test also returns a settling time; the spec uses only the peak for `glitch`.

### `wake`: wake-up time
**Deck** (`deck.py:234` `wake_deck`): the code is held at 2048 (an INTERPRETATION line), and `ena` is a PWL from 0 to
the logic level at t0. The DC start is solved with `ena = 0`, i.e. powered down.

**Math:** the same `settling()` as for `settle` (`run.py:184`): the time from `ena` rising to the output staying
within +-0.5 LSB.

Skipped automatically if the design has no `ena` pin (`bench.py:142`).

### `noise`: integrated output noise, 10 Hz .. 100 kHz, at code 2048
**Deck** (`deck.py:252` `noise_deck`):
1. All bits are DC sources for code 2048.
2. `Vavdd` gets `AC 1` (`:257`): ngspice needs an AC "input" source for `.noise`. It only matters for input-referred
   noise, which is not used.
3. `.option sparse` (`:258`): ngspice-47 cannot run `.noise` with the KLU solver.
4. `noise v(out) Vavdd dec 50 10 100k` computes the output noise density, 50 points per decade, from every noisy
   device: transistors, the PDK's resistors (`enable_noisy_r`), and the DUT's own parts. The bench load is
   noiseless (`noisy=0`).
5. The spectrum goes to `data.txt`; ngspice's own integrated total goes to `total.txt`.

**Math** (`metrics.py:172` `integrate_psd`, called at `run.py:214`):
- rms = sqrt(integral of S(f)^2 df) over 10 Hz .. 100 kHz.
- Between two simulated points S^2 is treated as a power law (`:186`). That is exact for white and 1/f noise; a
  straight-line trapezoid on a log grid overestimates.
- It also reports ngspice's `onoise_total` as an independent cross-check (`run.py:217`), and the noise in LSB rms.

### `idd`: supply currents
**Deck** (`deck.py:268` `idd_deck`): code 2048, no load. `.dc Vena 0 Vlogic Vlogic` gives two points, disabled and
enabled (`:276`). A design without `ena` gets a dummy one-point sweep (`:279`).

**Math:** the currents through `Vavdd`, `Vdvdd` and `Vvrefh`, sign-flipped (`run.py:86`). The ibias source has its
own supply, so its current is not counted in avdd (`deck.py:153`).

Reported only, not checked: power is commented out of proposal v3.

### `typical`: every test once at the typical condition
Job list: `static_buf`, `static_core`, `settle_up`, `settle_down`, `glitch`, `noise`, `idd`, plus `wake` if the design
has `ena` (`bench.py:142-144`). Same functions as above.

### `pvt`: corners x temperatures x supplies
- **Job list:** every combination of tests x corners x temperatures x avdd values (`bench.py:145-148`). Only the
  `.lib` corner, the `.temp` line and the supply values differ between the decks.
- **Corner names:** from `/foss/pdks/sky130A/libs.tech/combined/sky130.lib.spice`. `tt`, `ss`, `ff`, `sf`, `fs` are
  the FET corners; resistor/capacitor variants add `_ll`, `_hh`, `_hl`, `_lh` (e.g. `ss_hl` = slow FETs, high R,
  low C).
- **Report:** the worst run for each spec row (`report.py:52-61`).

### `mc`: Monte Carlo mismatch
- **Job list:** tests x seeds 1..N (`bench.py:149-150`).
- **Each deck** uses `.lib ... tt_mm`, the PDK's section with mismatch switched on, plus `.option seed=N`
  (`deck.py:130`). Every device gets its own random deviation from the PDK's mismatch data: a different chip per seed,
  and the same seed always reproduces the same chip.
- **Report:** mean +- 3 sigma (sample standard deviation) must lie within the limits, and the raw yield is shown
  (`metrics.py:194` `mc_summary`, `report.py:71-73`).

### `report`: the spec check over everything simulated so far
1. Collect every `results/*/*/metrics.json` (`report.py:24`) and leave out partial sweeps (`:41`).
2. For each row in `spec_v3.yaml` -> `rows`, find the runs of that test and read the metric:
   - **typ column:** the run tagged exactly `tt_27C_3.3V`.
   - **Worst-case column:** min, max, or farthest from the middle of a two-sided limit (`:52-61`).
   - **Settling-type rows:** fail if any run had `settled_in_window = False` (`:49`, `:62`).
   - **Monte Carlo columns:** mean +- 3 sigma against the limits, plus the yield (`:66-75`).
3. Write `report.md` (the table, the supply-current list, all runs) and `report.json`.

---

## Part C: Files to review, by what they control

| File | What it controls | Review for |
|---|---|---|
| `bench/spec_v3.yaml` | Limits, test conditions, simulator tolerances | The `INTERPRETATION` lines; each `rows` entry against the proposal |
| `bench/dacbench/deck.py` | What gets simulated: sources, load, bits, analyses | Each deck against the measurement setup in the proposal |
| `bench/dacbench/metrics.py` | How the numbers are computed | Each formula against its definition (file header) |
| `bench/dacbench/run.py` | Which deck goes with which math and parameters | Right node, window and tolerance into the math |
| `bench/dacbench/report.py` | How pass / fail is decided | The worst-case and Monte Carlo rules |
| `bench/bench.py` | The commands and job lists | Which tests each command runs |
| `bench/tests/test_metrics.py`, `bench/tests/test_golden.py` | The proof the above is right | The hand derivations in each test |
