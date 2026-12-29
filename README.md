# chiplooza_dac

12-bit DAC for Chipalooza Challenge #4 (Chip Foundry Sky130): proposal, architecture models, and a
schematic + simulation flow built on IIC-OSIC-TOOLS (xschem, ngspice, sky130A).

## The main design
![Block diagram of the DAC](designs/hybrid/img/arch_overview.svg)

A current-steering DAC: 63 equal current cells make the upper 6 bits, 2 smaller cells the next 2, and an R-2R ladder the last 4. A servo
ties the cell current to the reference and an amplifier doubles the voltage.
- **Results, what is new, how to run it: [designs/hybrid_v2/README.md](designs/hybrid_v2/README.md)**
- How it works, with a worked example: [designs/hybrid/README.md](designs/hybrid/README.md) (version 1, same principle)
- What to simulate and try next: [designs/hybrid_v2/log/NEXT.md](designs/hybrid_v2/log/NEXT.md)

Status: schematic complete; a wide set of corner simulations is in progress; layout not started. Why this design was chosen:
[docs/design_selection.md](docs/design_selection.md).
```bash
scripts/gui.sh designs/hybrid_v2/hybrid12.sch             # open it in xschem
```

## Start here
```bash
git clone <this repo> && cd chiplooza_dac
scripts/setup.sh          # checks Docker, installs the pinned tool image, runs the bench self-tests (about 2-3 min)
```
Only Docker is needed on the host (Linux, or Windows with WSL2; WSLg for the xschem window). All tools and the sky130
PDK come from one Docker image pinned by digest in `scripts/env.sh`, so everyone gets the same versions.

| dir | what |
|---|---|
| `proposal/` | `rdac12_proposal.tex`: the ACCEPTED proposal v3 = the spec |
| `bench/` | test bench for any DAC schematic: static/settling/glitch/wake/noise/idd, PVT, Monte Carlo, spec report (`bench/README.md`) |
| `designs/` | designs under test: `golden/` (reference DACs that verify the bench), `r2r12/`, `rdac3v_8bit/` (imported 8-bit block), `series_r/` (12-bit string, not simulated yet), **`hybrid_v2/` (the main design)**, `hybrid/` (its version 1), `hybrid66/` (string + R-2R, comparison design), `explore/` (behavioural A/B/C) |
| `explore/` | behavioural models of A/B/C, comparison and error-budget sweeps; results in `explore/budget_results.md` |
| `CLAUDE.md` | handoff notes from the earlier session: challenge facts, decisions, open questions |
| `model/` | numpy Monte Carlo: `dacmc/grad/seg/hybrid_mc.py` (earlier), `arch.py` (R-2R vs fine string, one model), `area.py` |
| `buffers/` | ngspice Monte Carlo of the reusable buffers (`follower_amp`, `lpopamp`); `own/` = own buffer candidates for `hybrid66` |
| `hybrid/` | yield models of the string + R-2R design `designs/hybrid66` (not the main design) |
| `r2r12/` | plain 12-bit R-2R DAC (exploration only): schematic generator; its tb.py/analyze.py are superseded by `bench/` |
| `scripts/` | `setup.sh` (start here), `env.sh` (pinned image), `new_design.sh` (start a design), `gui.sh` (xschem window), `bench.sh` (run the bench), `dk.sh` (any command in the image), `fetch_refs.sh` |
| `docs/` | `how_to_run.md` (tools, interactive shell), `findings.md` (earlier results), `dac_explorer.html`, `design_selection.md` (which architecture and why) |

## Quick start
```bash
scripts/bench.sh typical designs/golden/faulty.yaml        # every test on a reference DAC -> results_faulty/report.md
scripts/new_design.sh myarch --core                       # new design: folder, schematic with pins, bench YAML
scripts/gui.sh designs/myarch/myarch.sch                  # draw it in xschem
scripts/bench.sh netlist designs/myarch/myarch.yaml && scripts/bench.sh typical designs/myarch/myarch.yaml
scripts/dk.sh . 'python3 explore/compare.py --mc 50 -j 8' # behavioural A/B/C side by side
```
