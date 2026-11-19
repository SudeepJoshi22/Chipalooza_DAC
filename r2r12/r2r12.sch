v {xschem version=3.4.8 file_version=1.2}
G {}
K {type=subcircuit
format="@name @pinlist @symname"
template="name=x1"}
V {}
S {}
E {}
C {sky130_fd_pr/res_xhigh_po.sym} 250 0 1 0 {name=R1 W=1 L=9.5 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 250 -20 0 0 {name=l1 lab=vss}
N 0 0 220 0 {lab=n0}
N 280 0 500 0 {lab=n1}
N 0 0 0 60 {lab=n0}
C {sky130_fd_pr/res_xhigh_po.sym} 0 90 0 0 {name=R2 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} -20 90 0 0 {name=l6 lab=vss}
C {sky130_fd_pr/res_xhigh_po.sym} 0 150 0 0 {name=R3 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} -20 150 0 0 {name=l8 lab=vss}
N 0 120 0 120 {lab=lm0}
C {devices/lab_pin.sym} 0 120 0 0 {name=l10 lab=lm0}
C {devices/lab_pin.sym} 0 0 1 0 {name=l11 lab=n0}
N 0 180 0 210 {lab=l0}
C {devices/lab_pin.sym} 0 210 1 0 {name=l13 lab=l0}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} -180 300 0 0 {name=M1 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} -160 300 0 0 {name=l15 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} -100 300 2 0 {name=M2 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} -120 300 0 0 {name=l17 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 20 300 0 0 {name=M3 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 40 300 0 0 {name=l19 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 100 300 2 0 {name=M4 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 80 300 0 0 {name=l21 lab=vdd}
N -160 270 80 270 {}
N 0 180 0 270 {}
C {devices/lab_pin.sym} 0 270 1 0 {name=l24 lab=l0}
N -160 330 -120 330 {}
C {devices/lab_pin.sym} -140 330 1 0 {name=l26 lab=vref}
N 40 330 80 330 {}
C {devices/lab_pin.sym} 60 330 1 0 {name=l28 lab=vss}
N -200 300 -200 410 {}
N -200 410 120 410 {}
N 120 410 120 300 {}
N -80 300 0 300 {}
C {devices/lab_pin.sym} -60 300 1 0 {name=l33 lab=bb0}
C {devices/ipin.sym} -260 410 0 0 {name=p0 lab=b0}
N -260 410 -200 410 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} -60 470 0 0 {name=M5 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} -40 470 0 0 {name=l37 lab=vdd}
C {devices/lab_pin.sym} -40 440 0 0 {name=l38 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} -60 590 0 0 {name=M6 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} -40 590 0 0 {name=l40 lab=vss}
C {devices/lab_pin.sym} -40 620 0 0 {name=l41 lab=vss}
N -80 410 -80 470 {}
N -80 470 -80 590 {}
N -40 500 -40 560 {}
N -40 530 0 530 {}
N 0 530 0 300 {}
C {devices/lab_pin.sym} 0 530 1 0 {name=l47 lab=bb0}
C {sky130_fd_pr/res_xhigh_po.sym} 750 0 1 0 {name=R4 W=1 L=9.5 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 750 -20 0 0 {name=l49 lab=vss}
N 500 0 720 0 {lab=n1}
N 780 0 1000 0 {lab=n2}
N 500 0 500 60 {lab=n1}
C {sky130_fd_pr/res_xhigh_po.sym} 500 90 0 0 {name=R5 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 480 90 0 0 {name=l54 lab=vss}
C {sky130_fd_pr/res_xhigh_po.sym} 500 150 0 0 {name=R6 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 480 150 0 0 {name=l56 lab=vss}
N 500 120 500 120 {lab=lm1}
C {devices/lab_pin.sym} 500 120 0 0 {name=l58 lab=lm1}
C {devices/lab_pin.sym} 500 0 1 0 {name=l59 lab=n1}
N 500 180 500 210 {lab=l1}
C {devices/lab_pin.sym} 500 210 1 0 {name=l61 lab=l1}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 320 300 0 0 {name=M7 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 340 300 0 0 {name=l63 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 400 300 2 0 {name=M8 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 380 300 0 0 {name=l65 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 520 300 0 0 {name=M9 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 540 300 0 0 {name=l67 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 600 300 2 0 {name=M10 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 580 300 0 0 {name=l69 lab=vdd}
N 340 270 580 270 {}
N 500 180 500 270 {}
C {devices/lab_pin.sym} 500 270 1 0 {name=l72 lab=l1}
N 340 330 380 330 {}
C {devices/lab_pin.sym} 360 330 1 0 {name=l74 lab=vref}
N 540 330 580 330 {}
C {devices/lab_pin.sym} 560 330 1 0 {name=l76 lab=vss}
N 300 300 300 410 {}
N 300 410 620 410 {}
N 620 410 620 300 {}
N 420 300 500 300 {}
C {devices/lab_pin.sym} 440 300 1 0 {name=l81 lab=bb1}
C {devices/ipin.sym} 240 410 0 0 {name=p1 lab=b1}
N 240 410 300 410 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 440 470 0 0 {name=M11 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 460 470 0 0 {name=l85 lab=vdd}
C {devices/lab_pin.sym} 460 440 0 0 {name=l86 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 440 590 0 0 {name=M12 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 460 590 0 0 {name=l88 lab=vss}
C {devices/lab_pin.sym} 460 620 0 0 {name=l89 lab=vss}
N 420 410 420 470 {}
N 420 470 420 590 {}
N 460 500 460 560 {}
N 460 530 500 530 {}
N 500 530 500 300 {}
C {devices/lab_pin.sym} 500 530 1 0 {name=l95 lab=bb1}
C {sky130_fd_pr/res_xhigh_po.sym} 1250 0 1 0 {name=R7 W=1 L=9.5 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1250 -20 0 0 {name=l97 lab=vss}
N 1000 0 1220 0 {lab=n2}
N 1280 0 1500 0 {lab=n3}
N 1000 0 1000 60 {lab=n2}
C {sky130_fd_pr/res_xhigh_po.sym} 1000 90 0 0 {name=R8 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 980 90 0 0 {name=l102 lab=vss}
C {sky130_fd_pr/res_xhigh_po.sym} 1000 150 0 0 {name=R9 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 980 150 0 0 {name=l104 lab=vss}
N 1000 120 1000 120 {lab=lm2}
C {devices/lab_pin.sym} 1000 120 0 0 {name=l106 lab=lm2}
C {devices/lab_pin.sym} 1000 0 1 0 {name=l107 lab=n2}
N 1000 180 1000 210 {lab=l2}
C {devices/lab_pin.sym} 1000 210 1 0 {name=l109 lab=l2}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 820 300 0 0 {name=M13 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 840 300 0 0 {name=l111 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 900 300 2 0 {name=M14 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 880 300 0 0 {name=l113 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 1020 300 0 0 {name=M15 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 1040 300 0 0 {name=l115 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 1100 300 2 0 {name=M16 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 1080 300 0 0 {name=l117 lab=vdd}
N 840 270 1080 270 {}
N 1000 180 1000 270 {}
C {devices/lab_pin.sym} 1000 270 1 0 {name=l120 lab=l2}
N 840 330 880 330 {}
C {devices/lab_pin.sym} 860 330 1 0 {name=l122 lab=vref}
N 1040 330 1080 330 {}
C {devices/lab_pin.sym} 1060 330 1 0 {name=l124 lab=vss}
N 800 300 800 410 {}
N 800 410 1120 410 {}
N 1120 410 1120 300 {}
N 920 300 1000 300 {}
C {devices/lab_pin.sym} 940 300 1 0 {name=l129 lab=bb2}
C {devices/ipin.sym} 740 410 0 0 {name=p2 lab=b2}
N 740 410 800 410 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 940 470 0 0 {name=M17 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 960 470 0 0 {name=l133 lab=vdd}
C {devices/lab_pin.sym} 960 440 0 0 {name=l134 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 940 590 0 0 {name=M18 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 960 590 0 0 {name=l136 lab=vss}
C {devices/lab_pin.sym} 960 620 0 0 {name=l137 lab=vss}
N 920 410 920 470 {}
N 920 470 920 590 {}
N 960 500 960 560 {}
N 960 530 1000 530 {}
N 1000 530 1000 300 {}
C {devices/lab_pin.sym} 1000 530 1 0 {name=l143 lab=bb2}
C {sky130_fd_pr/res_xhigh_po.sym} 1750 0 1 0 {name=R10 W=1 L=9.5 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1750 -20 0 0 {name=l145 lab=vss}
N 1500 0 1720 0 {lab=n3}
N 1780 0 2000 0 {lab=n4}
N 1500 0 1500 60 {lab=n3}
C {sky130_fd_pr/res_xhigh_po.sym} 1500 90 0 0 {name=R11 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1480 90 0 0 {name=l150 lab=vss}
C {sky130_fd_pr/res_xhigh_po.sym} 1500 150 0 0 {name=R12 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1480 150 0 0 {name=l152 lab=vss}
N 1500 120 1500 120 {lab=lm3}
C {devices/lab_pin.sym} 1500 120 0 0 {name=l154 lab=lm3}
C {devices/lab_pin.sym} 1500 0 1 0 {name=l155 lab=n3}
N 1500 180 1500 210 {lab=l3}
C {devices/lab_pin.sym} 1500 210 1 0 {name=l157 lab=l3}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 1320 300 0 0 {name=M19 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 1340 300 0 0 {name=l159 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 1400 300 2 0 {name=M20 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 1380 300 0 0 {name=l161 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 1520 300 0 0 {name=M21 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 1540 300 0 0 {name=l163 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 1600 300 2 0 {name=M22 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 1580 300 0 0 {name=l165 lab=vdd}
N 1340 270 1580 270 {}
N 1500 180 1500 270 {}
C {devices/lab_pin.sym} 1500 270 1 0 {name=l168 lab=l3}
N 1340 330 1380 330 {}
C {devices/lab_pin.sym} 1360 330 1 0 {name=l170 lab=vref}
N 1540 330 1580 330 {}
C {devices/lab_pin.sym} 1560 330 1 0 {name=l172 lab=vss}
N 1300 300 1300 410 {}
N 1300 410 1620 410 {}
N 1620 410 1620 300 {}
N 1420 300 1500 300 {}
C {devices/lab_pin.sym} 1440 300 1 0 {name=l177 lab=bb3}
C {devices/ipin.sym} 1240 410 0 0 {name=p3 lab=b3}
N 1240 410 1300 410 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 1440 470 0 0 {name=M23 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 1460 470 0 0 {name=l181 lab=vdd}
C {devices/lab_pin.sym} 1460 440 0 0 {name=l182 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 1440 590 0 0 {name=M24 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 1460 590 0 0 {name=l184 lab=vss}
C {devices/lab_pin.sym} 1460 620 0 0 {name=l185 lab=vss}
N 1420 410 1420 470 {}
N 1420 470 1420 590 {}
N 1460 500 1460 560 {}
N 1460 530 1500 530 {}
N 1500 530 1500 300 {}
C {devices/lab_pin.sym} 1500 530 1 0 {name=l191 lab=bb3}
C {sky130_fd_pr/res_xhigh_po.sym} 2250 0 1 0 {name=R13 W=1 L=9.5 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 2250 -20 0 0 {name=l193 lab=vss}
N 2000 0 2220 0 {lab=n4}
N 2280 0 2500 0 {lab=n5}
N 2000 0 2000 60 {lab=n4}
C {sky130_fd_pr/res_xhigh_po.sym} 2000 90 0 0 {name=R14 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1980 90 0 0 {name=l198 lab=vss}
C {sky130_fd_pr/res_xhigh_po.sym} 2000 150 0 0 {name=R15 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1980 150 0 0 {name=l200 lab=vss}
N 2000 120 2000 120 {lab=lm4}
C {devices/lab_pin.sym} 2000 120 0 0 {name=l202 lab=lm4}
C {devices/lab_pin.sym} 2000 0 1 0 {name=l203 lab=n4}
N 2000 180 2000 210 {lab=l4}
C {devices/lab_pin.sym} 2000 210 1 0 {name=l205 lab=l4}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 1820 300 0 0 {name=M25 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 1840 300 0 0 {name=l207 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 1900 300 2 0 {name=M26 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 1880 300 0 0 {name=l209 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 2020 300 0 0 {name=M27 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 2040 300 0 0 {name=l211 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 2100 300 2 0 {name=M28 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 2080 300 0 0 {name=l213 lab=vdd}
N 1840 270 2080 270 {}
N 2000 180 2000 270 {}
C {devices/lab_pin.sym} 2000 270 1 0 {name=l216 lab=l4}
N 1840 330 1880 330 {}
C {devices/lab_pin.sym} 1860 330 1 0 {name=l218 lab=vref}
N 2040 330 2080 330 {}
C {devices/lab_pin.sym} 2060 330 1 0 {name=l220 lab=vss}
N 1800 300 1800 410 {}
N 1800 410 2120 410 {}
N 2120 410 2120 300 {}
N 1920 300 2000 300 {}
C {devices/lab_pin.sym} 1940 300 1 0 {name=l225 lab=bb4}
C {devices/ipin.sym} 1740 410 0 0 {name=p4 lab=b4}
N 1740 410 1800 410 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 1940 470 0 0 {name=M29 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 1960 470 0 0 {name=l229 lab=vdd}
C {devices/lab_pin.sym} 1960 440 0 0 {name=l230 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 1940 590 0 0 {name=M30 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 1960 590 0 0 {name=l232 lab=vss}
C {devices/lab_pin.sym} 1960 620 0 0 {name=l233 lab=vss}
N 1920 410 1920 470 {}
N 1920 470 1920 590 {}
N 1960 500 1960 560 {}
N 1960 530 2000 530 {}
N 2000 530 2000 300 {}
C {devices/lab_pin.sym} 2000 530 1 0 {name=l239 lab=bb4}
C {sky130_fd_pr/res_xhigh_po.sym} 2750 0 1 0 {name=R16 W=1 L=9.5 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 2750 -20 0 0 {name=l241 lab=vss}
N 2500 0 2720 0 {lab=n5}
N 2780 0 3000 0 {lab=n6}
N 2500 0 2500 60 {lab=n5}
C {sky130_fd_pr/res_xhigh_po.sym} 2500 90 0 0 {name=R17 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 2480 90 0 0 {name=l246 lab=vss}
C {sky130_fd_pr/res_xhigh_po.sym} 2500 150 0 0 {name=R18 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 2480 150 0 0 {name=l248 lab=vss}
N 2500 120 2500 120 {lab=lm5}
C {devices/lab_pin.sym} 2500 120 0 0 {name=l250 lab=lm5}
C {devices/lab_pin.sym} 2500 0 1 0 {name=l251 lab=n5}
N 2500 180 2500 210 {lab=l5}
C {devices/lab_pin.sym} 2500 210 1 0 {name=l253 lab=l5}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 2320 300 0 0 {name=M31 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 2340 300 0 0 {name=l255 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 2400 300 2 0 {name=M32 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 2380 300 0 0 {name=l257 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 2520 300 0 0 {name=M33 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 2540 300 0 0 {name=l259 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 2600 300 2 0 {name=M34 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 2580 300 0 0 {name=l261 lab=vdd}
N 2340 270 2580 270 {}
N 2500 180 2500 270 {}
C {devices/lab_pin.sym} 2500 270 1 0 {name=l264 lab=l5}
N 2340 330 2380 330 {}
C {devices/lab_pin.sym} 2360 330 1 0 {name=l266 lab=vref}
N 2540 330 2580 330 {}
C {devices/lab_pin.sym} 2560 330 1 0 {name=l268 lab=vss}
N 2300 300 2300 410 {}
N 2300 410 2620 410 {}
N 2620 410 2620 300 {}
N 2420 300 2500 300 {}
C {devices/lab_pin.sym} 2440 300 1 0 {name=l273 lab=bb5}
C {devices/ipin.sym} 2240 410 0 0 {name=p5 lab=b5}
N 2240 410 2300 410 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 2440 470 0 0 {name=M35 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 2460 470 0 0 {name=l277 lab=vdd}
C {devices/lab_pin.sym} 2460 440 0 0 {name=l278 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 2440 590 0 0 {name=M36 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 2460 590 0 0 {name=l280 lab=vss}
C {devices/lab_pin.sym} 2460 620 0 0 {name=l281 lab=vss}
N 2420 410 2420 470 {}
N 2420 470 2420 590 {}
N 2460 500 2460 560 {}
N 2460 530 2500 530 {}
N 2500 530 2500 300 {}
C {devices/lab_pin.sym} 2500 530 1 0 {name=l287 lab=bb5}
C {sky130_fd_pr/res_xhigh_po.sym} 3250 0 1 0 {name=R19 W=1 L=9.5 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 3250 -20 0 0 {name=l289 lab=vss}
N 3000 0 3220 0 {lab=n6}
N 3280 0 3500 0 {lab=n7}
N 3000 0 3000 60 {lab=n6}
C {sky130_fd_pr/res_xhigh_po.sym} 3000 90 0 0 {name=R20 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 2980 90 0 0 {name=l294 lab=vss}
C {sky130_fd_pr/res_xhigh_po.sym} 3000 150 0 0 {name=R21 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 2980 150 0 0 {name=l296 lab=vss}
N 3000 120 3000 120 {lab=lm6}
C {devices/lab_pin.sym} 3000 120 0 0 {name=l298 lab=lm6}
C {devices/lab_pin.sym} 3000 0 1 0 {name=l299 lab=n6}
N 3000 180 3000 210 {lab=l6}
C {devices/lab_pin.sym} 3000 210 1 0 {name=l301 lab=l6}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 2820 300 0 0 {name=M37 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 2840 300 0 0 {name=l303 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 2900 300 2 0 {name=M38 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 2880 300 0 0 {name=l305 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 3020 300 0 0 {name=M39 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 3040 300 0 0 {name=l307 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 3100 300 2 0 {name=M40 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 3080 300 0 0 {name=l309 lab=vdd}
N 2840 270 3080 270 {}
N 3000 180 3000 270 {}
C {devices/lab_pin.sym} 3000 270 1 0 {name=l312 lab=l6}
N 2840 330 2880 330 {}
C {devices/lab_pin.sym} 2860 330 1 0 {name=l314 lab=vref}
N 3040 330 3080 330 {}
C {devices/lab_pin.sym} 3060 330 1 0 {name=l316 lab=vss}
N 2800 300 2800 410 {}
N 2800 410 3120 410 {}
N 3120 410 3120 300 {}
N 2920 300 3000 300 {}
C {devices/lab_pin.sym} 2940 300 1 0 {name=l321 lab=bb6}
C {devices/ipin.sym} 2740 410 0 0 {name=p6 lab=b6}
N 2740 410 2800 410 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 2940 470 0 0 {name=M41 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 2960 470 0 0 {name=l325 lab=vdd}
C {devices/lab_pin.sym} 2960 440 0 0 {name=l326 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 2940 590 0 0 {name=M42 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 2960 590 0 0 {name=l328 lab=vss}
C {devices/lab_pin.sym} 2960 620 0 0 {name=l329 lab=vss}
N 2920 410 2920 470 {}
N 2920 470 2920 590 {}
N 2960 500 2960 560 {}
N 2960 530 3000 530 {}
N 3000 530 3000 300 {}
C {devices/lab_pin.sym} 3000 530 1 0 {name=l335 lab=bb6}
C {sky130_fd_pr/res_xhigh_po.sym} 3750 0 1 0 {name=R22 W=1 L=9.5 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 3750 -20 0 0 {name=l337 lab=vss}
N 3500 0 3720 0 {lab=n7}
N 3780 0 4000 0 {lab=n8}
N 3500 0 3500 60 {lab=n7}
C {sky130_fd_pr/res_xhigh_po.sym} 3500 90 0 0 {name=R23 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 3480 90 0 0 {name=l342 lab=vss}
C {sky130_fd_pr/res_xhigh_po.sym} 3500 150 0 0 {name=R24 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 3480 150 0 0 {name=l344 lab=vss}
N 3500 120 3500 120 {lab=lm7}
C {devices/lab_pin.sym} 3500 120 0 0 {name=l346 lab=lm7}
C {devices/lab_pin.sym} 3500 0 1 0 {name=l347 lab=n7}
N 3500 180 3500 210 {lab=l7}
C {devices/lab_pin.sym} 3500 210 1 0 {name=l349 lab=l7}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 3320 300 0 0 {name=M43 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 3340 300 0 0 {name=l351 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 3400 300 2 0 {name=M44 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 3380 300 0 0 {name=l353 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 3520 300 0 0 {name=M45 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 3540 300 0 0 {name=l355 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 3600 300 2 0 {name=M46 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 3580 300 0 0 {name=l357 lab=vdd}
N 3340 270 3580 270 {}
N 3500 180 3500 270 {}
C {devices/lab_pin.sym} 3500 270 1 0 {name=l360 lab=l7}
N 3340 330 3380 330 {}
C {devices/lab_pin.sym} 3360 330 1 0 {name=l362 lab=vref}
N 3540 330 3580 330 {}
C {devices/lab_pin.sym} 3560 330 1 0 {name=l364 lab=vss}
N 3300 300 3300 410 {}
N 3300 410 3620 410 {}
N 3620 410 3620 300 {}
N 3420 300 3500 300 {}
C {devices/lab_pin.sym} 3440 300 1 0 {name=l369 lab=bb7}
C {devices/ipin.sym} 3240 410 0 0 {name=p7 lab=b7}
N 3240 410 3300 410 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 3440 470 0 0 {name=M47 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 3460 470 0 0 {name=l373 lab=vdd}
C {devices/lab_pin.sym} 3460 440 0 0 {name=l374 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 3440 590 0 0 {name=M48 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 3460 590 0 0 {name=l376 lab=vss}
C {devices/lab_pin.sym} 3460 620 0 0 {name=l377 lab=vss}
N 3420 410 3420 470 {}
N 3420 470 3420 590 {}
N 3460 500 3460 560 {}
N 3460 530 3500 530 {}
N 3500 530 3500 300 {}
C {devices/lab_pin.sym} 3500 530 1 0 {name=l383 lab=bb7}
C {sky130_fd_pr/res_xhigh_po.sym} 4250 0 1 0 {name=R25 W=1 L=9.5 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 4250 -20 0 0 {name=l385 lab=vss}
N 4000 0 4220 0 {lab=n8}
N 4280 0 4500 0 {lab=n9}
N 4000 0 4000 60 {lab=n8}
C {sky130_fd_pr/res_xhigh_po.sym} 4000 90 0 0 {name=R26 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 3980 90 0 0 {name=l390 lab=vss}
C {sky130_fd_pr/res_xhigh_po.sym} 4000 150 0 0 {name=R27 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 3980 150 0 0 {name=l392 lab=vss}
N 4000 120 4000 120 {lab=lm8}
C {devices/lab_pin.sym} 4000 120 0 0 {name=l394 lab=lm8}
C {devices/lab_pin.sym} 4000 0 1 0 {name=l395 lab=n8}
N 4000 180 4000 210 {lab=l8}
C {devices/lab_pin.sym} 4000 210 1 0 {name=l397 lab=l8}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 3820 300 0 0 {name=M49 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 3840 300 0 0 {name=l399 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 3900 300 2 0 {name=M50 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 3880 300 0 0 {name=l401 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 4020 300 0 0 {name=M51 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 4040 300 0 0 {name=l403 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 4100 300 2 0 {name=M52 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 4080 300 0 0 {name=l405 lab=vdd}
N 3840 270 4080 270 {}
N 4000 180 4000 270 {}
C {devices/lab_pin.sym} 4000 270 1 0 {name=l408 lab=l8}
N 3840 330 3880 330 {}
C {devices/lab_pin.sym} 3860 330 1 0 {name=l410 lab=vref}
N 4040 330 4080 330 {}
C {devices/lab_pin.sym} 4060 330 1 0 {name=l412 lab=vss}
N 3800 300 3800 410 {}
N 3800 410 4120 410 {}
N 4120 410 4120 300 {}
N 3920 300 4000 300 {}
C {devices/lab_pin.sym} 3940 300 1 0 {name=l417 lab=bb8}
C {devices/ipin.sym} 3740 410 0 0 {name=p8 lab=b8}
N 3740 410 3800 410 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 3940 470 0 0 {name=M53 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 3960 470 0 0 {name=l421 lab=vdd}
C {devices/lab_pin.sym} 3960 440 0 0 {name=l422 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 3940 590 0 0 {name=M54 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 3960 590 0 0 {name=l424 lab=vss}
C {devices/lab_pin.sym} 3960 620 0 0 {name=l425 lab=vss}
N 3920 410 3920 470 {}
N 3920 470 3920 590 {}
N 3960 500 3960 560 {}
N 3960 530 4000 530 {}
N 4000 530 4000 300 {}
C {devices/lab_pin.sym} 4000 530 1 0 {name=l431 lab=bb8}
C {sky130_fd_pr/res_xhigh_po.sym} 4750 0 1 0 {name=R28 W=1 L=9.5 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 4750 -20 0 0 {name=l433 lab=vss}
N 4500 0 4720 0 {lab=n9}
N 4780 0 5000 0 {lab=n10}
N 4500 0 4500 60 {lab=n9}
C {sky130_fd_pr/res_xhigh_po.sym} 4500 90 0 0 {name=R29 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 4480 90 0 0 {name=l438 lab=vss}
C {sky130_fd_pr/res_xhigh_po.sym} 4500 150 0 0 {name=R30 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 4480 150 0 0 {name=l440 lab=vss}
N 4500 120 4500 120 {lab=lm9}
C {devices/lab_pin.sym} 4500 120 0 0 {name=l442 lab=lm9}
C {devices/lab_pin.sym} 4500 0 1 0 {name=l443 lab=n9}
N 4500 180 4500 210 {lab=l9}
C {devices/lab_pin.sym} 4500 210 1 0 {name=l445 lab=l9}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 4320 300 0 0 {name=M55 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 4340 300 0 0 {name=l447 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 4400 300 2 0 {name=M56 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 4380 300 0 0 {name=l449 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 4520 300 0 0 {name=M57 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 4540 300 0 0 {name=l451 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 4600 300 2 0 {name=M58 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 4580 300 0 0 {name=l453 lab=vdd}
N 4340 270 4580 270 {}
N 4500 180 4500 270 {}
C {devices/lab_pin.sym} 4500 270 1 0 {name=l456 lab=l9}
N 4340 330 4380 330 {}
C {devices/lab_pin.sym} 4360 330 1 0 {name=l458 lab=vref}
N 4540 330 4580 330 {}
C {devices/lab_pin.sym} 4560 330 1 0 {name=l460 lab=vss}
N 4300 300 4300 410 {}
N 4300 410 4620 410 {}
N 4620 410 4620 300 {}
N 4420 300 4500 300 {}
C {devices/lab_pin.sym} 4440 300 1 0 {name=l465 lab=bb9}
C {devices/ipin.sym} 4240 410 0 0 {name=p9 lab=b9}
N 4240 410 4300 410 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 4440 470 0 0 {name=M59 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 4460 470 0 0 {name=l469 lab=vdd}
C {devices/lab_pin.sym} 4460 440 0 0 {name=l470 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 4440 590 0 0 {name=M60 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 4460 590 0 0 {name=l472 lab=vss}
C {devices/lab_pin.sym} 4460 620 0 0 {name=l473 lab=vss}
N 4420 410 4420 470 {}
N 4420 470 4420 590 {}
N 4460 500 4460 560 {}
N 4460 530 4500 530 {}
N 4500 530 4500 300 {}
C {devices/lab_pin.sym} 4500 530 1 0 {name=l479 lab=bb9}
C {sky130_fd_pr/res_xhigh_po.sym} 5250 0 1 0 {name=R31 W=1 L=9.5 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 5250 -20 0 0 {name=l481 lab=vss}
N 5000 0 5220 0 {lab=n10}
N 5280 0 5500 0 {lab=n11}
N 5000 0 5000 60 {lab=n10}
C {sky130_fd_pr/res_xhigh_po.sym} 5000 90 0 0 {name=R32 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 4980 90 0 0 {name=l486 lab=vss}
C {sky130_fd_pr/res_xhigh_po.sym} 5000 150 0 0 {name=R33 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 4980 150 0 0 {name=l488 lab=vss}
N 5000 120 5000 120 {lab=lm10}
C {devices/lab_pin.sym} 5000 120 0 0 {name=l490 lab=lm10}
C {devices/lab_pin.sym} 5000 0 1 0 {name=l491 lab=n10}
N 5000 180 5000 210 {lab=l10}
C {devices/lab_pin.sym} 5000 210 1 0 {name=l493 lab=l10}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 4820 300 0 0 {name=M61 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 4840 300 0 0 {name=l495 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 4900 300 2 0 {name=M62 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 4880 300 0 0 {name=l497 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 5020 300 0 0 {name=M63 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 5040 300 0 0 {name=l499 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 5100 300 2 0 {name=M64 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 5080 300 0 0 {name=l501 lab=vdd}
N 4840 270 5080 270 {}
N 5000 180 5000 270 {}
C {devices/lab_pin.sym} 5000 270 1 0 {name=l504 lab=l10}
N 4840 330 4880 330 {}
C {devices/lab_pin.sym} 4860 330 1 0 {name=l506 lab=vref}
N 5040 330 5080 330 {}
C {devices/lab_pin.sym} 5060 330 1 0 {name=l508 lab=vss}
N 4800 300 4800 410 {}
N 4800 410 5120 410 {}
N 5120 410 5120 300 {}
N 4920 300 5000 300 {}
C {devices/lab_pin.sym} 4940 300 1 0 {name=l513 lab=bb10}
C {devices/ipin.sym} 4740 410 0 0 {name=p10 lab=b10}
N 4740 410 4800 410 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 4940 470 0 0 {name=M65 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 4960 470 0 0 {name=l517 lab=vdd}
C {devices/lab_pin.sym} 4960 440 0 0 {name=l518 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 4940 590 0 0 {name=M66 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 4960 590 0 0 {name=l520 lab=vss}
C {devices/lab_pin.sym} 4960 620 0 0 {name=l521 lab=vss}
N 4920 410 4920 470 {}
N 4920 470 4920 590 {}
N 4960 500 4960 560 {}
N 4960 530 5000 530 {}
N 5000 530 5000 300 {}
C {devices/lab_pin.sym} 5000 530 1 0 {name=l527 lab=bb10}
N 5500 0 5500 60 {lab=n11}
C {sky130_fd_pr/res_xhigh_po.sym} 5500 90 0 0 {name=R34 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 5480 90 0 0 {name=l530 lab=vss}
C {sky130_fd_pr/res_xhigh_po.sym} 5500 150 0 0 {name=R35 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 5480 150 0 0 {name=l532 lab=vss}
N 5500 120 5500 120 {lab=lm11}
C {devices/lab_pin.sym} 5500 120 0 0 {name=l534 lab=lm11}
C {devices/lab_pin.sym} 5500 0 1 0 {name=l535 lab=out}
N 5500 180 5500 210 {lab=l11}
C {devices/lab_pin.sym} 5500 210 1 0 {name=l537 lab=l11}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 5320 300 0 0 {name=M67 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 5340 300 0 0 {name=l539 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 5400 300 2 0 {name=M68 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 5380 300 0 0 {name=l541 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 5520 300 0 0 {name=M69 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 5540 300 0 0 {name=l543 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 5600 300 2 0 {name=M70 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 5580 300 0 0 {name=l545 lab=vdd}
N 5340 270 5580 270 {}
N 5500 180 5500 270 {}
C {devices/lab_pin.sym} 5500 270 1 0 {name=l548 lab=l11}
N 5340 330 5380 330 {}
C {devices/lab_pin.sym} 5360 330 1 0 {name=l550 lab=vref}
N 5540 330 5580 330 {}
C {devices/lab_pin.sym} 5560 330 1 0 {name=l552 lab=vss}
N 5300 300 5300 410 {}
N 5300 410 5620 410 {}
N 5620 410 5620 300 {}
N 5420 300 5500 300 {}
C {devices/lab_pin.sym} 5440 300 1 0 {name=l557 lab=bb11}
C {devices/ipin.sym} 5240 410 0 0 {name=p11 lab=b11}
N 5240 410 5300 410 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 5440 470 0 0 {name=M71 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 5460 470 0 0 {name=l561 lab=vdd}
C {devices/lab_pin.sym} 5460 440 0 0 {name=l562 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 5440 590 0 0 {name=M72 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 5460 590 0 0 {name=l564 lab=vss}
C {devices/lab_pin.sym} 5460 620 0 0 {name=l565 lab=vss}
N 5420 410 5420 470 {}
N 5420 470 5420 590 {}
N 5460 500 5460 560 {}
N 5460 530 5500 530 {}
N 5500 530 5500 300 {}
C {devices/lab_pin.sym} 5500 530 1 0 {name=l571 lab=bb11}
N 0 0 -250 0 {lab=n0}
N -250 0 -250 60 {lab=n0}
C {sky130_fd_pr/res_xhigh_po.sym} -250 90 0 0 {name=R36 W=1 L=9.5 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} -270 90 0 0 {name=l575 lab=vss}
C {sky130_fd_pr/res_xhigh_po.sym} -250 150 0 0 {name=R37 W=1 L=9.5 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} -270 150 0 0 {name=l577 lab=vss}
N -250 120 -250 120 {lab=lmt}
C {devices/lab_pin.sym} -250 120 0 0 {name=l579 lab=lmt}
N -250 180 -250 210 {lab=vss}
C {devices/lab_pin.sym} -250 210 1 0 {name=l581 lab=vss}
N 5500 0 5620 0 {lab=out}
C {devices/opin.sym} 5620 0 0 0 {name=pout lab=out}
C {devices/ipin.sym} -400 -200 0 0 {name=pvdd lab=vdd}
C {devices/ipin.sym} -400 -160 0 0 {name=pvss lab=vss}
C {devices/ipin.sym} -400 -120 0 0 {name=pvref lab=vref}
T {12-bit voltage-mode R-2R DAC, sky130 (xhrpoly unit R, 5V TG switches)  vout = vref*code/2^12} -400 -300 0 0 0.6 0.6 {}
