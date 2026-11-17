#!/bin/bash
cd /foss/designs/buffers/follower_mc
python3 - "$1" <<'P'
import sys
s=sys.argv[1]
t=open('tb_fol_dc.spice').read()
t=t.replace(".param mc_mm_switch=0\n","").replace(".param mc_pr_switch=0\n","")
t=t.replace(".include", f".param mc_mm_switch=1\n.option seed={s}\n.include",1)
t=t.replace("nom_off.txt",f"mc_{s}.txt").replace(".dc Vin 0.02 3.28 0.02",".dc Vin 0.1 2.7 0.4")
open(f'tb_{s}.spice','w').write(t)
P
ngspice -b tb_$1.spice > log_$1.txt 2>&1
