#!/bin/bash
# Full flow, run INSIDE the container from r2r12/ :   scripts/dk.sh r2r12 './run_all.sh [leg_dL]'
#  1 schematic -> 2 xschem netlist -> 3 testbenches -> 4 ngspice -> 5 analysis
set -x
DL=${1:-0.24}
python3 gen_sch.py --leg_dL $DL --out .
PDK=sky130A xschem --no_x --rcfile $PDK_ROOT/sky130A/libs.tech/xschem/xschemrc --tcl "set top_is_subckt 1" -n -s -q -o net r2r12.sch
mkdir -p sim
python3 tb.py static --tag static; python3 tb.py tran --tag tran_major; python3 tb.py tran --from 0 --to 4095 --tag tran_full
python3 tb.py ac --tag ac
for t in static tran_major tran_full ac; do ngspice -b sim/$t.spice > sim/$t.log 2>&1 & done; wait
python3 analyze.py static sim/static
python3 analyze.py tran sim/tran_major --from 2047 --to 2048
python3 analyze.py tran sim/tran_full --from 0 --to 4095
python3 analyze.py ac sim/ac
