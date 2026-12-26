v {xschem version=3.4.8 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
L 4 -240 -300 800 -300 {}
L 4 800 -300 800 190 {}
L 4 -240 190 800 190 {}
L 4 -240 -300 -240 190 {}
C {tg_x20.sym} 500 0 0 0 {name=x1}
C {devices/lab_pin.sym} 540 -40 0 1 {name=l1 sig_type=std_logic lab=vdd}
C {devices/lab_pin.sym} 540 40 0 1 {name=l2 sig_type=std_logic lab=vss}
N -100 0 440 0 {}
C {devices/iopin.sym} -100 0 0 1 {name=p1 lab=tap}
N 560 0 680 0 {}
C {devices/iopin.sym} 680 0 0 0 {name=p2 lab=a}
C {sky130_stdcells/nand2_1.sym} 60 -140 0 0 {name=x2 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
C {sky130_stdcells/inv_2.sym} 260 -140 0 0 {name=x3 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
N -100 -160 0 -160 {}
C {devices/ipin.sym} -100 -160 0 0 {name=p3 lab=selp}
N -100 -120 0 -120 {}
C {devices/ipin.sym} -100 -120 0 0 {name=p4 lab=s0}
N 120 -140 220 -140 {}
N 170 -140 170 -190 {}
N 170 -190 500 -190 {}
N 500 -190 500 -40 {}
N 300 -140 360 -140 {}
N 360 -140 360 80 {}
N 360 80 500 80 {}
N 500 80 500 40 {}
C {devices/iopin.sym} -100 100 0 1 {name=p5 lab=vdd}
C {devices/iopin.sym} -100 140 0 1 {name=p6 lab=vss}
T {Top tap (even) of the string: used only in the last segment} -220 -285 0 0 0.5 0.5 {}
