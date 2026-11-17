#!/bin/bash
# Monte Carlo (transistor + resistor mismatch), N seeds in parallel; inside the container from r2r12/
N=${1:-8}
for s in $(seq 1 $N); do python3 tb.py static --mc $s --tag static_mc$s >/dev/null; ngspice -b sim/static_mc$s.spice > sim/static_mc$s.log 2>&1 & done; wait
python3 analyze.py mc sim/static_mc*.txt
