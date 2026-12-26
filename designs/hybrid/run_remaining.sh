#!/bin/bash
# Simulations of the paper design still to run (stopped 2026-12-26 for a restart).
# Run from anywhere:  bash designs/hybrid/run_remaining.sh
# At most 4 simulators at once, about 0.9 GB each. A finished run is skipped, so it is safe to start again.
cd "$(dirname "$0")/../.." || exit 1
export IIC_MEM=1400m
H=designs/hybrid/hybrid12_ref.yaml; R=designs/hybrid/results_ref; L=$R/logs; mkdir -p $L
todo(){ [ ! -f "$R/$1/metrics.json" ]; }
mc_tt(){ [ -f $R/mismatch/tt.done ] || { mkdir -p $R/mismatch; scripts/dk.sh . "python3 designs/hybrid/tools/opmc.py $H -n 40 -j 1 --corner tt --temp 27 --avdd 3.3 --csv $R/mismatch/opmc_tt.csv" && touch $R/mismatch/tt.done; }; }
S="scripts/bench.sh static $H --profile static_buf"
(todo static_buf/tt_27C_3.3V && $S) > $L/static_tt.log 2>&1 &
(todo static_buf/ss_110C_3V && $S --corner ss --temp 110 --avdd 3.0
 todo static_buf/ff_110C_3.6V && $S --corner ff --temp 110 --avdd 3.6) > $L/static_hot.log 2>&1 &
(todo static_buf/ss_-40C_3V_mc001 && $S --corner ss --temp -40 --avdd 3.0 --mc 1) > $L/static_mc1.log 2>&1 &
(mc_tt; todo glitch/tt_27C_3.3V && scripts/bench.sh glitch $H) > $L/mc_glitch.log 2>&1 &
wait
grep -h "^static\|^glitch\|^dnl\|^inl\|^offset\|^gain\|^monotonic\|rror" $L/*.log
