# chiplooza_dac

12-bit DAC for Chipalooza Challenge #4 (Chip Foundry Sky130): proposal, architecture models, and a
schematic + simulation flow built on IIC-OSIC-TOOLS (xschem, ngspice, sky130A).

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
| `designs/` | one YAML per design under test (`golden/` = behavioural reference DACs that verify the bench, `r2r12/`) |
| `CLAUDE.md` | handoff notes from the earlier session: challenge facts, decisions, open questions |
| `model/` | numpy Monte Carlo: `dacmc/grad/seg/hybrid_mc.py` (earlier), `arch.py` (R-2R vs fine string, one model), `area.py` |
| `buffers/` | ngspice Monte Carlo of the reusable buffers (`follower_amp`, `lpopamp`) |
| `r2r12/` | plain 12-bit R-2R DAC (exploration only): schematic generator; its tb.py/analyze.py are superseded by `bench/` |
| `scripts/` | `setup.sh` (start here), `env.sh` (pinned image), `new_design.sh` (start a design), `gui.sh` (xschem window), `bench.sh` (run the bench), `dk.sh` (any command in the image), `fetch_refs.sh` |
| `docs/findings.md` | results so far |

## Quick start
```bash
scripts/new_design.sh myarch --core                       # new design: folder, schematic with pins, bench YAML
scripts/gui.sh designs/myarch/myarch.sch                  # draw it in xschem
scripts/bench.sh typical designs/golden/faulty.yaml        # every test on a reference DAC, then results/report.md
scripts/bench.sh netlist designs/r2r12/r2r12.yaml         # schematic -> netlist
scripts/bench.sh static  designs/r2r12/r2r12.yaml --profile static_core
```
```bash
scripts/fetch_refs.sh                                   # reference IP (only needed for buffers/ and area numbers)
scripts/dk.sh r2r12 'python3 gen_sch.py --out .'        # writes r2r12.sch / r2r12.sym
```
See `r2r12/README.md` for netlisting and simulation.
