# explore/: behavioural candidates for the architecture decision

The three candidates of proposal v3 (A, B, C) as behavioural ngspice netlists with the full proposal pinout, so the
existing bench (`bench/`, unchanged) runs them exactly like a schematic: every spec row, PVT command, Monte Carlo and
report. Each block has the error parameters a real one would have (unit mismatch, gradient, buffer offset, gain,
bandwidth, slew, switch resistance, bit skew, noise), all ideal unless you set them. Sweeping one parameter at a time
shows which spec row it moves and by how much: that is the error budget, and the basis for choosing what to design.

Nothing here decides anything: every number in `designs/explore/arch*.yaml` is a placeholder (each says where it
was copied from) for you to set.

## Files

| file | what it is |
|---|---|
| `explore/gen_beh.py` | YAML `beh:` section -> netlist (`net/<name>.spice` next to the YAML) |
| `explore/nopdk.lib` | stub corner library: `tt`, `ss`, ... set `mm_on=0`; `tt_mm`, ... set `mm_on=1` (mismatch on) |
| `designs/explore/archA.yaml`, `archB.yaml`, `archC.yaml` | one design per candidate, bench keys + `beh:` |
| `explore/compare.py` | runs all candidates, writes `designs/explore/compare.md` / `.csv` (spec rows side by side) |
| `explore/sweep.py` | sweeps one `beh:` parameter, writes `designs/explore/sweeps/<design>__<param>.md` / `.csv` |
| `explore/test_beh.py` | checks the models against numpy and hand values through the real bench (132 checks) |
| `explore/common.py` | helpers for compare/sweep |
| `explore/run_budget_sweeps.sh` | the 14 one-error-at-a-time sweeps behind `budget_results.md` |
| `explore/summarize_sweeps.py` | all sweep tables -> `designs/explore/sweeps/SUMMARY.md` (largest passing value per error) |
| `explore/budget_results.md` | results of those sweeps (2026-12-13) |

## Run (inside the container, like the bench)

```bash
# 0. once: check the models (132 checks; pass on the container's ngspice 47)
scripts/dk.sh . 'python3 explore/test_beh.py'                    # about 2 min, ends "0 failure(s)"

# 1. one candidate by hand: generate the netlist after EVERY change to its YAML, then use the bench as usual
scripts/dk.sh . 'python3 explore/gen_beh.py designs/explore/archA.yaml'
scripts/bench.sh typical designs/explore/archA.yaml
scripts/bench.sh mc designs/explore/archA.yaml -n 200 --tests static_buf,static_core -j 8
cat designs/explore/results_archA/report.md

# 2. all candidates side by side (generates, simulates, reports, tabulates)
scripts/dk.sh . 'python3 explore/compare.py --mc 200 -j 8'
cat designs/explore/compare.md

# 3. one parameter against the spec rows (other parameters as in the YAML, or fixed with --set)
scripts/dk.sh . 'python3 explore/sweep.py designs/explore/archA.yaml --param buf_in.sigma_vos \
                 --values 0.25e-3 0.5e-3 1e-3 2e-3 --set coarse.sigma=0 --set fine.sigma=0 --mc 200 -j 8'
scripts/dk.sh . 'python3 explore/sweep.py designs/explore/archB.yaml --param split --values "[5, 7]" "[6, 6]" "[7, 5]" --mc 200 -j 8'
scripts/dk.sh . 'python3 explore/sweep.py designs/explore/archA.yaml --param buf_out.gbw --values 1e5 3e5 1e6 \
                 --tests settle_up,settle_down,glitch,noise --mc 0'
```

Run times (16-core laptop, `-j 8`): `compare.py --mc 50` about 7 min; `run_budget_sweeps.sh` (100 chips) about 2 h.
Numbers on the command line must be YAML numbers: `1.0e+9` or `1000000000`, not `1e9` (read as text).

`pdk_lib: /foss/designs/explore/nopdk.lib` in the YAMLs is the path inside the container. `bench/dacbench/deck.py`
uses `pdk_lib` as written, so outside the container give your own absolute path (`explore/test_beh.py` does this
for its temporary designs).

## The models (what each parameter is, and what it moves)

Every number below is checked by `explore/test_beh.py` against an independent numpy model of the same circuit, or
a hand value, through the bench (results of my run in brackets). LSB = 3.3 V / 4096 = 0.806 mV.

### A: coarse string -> leapfrog buffers -> fine string -> output buffer

`split: [nc, nf]`: 2^nc coarse units between `rtop` (avdd or vrefh, through `ref.r_on`) and avss. Segment
s = code >> nf. Buffer A sits on the even tap of the segment, B on the odd tap (leapfrog: a buffer never moves by
more than one tap). The fine string (2^nf units) hangs between the two buffer outputs; on odd segments the fine
index is reversed because A is then the upper end.

| parameter | models | moves | worked number |
|---|---|---|---|
| `coarse.sigma` | random unit mismatch | INL (random walk), DNL a little | measured unit sigma 0.977 % for 1 % asked |
| `coarse.grad` | linear gradient across the string | INL bow, 4096 g / 8 LSB | 0.5 %: -2.559 LSB [want 2.56] |
| `buf_in.vos_a`, `vos_b`, `sigma_vos` | inner buffer offsets | INL triangle of (vos_a - vos_b)/LSB; DNL (vos_a - vos_b)/(2^nf LSB) | +0.5 / -0.5 mV: INL -1.241 LSB, DNL 0.0198 LSB |
| `fine.sigma` | fine unit mismatch | DNL within a segment | small effect on INL (the fine string spans one coarse step) |
| `coarse.r_on`, `coarse.c_bus` | switch tree and bus | settling (RC with the string impedance) | |
| `fine.r_on`, `fine.c_bus` | fine mux and output node | settling, glitch | |
| `buf_in.vhr`, `vfr` | buffer output swing | clipping at the code ends (rdac3v_8bit's rail problem) | |

### B: same coarse stage -> R-2R between the buffers

`split: [nc, nf]` with nf R-2R bits (the proposal leaves 6+6, 5+7, 7+5 open). 2R legs are two units in series,
each leg with its own switch to A and to B (`fine.r_on`, random `fine.sigma_ron`); the termination leg goes to the
lower buffer, so roles swap on odd segments like `model/arch.py`.

| parameter | moves | worked number |
|---|---|---|
| `fine.r_on` (all legs equal) | DNL at the R-2R's own carries (the ladder is no longer binary) | 1 % of R: DNL -0.0985 LSB, INL +-0.0531 LSB, equal to `model/arch.py ladder_weights` to 2e-5 LSB |
| `fine.sigma`, `fine.sigma_ron` | random DNL at those carries | see `sweep.py --param fine.sigma` |
| coarse and buffer parameters | as in A | |

### C: current steering into a resistor

`split: [nu, nb]`: 2^nu - 1 unary cells of weight 2^nb, switched in order 1, 2, 3, ... (thermometer), plus nb binary
cells. Unit current Vref / (4096 r_load), so full scale is Vref and gain is a resistor ratio (the servo of
`docs/design_exploration.md` item 3, idealised).

| parameter | moves | worked number |
|---|---|---|
| `cells.sigma_unit` | random DNL at unary and binary transitions; INL random walk | 1.5 %: unary cell sigma measured 0.184 % [want 1.5 % / 8 = 0.1875 %] |
| `cells.grad` | INL bow | 1 %: INL -5.04 LSB |
| `cells.ratio_err`, `sigma_ratio` | gain error | +0.5 % -> +0.500 %FS |
| `cells.headroom` | cells lose current near avdd: compression at the top (item 2 of the C notes) | 0.5 V: gain -13.1 %, INL +526 LSB |
| `cells.r_out_unit` | code-dependent output current: INL bow | |
| `cells.c_out` with `r_load` | settling of the summing node | |

### Buffers (`buf_in` for A/B, `buf_out` for all)

A closed-loop model of a unity follower: DC gain a0/(1+a0), output clipped to [vss + vfr, vdd - vhr], one pole at
`gbw` (a follower of a one-pole amplifier), slew limit `sr`, closed-loop output resistance `rout`, input noise
4kT `rn`, supply current `iq`, high impedance when disabled. Offset `vos` (+ random `sigma_vos`) is a source at the
input.

| parameter | moves | worked number |
|---|---|---|
| `a0` | gain error -100/(1+a0) % | a0 = 1000: -0.0999 %FS |
| `gbw` | settling: tau = 1/(2 pi gbw), t = tau ln(step / 0.5 LSB) | 1 MHz: 1.426 us for 128 -> 3967 [want 1.424] |
| `sr` | slewing of large steps | |
| `rn` | output noise, with the string's own thermal noise | 10 k plus tap 32 of a 20 k x 64 string: 23.35 uV rms [want 23.35] |
| `iq` | supply current | 3 x 50 uA + strings: 152.618 uA |

The string noise alone is worth knowing: tap 32 of 64 x 20 kohm sees 320 kohm, which is 23 uV rms over
10 Hz..100 kHz with ideal buffers (spec: 20 typ / 50 max uV rms).

### Logic

`logic.delay` or `logic.delay_per_bit` (12 values, d0..d11): delay from a pin to the switches. Bit skew is what
makes a glitch here (switches are ideal): d11 100 ns late with a 1 MHz output buffer gave 952 LSB [want 955].

### Monte Carlo

Each `sigma` term is `agauss()` per element, multiplied by `mm_on`, which `nopdk.lib` sets to 1 only in the `*_mm`
sections the bench uses for `mc`. Checked: nominal runs ignore every sigma; the same seed gives the same chip;
another seed another chip; the drawn sigma matches the asked one (coarse units 0.977 % for 1 %, buffer offsets
0.987 mV for 1 mV, unary cells as above).

## What the models leave out (so they cannot show it)

- Switch charge injection, clock feedthrough and break-before-make: glitch here comes only from bit skew and the
  buffer's response. Switch resistance is noiseless unless set as `r_on` (then it is a normal, noisy resistor).
- Buffer: one pole only (no ringing or phase margin), no PSRR, no offset drift, no temperature or corner effect.
  `nopdk.lib` only switches mismatch on, so `pvt` runs of these designs all give the typical result.
- Current cells: no noise (B-sources are noiseless), no 1/f.
- Resistors: no voltage or temperature coefficient (add one later if the comparison needs it).

## ngspice lessons found while building this (ngspice 42 here; check on 47)

- A SPICE `sw` switch that is on at the operating point was linearised as off in `.ac` and `.noise` (the string
  floated in AC and its noise came out at 0.2 V rms). The netlists therefore use B-source conductances as switches.
- A high-gain loop inside a buffer model (a0 = 1e9 integrator plus an output clamp) made every DC point take about
  130 Newton iterations instead of 8; hence the closed-loop buffer model.
- `{nominal*(1+mm_on*agauss(0,s,1))}` on an element or a DC source is drawn once per element when the netlist is
  read, and `.option seed=N` changes the draw.
- With `roff = 1e12`, 32 off switches leaking into one bus moved a tap by 8 uV (0.01 LSB); 1e15 ohm is used.
