#!/bin/bash
# Checks of the drawn schematic hybrid12.sch. Run from anywhere: bash designs/hybrid/run_final.sh
# At most 5 simulators at once, about 0.9 GB each; roughly one hour. Logs in results/logs.
cd "$(dirname "$0")/../.." || exit 1
export IIC_MEM=1400m
H=designs/hybrid/hybrid12.yaml; R=designs/hybrid/results; L=$R/logs; mkdir -p $L $R/mismatch
b(){ t=$1; shift; scripts/bench.sh $t $H "$@"; }
mc(){ scripts/dk.sh . "python3 designs/hybrid/tools/opmc.py $H -n 40 -j 1 --corner $1 --temp $2 --avdd $3 --csv $R/mismatch/opmc_$1.csv"; }
(b noise; b idd; b settle --dir up; b wake) > $L/a.log 2>&1 &
(b settle --dir down; b glitch) > $L/b.log 2>&1 &
mc tt 27 3.3 > $L/mc_tt.log 2>&1 &
mc ss -40 3.0 > $L/mc_ss.log 2>&1 &
wait
# all 4096 codes, in 4 pieces at a time
IIC_MEM=5g b static --profile static_buf --chunks 4 -j 4 > $L/static_tt.log 2>&1
grep -h "^static\|^glitch\|^noise\|^idd\|^settle\|^wake\|^dnl\|^inl\|^offset\|^gain\|^monotonic\|rror" $L/*.log
