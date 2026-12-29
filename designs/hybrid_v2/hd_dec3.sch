v {xschem version=3.4.8 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
L 4 -240 -120 760 -120 {}
L 4 760 -120 760 1290 {}
L 4 -240 1290 760 1290 {}
L 4 -240 -120 -240 1290 {}
C {sky130_stdcells/or3_1.sym} 280 160 0 0 {name=xG1 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
C {sky130_stdcells/buf_4.sym} 480 160 0 0 {name=xB1 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 0 120 220 120 {}
N 40 160 220 160 {}
N 80 200 220 200 {}
N 340 160 440 160 {}
C {devices/lab_wire.sym} 400 160 0 0 {name=l1 sig_type=std_logic lab=x1}
N 520 160 620 160 {}
C {devices/opin.sym} 620 160 0 0 {name=p1 lab=t1}
C {sky130_stdcells/or2_1.sym} 280 320 0 0 {name=xG2 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
C {sky130_stdcells/buf_4.sym} 480 320 0 0 {name=xB2 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 0 300 220 300 {}
N 40 340 220 340 {}
N 340 320 440 320 {}
C {devices/lab_wire.sym} 400 320 0 0 {name=l2 sig_type=std_logic lab=x2}
N 520 320 620 320 {}
C {devices/opin.sym} 620 320 0 0 {name=p2 lab=t2}
C {sky130_stdcells/a21o_1.sym} 280 480 0 0 {name=xG3 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
C {sky130_stdcells/buf_4.sym} 480 480 0 0 {name=xB3 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 40 440 200 440 {}
N 80 480 200 480 {}
N 0 520 200 520 {}
N 360 480 440 480 {}
C {devices/lab_wire.sym} 400 480 0 0 {name=l3 sig_type=std_logic lab=x3}
N 520 480 620 480 {}
C {devices/opin.sym} 620 480 0 0 {name=p3 lab=t3}
C {sky130_stdcells/buf_1.sym} 280 640 0 0 {name=xG4 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
C {sky130_stdcells/buf_4.sym} 480 640 0 0 {name=xB4 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 0 640 240 640 {}
N 320 640 440 640 {}
C {devices/lab_wire.sym} 400 640 0 0 {name=l4 sig_type=std_logic lab=x4}
N 520 640 620 640 {}
C {devices/opin.sym} 620 640 0 0 {name=p4 lab=t4}
C {sky130_stdcells/o21a_1.sym} 280 800 0 0 {name=xG5 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
C {sky130_stdcells/buf_4.sym} 480 800 0 0 {name=xB5 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 40 760 200 760 {}
N 80 800 200 800 {}
N 0 840 200 840 {}
N 360 800 440 800 {}
C {devices/lab_wire.sym} 400 800 0 0 {name=l5 sig_type=std_logic lab=x5}
N 520 800 620 800 {}
C {devices/opin.sym} 620 800 0 0 {name=p5 lab=t5}
C {sky130_stdcells/and2_1.sym} 280 960 0 0 {name=xG6 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
C {sky130_stdcells/buf_4.sym} 480 960 0 0 {name=xB6 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 0 940 220 940 {}
N 40 980 220 980 {}
N 340 960 440 960 {}
C {devices/lab_wire.sym} 400 960 0 0 {name=l6 sig_type=std_logic lab=x6}
N 520 960 620 960 {}
C {devices/opin.sym} 620 960 0 0 {name=p6 lab=t6}
C {sky130_stdcells/and3_1.sym} 280 1120 0 0 {name=xG7 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
C {sky130_stdcells/buf_4.sym} 480 1120 0 0 {name=xB7 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 0 1080 220 1080 {}
N 40 1120 220 1120 {}
N 80 1160 220 1160 {}
N 340 1120 440 1120 {}
C {devices/lab_wire.sym} 400 1120 0 0 {name=l7 sig_type=std_logic lab=x7}
N 520 1120 620 1120 {}
C {devices/opin.sym} 620 1120 0 0 {name=p7 lab=t7}
C {devices/ipin.sym} -120 0 0 0 {name=p8 lab=a}
N -120 0 0 0 {}
N 0 0 0 1080 {}
C {devices/ipin.sym} -120 30 0 0 {name=p9 lab=b}
N -120 30 40 30 {}
N 40 30 40 1120 {}
C {devices/ipin.sym} -120 60 0 0 {name=p10 lab=c}
N -120 60 80 60 {}
N 80 60 80 1160 {}
C {devices/iopin.sym} -120 1200 0 1 {name=p11 lab=avdd}
C {devices/iopin.sym} -120 1240 0 1 {name=p12 lab=avss}
T {3 bits to 7 lines: t<j> high when (a b c) >= j} -220 -105 0 0 0.5 0.5 {}
