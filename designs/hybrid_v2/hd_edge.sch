v {xschem version=3.4.8 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
L 4 -260 -120 1180 -120 {}
L 4 1180 -120 1180 560 {}
L 4 -260 560 1180 560 {}
L 4 -260 -120 -260 560 {}
C {devices/ipin.sym} -100 0 0 0 {name=p1 lab=b}
C {sky130_stdcells/buf_1.sym} 0 0 0 0 {name=xD1 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N -100 0 -40 0 {}
N 40 0 110 0 {}
C {devices/lab_wire.sym} 60 0 0 0 {name=l1 sig_type=std_logic lab=b_1}
C {sky130_stdcells/buf_1.sym} 170 0 0 0 {name=xD2 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 110 0 130 0 {}
N 210 0 280 0 {}
C {devices/lab_wire.sym} 230 0 0 0 {name=l2 sig_type=std_logic lab=b_2}
C {sky130_stdcells/buf_1.sym} 340 0 0 0 {name=xD3 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 280 0 300 0 {}
N 380 0 450 0 {}
C {devices/lab_wire.sym} 400 0 0 0 {name=l3 sig_type=std_logic lab=b_3}
C {sky130_stdcells/buf_1.sym} 510 0 0 0 {name=xD4 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 450 0 470 0 {}
N 550 0 620 0 {}
C {devices/lab_wire.sym} 570 0 0 0 {name=l4 sig_type=std_logic lab=b_4}
C {sky130_stdcells/buf_1.sym} 680 0 0 0 {name=xD5 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 620 0 640 0 {}
N 720 0 790 0 {}
C {devices/lab_wire.sym} 740 0 0 0 {name=l5 sig_type=std_logic lab=b_5}
C {sky130_stdcells/buf_1.sym} 850 0 0 0 {name=xD6 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 790 0 810 0 {}
N 890 0 960 0 {}
C {devices/lab_wire.sym} 910 0 0 0 {name=l6 sig_type=std_logic lab=b_6}
C {sky130_stdcells/buf_1.sym} 0 140 0 0 {name=xD7 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
C {devices/lab_pin.sym} -100 140 0 0 {name=l7 sig_type=std_logic lab=b_6}
N -100 140 -40 140 {}
N 40 140 110 140 {}
C {devices/lab_wire.sym} 60 140 0 0 {name=l8 sig_type=std_logic lab=b_7}
C {sky130_stdcells/buf_1.sym} 170 140 0 0 {name=xD8 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 110 140 130 140 {}
N 210 140 280 140 {}
C {devices/lab_wire.sym} 230 140 0 0 {name=l9 sig_type=std_logic lab=b_8}
C {sky130_stdcells/buf_1.sym} 340 140 0 0 {name=xD9 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 280 140 300 140 {}
N 380 140 450 140 {}
C {devices/lab_wire.sym} 400 140 0 0 {name=l10 sig_type=std_logic lab=b_9}
C {sky130_stdcells/buf_1.sym} 510 140 0 0 {name=xD10 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 450 140 470 140 {}
N 550 140 620 140 {}
C {devices/lab_wire.sym} 570 140 0 0 {name=l11 sig_type=std_logic lab=b_10}
C {sky130_stdcells/buf_1.sym} 680 140 0 0 {name=xD11 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 620 140 640 140 {}
N 720 140 790 140 {}
C {devices/lab_wire.sym} 740 140 0 0 {name=l12 sig_type=std_logic lab=b_11}
C {sky130_stdcells/buf_1.sym} 850 140 0 0 {name=xDQ VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 790 140 810 140 {}
N 890 140 960 140 {}
C {devices/opin.sym} 960 140 0 0 {name=p2 lab=q}
C {sky130_stdcells/xor2_1.sym} 0 320 0 0 {name=xX VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N -130 300 -60 300 {}
C {devices/lab_pin.sym} -130 300 0 0 {name=l13 sig_type=std_logic lab=b}
N -130 340 -60 340 {}
C {devices/lab_pin.sym} -130 340 0 0 {name=l14 sig_type=std_logic lab=q}
N 60 320 130 320 {}
C {devices/opin.sym} 130 320 0 0 {name=p3 lab=e}
C {devices/iopin.sym} -100 440 0 1 {name=p4 lab=avdd}
C {devices/iopin.sym} -100 480 0 1 {name=p5 lab=avss}
T {Delays one bit (b to q); e is a pulse at every edge of b} -240 -105 0 0 0.5 0.5 {}
