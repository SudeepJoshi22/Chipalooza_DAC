#!/bin/bash
# Error-budget sweeps for the architecture decision (A, B, C): one error at a time, the other random errors at 0,
# so each table shows how much of that one error the spec tolerates. Ranges are neutral (spanning "easy" to "hard"),
# not proposals. Run inside the container (memory-capped):
#   scripts/dk.sh . 'bash explore/run_budget_sweeps.sh [MC] [J]'      default MC=100 chips, J=8 parallel runs
# Tables: designs/explore/sweeps/<design>__<param>.md / .csv ; summary: python3 explore/summarize_sweeps.py
MC=${1:-100}; J=${2:-8}
cd "$(dirname "$0")/.." || exit 1
S="python3 explore/sweep.py"
A=designs/explore/archA.yaml; B=designs/explore/archB.yaml; C=designs/explore/archC.yaml
run() { echo; echo "######## $*"; date; "$@" || echo "SWEEP FAILED: $*"; }

# ---- A (and the coarse/buffer front end it shares with B) ----
run $S $A --param buf_in.sigma_vos --values 0.25e-3 0.5e-3 1e-3 2e-3 --set coarse.sigma=0 --set fine.sigma=0 --mc $MC -j $J
run $S $A --param coarse.sigma --values 0.001 0.002 0.003 0.005 0.01 --set buf_in.sigma_vos=0 --set fine.sigma=0 --mc $MC -j $J
run $S $A --param fine.sigma --values 0.003 0.01 0.03 --set buf_in.sigma_vos=0 --set coarse.sigma=0 --mc $MC -j $J
run $S $A --param coarse.grad --values 0.001 0.0025 0.005 0.01 --set buf_in.sigma_vos=0 --set coarse.sigma=0 --set fine.sigma=0 --mc 0 -j $J
run $S $A --param split --values "[5, 7]" "[6, 6]" "[7, 5]" --mc $MC -j $J
# ---- B (R-2R fine stage) ----
run $S $B --param fine.r_on --values 0 100 200 500 1000 --set fine.sigma_ron=0 --set fine.sigma=0 --set coarse.sigma=0 --set buf_in.sigma_vos=0 --mc 0 -j $J
run $S $B --param fine.sigma --values 0.001 0.003 0.01 0.03 --set coarse.sigma=0 --set buf_in.sigma_vos=0 --set fine.sigma_ron=0 --set fine.r_on=0 --mc $MC -j $J
run $S $B --param split --values "[5, 7]" "[6, 6]" "[7, 5]" --mc $MC -j $J
# ---- C (current steering) ----
run $S $C --param cells.sigma_unit --values 0.005 0.01 0.015 0.03 0.05 --mc $MC -j $J
run $S $C --param cells.headroom --values 0.05 0.1 0.2 0.3 --set cells.sigma_unit=0 --mc 0 -j $J
run $S $C --param cells.r_out_unit --values 1.0e+9 1.0e+10 3.0e+10 1.0e+11 1.0e+12 --set cells.sigma_unit=0 --mc 0 -j $J
run $S $C --param cells.grad --values 0.0025 0.005 0.01 0.02 --set cells.sigma_unit=0 --mc 0 -j $J
run $S $C --param split --values "[4, 8]" "[5, 7]" "[6, 6]" "[7, 5]" --mc $MC -j $J
# ---- dynamic: output buffer bandwidth (same buffer model in every candidate) ----
run $S $A --param buf_out.gbw --values 1.0e+5 3.0e+5 1.0e+6 3.0e+6 --tests settle_up,settle_down,glitch --mc 0 -j $J
echo; echo "ALL SWEEPS DONE"; date
