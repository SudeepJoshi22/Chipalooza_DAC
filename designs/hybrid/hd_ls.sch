v {xschem version=3.4.8 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
L 4 -300 -180 700 -180 {}
L 4 700 -180 700 230 {}
L 4 -300 230 700 230 {}
L 4 -300 -180 -300 230 {}
C {lsbuflv2hv_1.sym} 0 0 0 0 {name=xL LVPWR=dvdd VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
C {sky130_stdcells/inv_2.sym} 200 0 0 0 {name=xI1 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
C {sky130_stdcells/inv_2.sym} 420 0 0 0 {name=xI2 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N -160 0 -40 0 {}
C {devices/ipin.sym} -160 0 0 0 {name=p1 lab=d}
N 40 0 160 0 {}
C {devices/lab_wire.sym} 90 0 0 0 {name=l1 sig_type=std_logic lab=x}
N 240 0 380 0 {}
N 460 0 560 0 {}
C {devices/opin.sym} 560 0 0 0 {name=p2 lab=q}
N 310 0 310 100 {}
N 310 100 560 100 {}
C {devices/opin.sym} 560 100 0 0 {name=p3 lab=qb}
C {devices/iopin.sym} -160 100 0 1 {name=p4 lab=avdd}
C {devices/iopin.sym} -160 140 0 1 {name=p5 lab=dvdd}
C {devices/iopin.sym} -160 180 0 1 {name=p6 lab=avss}
T {Level shifter 1.8 V to 3.3 V, both polarities} -280 -165 0 0 0.5 0.5 {}
