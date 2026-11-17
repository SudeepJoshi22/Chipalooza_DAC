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
C {sky130_fd_pr/nfet_g5v0d10v5.sym} -150 300 0 0 {name=M1 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} -130 270 0 0 {name=l15 lab=l0}
C {devices/lab_pin.sym} -170 300 2 0 {name=l16 lab=b0}
C {devices/lab_pin.sym} -130 330 0 0 {name=l17 lab=vref}
C {devices/lab_pin.sym} -130 300 0 0 {name=l18 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} -50 300 0 0 {name=M2 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} -30 330 0 0 {name=l20 lab=l0}
C {devices/lab_pin.sym} -70 300 2 0 {name=l21 lab=bb0}
C {devices/lab_pin.sym} -30 270 0 0 {name=l22 lab=vref}
C {devices/lab_pin.sym} -30 300 0 0 {name=l23 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 50 300 0 0 {name=M3 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 70 270 0 0 {name=l25 lab=l0}
C {devices/lab_pin.sym} 30 300 2 0 {name=l26 lab=bb0}
C {devices/lab_pin.sym} 70 330 0 0 {name=l27 lab=vss}
C {devices/lab_pin.sym} 70 300 0 0 {name=l28 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 150 300 0 0 {name=M4 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 170 330 0 0 {name=l30 lab=vss}
C {devices/lab_pin.sym} 130 300 2 0 {name=l31 lab=b0}
C {devices/lab_pin.sym} 170 270 0 0 {name=l32 lab=l0}
C {devices/lab_pin.sym} 170 300 0 0 {name=l33 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} -50 450 0 0 {name=M5 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} -30 420 0 0 {name=l35 lab=bb0}
C {devices/lab_pin.sym} -70 450 2 0 {name=l36 lab=b0}
C {devices/lab_pin.sym} -30 480 0 0 {name=l37 lab=vss}
C {devices/lab_pin.sym} -30 450 0 0 {name=l38 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 50 450 0 0 {name=M6 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 70 480 0 0 {name=l40 lab=bb0}
C {devices/lab_pin.sym} 30 450 2 0 {name=l41 lab=b0}
C {devices/lab_pin.sym} 70 420 0 0 {name=l42 lab=vdd}
C {devices/lab_pin.sym} 70 450 0 0 {name=l43 lab=vdd}
C {devices/ipin.sym} 0 560 0 0 {name=p0 lab=b0}
C {sky130_fd_pr/res_xhigh_po.sym} 750 0 1 0 {name=R4 W=1 L=9.5 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 750 -20 0 0 {name=l46 lab=vss}
N 500 0 720 0 {lab=n1}
N 780 0 1000 0 {lab=n2}
N 500 0 500 60 {lab=n1}
C {sky130_fd_pr/res_xhigh_po.sym} 500 90 0 0 {name=R5 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 480 90 0 0 {name=l51 lab=vss}
C {sky130_fd_pr/res_xhigh_po.sym} 500 150 0 0 {name=R6 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 480 150 0 0 {name=l53 lab=vss}
N 500 120 500 120 {lab=lm1}
C {devices/lab_pin.sym} 500 120 0 0 {name=l55 lab=lm1}
C {devices/lab_pin.sym} 500 0 1 0 {name=l56 lab=n1}
N 500 180 500 210 {lab=l1}
C {devices/lab_pin.sym} 500 210 1 0 {name=l58 lab=l1}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 350 300 0 0 {name=M7 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 370 270 0 0 {name=l60 lab=l1}
C {devices/lab_pin.sym} 330 300 2 0 {name=l61 lab=b1}
C {devices/lab_pin.sym} 370 330 0 0 {name=l62 lab=vref}
C {devices/lab_pin.sym} 370 300 0 0 {name=l63 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 450 300 0 0 {name=M8 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 470 330 0 0 {name=l65 lab=l1}
C {devices/lab_pin.sym} 430 300 2 0 {name=l66 lab=bb1}
C {devices/lab_pin.sym} 470 270 0 0 {name=l67 lab=vref}
C {devices/lab_pin.sym} 470 300 0 0 {name=l68 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 550 300 0 0 {name=M9 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 570 270 0 0 {name=l70 lab=l1}
C {devices/lab_pin.sym} 530 300 2 0 {name=l71 lab=bb1}
C {devices/lab_pin.sym} 570 330 0 0 {name=l72 lab=vss}
C {devices/lab_pin.sym} 570 300 0 0 {name=l73 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 650 300 0 0 {name=M10 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 670 330 0 0 {name=l75 lab=vss}
C {devices/lab_pin.sym} 630 300 2 0 {name=l76 lab=b1}
C {devices/lab_pin.sym} 670 270 0 0 {name=l77 lab=l1}
C {devices/lab_pin.sym} 670 300 0 0 {name=l78 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 450 450 0 0 {name=M11 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 470 420 0 0 {name=l80 lab=bb1}
C {devices/lab_pin.sym} 430 450 2 0 {name=l81 lab=b1}
C {devices/lab_pin.sym} 470 480 0 0 {name=l82 lab=vss}
C {devices/lab_pin.sym} 470 450 0 0 {name=l83 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 550 450 0 0 {name=M12 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 570 480 0 0 {name=l85 lab=bb1}
C {devices/lab_pin.sym} 530 450 2 0 {name=l86 lab=b1}
C {devices/lab_pin.sym} 570 420 0 0 {name=l87 lab=vdd}
C {devices/lab_pin.sym} 570 450 0 0 {name=l88 lab=vdd}
C {devices/ipin.sym} 500 560 0 0 {name=p1 lab=b1}
C {sky130_fd_pr/res_xhigh_po.sym} 1250 0 1 0 {name=R7 W=1 L=9.5 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1250 -20 0 0 {name=l91 lab=vss}
N 1000 0 1220 0 {lab=n2}
N 1280 0 1500 0 {lab=n3}
N 1000 0 1000 60 {lab=n2}
C {sky130_fd_pr/res_xhigh_po.sym} 1000 90 0 0 {name=R8 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 980 90 0 0 {name=l96 lab=vss}
C {sky130_fd_pr/res_xhigh_po.sym} 1000 150 0 0 {name=R9 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 980 150 0 0 {name=l98 lab=vss}
N 1000 120 1000 120 {lab=lm2}
C {devices/lab_pin.sym} 1000 120 0 0 {name=l100 lab=lm2}
C {devices/lab_pin.sym} 1000 0 1 0 {name=l101 lab=n2}
N 1000 180 1000 210 {lab=l2}
C {devices/lab_pin.sym} 1000 210 1 0 {name=l103 lab=l2}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 850 300 0 0 {name=M13 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 870 270 0 0 {name=l105 lab=l2}
C {devices/lab_pin.sym} 830 300 2 0 {name=l106 lab=b2}
C {devices/lab_pin.sym} 870 330 0 0 {name=l107 lab=vref}
C {devices/lab_pin.sym} 870 300 0 0 {name=l108 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 950 300 0 0 {name=M14 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 970 330 0 0 {name=l110 lab=l2}
C {devices/lab_pin.sym} 930 300 2 0 {name=l111 lab=bb2}
C {devices/lab_pin.sym} 970 270 0 0 {name=l112 lab=vref}
C {devices/lab_pin.sym} 970 300 0 0 {name=l113 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 1050 300 0 0 {name=M15 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 1070 270 0 0 {name=l115 lab=l2}
C {devices/lab_pin.sym} 1030 300 2 0 {name=l116 lab=bb2}
C {devices/lab_pin.sym} 1070 330 0 0 {name=l117 lab=vss}
C {devices/lab_pin.sym} 1070 300 0 0 {name=l118 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 1150 300 0 0 {name=M16 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 1170 330 0 0 {name=l120 lab=vss}
C {devices/lab_pin.sym} 1130 300 2 0 {name=l121 lab=b2}
C {devices/lab_pin.sym} 1170 270 0 0 {name=l122 lab=l2}
C {devices/lab_pin.sym} 1170 300 0 0 {name=l123 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 950 450 0 0 {name=M17 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 970 420 0 0 {name=l125 lab=bb2}
C {devices/lab_pin.sym} 930 450 2 0 {name=l126 lab=b2}
C {devices/lab_pin.sym} 970 480 0 0 {name=l127 lab=vss}
C {devices/lab_pin.sym} 970 450 0 0 {name=l128 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 1050 450 0 0 {name=M18 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 1070 480 0 0 {name=l130 lab=bb2}
C {devices/lab_pin.sym} 1030 450 2 0 {name=l131 lab=b2}
C {devices/lab_pin.sym} 1070 420 0 0 {name=l132 lab=vdd}
C {devices/lab_pin.sym} 1070 450 0 0 {name=l133 lab=vdd}
C {devices/ipin.sym} 1000 560 0 0 {name=p2 lab=b2}
C {sky130_fd_pr/res_xhigh_po.sym} 1750 0 1 0 {name=R10 W=1 L=9.5 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1750 -20 0 0 {name=l136 lab=vss}
N 1500 0 1720 0 {lab=n3}
N 1780 0 2000 0 {lab=n4}
N 1500 0 1500 60 {lab=n3}
C {sky130_fd_pr/res_xhigh_po.sym} 1500 90 0 0 {name=R11 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1480 90 0 0 {name=l141 lab=vss}
C {sky130_fd_pr/res_xhigh_po.sym} 1500 150 0 0 {name=R12 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1480 150 0 0 {name=l143 lab=vss}
N 1500 120 1500 120 {lab=lm3}
C {devices/lab_pin.sym} 1500 120 0 0 {name=l145 lab=lm3}
C {devices/lab_pin.sym} 1500 0 1 0 {name=l146 lab=n3}
N 1500 180 1500 210 {lab=l3}
C {devices/lab_pin.sym} 1500 210 1 0 {name=l148 lab=l3}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 1350 300 0 0 {name=M19 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 1370 270 0 0 {name=l150 lab=l3}
C {devices/lab_pin.sym} 1330 300 2 0 {name=l151 lab=b3}
C {devices/lab_pin.sym} 1370 330 0 0 {name=l152 lab=vref}
C {devices/lab_pin.sym} 1370 300 0 0 {name=l153 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 1450 300 0 0 {name=M20 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 1470 330 0 0 {name=l155 lab=l3}
C {devices/lab_pin.sym} 1430 300 2 0 {name=l156 lab=bb3}
C {devices/lab_pin.sym} 1470 270 0 0 {name=l157 lab=vref}
C {devices/lab_pin.sym} 1470 300 0 0 {name=l158 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 1550 300 0 0 {name=M21 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 1570 270 0 0 {name=l160 lab=l3}
C {devices/lab_pin.sym} 1530 300 2 0 {name=l161 lab=bb3}
C {devices/lab_pin.sym} 1570 330 0 0 {name=l162 lab=vss}
C {devices/lab_pin.sym} 1570 300 0 0 {name=l163 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 1650 300 0 0 {name=M22 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 1670 330 0 0 {name=l165 lab=vss}
C {devices/lab_pin.sym} 1630 300 2 0 {name=l166 lab=b3}
C {devices/lab_pin.sym} 1670 270 0 0 {name=l167 lab=l3}
C {devices/lab_pin.sym} 1670 300 0 0 {name=l168 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 1450 450 0 0 {name=M23 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 1470 420 0 0 {name=l170 lab=bb3}
C {devices/lab_pin.sym} 1430 450 2 0 {name=l171 lab=b3}
C {devices/lab_pin.sym} 1470 480 0 0 {name=l172 lab=vss}
C {devices/lab_pin.sym} 1470 450 0 0 {name=l173 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 1550 450 0 0 {name=M24 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 1570 480 0 0 {name=l175 lab=bb3}
C {devices/lab_pin.sym} 1530 450 2 0 {name=l176 lab=b3}
C {devices/lab_pin.sym} 1570 420 0 0 {name=l177 lab=vdd}
C {devices/lab_pin.sym} 1570 450 0 0 {name=l178 lab=vdd}
C {devices/ipin.sym} 1500 560 0 0 {name=p3 lab=b3}
C {sky130_fd_pr/res_xhigh_po.sym} 2250 0 1 0 {name=R13 W=1 L=9.5 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 2250 -20 0 0 {name=l181 lab=vss}
N 2000 0 2220 0 {lab=n4}
N 2280 0 2500 0 {lab=n5}
N 2000 0 2000 60 {lab=n4}
C {sky130_fd_pr/res_xhigh_po.sym} 2000 90 0 0 {name=R14 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1980 90 0 0 {name=l186 lab=vss}
C {sky130_fd_pr/res_xhigh_po.sym} 2000 150 0 0 {name=R15 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1980 150 0 0 {name=l188 lab=vss}
N 2000 120 2000 120 {lab=lm4}
C {devices/lab_pin.sym} 2000 120 0 0 {name=l190 lab=lm4}
C {devices/lab_pin.sym} 2000 0 1 0 {name=l191 lab=n4}
N 2000 180 2000 210 {lab=l4}
C {devices/lab_pin.sym} 2000 210 1 0 {name=l193 lab=l4}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 1850 300 0 0 {name=M25 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 1870 270 0 0 {name=l195 lab=l4}
C {devices/lab_pin.sym} 1830 300 2 0 {name=l196 lab=b4}
C {devices/lab_pin.sym} 1870 330 0 0 {name=l197 lab=vref}
C {devices/lab_pin.sym} 1870 300 0 0 {name=l198 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 1950 300 0 0 {name=M26 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 1970 330 0 0 {name=l200 lab=l4}
C {devices/lab_pin.sym} 1930 300 2 0 {name=l201 lab=bb4}
C {devices/lab_pin.sym} 1970 270 0 0 {name=l202 lab=vref}
C {devices/lab_pin.sym} 1970 300 0 0 {name=l203 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 2050 300 0 0 {name=M27 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 2070 270 0 0 {name=l205 lab=l4}
C {devices/lab_pin.sym} 2030 300 2 0 {name=l206 lab=bb4}
C {devices/lab_pin.sym} 2070 330 0 0 {name=l207 lab=vss}
C {devices/lab_pin.sym} 2070 300 0 0 {name=l208 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 2150 300 0 0 {name=M28 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 2170 330 0 0 {name=l210 lab=vss}
C {devices/lab_pin.sym} 2130 300 2 0 {name=l211 lab=b4}
C {devices/lab_pin.sym} 2170 270 0 0 {name=l212 lab=l4}
C {devices/lab_pin.sym} 2170 300 0 0 {name=l213 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 1950 450 0 0 {name=M29 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 1970 420 0 0 {name=l215 lab=bb4}
C {devices/lab_pin.sym} 1930 450 2 0 {name=l216 lab=b4}
C {devices/lab_pin.sym} 1970 480 0 0 {name=l217 lab=vss}
C {devices/lab_pin.sym} 1970 450 0 0 {name=l218 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 2050 450 0 0 {name=M30 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 2070 480 0 0 {name=l220 lab=bb4}
C {devices/lab_pin.sym} 2030 450 2 0 {name=l221 lab=b4}
C {devices/lab_pin.sym} 2070 420 0 0 {name=l222 lab=vdd}
C {devices/lab_pin.sym} 2070 450 0 0 {name=l223 lab=vdd}
C {devices/ipin.sym} 2000 560 0 0 {name=p4 lab=b4}
C {sky130_fd_pr/res_xhigh_po.sym} 2750 0 1 0 {name=R16 W=1 L=9.5 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 2750 -20 0 0 {name=l226 lab=vss}
N 2500 0 2720 0 {lab=n5}
N 2780 0 3000 0 {lab=n6}
N 2500 0 2500 60 {lab=n5}
C {sky130_fd_pr/res_xhigh_po.sym} 2500 90 0 0 {name=R17 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 2480 90 0 0 {name=l231 lab=vss}
C {sky130_fd_pr/res_xhigh_po.sym} 2500 150 0 0 {name=R18 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 2480 150 0 0 {name=l233 lab=vss}
N 2500 120 2500 120 {lab=lm5}
C {devices/lab_pin.sym} 2500 120 0 0 {name=l235 lab=lm5}
C {devices/lab_pin.sym} 2500 0 1 0 {name=l236 lab=n5}
N 2500 180 2500 210 {lab=l5}
C {devices/lab_pin.sym} 2500 210 1 0 {name=l238 lab=l5}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 2350 300 0 0 {name=M31 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 2370 270 0 0 {name=l240 lab=l5}
C {devices/lab_pin.sym} 2330 300 2 0 {name=l241 lab=b5}
C {devices/lab_pin.sym} 2370 330 0 0 {name=l242 lab=vref}
C {devices/lab_pin.sym} 2370 300 0 0 {name=l243 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 2450 300 0 0 {name=M32 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 2470 330 0 0 {name=l245 lab=l5}
C {devices/lab_pin.sym} 2430 300 2 0 {name=l246 lab=bb5}
C {devices/lab_pin.sym} 2470 270 0 0 {name=l247 lab=vref}
C {devices/lab_pin.sym} 2470 300 0 0 {name=l248 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 2550 300 0 0 {name=M33 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 2570 270 0 0 {name=l250 lab=l5}
C {devices/lab_pin.sym} 2530 300 2 0 {name=l251 lab=bb5}
C {devices/lab_pin.sym} 2570 330 0 0 {name=l252 lab=vss}
C {devices/lab_pin.sym} 2570 300 0 0 {name=l253 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 2650 300 0 0 {name=M34 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 2670 330 0 0 {name=l255 lab=vss}
C {devices/lab_pin.sym} 2630 300 2 0 {name=l256 lab=b5}
C {devices/lab_pin.sym} 2670 270 0 0 {name=l257 lab=l5}
C {devices/lab_pin.sym} 2670 300 0 0 {name=l258 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 2450 450 0 0 {name=M35 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 2470 420 0 0 {name=l260 lab=bb5}
C {devices/lab_pin.sym} 2430 450 2 0 {name=l261 lab=b5}
C {devices/lab_pin.sym} 2470 480 0 0 {name=l262 lab=vss}
C {devices/lab_pin.sym} 2470 450 0 0 {name=l263 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 2550 450 0 0 {name=M36 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 2570 480 0 0 {name=l265 lab=bb5}
C {devices/lab_pin.sym} 2530 450 2 0 {name=l266 lab=b5}
C {devices/lab_pin.sym} 2570 420 0 0 {name=l267 lab=vdd}
C {devices/lab_pin.sym} 2570 450 0 0 {name=l268 lab=vdd}
C {devices/ipin.sym} 2500 560 0 0 {name=p5 lab=b5}
C {sky130_fd_pr/res_xhigh_po.sym} 3250 0 1 0 {name=R19 W=1 L=9.5 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 3250 -20 0 0 {name=l271 lab=vss}
N 3000 0 3220 0 {lab=n6}
N 3280 0 3500 0 {lab=n7}
N 3000 0 3000 60 {lab=n6}
C {sky130_fd_pr/res_xhigh_po.sym} 3000 90 0 0 {name=R20 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 2980 90 0 0 {name=l276 lab=vss}
C {sky130_fd_pr/res_xhigh_po.sym} 3000 150 0 0 {name=R21 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 2980 150 0 0 {name=l278 lab=vss}
N 3000 120 3000 120 {lab=lm6}
C {devices/lab_pin.sym} 3000 120 0 0 {name=l280 lab=lm6}
C {devices/lab_pin.sym} 3000 0 1 0 {name=l281 lab=n6}
N 3000 180 3000 210 {lab=l6}
C {devices/lab_pin.sym} 3000 210 1 0 {name=l283 lab=l6}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 2850 300 0 0 {name=M37 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 2870 270 0 0 {name=l285 lab=l6}
C {devices/lab_pin.sym} 2830 300 2 0 {name=l286 lab=b6}
C {devices/lab_pin.sym} 2870 330 0 0 {name=l287 lab=vref}
C {devices/lab_pin.sym} 2870 300 0 0 {name=l288 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 2950 300 0 0 {name=M38 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 2970 330 0 0 {name=l290 lab=l6}
C {devices/lab_pin.sym} 2930 300 2 0 {name=l291 lab=bb6}
C {devices/lab_pin.sym} 2970 270 0 0 {name=l292 lab=vref}
C {devices/lab_pin.sym} 2970 300 0 0 {name=l293 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 3050 300 0 0 {name=M39 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 3070 270 0 0 {name=l295 lab=l6}
C {devices/lab_pin.sym} 3030 300 2 0 {name=l296 lab=bb6}
C {devices/lab_pin.sym} 3070 330 0 0 {name=l297 lab=vss}
C {devices/lab_pin.sym} 3070 300 0 0 {name=l298 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 3150 300 0 0 {name=M40 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 3170 330 0 0 {name=l300 lab=vss}
C {devices/lab_pin.sym} 3130 300 2 0 {name=l301 lab=b6}
C {devices/lab_pin.sym} 3170 270 0 0 {name=l302 lab=l6}
C {devices/lab_pin.sym} 3170 300 0 0 {name=l303 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 2950 450 0 0 {name=M41 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 2970 420 0 0 {name=l305 lab=bb6}
C {devices/lab_pin.sym} 2930 450 2 0 {name=l306 lab=b6}
C {devices/lab_pin.sym} 2970 480 0 0 {name=l307 lab=vss}
C {devices/lab_pin.sym} 2970 450 0 0 {name=l308 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 3050 450 0 0 {name=M42 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 3070 480 0 0 {name=l310 lab=bb6}
C {devices/lab_pin.sym} 3030 450 2 0 {name=l311 lab=b6}
C {devices/lab_pin.sym} 3070 420 0 0 {name=l312 lab=vdd}
C {devices/lab_pin.sym} 3070 450 0 0 {name=l313 lab=vdd}
C {devices/ipin.sym} 3000 560 0 0 {name=p6 lab=b6}
C {sky130_fd_pr/res_xhigh_po.sym} 3750 0 1 0 {name=R22 W=1 L=9.5 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 3750 -20 0 0 {name=l316 lab=vss}
N 3500 0 3720 0 {lab=n7}
N 3780 0 4000 0 {lab=n8}
N 3500 0 3500 60 {lab=n7}
C {sky130_fd_pr/res_xhigh_po.sym} 3500 90 0 0 {name=R23 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 3480 90 0 0 {name=l321 lab=vss}
C {sky130_fd_pr/res_xhigh_po.sym} 3500 150 0 0 {name=R24 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 3480 150 0 0 {name=l323 lab=vss}
N 3500 120 3500 120 {lab=lm7}
C {devices/lab_pin.sym} 3500 120 0 0 {name=l325 lab=lm7}
C {devices/lab_pin.sym} 3500 0 1 0 {name=l326 lab=n7}
N 3500 180 3500 210 {lab=l7}
C {devices/lab_pin.sym} 3500 210 1 0 {name=l328 lab=l7}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 3350 300 0 0 {name=M43 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 3370 270 0 0 {name=l330 lab=l7}
C {devices/lab_pin.sym} 3330 300 2 0 {name=l331 lab=b7}
C {devices/lab_pin.sym} 3370 330 0 0 {name=l332 lab=vref}
C {devices/lab_pin.sym} 3370 300 0 0 {name=l333 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 3450 300 0 0 {name=M44 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 3470 330 0 0 {name=l335 lab=l7}
C {devices/lab_pin.sym} 3430 300 2 0 {name=l336 lab=bb7}
C {devices/lab_pin.sym} 3470 270 0 0 {name=l337 lab=vref}
C {devices/lab_pin.sym} 3470 300 0 0 {name=l338 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 3550 300 0 0 {name=M45 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 3570 270 0 0 {name=l340 lab=l7}
C {devices/lab_pin.sym} 3530 300 2 0 {name=l341 lab=bb7}
C {devices/lab_pin.sym} 3570 330 0 0 {name=l342 lab=vss}
C {devices/lab_pin.sym} 3570 300 0 0 {name=l343 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 3650 300 0 0 {name=M46 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 3670 330 0 0 {name=l345 lab=vss}
C {devices/lab_pin.sym} 3630 300 2 0 {name=l346 lab=b7}
C {devices/lab_pin.sym} 3670 270 0 0 {name=l347 lab=l7}
C {devices/lab_pin.sym} 3670 300 0 0 {name=l348 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 3450 450 0 0 {name=M47 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 3470 420 0 0 {name=l350 lab=bb7}
C {devices/lab_pin.sym} 3430 450 2 0 {name=l351 lab=b7}
C {devices/lab_pin.sym} 3470 480 0 0 {name=l352 lab=vss}
C {devices/lab_pin.sym} 3470 450 0 0 {name=l353 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 3550 450 0 0 {name=M48 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 3570 480 0 0 {name=l355 lab=bb7}
C {devices/lab_pin.sym} 3530 450 2 0 {name=l356 lab=b7}
C {devices/lab_pin.sym} 3570 420 0 0 {name=l357 lab=vdd}
C {devices/lab_pin.sym} 3570 450 0 0 {name=l358 lab=vdd}
C {devices/ipin.sym} 3500 560 0 0 {name=p7 lab=b7}
C {sky130_fd_pr/res_xhigh_po.sym} 4250 0 1 0 {name=R25 W=1 L=9.5 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 4250 -20 0 0 {name=l361 lab=vss}
N 4000 0 4220 0 {lab=n8}
N 4280 0 4500 0 {lab=n9}
N 4000 0 4000 60 {lab=n8}
C {sky130_fd_pr/res_xhigh_po.sym} 4000 90 0 0 {name=R26 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 3980 90 0 0 {name=l366 lab=vss}
C {sky130_fd_pr/res_xhigh_po.sym} 4000 150 0 0 {name=R27 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 3980 150 0 0 {name=l368 lab=vss}
N 4000 120 4000 120 {lab=lm8}
C {devices/lab_pin.sym} 4000 120 0 0 {name=l370 lab=lm8}
C {devices/lab_pin.sym} 4000 0 1 0 {name=l371 lab=n8}
N 4000 180 4000 210 {lab=l8}
C {devices/lab_pin.sym} 4000 210 1 0 {name=l373 lab=l8}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 3850 300 0 0 {name=M49 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 3870 270 0 0 {name=l375 lab=l8}
C {devices/lab_pin.sym} 3830 300 2 0 {name=l376 lab=b8}
C {devices/lab_pin.sym} 3870 330 0 0 {name=l377 lab=vref}
C {devices/lab_pin.sym} 3870 300 0 0 {name=l378 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 3950 300 0 0 {name=M50 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 3970 330 0 0 {name=l380 lab=l8}
C {devices/lab_pin.sym} 3930 300 2 0 {name=l381 lab=bb8}
C {devices/lab_pin.sym} 3970 270 0 0 {name=l382 lab=vref}
C {devices/lab_pin.sym} 3970 300 0 0 {name=l383 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 4050 300 0 0 {name=M51 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 4070 270 0 0 {name=l385 lab=l8}
C {devices/lab_pin.sym} 4030 300 2 0 {name=l386 lab=bb8}
C {devices/lab_pin.sym} 4070 330 0 0 {name=l387 lab=vss}
C {devices/lab_pin.sym} 4070 300 0 0 {name=l388 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 4150 300 0 0 {name=M52 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 4170 330 0 0 {name=l390 lab=vss}
C {devices/lab_pin.sym} 4130 300 2 0 {name=l391 lab=b8}
C {devices/lab_pin.sym} 4170 270 0 0 {name=l392 lab=l8}
C {devices/lab_pin.sym} 4170 300 0 0 {name=l393 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 3950 450 0 0 {name=M53 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 3970 420 0 0 {name=l395 lab=bb8}
C {devices/lab_pin.sym} 3930 450 2 0 {name=l396 lab=b8}
C {devices/lab_pin.sym} 3970 480 0 0 {name=l397 lab=vss}
C {devices/lab_pin.sym} 3970 450 0 0 {name=l398 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 4050 450 0 0 {name=M54 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 4070 480 0 0 {name=l400 lab=bb8}
C {devices/lab_pin.sym} 4030 450 2 0 {name=l401 lab=b8}
C {devices/lab_pin.sym} 4070 420 0 0 {name=l402 lab=vdd}
C {devices/lab_pin.sym} 4070 450 0 0 {name=l403 lab=vdd}
C {devices/ipin.sym} 4000 560 0 0 {name=p8 lab=b8}
C {sky130_fd_pr/res_xhigh_po.sym} 4750 0 1 0 {name=R28 W=1 L=9.5 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 4750 -20 0 0 {name=l406 lab=vss}
N 4500 0 4720 0 {lab=n9}
N 4780 0 5000 0 {lab=n10}
N 4500 0 4500 60 {lab=n9}
C {sky130_fd_pr/res_xhigh_po.sym} 4500 90 0 0 {name=R29 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 4480 90 0 0 {name=l411 lab=vss}
C {sky130_fd_pr/res_xhigh_po.sym} 4500 150 0 0 {name=R30 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 4480 150 0 0 {name=l413 lab=vss}
N 4500 120 4500 120 {lab=lm9}
C {devices/lab_pin.sym} 4500 120 0 0 {name=l415 lab=lm9}
C {devices/lab_pin.sym} 4500 0 1 0 {name=l416 lab=n9}
N 4500 180 4500 210 {lab=l9}
C {devices/lab_pin.sym} 4500 210 1 0 {name=l418 lab=l9}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 4350 300 0 0 {name=M55 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 4370 270 0 0 {name=l420 lab=l9}
C {devices/lab_pin.sym} 4330 300 2 0 {name=l421 lab=b9}
C {devices/lab_pin.sym} 4370 330 0 0 {name=l422 lab=vref}
C {devices/lab_pin.sym} 4370 300 0 0 {name=l423 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 4450 300 0 0 {name=M56 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 4470 330 0 0 {name=l425 lab=l9}
C {devices/lab_pin.sym} 4430 300 2 0 {name=l426 lab=bb9}
C {devices/lab_pin.sym} 4470 270 0 0 {name=l427 lab=vref}
C {devices/lab_pin.sym} 4470 300 0 0 {name=l428 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 4550 300 0 0 {name=M57 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 4570 270 0 0 {name=l430 lab=l9}
C {devices/lab_pin.sym} 4530 300 2 0 {name=l431 lab=bb9}
C {devices/lab_pin.sym} 4570 330 0 0 {name=l432 lab=vss}
C {devices/lab_pin.sym} 4570 300 0 0 {name=l433 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 4650 300 0 0 {name=M58 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 4670 330 0 0 {name=l435 lab=vss}
C {devices/lab_pin.sym} 4630 300 2 0 {name=l436 lab=b9}
C {devices/lab_pin.sym} 4670 270 0 0 {name=l437 lab=l9}
C {devices/lab_pin.sym} 4670 300 0 0 {name=l438 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 4450 450 0 0 {name=M59 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 4470 420 0 0 {name=l440 lab=bb9}
C {devices/lab_pin.sym} 4430 450 2 0 {name=l441 lab=b9}
C {devices/lab_pin.sym} 4470 480 0 0 {name=l442 lab=vss}
C {devices/lab_pin.sym} 4470 450 0 0 {name=l443 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 4550 450 0 0 {name=M60 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 4570 480 0 0 {name=l445 lab=bb9}
C {devices/lab_pin.sym} 4530 450 2 0 {name=l446 lab=b9}
C {devices/lab_pin.sym} 4570 420 0 0 {name=l447 lab=vdd}
C {devices/lab_pin.sym} 4570 450 0 0 {name=l448 lab=vdd}
C {devices/ipin.sym} 4500 560 0 0 {name=p9 lab=b9}
C {sky130_fd_pr/res_xhigh_po.sym} 5250 0 1 0 {name=R31 W=1 L=9.5 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 5250 -20 0 0 {name=l451 lab=vss}
N 5000 0 5220 0 {lab=n10}
N 5280 0 5500 0 {lab=n11}
N 5000 0 5000 60 {lab=n10}
C {sky130_fd_pr/res_xhigh_po.sym} 5000 90 0 0 {name=R32 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 4980 90 0 0 {name=l456 lab=vss}
C {sky130_fd_pr/res_xhigh_po.sym} 5000 150 0 0 {name=R33 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 4980 150 0 0 {name=l458 lab=vss}
N 5000 120 5000 120 {lab=lm10}
C {devices/lab_pin.sym} 5000 120 0 0 {name=l460 lab=lm10}
C {devices/lab_pin.sym} 5000 0 1 0 {name=l461 lab=n10}
N 5000 180 5000 210 {lab=l10}
C {devices/lab_pin.sym} 5000 210 1 0 {name=l463 lab=l10}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 4850 300 0 0 {name=M61 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 4870 270 0 0 {name=l465 lab=l10}
C {devices/lab_pin.sym} 4830 300 2 0 {name=l466 lab=b10}
C {devices/lab_pin.sym} 4870 330 0 0 {name=l467 lab=vref}
C {devices/lab_pin.sym} 4870 300 0 0 {name=l468 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 4950 300 0 0 {name=M62 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 4970 330 0 0 {name=l470 lab=l10}
C {devices/lab_pin.sym} 4930 300 2 0 {name=l471 lab=bb10}
C {devices/lab_pin.sym} 4970 270 0 0 {name=l472 lab=vref}
C {devices/lab_pin.sym} 4970 300 0 0 {name=l473 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 5050 300 0 0 {name=M63 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 5070 270 0 0 {name=l475 lab=l10}
C {devices/lab_pin.sym} 5030 300 2 0 {name=l476 lab=bb10}
C {devices/lab_pin.sym} 5070 330 0 0 {name=l477 lab=vss}
C {devices/lab_pin.sym} 5070 300 0 0 {name=l478 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 5150 300 0 0 {name=M64 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 5170 330 0 0 {name=l480 lab=vss}
C {devices/lab_pin.sym} 5130 300 2 0 {name=l481 lab=b10}
C {devices/lab_pin.sym} 5170 270 0 0 {name=l482 lab=l10}
C {devices/lab_pin.sym} 5170 300 0 0 {name=l483 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 4950 450 0 0 {name=M65 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 4970 420 0 0 {name=l485 lab=bb10}
C {devices/lab_pin.sym} 4930 450 2 0 {name=l486 lab=b10}
C {devices/lab_pin.sym} 4970 480 0 0 {name=l487 lab=vss}
C {devices/lab_pin.sym} 4970 450 0 0 {name=l488 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 5050 450 0 0 {name=M66 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 5070 480 0 0 {name=l490 lab=bb10}
C {devices/lab_pin.sym} 5030 450 2 0 {name=l491 lab=b10}
C {devices/lab_pin.sym} 5070 420 0 0 {name=l492 lab=vdd}
C {devices/lab_pin.sym} 5070 450 0 0 {name=l493 lab=vdd}
C {devices/ipin.sym} 5000 560 0 0 {name=p10 lab=b10}
N 5500 0 5500 60 {lab=n11}
C {sky130_fd_pr/res_xhigh_po.sym} 5500 90 0 0 {name=R34 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 5480 90 0 0 {name=l497 lab=vss}
C {sky130_fd_pr/res_xhigh_po.sym} 5500 150 0 0 {name=R35 W=1 L=9.26 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 5480 150 0 0 {name=l499 lab=vss}
N 5500 120 5500 120 {lab=lm11}
C {devices/lab_pin.sym} 5500 120 0 0 {name=l501 lab=lm11}
C {devices/lab_pin.sym} 5500 0 1 0 {name=l502 lab=out}
N 5500 180 5500 210 {lab=l11}
C {devices/lab_pin.sym} 5500 210 1 0 {name=l504 lab=l11}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 5350 300 0 0 {name=M67 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 5370 270 0 0 {name=l506 lab=l11}
C {devices/lab_pin.sym} 5330 300 2 0 {name=l507 lab=b11}
C {devices/lab_pin.sym} 5370 330 0 0 {name=l508 lab=vref}
C {devices/lab_pin.sym} 5370 300 0 0 {name=l509 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 5450 300 0 0 {name=M68 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 5470 330 0 0 {name=l511 lab=l11}
C {devices/lab_pin.sym} 5430 300 2 0 {name=l512 lab=bb11}
C {devices/lab_pin.sym} 5470 270 0 0 {name=l513 lab=vref}
C {devices/lab_pin.sym} 5470 300 0 0 {name=l514 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 5550 300 0 0 {name=M69 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 5570 270 0 0 {name=l516 lab=l11}
C {devices/lab_pin.sym} 5530 300 2 0 {name=l517 lab=bb11}
C {devices/lab_pin.sym} 5570 330 0 0 {name=l518 lab=vss}
C {devices/lab_pin.sym} 5570 300 0 0 {name=l519 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 5650 300 0 0 {name=M70 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 5670 330 0 0 {name=l521 lab=vss}
C {devices/lab_pin.sym} 5630 300 2 0 {name=l522 lab=b11}
C {devices/lab_pin.sym} 5670 270 0 0 {name=l523 lab=l11}
C {devices/lab_pin.sym} 5670 300 0 0 {name=l524 lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 5450 450 0 0 {name=M71 L=0.5 W=3 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 5470 420 0 0 {name=l526 lab=bb11}
C {devices/lab_pin.sym} 5430 450 2 0 {name=l527 lab=b11}
C {devices/lab_pin.sym} 5470 480 0 0 {name=l528 lab=vss}
C {devices/lab_pin.sym} 5470 450 0 0 {name=l529 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 5550 450 0 0 {name=M72 L=0.5 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X}
C {devices/lab_pin.sym} 5570 480 0 0 {name=l531 lab=bb11}
C {devices/lab_pin.sym} 5530 450 2 0 {name=l532 lab=b11}
C {devices/lab_pin.sym} 5570 420 0 0 {name=l533 lab=vdd}
C {devices/lab_pin.sym} 5570 450 0 0 {name=l534 lab=vdd}
C {devices/ipin.sym} 5500 560 0 0 {name=p11 lab=b11}
N 0 0 -250 0 {lab=n0}
N -250 0 -250 60 {lab=n0}
C {sky130_fd_pr/res_xhigh_po.sym} -250 90 0 0 {name=R36 W=1 L=9.5 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} -270 90 0 0 {name=l539 lab=vss}
C {sky130_fd_pr/res_xhigh_po.sym} -250 150 0 0 {name=R37 W=1 L=9.5 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} -270 150 0 0 {name=l541 lab=vss}
N -250 120 -250 120 {lab=lmt}
C {devices/lab_pin.sym} -250 120 0 0 {name=l543 lab=lmt}
N -250 180 -250 210 {lab=vss}
C {devices/lab_pin.sym} -250 210 1 0 {name=l545 lab=vss}
N 5500 0 5620 0 {lab=out}
C {devices/opin.sym} 5620 0 0 0 {name=pout lab=out}
C {devices/ipin.sym} -400 -200 0 0 {name=pvdd lab=vdd}
C {devices/ipin.sym} -400 -160 0 0 {name=pvss lab=vss}
C {devices/ipin.sym} -400 -120 0 0 {name=pvref lab=vref}
T {12-bit voltage-mode R-2R DAC, sky130 (xhrpoly unit R, 5V TG switches)  vout = vref*code/2^12} -400 -300 0 0 0.6 0.6 {}
