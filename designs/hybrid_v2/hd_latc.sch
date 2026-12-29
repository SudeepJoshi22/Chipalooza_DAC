v {xschem version=3.4.8 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
L 4 -300 -120 900 -120 {}
L 4 900 -120 900 320 {}
L 4 -300 320 900 320 {}
L 4 -300 -120 -300 320 {}
C {sky130_stdcells/dlxtp_1.sym} 0 0 0 0 {name=xL VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N -160 -10 -90 -10 {}
C {devices/ipin.sym} -160 -10 0 0 {name=p1 lab=d}
N -160 10 -90 10 {}
C {devices/ipin.sym} -160 10 0 0 {name=p2 lab=g}
C {sky130_stdcells/buf_4.sym} 300 -10 0 0 {name=xB VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 90 -10 260 -10 {}
C {devices/lab_wire.sym} 140 -10 0 0 {name=l1 sig_type=std_logic lab=x}
N 340 -10 460 -10 {}
C {devices/opin.sym} 460 -10 0 0 {name=p3 lab=q}
C {sky130_stdcells/inv_4.sym} 300 130 0 0 {name=xI VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 190 -10 190 130 {}
N 190 130 260 130 {}
N 340 130 460 130 {}
C {devices/opin.sym} 460 130 0 0 {name=p4 lab=qb}
C {devices/iopin.sym} -160 180 0 1 {name=p5 lab=avdd}
C {devices/iopin.sym} -160 220 0 1 {name=p6 lab=avss}
T {Column latch with both polarities (qb drives the backward rows)} -280 -105 0 0 0.5 0.5 {}
