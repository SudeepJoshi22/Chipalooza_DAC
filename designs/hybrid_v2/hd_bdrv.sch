v {xschem version=3.4.8 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
L 4 -280 -120 1320 -120 {}
L 4 1320 -120 1320 360 {}
L 4 -280 360 1320 360 {}
L 4 -280 -120 -280 360 {}
C {sky130_stdcells/buf_1.sym} 0 0 0 0 {name=xD1 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
C {sky130_stdcells/buf_1.sym} 200 0 0 0 {name=xD2 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
C {devices/ipin.sym} -120 0 0 0 {name=p1 lab=b}
N -120 0 -40 0 {}
N 40 0 160 0 {}
C {devices/lab_wire.sym} 100 0 0 0 {name=l1 sig_type=std_logic lab=b1}
C {hd_lat.sym} 440 10 0 0 {name=xL}
N 240 0 370 0 {}
C {devices/lab_wire.sym} 300 0 0 0 {name=l2 sig_type=std_logic lab=b2}
C {devices/lab_pin.sym} 440 -45 0 1 {name=l3 sig_type=std_logic lab=avdd}
C {devices/lab_pin.sym} 440 65 0 1 {name=l4 sig_type=std_logic lab=avss}
N 330 30 330 160 {}
N 330 160 -120 160 {}
N 330 30 370 30 {}
C {devices/ipin.sym} -120 160 0 0 {name=p2 lab=g}
C {sky130_stdcells/a21oi_1.sym} 760 0 0 0 {name=xG VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 510 0 600 0 {}
N 600 0 600 -40 {}
N 600 -40 680 -40 {}
C {devices/lab_wire.sym} 620 -40 0 0 {name=l5 sig_type=std_logic lab=y}
C {devices/lab_pin.sym} 680 0 0 0 {name=l6 sig_type=std_logic lab=avdd}
C {devices/lab_pin.sym} 680 40 0 0 {name=l7 sig_type=std_logic lab=avss}
C {sky130_stdcells/inv_1.sym} 1000 100 0 0 {name=xI VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 840 0 900 0 {}
N 900 0 1160 0 {}
C {devices/opin.sym} 1160 0 0 0 {name=p3 lab=sw}
N 900 0 900 100 {}
N 900 100 960 100 {}
N 1040 100 1160 100 {}
C {devices/opin.sym} 1160 100 0 0 {name=p4 lab=swb}
C {devices/iopin.sym} -120 240 0 1 {name=p5 lab=avdd}
C {devices/iopin.sym} -120 280 0 1 {name=p6 lab=avss}
T {Driver of a binary cell: latch + the same gates as in a unary cell} -260 -105 0 0 0.5 0.5 {}
