#!/bin/bash
cd /foss/designs/buffers/lpopamp_mc
cat > tb_lp_$1.spice <<EOT
.lib /foss/pdks/sky130A/libs.tech/combined/sky130.lib.spice tt
.param mc_mm_switch=1
.param mc_pr_switch=0
.option seed=$1
.include /foss/designs/ref/sky130_rodovalho_ip__lpopamp/ngspice/netlists/lpopamp.cc.spice
.option rshunt=1e12
Vavdd avdd 0 3.3
Vavss avss 0 0
Ven en 0 3.3
Venb enb 0 0
Ib avdd ib 10u
Vsub vsub 0 0
Vin ip 0 1.65
Xamp o o ib vsub avss avdd enb en ip lpopamp
Rl o 0 1e9
.dc Vin 0.3 3.0 1.35
.control
 run
 let off = v(o) - v(ip)
 wrdata /foss/designs/buffers/lpopamp_mc/lp_$1.txt off
.endc
.end
EOT
ngspice -b tb_lp_$1.spice > lplog_$1.txt 2>&1
