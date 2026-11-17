#!/bin/bash
# scan the leg-length trim: for each dL generate schematic+netlist, simulate the two largest carries, print DNL
# usage (inside container, from r2r12/):  ./scan_trim.sh 0.10 0.14 0.18 0.22
for dL in "$@"; do
  d=trim_$dL; mkdir -p $d/net $d/sim
  python3 gen_sch.py --leg_dL $dL --out $d >/dev/null
  (cd $d && PDK=sky130A xschem --no_x --rcfile $PDK_ROOT/sky130A/libs.tech/xschem/xschemrc --tcl "set top_is_subckt 1" -n -s -q -o net r2r12.sch >/dev/null 2>&1
   for b in 11 10 9; do python3 ../tb.py static --lo $((2**b-1)) --hi $((2**b)) --tag c$b >/dev/null; ngspice -b sim/c$b.spice >/dev/null 2>&1; done
   python3 - $dL <<'P'
import numpy as np,sys
out=[]
for b in (11,10,9):
    d=np.loadtxt('sim/c%d.txt'%b); dv=d[1,1]-d[0,1]; out.append((dv/(3.3/4096)-1))
print("dL=%s  DNL(carry bit11,10,9) = %s LSB"%(sys.argv[1], ["%.2f"%x for x in out]))
P
  ) &
done; wait
