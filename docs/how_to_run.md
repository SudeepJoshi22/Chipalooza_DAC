# How to run everything yourself (WSL + Docker + IIC-OSIC-TOOLS)

> **2026-12-02:** DAC measurements now go through the generic bench: `scripts/bench.sh <command> <design.yaml>`,
> documented in `bench/README.md`. Sections 3 to 5 below (the `r2r12/tb.py` and `analyze.py` flow) are the older
> exploration flow and are kept for reference only. Its known flaws are listed in bench/README.md.

Repo: `/home/sudeep/github/chiplooza/chiplooza_dac`. Tools come from the Docker image `hpretl/iic-osic-tools:latest`
(already pulled; install scripts are in `~/iic-osic-tools`). The repo root appears inside the container as `/foss/designs`.

## 0. One-time check
```bash
cd ~/github/chiplooza/chiplooza_dac
docker images | grep iic-osic-tools            # image present?
scripts/fetch_refs.sh                          # clones the reference IP into ref/ (8-bit DAC, lpopamp, samplehold)
scripts/dk.sh . 'which xschem ngspice magic klayout netgen yosys'   # tools found?
```

## 1. Two ways to run things
**A. One command inside the container (what all my scripts use)**
```bash
scripts/dk.sh <folder-in-repo> '<command>'
scripts/dk.sh r2r12 'ngspice -b sim/static.spice'
```
Always use `--skip`-style batch mode (the wrapper does). Do not set `PDK=sky130A` globally: it makes ngspice try to
load IHP libraries. Set it only for xschem, as below.

**B. Interactive shell or GUI**
```bash
cd ~/iic-osic-tools
export DESIGNS=$HOME/github/chiplooza/chiplooza_dac    # the scripts mount $DESIGNS at /foss/designs (default: ~/eda/designs)
./start_shell.sh          # terminal inside the container (no GUI)
./start_x.sh              # GUI over X11 (WSLg should work; not tested here)  |  ./start_vnc.sh  -> browser desktop
```
Inside, the repo is at `/foss/designs`; the PDK is at `$PDK_ROOT/sky130A`. (`scripts/dk.sh` does its own mount, so it does not need `DESIGNS`.)

## 2. Open and edit a schematic (xschem GUI)
Fastest way (no image pull, goes straight through WSLg; first window can take 30 to 40 s):
```bash
cd ~/github/chiplooza/chiplooza_dac
scripts/gui.sh                      # opens r2r12/r2r12.sch
scripts/gui.sh buffers/follower_mc ../../ref/sky130_ef_ip__samplehold/xschem/follower_amp.sch   # any other schematic
```
`start_x.sh` runs a silent `docker pull` first, which can take very long; if it hangs, Ctrl+C it and use `scripts/gui.sh`.
The older route, if you want a full container with a terminal:
```bash
export DESIGNS=$HOME/github/chiplooza/chiplooza_dac
cd ~/iic-osic-tools && ./start_x.sh           # a terminal opens inside the container; there:
cd /foss/designs/r2r12
PDK=sky130A xschem r2r12.sch
```
Keys: `Insert` place part, `w` wire, `q` edit properties, `m` move, `c` copy, `Del` delete, `f` zoom full,
`N` write netlist, `Ctrl+S` save. Net names come from label pins (`lab_pin`), not wires. Parts: `sky130_fd_pr/res_xhigh_po`,
`nfet_g5v0d10v5`, `pfet_g5v0d10v5`, `devices/vsource`, `devices/ipin`, `devices/opin`.
Reference schematics to study: `ref/sky130_ef_ip__rdac3v_8bit/xschem/*.sch`, `ref/sky130_ef_ip__samplehold/xschem/follower_amp.sch`.

## 3. Regenerate the R-2R schematic from Python, then netlist it
```bash
cd ~/github/chiplooza/chiplooza_dac
scripts/dk.sh r2r12 'python3 gen_sch.py --bits 12 --W 1.0 --L 9.5 --leg_dL 0.24 --out .'     # writes r2r12.sch + .sym
scripts/dk.sh r2r12 'PDK=sky130A xschem --no_x --rcfile $PDK_ROOT/sky130A/libs.tech/xschem/xschemrc --tcl "set top_is_subckt 1" -n -s -q -o net r2r12.sch'
# writes net/r2r12.spice  (xschem exits with code 10 here: normal)
```
Knobs: `--W/--L` unit resistor, `--wn/--wp` switch widths, `--leg_dL` leg trim (um) that absorbs switch on-resistance.

## 4. Simulate
```bash
scripts/dk.sh r2r12 'python3 tb.py static --tag static && ngspice -b sim/static.spice'          # all 4096 codes, about 6 min
scripts/dk.sh r2r12 'python3 tb.py static --step 64 --tag quick && ngspice -b sim/quick.spice'  # fast sanity check, 10 s
scripts/dk.sh r2r12 'python3 tb.py tran --from 2047 --to 2048 --tag tran_major && ngspice -b sim/tran_major.spice'
scripts/dk.sh r2r12 'python3 tb.py ac --tag ac && ngspice -b sim/ac.spice'                      # Zout, bandwidth, PSRR, noise
scripts/dk.sh r2r12 'python3 tb.py static --temp 110 --tag static_T110 && ngspice -b sim/static_T110.spice'
scripts/dk.sh r2r12 'python3 tb.py static --corner ss --tag static_ss && ngspice -b sim/static_ss.spice'
```
Everything in one go (generate, netlist, 4 sims, analysis, about 7 min): `scripts/dk.sh r2r12 './run_all.sh 0.24'`
Monte Carlo (mismatch on, N seeds in parallel; heavy on CPU and RAM, start with 4): `scripts/dk.sh r2r12 './mc.sh 4'`
Scan the leg trim: `scripts/dk.sh r2r12 './scan_trim.sh 0.20 0.24 0.28'`
Useful `tb.py` options: `--mc SEED` (mismatch), `--temp`, `--corner tt|ff|ss|sf|fs`, `--vref`, `--vdd`, `--step`,
`--lo/--hi` (code range), `--cload`, `--rload`, `--skew`, `--tag`.

## 4b. Waveforms (optional `--raw`)
Add `--raw` to any `tb.py` command and the testbench also writes ngspice raw files with every node voltage and current:
```bash
python3 tb.py static --raw --tag static        # writes sim/static.raw  (about 12 MB for 4096 codes)
python3 tb.py tran --raw --tag tran_major      # writes sim/tran_major.raw (about 45 MB, long run)
python3 tb.py ac --raw --tag ac                # writes sim/ac_zout.raw, ac_vref.raw, ac_vdd.raw, ac_noise.raw
ngspice -b sim/static.spice
gaw sim/static.raw                              # waveform viewer (in the VNC desktop)
```
In `gaw` the sweep axis of the static test is called `v-sweep` (that is the code). Without `--raw` nothing changes.
Interactive alternative without raw files: `ngspice sim/quick.spice`, then `plot v(out) vs v(code)` at the prompt.

## 5. Analyse
```bash
scripts/dk.sh r2r12 'python3 analyze.py static sim/static'                       # sim/static_metrics.json + sim/static.png
scripts/dk.sh r2r12 'python3 analyze.py tran sim/tran_major --from 2047 --to 2048'
scripts/dk.sh r2r12 'python3 analyze.py ac sim/ac'
scripts/dk.sh r2r12 'python3 analyze.py mc sim/static_mc*.txt'                   # mean/std/worst, % monotonic
```
Open the plots from Windows: `explorer.exe r2r12/sim` (or `\\wsl$\...`). Reported: offset, gain error, INL (endpoint and
best fit), DNL, monotonicity, missing codes, DNL at each major carry, power vs code, settling, glitch, Zout, bandwidth,
vdd to out, noise. Definitions are in the header of `r2r12/analyze.py`.

## 6. Python architecture models (no Docker needed; numpy only on the host)
```bash
cd ~/github/chiplooza/chiplooza_dac/model
python3 sweep1.py                    # R-2R vs fine string, fine section only
python3 hybrid_mc.py                 # earlier 6+6 hybrid study (400 chips per row)
python3 area.py                      # coarse-string area vs matching
PYTHONPATH=. python3 -c "from arch import *; print(run('string', sig_c=0.003, sig_f=0.01, sig_os=0.001))"
```
Do not use `python3 -I` on these: it blocks importing `arch.py` from the same folder.

## 7. Reference IP and buffer studies
```bash
scripts/dk.sh buffers/follower_mc 'ngspice -b tb_fol_dc.spice'      # follower_amp nominal offset sweep
scripts/dk.sh buffers/follower_mc 'for s in $(seq 1 8); do ./run_fol.sh $s & done; wait'   # mismatch Monte Carlo (writes mc_*.txt)
scripts/dk.sh buffers/lpopamp_mc 'ngspice -b tb_nom.spice'          # lpopamp operating point (about 3.5 min)
```
Rule for any Monte Carlo: put `.param mc_mm_switch=1` AFTER the `.lib` line, and give each run its own `.option seed=N`.
Resistors have per-instance mismatch in the PDK (`res_xhigh_po`: 3.47 %.um / sqrt(W L)).

## 8. Layout area, picture of a schematic, LaTeX
```bash
scripts/dk.sh . 'klayout -b -r scripts/bbox2.py'        # area of follower_amp from GDS (edit the path inside for other cells)
# schematic picture (virtual display, needs about 45 s):
scripts/dk.sh r2r12 'timeout 100 xvfb-run -a xschem --rcfile $PDK_ROOT/sky130A/libs.tech/xschem/xschemrc --tcl "after 3000 {xschem zoom_full; xschem print png r2r12.png 2400 1000; exit}" r2r12.sch'
# proposal: no LaTeX installed here. Install once, then build twice:
sudo apt install texlive-latex-extra texlive-fonts-recommended lmodern
cd proposal && pdflatex rdac12_proposal.tex && pdflatex rdac12_proposal.tex
```

## 9. Git
```bash
cd ~/github/chiplooza/chiplooza_dac
git status; git log --oneline; git add -A && git commit -m "message"
```
Ignored on purpose: `ref/` (clones), `sim/` and `net/` (generated), `*.log`, `core.*`. No remote is configured yet:
`git remote add origin <url>` then `git push -u origin master`.

## 10. Troubleshooting
| symptom | cause and fix |
|---|---|
| UI help text instead of a command running | forgot `--skip` (use `scripts/dk.sh`) |
| `Error opening osdi lib ... psp103.osdi` | `PDK=sky130A` exported globally: unset it, set only for xschem |
| netlist full of `IS MISSING` | xschem did not load the sky130 symbols: pass `--rcfile .../xschemrc` and `PDK=sky130A` |
| instances commented out (`**.subckt`) | add `--tcl "set top_is_subckt 1"` |
| output pin 0 V but internal node correct | two labels on one wire; name the end node once |
| Monte Carlo gives identical runs | `mc_mm_switch=1` placed before `.lib`; move it after |
| `pkill -f` kills your own shell | do not use `pkill -f` with a pattern that appears in your command |
| xschem GUI or PNG render hangs | use `timeout`, run through `xvfb-run -a`; headless `--svg` draws nothing |
