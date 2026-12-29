v {xschem version=3.4.8 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
L 4 -320 -120 1180 -120 {}
L 4 1180 -120 1180 800 {}
L 4 -320 800 1180 800 {}
L 4 -320 -120 -320 800 {}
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
C {sky130_stdcells/and2_1.sym} 0 180 0 0 {name=xA VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N -130 160 -60 160 {}
C {devices/lab_pin.sym} -130 160 0 0 {name=l4 sig_type=std_logic lab=x}
N -130 200 -60 200 {}
C {devices/lab_pin.sym} -130 200 0 0 {name=l5 sig_type=std_logic lab=x_t1}
N 60 180 130 180 {}
C {devices/lab_pin.sym} 130 180 0 1 {name=l6 sig_type=std_logic lab=y}
C {devices/lab_pin.sym} -160 360 0 0 {name=l7 sig_type=std_logic lab=y}
C {sky130_stdcells/buf_1.sym} 0 360 0 0 {name=xDy1_0 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N -160 360 -40 360 {}
N 40 360 110 360 {}
C {devices/lab_wire.sym} 70 360 0 0 {name=l8 sig_type=std_logic lab=y_t1_0}
C {sky130_stdcells/buf_1.sym} 170 360 0 0 {name=xDy1_1 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 110 360 130 360 {}
N 210 360 280 360 {}
C {devices/lab_wire.sym} 240 360 0 0 {name=l9 sig_type=std_logic lab=y_t1_1}
C {sky130_stdcells/buf_1.sym} 340 360 0 0 {name=xDy1_2 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 280 360 300 360 {}
N 380 360 450 360 {}
C {devices/lab_wire.sym} 410 360 0 0 {name=l10 sig_type=std_logic lab=y_t1}
C {sky130_stdcells/buf_1.sym} 510 360 0 0 {name=xDy2_0 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 450 360 470 360 {}
N 550 360 620 360 {}
C {devices/lab_wire.sym} 580 360 0 0 {name=l11 sig_type=std_logic lab=y_t2_0}
C {sky130_stdcells/buf_1.sym} 680 360 0 0 {name=xDy2_1 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 620 360 640 360 {}
N 720 360 790 360 {}
C {devices/lab_wire.sym} 750 360 0 0 {name=l12 sig_type=std_logic lab=y_t2_1}
C {sky130_stdcells/buf_1.sym} 850 360 0 0 {name=xDy2_2 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 790 360 810 360 {}
N 890 360 960 360 {}
C {devices/lab_wire.sym} 920 360 0 0 {name=l13 sig_type=std_logic lab=y_t2}
C {sky130_stdcells/or2_1.sym} 0 540 0 0 {name=xO VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N -130 520 -60 520 {}
C {devices/lab_pin.sym} -130 520 0 0 {name=l14 sig_type=std_logic lab=y}
N -130 560 -60 560 {}
C {devices/lab_pin.sym} -130 560 0 0 {name=l15 sig_type=std_logic lab=y_t2}
N 60 540 130 540 {}
C {devices/opin.sym} 130 540 0 0 {name=p2 lab=q}
C {devices/iopin.sym} -160 680 0 1 {name=p3 lab=avdd}
C {devices/iopin.sym} -160 720 0 1 {name=p4 lab=avss}
T {Pulse filter: removes pulses shorter than one delay step (3 buffers), high or low} -300 -105 0 0 0.5 0.5 {}
