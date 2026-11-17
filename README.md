# chiplooza_dac

12-bit DAC for Chipalooza Challenge #4 (Chip Foundry Sky130): proposal, architecture models, and a
schematic + simulation flow built on IIC-OSIC-TOOLS (xschem, ngspice, sky130A).

| dir | what |
|---|---|
| `proposal/` | LaTeX proposal (`rdac12_proposal.tex`; **still describes the rejected 4096-R string**, rewrite pending) |
| `CLAUDE.md` | handoff notes from the earlier session: challenge facts, decisions, open questions |
| `model/` | numpy Monte Carlo: `dacmc/grad/seg/hybrid_mc.py` (earlier), `arch.py` (R-2R vs fine string, one model), `area.py` |
| `buffers/` | ngspice Monte Carlo of the reusable buffers (`follower_amp`, `lpopamp`) |
| `r2r12/` | plain 12-bit R-2R DAC: schematic generator, testbench generator, analysis |
| `scripts/` | `dk.sh` (run in the Docker image), `fetch_refs.sh` (clone reference IP into `ref/`) |
| `docs/findings.md` | results so far |

## Quick start
```bash
scripts/fetch_refs.sh                                   # reference IP (only needed for buffers/ and area numbers)
scripts/dk.sh r2r12 'python3 gen_sch.py --out .'        # writes r2r12.sch / r2r12.sym
```
See `r2r12/README.md` for netlisting and simulation.
