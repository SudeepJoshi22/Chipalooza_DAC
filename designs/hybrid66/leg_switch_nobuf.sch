v {xschem version=3.4.8 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
L 4 -320 -320 940 -320 {}
L 4 940 -320 940 270 {}
L 4 -320 270 940 270 {}
L 4 -320 -320 -320 270 {}
C {sky130_stdcells/xor2_1.sym} 0 0 0 0 {name=x1 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
C {sky130_stdcells/inv_4.sym} 200 0 0 0 {name=x2 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
N -180 -20 -60 -20 {}
C {devices/ipin.sym} -180 -20 0 0 {name=p1 lab=d}
N -180 20 -60 20 {}
C {devices/ipin.sym} -180 20 0 0 {name=p2 lab=s0}
N 60 0 160 0 {}
C {tg_x4.sym} 600 -120 0 0 {name=x3}
C {tg_x4.sym} 600 120 0 0 {name=x4}
C {devices/lab_pin.sym} 640 -160 0 1 {name=l1 sig_type=std_logic lab=vdd}
C {devices/lab_pin.sym} 640 -80 0 1 {name=l2 sig_type=std_logic lab=vss}
C {devices/lab_pin.sym} 640 80 0 1 {name=l3 sig_type=std_logic lab=vdd}
C {devices/lab_pin.sym} 640 160 0 1 {name=l4 sig_type=std_logic lab=vss}
N 110 0 110 -200 {}
N 110 -200 600 -200 {}
N 600 -200 600 -160 {}
N 110 0 110 200 {}
N 110 200 600 200 {}
N 600 200 600 160 {}
N 240 0 420 0 {}
N 420 -60 420 60 {}
N 420 -60 600 -60 {}
N 600 -60 600 -80 {}
N 420 60 600 60 {}
N 600 60 600 80 {}
C {devices/lab_wire.sym} 120 0 0 0 {name=l5 sig_type=std_logic lab=c}
C {devices/lab_wire.sym} 300 0 0 0 {name=l6 sig_type=std_logic lab=cb}
N 480 -120 540 -120 {}
C {devices/iopin.sym} 480 -120 0 1 {name=p3 lab=a}
N 480 120 540 120 {}
C {devices/iopin.sym} 480 120 0 1 {name=p4 lab=b}
N 660 -120 760 -120 {}
N 760 -120 760 120 {}
N 760 120 660 120 {}
N 760 0 820 0 {}
C {devices/iopin.sym} 820 0 0 0 {name=p5 lab=leg}
C {devices/iopin.sym} -180 120 0 1 {name=p6 lab=vdd}
C {devices/iopin.sym} -180 160 0 1 {name=p7 lab=vss}
T {Ladder leg switch with role swap: leg = a when (d xor s0) = 0, else b} -300 -305 0 0 0.5 0.5 {}
