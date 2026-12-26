v {xschem version=3.4.8 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
L 4 -360 -160 2220 -160 {}
L 4 2220 -160 2220 640 {}
L 4 -360 640 2220 640 {}
L 4 -360 -160 -360 640 {}
C {leg_switch_buf.sym} 0 300 0 0 {name=x1}
C {devices/lab_pin.sym} 80 220 0 1 {name=l1 sig_type=std_logic lab=vdd}
C {devices/lab_pin.sym} 90 380 0 1 {name=l2 sig_type=std_logic lab=vss}
C {sky130_fd_pr/res_xhigh_po.sym} 0 170 0 0 {name=R1 W=1.1 L=9.848 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} -20 170 0 0 {name=l3 sig_type=std_logic lab=vss}
C {sky130_fd_pr/res_xhigh_po.sym} 0 70 0 0 {name=R2 W=1.1 L=9.848 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} -20 70 0 0 {name=l4 sig_type=std_logic lab=vss}
N 0 200 0 220 {}
N 0 100 0 140 {}
N 0 0 0 40 {}
N -60 380 -60 420 {}
N -20 380 -20 460 {}
N 20 380 20 500 {}
C {devices/lab_pin.sym} 60 380 0 1 {name=l5 sig_type=std_logic lab=vss}
T {termination leg} -90 -60 0 0 0.25 0.25 {}
C {leg_switch_buf.sym} 320 300 0 0 {name=x2}
C {devices/lab_pin.sym} 400 220 0 1 {name=l6 sig_type=std_logic lab=vdd}
C {devices/lab_pin.sym} 410 380 0 1 {name=l7 sig_type=std_logic lab=vss}
C {sky130_fd_pr/res_xhigh_po.sym} 320 170 0 0 {name=R3 W=1.1 L=9.848 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 300 170 0 0 {name=l8 sig_type=std_logic lab=vss}
C {sky130_fd_pr/res_xhigh_po.sym} 320 70 0 0 {name=R4 W=1.1 L=9.848 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 300 70 0 0 {name=l9 sig_type=std_logic lab=vss}
N 320 200 320 220 {}
N 320 100 320 140 {}
N 320 0 320 40 {}
N 260 380 260 420 {}
N 300 380 300 460 {}
N 340 380 340 500 {}
N 380 380 380 580 {}
C {devices/ipin.sym} 380 580 0 0 {name=p1 lab=d0}
T {2R, bit 0} 335 110 0 0 0.25 0.25 {}
C {leg_switch_buf.sym} 640 300 0 0 {name=x3}
C {devices/lab_pin.sym} 720 220 0 1 {name=l10 sig_type=std_logic lab=vdd}
C {devices/lab_pin.sym} 730 380 0 1 {name=l11 sig_type=std_logic lab=vss}
C {sky130_fd_pr/res_xhigh_po.sym} 640 170 0 0 {name=R5 W=1.1 L=9.848 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 620 170 0 0 {name=l12 sig_type=std_logic lab=vss}
C {sky130_fd_pr/res_xhigh_po.sym} 640 70 0 0 {name=R6 W=1.1 L=9.848 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 620 70 0 0 {name=l13 sig_type=std_logic lab=vss}
N 640 200 640 220 {}
N 640 100 640 140 {}
N 640 0 640 40 {}
N 580 380 580 420 {}
N 620 380 620 460 {}
N 660 380 660 500 {}
N 700 380 700 580 {}
C {devices/ipin.sym} 700 580 0 0 {name=p2 lab=d1}
T {2R, bit 1} 655 110 0 0 0.25 0.25 {}
C {leg_switch_buf.sym} 960 300 0 0 {name=x4}
C {devices/lab_pin.sym} 1040 220 0 1 {name=l14 sig_type=std_logic lab=vdd}
C {devices/lab_pin.sym} 1050 380 0 1 {name=l15 sig_type=std_logic lab=vss}
C {sky130_fd_pr/res_xhigh_po.sym} 960 170 0 0 {name=R7 W=1.1 L=9.848 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 940 170 0 0 {name=l16 sig_type=std_logic lab=vss}
C {sky130_fd_pr/res_xhigh_po.sym} 960 70 0 0 {name=R8 W=1.1 L=9.848 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 940 70 0 0 {name=l17 sig_type=std_logic lab=vss}
N 960 200 960 220 {}
N 960 100 960 140 {}
N 960 0 960 40 {}
N 900 380 900 420 {}
N 940 380 940 460 {}
N 980 380 980 500 {}
N 1020 380 1020 580 {}
C {devices/ipin.sym} 1020 580 0 0 {name=p3 lab=d2}
T {2R, bit 2} 975 110 0 0 0.25 0.25 {}
C {leg_switch_buf.sym} 1280 300 0 0 {name=x5}
C {devices/lab_pin.sym} 1360 220 0 1 {name=l18 sig_type=std_logic lab=vdd}
C {devices/lab_pin.sym} 1370 380 0 1 {name=l19 sig_type=std_logic lab=vss}
C {sky130_fd_pr/res_xhigh_po.sym} 1280 170 0 0 {name=R9 W=1.1 L=9.848 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1260 170 0 0 {name=l20 sig_type=std_logic lab=vss}
C {sky130_fd_pr/res_xhigh_po.sym} 1280 70 0 0 {name=R10 W=1.1 L=9.848 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1260 70 0 0 {name=l21 sig_type=std_logic lab=vss}
N 1280 200 1280 220 {}
N 1280 100 1280 140 {}
N 1280 0 1280 40 {}
N 1220 380 1220 420 {}
N 1260 380 1260 460 {}
N 1300 380 1300 500 {}
N 1340 380 1340 580 {}
C {devices/ipin.sym} 1340 580 0 0 {name=p4 lab=d3}
T {2R, bit 3} 1295 110 0 0 0.25 0.25 {}
C {leg_switch_buf.sym} 1600 300 0 0 {name=x6}
C {devices/lab_pin.sym} 1680 220 0 1 {name=l22 sig_type=std_logic lab=vdd}
C {devices/lab_pin.sym} 1690 380 0 1 {name=l23 sig_type=std_logic lab=vss}
C {sky130_fd_pr/res_xhigh_po.sym} 1600 170 0 0 {name=R11 W=1.1 L=9.848 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1580 170 0 0 {name=l24 sig_type=std_logic lab=vss}
C {sky130_fd_pr/res_xhigh_po.sym} 1600 70 0 0 {name=R12 W=1.1 L=9.848 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1580 70 0 0 {name=l25 sig_type=std_logic lab=vss}
N 1600 200 1600 220 {}
N 1600 100 1600 140 {}
N 1600 0 1600 40 {}
N 1540 380 1540 420 {}
N 1580 380 1580 460 {}
N 1620 380 1620 500 {}
N 1660 380 1660 580 {}
C {devices/ipin.sym} 1660 580 0 0 {name=p5 lab=d4}
T {2R, bit 4} 1615 110 0 0 0.25 0.25 {}
C {leg_switch_buf.sym} 1920 300 0 0 {name=x7}
C {devices/lab_pin.sym} 2000 220 0 1 {name=l26 sig_type=std_logic lab=vdd}
C {devices/lab_pin.sym} 2010 380 0 1 {name=l27 sig_type=std_logic lab=vss}
C {sky130_fd_pr/res_xhigh_po.sym} 1920 170 0 0 {name=R13 W=1.1 L=9.848 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1900 170 0 0 {name=l28 sig_type=std_logic lab=vss}
C {sky130_fd_pr/res_xhigh_po.sym} 1920 70 0 0 {name=R14 W=1.1 L=9.848 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1900 70 0 0 {name=l29 sig_type=std_logic lab=vss}
N 1920 200 1920 220 {}
N 1920 100 1920 140 {}
N 1920 0 1920 40 {}
N 1860 380 1860 420 {}
N 1900 380 1900 460 {}
N 1940 380 1940 500 {}
N 1980 380 1980 580 {}
C {devices/ipin.sym} 1980 580 0 0 {name=p6 lab=d5}
T {2R, bit 5} 1935 110 0 0 0.25 0.25 {}
N 0 0 320 0 {}
C {devices/lab_wire.sym} 150 0 0 0 {name=l30 sig_type=std_logic lab=n0}
C {sky130_fd_pr/res_xhigh_po.sym} 480 0 3 0 {name=R15 W=1.1 L=10.419 model=res_xhigh_po spiceprefix=X mult=1}
N 320 0 450 0 {}
N 510 0 640 0 {}
C {devices/lab_pin.sym} 480 20 0 1 {name=l31 sig_type=std_logic lab=vss}
C {devices/lab_wire.sym} 700 0 0 0 {name=l32 sig_type=std_logic lab=n1}
C {sky130_fd_pr/res_xhigh_po.sym} 800 0 3 0 {name=R16 W=1.1 L=10.419 model=res_xhigh_po spiceprefix=X mult=1}
N 640 0 770 0 {}
N 830 0 960 0 {}
C {devices/lab_pin.sym} 800 20 0 1 {name=l33 sig_type=std_logic lab=vss}
C {devices/lab_wire.sym} 1020 0 0 0 {name=l34 sig_type=std_logic lab=n2}
C {sky130_fd_pr/res_xhigh_po.sym} 1120 0 3 0 {name=R17 W=1.1 L=10.419 model=res_xhigh_po spiceprefix=X mult=1}
N 960 0 1090 0 {}
N 1150 0 1280 0 {}
C {devices/lab_pin.sym} 1120 20 0 1 {name=l35 sig_type=std_logic lab=vss}
C {devices/lab_wire.sym} 1340 0 0 0 {name=l36 sig_type=std_logic lab=n3}
C {sky130_fd_pr/res_xhigh_po.sym} 1440 0 3 0 {name=R18 W=1.1 L=10.419 model=res_xhigh_po spiceprefix=X mult=1}
N 1280 0 1410 0 {}
N 1470 0 1600 0 {}
C {devices/lab_pin.sym} 1440 20 0 1 {name=l37 sig_type=std_logic lab=vss}
C {devices/lab_wire.sym} 1660 0 0 0 {name=l38 sig_type=std_logic lab=n4}
C {sky130_fd_pr/res_xhigh_po.sym} 1760 0 3 0 {name=R19 W=1.1 L=10.419 model=res_xhigh_po spiceprefix=X mult=1}
N 1600 0 1730 0 {}
N 1790 0 1920 0 {}
C {devices/lab_pin.sym} 1760 20 0 1 {name=l39 sig_type=std_logic lab=vss}
N 1920 0 2060 0 {}
C {devices/iopin.sym} 2060 0 0 0 {name=p7 lab=out}
N -220 420 1860 420 {}
C {devices/iopin.sym} -220 420 0 1 {name=p8 lab=a}
N -220 460 1900 460 {}
C {devices/iopin.sym} -220 460 0 1 {name=p9 lab=b}
N -220 500 1940 500 {}
C {devices/ipin.sym} -220 500 0 0 {name=p10 lab=s0}
C {devices/iopin.sym} -220 0 0 1 {name=p11 lab=vdd}
C {devices/iopin.sym} -220 40 0 1 {name=p12 lab=vss}
T {6-bit R-2R ladder between buses a and b (unit R: res_xhigh_po W=1.1 L=10.419, leg units 0.571 shorter)} -340 -145 0 0 0.5 0.5 {}
