# How to run the tools

All tools (xschem, ngspice, magic, klayout, Xyce, CACE) and the sky130A PDK come from the Docker image pinned in
`scripts/env.sh`. The repo appears inside the container as `/foss/designs`. First time: `scripts/setup.sh`.
Every container is memory-capped (`IIC_MEM`, default half the RAM) so a runaway simulation cannot crash WSL.

## One command per container (scripts)
```bash
scripts/bench.sh <command> designs/<name>/<name>.yaml     # the DAC test bench (bench/README.md)
scripts/dk.sh <folder> '<command>'                        # any command, e.g. scripts/dk.sh . 'ngspice -b x.spice'
scripts/gui.sh designs/<name>/<name>.sch                  # xschem window (WSLg)
scripts/new_design.sh <name> [--core]                     # new design folder: schematic with pins + bench YAML
```

## Interactive shell (open tools yourself)
```bash
source scripts/env.sh
docker run -it --rm --user "$(id -u):$(id -g)" --memory "$IIC_MEM" --memory-swap "$IIC_MEM" \
  -e DISPLAY=:0 -e LIBGL_ALWAYS_SOFTWARE=1 -v /tmp/.X11-unix:/tmp/.X11-unix \
  -v ~/github/chiplooza:/foss/designs "$IIC_IMAGE" --skip bash
export PDK=sky130A                                        # the image defaults to the IHP PDK
xschem --rcfile $PDK_ROOT/sky130A/libs.tech/xschem/xschemrc file.sch &
magic -rcfile $PDK_ROOT/sky130A/libs.tech/magic/sky130A.magicrc &
```
This mounts the parent folder, so other repos next to this one (e.g. `sky130_ef_ip__rdac3v_8bit`) are visible too.
A block with its own `xschemrc` is opened from its `xschem/` folder with `--rcfile ./xschemrc`.

xschem keys: `Insert` place, `w` wire, `q` properties, `m` move, `c` copy, `e` / `Ctrl+e` descend / ascend,
`f` zoom full, `Ctrl+S` save. Nets are named by labels (`lab_pin`) and pins.

## Other studies
```bash
cd model && python3 hybrid_mc.py                          # numpy architecture models (host, no Docker)
scripts/dk.sh buffers/follower_mc 'ngspice -b tb_fol_dc.spice'      # follower_amp offset (needs scripts/fetch_refs.sh)
scripts/dk.sh . 'python3 explore/compare.py --mc 50 -j 8'           # behavioural A/B/C (explore/README.md)
```
Monte Carlo by hand: `.lib ... tt_mm` (or `.param mc_mm_switch=1` after the `.lib` line) and `.option seed=N` per run.
Proposal (not built here): `cd proposal && pdflatex rdac12_proposal.tex` twice, or Overleaf.

## Troubleshooting
| symptom | cause and fix |
|---|---|
| usage text instead of the command | `--skip` missing: use `scripts/dk.sh` |
| `Error opening osdi lib ... psp103.osdi` | harmless with `PDK=sky130A` (IHP models not found); sky130 results are unaffected |
| netlist has `IS MISSING` | symbol not found: use the PDK or block `xschemrc`; for a block with submodules, `git submodule update --init` |
| exit 137 / `container killed` | hit the memory cap: smaller run, lower `-j`/`--chunks`, or raise `IIC_MEM` |
| Monte Carlo runs identical | `mc_mm_switch=1` placed before `.lib`, or no `.option seed` |
| DC sweep very slow | PDK `option klu` in a `.spiceinit`: the bench drops it; do the same in hand-written decks |
