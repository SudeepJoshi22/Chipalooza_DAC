v {xschem version=3.4.8 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
L 4 -320 -120 1180 -120 {}
L 4 1180 -120 1180 620 {}
L 4 -320 620 1180 620 {}
L 4 -320 -120 -320 620 {}
C {devices/ipin.sym} -160 0 0 0 {name=p1 lab=x}
C {sky130_stdcells/buf_1.sym} 0 0 0 0 {name=xDx1_0 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N -160 0 -40 0 {}
N 40 0 110 0 {}
C {devices/lab_wire.sym} 70 0 0 0 {name=l1 sig_type=std_logic lab=x_t1_0}
C {sky130_stdcells/buf_1.sym} 170 0 0 0 {name=xDx1_1 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 110 0 130 0 {}
N 210 0 280 0 {}
C {devices/lab_wire.sym} 240 0 0 0 {name=l2 sig_type=std_logic lab=x_t1_1}
C {sky130_stdcells/buf_1.sym} 340 0 0 0 {name=xDx1_2 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 280 0 300 0 {}
N 380 0 450 0 {}
C {devices/lab_wire.sym} 410 0 0 0 {name=l3 sig_type=std_logic lab=x_t1}
C {sky130_stdcells/buf_1.sym} 510 0 0 0 {name=xDx2_0 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 450 0 470 0 {}
N 550 0 620 0 {}
C {devices/lab_wire.sym} 580 0 0 0 {name=l4 sig_type=std_logic lab=x_t2_0}
C {sky130_stdcells/buf_1.sym} 680 0 0 0 {name=xDx2_1 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 620 0 640 0 {}
N 720 0 790 0 {}
C {devices/lab_wire.sym} 750 0 0 0 {name=l5 sig_type=std_logic lab=x_t2_1}
C {sky130_stdcells/buf_1.sym} 850 0 0 0 {name=xDx2_2 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 790 0 810 0 {}
N 890 0 960 0 {}
C {devices/lab_wire.sym} 920 0 0 0 {name=l6 sig_type=std_logic lab=x_t2}
C {sky130_stdcells/and2_1.sym} 0 180 0 0 {name=xA VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N -130 160 -60 160 {}
C {devices/lab_pin.sym} -130 160 0 0 {name=l7 sig_type=std_logic lab=x}
N -130 200 -60 200 {}
C {devices/lab_pin.sym} -130 200 0 0 {name=l8 sig_type=std_logic lab=x_t1}
N 60 180 130 180 {}
C {devices/lab_pin.sym} 130 180 0 1 {name=l9 sig_type=std_logic lab=y}
C {sky130_stdcells/or2_1.sym} 0 340 0 0 {name=xO VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N -130 320 -60 320 {}
C {devices/lab_pin.sym} -130 320 0 0 {name=l10 sig_type=std_logic lab=x}
N -130 360 -60 360 {}
C {devices/lab_pin.sym} -130 360 0 0 {name=l11 sig_type=std_logic lab=x_t1}
N 60 340 130 340 {}
C {devices/lab_pin.sym} 130 340 0 1 {name=l12 sig_type=std_logic lab=z}
C {sky130_stdcells/a21o_1.sym} 520 260 0 0 {name=xM VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 390 220 440 220 {}
C {devices/lab_pin.sym} 390 220 0 0 {name=l13 sig_type=std_logic lab=z}
N 390 260 440 260 {}
C {devices/lab_pin.sym} 390 260 0 0 {name=l14 sig_type=std_logic lab=x_t2}
N 390 300 440 300 {}
C {devices/lab_pin.sym} 390 300 0 0 {name=l15 sig_type=std_logic lab=y}
N 600 260 650 260 {}
C {devices/opin.sym} 650 260 0 0 {name=p2 lab=q}
C {devices/iopin.sym} -160 480 0 1 {name=p3 lab=avdd}
C {devices/iopin.sym} -160 520 0 1 {name=p4 lab=avss}
T {Pulse filter: majority of x now, 1 and 2 steps ago} -300 -105 0 0 0.5 0.5 {}
