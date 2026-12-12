# bench: test bench for any 12-bit DAC schematic

You point the bench at a DAC subcircuit, and it runs the measurements in proposal v3
(`proposal/rdac12_proposal.tex`) and checks them against the spec. Each architecture you try
(A, B, C or anything else) gets a small YAML file under `designs/`. The bench itself does not change between
architectures.

```
scripts/bench.sh <command> <designs/.../design.yaml> [options]       # runs inside IIC-OSIC-TOOLS (Docker)
```

| command | what it runs |
|---|---|
| `netlist` | xschem: schematic -> SPICE netlist (path from the design YAML) |
| `static --profile static_buf` | DC sweep of all 4096 codes on `out`, 100 kohm \|\| 30 pF load: DNL, monotonicity, INL 128..3967, offset @128, gain, linear range |
| `static --profile static_core` | same on `out_unbuf` (or `out` if the design has no test path), `buf_byp=1`, no load, INL over all codes |
| `settle [--dir up\|down\|both]` | code step 128 <-> 3967, settling to 0.5 LSB of the final value |
| `glitch [--skew S]` | 2047 -> 2048 step, peak excursion outside the two levels and its area |
| `wake [--code C]` | `ena` 0 -> 1, settling to 0.5 LSB |
| `noise [--code C]` | `.noise` at code 2048, integrated 10 Hz .. 100 kHz |
| `idd` | supply currents with `ena` = 0 and 1 (reported only: power is commented out in v3) |
| `typical` | all of the above once at the typical condition |
| `pvt --tests static_buf,settle_up --corners tt ss ff --temps -40 27 110 --avdds 3.0 3.3 3.6` | grid of runs |
| `mc -n 200 --tests static_buf,static_core` | Monte Carlo (PDK `<corner>_mm` sections, seed per run) |
| `report` | spec check over everything simulated so far: `results/report.md` |

Condition options for every command: `--corner --temp --avdd --dvdd --vrefh --ref_sel --ibias --load spec|none|mid
--mc SEED -j JOBS --raw` (`--raw` also keeps the ngspice raw file for waveform viewing).
For a partial static sweep use `--lo --hi --step`. DNL and monotonicity are reported as `None` unless every consecutive
code was simulated.

Step-by-step explanation of every command, with file and line references: [`WALKTHROUGH.md`](WALKTHROUGH.md).

## Adding a design
Fastest way: `scripts/new_design.sh <name>` (full proposal pinout) or `scripts/new_design.sh <name> --core` (core only:
avdd avss vrefh d0..d11 out). It creates `designs/<name>/` with a starting schematic that already has the pins and a
matching YAML. Then:
```bash
scripts/gui.sh designs/<name>/<name>.sch                 # draw the circuit between the pins, Ctrl+S
scripts/bench.sh netlist designs/<name>/<name>.yaml      # after every schematic change
scripts/bench.sh typical designs/<name>/<name>.yaml -j 4
```
In the schematic, draw only the DAC (pins = ipin/opin/iopin). The bench adds sources, load, models and analyses.
If you rename, add or delete pins, update `port_map` in the YAML to match. The YAML format by hand:
```yaml
name: archA_6p6                 # results go to designs/<dir>/results/ (or 'results:')
schematic: archA.sch            # optional; 'bench.py netlist' writes 'netlist' from it
netlist: net/archA.spice
subckt: archA
nbits: 12
logic_supply: dvdd              # dvdd: bits driven at 1.8 V (design has level shifters); avdd: 3.3 V core logic
ibias: {direction: into_dut}    # required if ibias is mapped: into_dut | out_of_dut
fixed_nets: {vrefl: 0}          # optional extra DC nets
includes:                       # optional extra SPICE files the netlist needs ($VARS expanded), e.g. standard cells
  - $PDK_ROOT/sky130A/libs.ref/sky130_fd_sc_hvl/spice/sky130_fd_sc_hvl.spice
port_map:                       # every subckt port -> a bench net ({i} = bit index)
  avdd: avdd
  avss: avss
  "b{i}": "d{i}"
  vref: vrefh
  out: out
  vtap_a: probe_vtap_a          # probe_*: internal node recorded alongside the output
```
The bench nets are the proposal pins: `avdd avss dvdd dvss vrefh ibias ena ref_sel buf_byp tst0..2 d0..d11 out out_unbuf`.
A core-only exploration circuit maps only the ones it has. Vref for the ideal line is `avdd` when `ref_sel`=0 (or the
design has no `vrefh` pin), otherwise `vrefh`.

## Where the numbers are defined
- Math: `dacbench/metrics.py`. The definitions are in its header (endpoint INL and DNL with the same endpoint LSB,
  offset at a code, gain error as the endpoint slope ratio, settling, glitch, noise integral).
- Spec limits, measurement conditions and simulator tolerances: `spec_v3.yaml`. Lines marked `INTERPRETATION` are
  details the proposal leaves open. Review them, they are yours to decide.
- Report: worst case across PVT runs; mean +- 3 sigma across Monte Carlo runs, plus raw yield.

## Verification of the bench itself
- `python3 bench/tests/test_metrics.py`: the math against hand-derived answers (ideal, offset+gain, a half-sine bow,
  a single DNL step, non-monotonic, coarse sweeps, exponential settling, glitch, white + 1/f noise, MC stats).
  Runs on the host, no simulator needed.
- `scripts/dk.sh . 'python3 bench/tests/test_golden.py'`: the full chain (deck -> ngspice -> parse -> math) on
  behavioural DACs (`designs/golden/`) with known injected errors: offset 3 mV, gain +0.5 %, 2.5 LSB bow, +0.7 LSB step
  at the major carry, 2 us output lag, 10 kohm noise source, 200 uA supply. Every result is compared with values
  computed independently from the model equation (about 1.5 min). **Run both after any change to `bench/`.**

## Simulator notes (learned while building this)
- ngspice reads `.spiceinit` from the deck's folder; the bench writes one per job with the PDK's settings
  (`skywaterpdk`, `enable_noisy_r`, ...) but NOT the PDK's `option klu`: with KLU every DC point of the
  r2r12 sweep failed Newton and fell back to source stepping (15x slower).
- Default `reltol=1e-3` is too loose for 12 bits: the golden test showed a 0.7 LSB step landing one code late.
  `spec_v3.yaml: sim_options` tightens it (`reltol=1e-6` DC, `1e-5` transient).
- ngspice-47 cannot run `.noise` with KLU: the noise deck switches to `.option sparse`, and the noise input source
  needs an `AC` value.
- Transients start from the DC operating point at the first code (no `uic`), so internal nodes start correctly.
- The bench load resistor is noiseless (`noisy=0`); the harness `ibias` source has its own supply, so it is not
  counted in the DUT's `avdd` current.

## Problems found in the earlier scripts (why the bench replaces them)
`r2r12/tb.py` + `r2r12/analyze.py`:
1. Offset was the best-fit intercept, not V(128) - ideal as the spec says.
2. INL used the endpoint line over all codes only; the spec's buffered INL is endpoint over 128..3967.
3. With `--step > 1`, DNL and "monotonic" were still reported (as averages over the step); they are undefined there.
4. Transient used `uic` with only `out` initialised: every internal node started at 0 V, so with a buffer or level
   shifters the "settling" would include start-up. Fixed window of 3 us: too short for 30 pF and a 20 us spec.
5. Default load 100 Mohm / 2 pF, not the spec's 100 kohm / 30 pF; output impedance was measured with the load in
   parallel.
6. Noise was integrated with a linear trapezoid on log-spaced points (small error; now exact power-law segments).
7. Default ngspice tolerances (see above).
The numbers it produced for r2r12 are still right for what they measured: the bench reproduces its INL (-9.18 LSB) and
DNL (-0.694 / +1.409 LSB) to 0.002 LSB.

`ref/sky130_ef_ip__rdac3v_8bit/cace/scripts/` (the 8-bit block's CACE scripts, which the proposal mentions reusing):
1. `inl.py` computes INL against the IDEAL line (absolute error, includes offset and gain), not the endpoint method.
2. `dnl.py` divides by the ideal LSB, not the measured one.
3. `gain_error.py` computes `slope * 255 / FSR - 1`; the ideal slope is FSR/256, so a perfect DAC reports
   -0.39 % gain error.
Do not reuse them as they are. CACE evaluation scripts for this block should call `bench/dacbench/metrics.py`, so that
the bench, CACE and the lab measurements (proposal test plan) all use one definition.

## Memory
Every container started by `scripts/dk.sh`, `bench.sh` or `gui.sh` is capped at `IIC_MEM` (default: half the RAM,
set in `scripts/env.sh`); a run that needs more is killed with exit 137 instead of crashing WSL. ngspice needs about
0.34 MB per sky130 transistor (resistors are cheap): measure a small run before a big one, and lower `-j`/`--chunks`
when each run is large. Long runs: `--timeout SECONDS` (default 7200 per ngspice run).
