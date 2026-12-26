v {xschem version=3.4.8 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
L 4 -240 -260 320 -260 {}
L 4 320 -260 320 220 {}
L 4 -240 220 320 220 {}
L 4 -240 -260 -240 220 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 0 -80 0 0 {name=M1 L=0.5 W=1 nf=1 mult=100 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd="'0.29 / W'" nrs="'0.29 / W'" sa=0 sb=0 sd=0}
N 20 -80 110 -80 {}
C {devices/lab_pin.sym} 110 -80 0 1 {name=l1 sig_type=std_logic lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 0 80 0 0 {name=M2 L=0.5 W=0.65 nf=1 mult=100 model=nfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd="'0.29 / W'" nrs="'0.29 / W'" sa=0 sb=0 sd=0}
N 20 80 110 80 {}
C {devices/lab_pin.sym} 110 80 0 1 {name=l2 sig_type=std_logic lab=vss}
N -20 -80 -120 -80 {}
C {devices/ipin.sym} -120 -80 0 0 {name=p1 lab=enab}
N -20 80 -120 80 {}
C {devices/ipin.sym} -120 80 0 0 {name=p2 lab=ena}
N 20 -50 20 50 {}
N 20 0 -120 0 {}
C {devices/iopin.sym} -120 0 0 1 {name=p3 lab=in}
N 20 -110 20 -140 {}
N 20 -140 160 -140 {}
N 160 -140 160 140 {}
N 160 140 20 140 {}
N 20 140 20 110 {}
N 160 0 220 0 {}
C {devices/iopin.sym} 220 0 0 0 {name=p4 lab=out}
C {devices/iopin.sym} -120 -160 0 1 {name=p5 lab=vdd}
C {devices/iopin.sym} -120 160 0 1 {name=p6 lab=vss}
T {Switch: 100 x 8-bit passtrans} -220 -245 0 0 0.5 0.5 {}
