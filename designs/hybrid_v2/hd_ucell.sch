v {xschem version=3.4.8 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
L 4 -340 -350 940 -350 {}
L 4 940 -350 940 250 {}
L 4 -340 250 940 250 {}
L 4 -340 -350 -340 250 {}
C {sky130_stdcells/a21oi_1.sym} 0 0 0 0 {name=xG VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
C {sky130_stdcells/inv_1.sym} 280 60 0 0 {name=xI VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
C {cs_cell.sym} 580 30 0 0 {name=xC nu=4}
N -200 -40 -80 -40 {}
C {devices/ipin.sym} -200 -40 0 0 {name=p1 lab=r0}
N -200 0 -80 0 {}
C {devices/ipin.sym} -200 0 0 0 {name=p2 lab=c}
N -200 40 -80 40 {}
C {devices/ipin.sym} -200 40 0 0 {name=p3 lab=r1}
N 80 0 480 0 {}
C {devices/lab_wire.sym} 120 0 0 0 {name=l1 sig_type=std_logic lab=swn}
N 180 0 180 60 {}
N 180 60 240 60 {}
N 320 60 480 60 {}
C {devices/lab_wire.sym} 380 60 0 0 {name=l2 sig_type=std_logic lab=swp}
N 530 -60 530 -140 {}
N 530 -140 -200 -140 {}
C {devices/iopin.sym} -200 -140 0 1 {name=p4 lab=avdd}
N 580 -60 580 -180 {}
N 580 -180 -200 -180 {}
C {devices/ipin.sym} -200 -180 0 0 {name=p5 lab=vbp}
N 630 -60 630 -220 {}
N 630 -220 -200 -220 {}
C {devices/ipin.sym} -200 -220 0 0 {name=p6 lab=vcp}
N 680 0 800 0 {}
C {devices/opin.sym} 800 0 0 0 {name=p7 lab=core}
N 680 60 720 60 {}
N 720 60 720 180 {}
N 720 180 -200 180 {}
C {devices/iopin.sym} -200 180 0 1 {name=p8 lab=avss}
T {Unary cell (64 LSB): on when r1 OR (r0 AND c)} -320 -335 0 0 0.5 0.5 {}
