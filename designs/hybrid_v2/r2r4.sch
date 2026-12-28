v {xschem version=3.4.8 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
L 4 -160 -270 1640 -270 {}
L 4 1640 -270 1640 360 {}
L 4 -160 360 1640 360 {}
L 4 -160 -270 -160 360 {}
C {devices/iopin.sym} 0 -140 0 1 {name=p1 lab=n0}
N 0 -140 0 60 {}
C {sky130_fd_pr/res_high_po.sym} 0 90 2 0 {name=RL0_0 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 20 90 0 1 {name=l1 sig_type=std_logic lab=avss}
C {sky130_fd_pr/res_high_po.sym} 0 150 2 0 {name=RL0_1 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 20 150 0 1 {name=l2 sig_type=std_logic lab=avss}
N 0 180 0 260 {}
C {sky130_fd_pr/res_high_po.sym} 180 0 1 0 {name=RS0_0 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 180 -20 0 1 {name=l3 sig_type=std_logic lab=avss}
N 0 0 150 0 {}
N 210 0 360 0 {}
C {devices/iopin.sym} 360 -140 0 1 {name=p2 lab=n1}
N 360 -140 360 60 {}
C {sky130_fd_pr/res_high_po.sym} 360 90 2 0 {name=RL1_0 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 380 90 0 1 {name=l4 sig_type=std_logic lab=avss}
C {sky130_fd_pr/res_high_po.sym} 360 150 2 0 {name=RL1_1 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 380 150 0 1 {name=l5 sig_type=std_logic lab=avss}
N 360 180 360 260 {}
C {sky130_fd_pr/res_high_po.sym} 540 0 1 0 {name=RS1_0 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 540 -20 0 1 {name=l6 sig_type=std_logic lab=avss}
N 360 0 510 0 {}
N 570 0 720 0 {}
C {devices/iopin.sym} 720 -140 0 1 {name=p3 lab=n2}
N 720 -140 720 60 {}
C {sky130_fd_pr/res_high_po.sym} 720 90 2 0 {name=RL2_0 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 740 90 0 1 {name=l7 sig_type=std_logic lab=avss}
C {sky130_fd_pr/res_high_po.sym} 720 150 2 0 {name=RL2_1 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 740 150 0 1 {name=l8 sig_type=std_logic lab=avss}
N 720 180 720 260 {}
C {sky130_fd_pr/res_high_po.sym} 900 0 1 0 {name=RS2_0 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 900 -20 0 1 {name=l9 sig_type=std_logic lab=avss}
N 720 0 870 0 {}
N 930 0 1080 0 {}
C {devices/iopin.sym} 1080 -140 0 1 {name=p4 lab=n3}
N 1080 -140 1080 60 {}
C {sky130_fd_pr/res_high_po.sym} 1080 90 2 0 {name=RL3_0 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1100 90 0 1 {name=l10 sig_type=std_logic lab=avss}
C {sky130_fd_pr/res_high_po.sym} 1080 150 2 0 {name=RL3_1 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1100 150 0 1 {name=l11 sig_type=std_logic lab=avss}
N 1080 180 1080 260 {}
C {sky130_fd_pr/res_high_po.sym} 1260 0 1 0 {name=RS3_0 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1260 -20 0 1 {name=l12 sig_type=std_logic lab=avss}
N 1080 0 1230 0 {}
N 1290 0 1440 0 {}
C {devices/iopin.sym} 1440 -140 0 1 {name=p5 lab=n4}
N 1440 -140 1440 60 {}
C {sky130_fd_pr/res_high_po.sym} 1440 90 2 0 {name=RT_0 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1460 90 0 1 {name=l13 sig_type=std_logic lab=avss}
N 1440 120 1440 260 {}
N 0 260 1440 260 {}
C {devices/iopin.sym} 0 260 0 1 {name=p6 lab=avss}
T {all 13 resistors are the same unit, 12.8 kohm; 2 R is two units in series} 0 290 0 0 0.25 0.25 {}
T {R-2R ladder: current into n0..n4 counts 1, 1/2, 1/4, 1/8, 1/16 at n0} -140 -255 0 0 0.5 0.5 {}
