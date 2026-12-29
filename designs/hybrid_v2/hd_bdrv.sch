v {xschem version=3.4.8 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
L 4 -320 -120 1980 -120 {}
L 4 1980 -120 1980 260 {}
L 4 -320 260 1980 260 {}
L 4 -320 -120 -320 260 {}
C {devices/ipin.sym} -160 0 0 0 {name=p1 lab=b}
C {sky130_stdcells/buf_1.sym} 0 0 0 0 {name=xDb1_0 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N -160 0 -40 0 {}
N 40 0 110 0 {}
C {devices/lab_wire.sym} 70 0 0 0 {name=l1 sig_type=std_logic lab=b_t1_0}
C {sky130_stdcells/buf_1.sym} 170 0 0 0 {name=xDb1_1 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 110 0 130 0 {}
N 210 0 280 0 {}
C {devices/lab_wire.sym} 240 0 0 0 {name=l2 sig_type=std_logic lab=b_t1_1}
C {sky130_stdcells/buf_1.sym} 340 0 0 0 {name=xDb1_2 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 280 0 300 0 {}
N 380 0 450 0 {}
C {devices/lab_wire.sym} 410 0 0 0 {name=l3 sig_type=std_logic lab=b_t1}
C {sky130_stdcells/buf_1.sym} 510 0 0 0 {name=xDb2_0 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 450 0 470 0 {}
N 550 0 620 0 {}
C {devices/lab_wire.sym} 580 0 0 0 {name=l4 sig_type=std_logic lab=b_t2_0}
C {sky130_stdcells/buf_1.sym} 680 0 0 0 {name=xDb2_1 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 620 0 640 0 {}
N 720 0 790 0 {}
C {devices/lab_wire.sym} 750 0 0 0 {name=l5 sig_type=std_logic lab=b_t2_1}
C {sky130_stdcells/buf_1.sym} 850 0 0 0 {name=xDb2_2 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 790 0 810 0 {}
N 890 0 960 0 {}
C {devices/lab_wire.sym} 920 0 0 0 {name=l6 sig_type=std_logic lab=b_t2}
C {sky130_stdcells/buf_1.sym} 1020 0 0 0 {name=xB1 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
C {sky130_stdcells/buf_4.sym} 1190 0 0 0 {name=xB2 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 960 0 980 0 {}
N 1060 0 1150 0 {}
C {devices/lab_wire.sym} 1100 0 0 0 {name=l7 sig_type=std_logic lab=x}
C {sky130_stdcells/a21oi_1.sym} 1420 0 0 0 {name=xG VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 1230 0 1280 0 {}
N 1280 0 1280 -40 {}
N 1280 -40 1340 -40 {}
C {devices/lab_wire.sym} 1300 -40 0 0 {name=l8 sig_type=std_logic lab=y}
C {devices/lab_pin.sym} 1340 0 0 0 {name=l9 sig_type=std_logic lab=avdd}
C {devices/lab_pin.sym} 1340 40 0 0 {name=l10 sig_type=std_logic lab=avss}
C {sky130_stdcells/inv_1.sym} 1660 100 0 0 {name=xI VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 1500 0 1560 0 {}
N 1560 0 1820 0 {}
C {devices/opin.sym} 1820 0 0 0 {name=p2 lab=sw}
N 1560 0 1560 100 {}
N 1560 100 1620 100 {}
N 1700 100 1820 100 {}
C {devices/opin.sym} 1820 100 0 0 {name=p3 lab=swb}
C {devices/iopin.sym} -160 140 0 1 {name=p4 lab=avdd}
C {devices/iopin.sym} -160 180 0 1 {name=p5 lab=avss}
T {Driver of a binary cell: same delay as the path decoder + unary cell} -300 -105 0 0 0.5 0.5 {}
