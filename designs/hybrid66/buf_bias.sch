v {xschem version=3.4.8 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
L 4 -300 -380 880 -380 {}
L 4 880 -380 880 400 {}
L 4 -300 400 880 400 {}
L 4 -300 -380 -300 400 {}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 0 200 0 0 {name=M1 L=2 W=4 nf=1 mult=4 model=nfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd="'0.29 / W'" nrs="'0.29 / W'" sa=0 sb=0 sd=0}
N 20 200 20 230 {}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 200 200 0 0 {name=M2 L=2 W=4 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd="'0.29 / W'" nrs="'0.29 / W'" sa=0 sb=0 sd=0}
N 220 200 220 230 {}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 400 200 0 0 {name=M3 L=2 W=4 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd="'0.29 / W'" nrs="'0.29 / W'" sa=0 sb=0 sd=0}
N 420 200 420 230 {}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 600 200 0 0 {name=M4 L=4 W=1 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd="'0.29 / W'" nrs="'0.29 / W'" sa=0 sb=0 sd=0}
N 620 200 620 230 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 200 -100 0 0 {name=M5 L=8 W=4 nf=1 mult=12 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd="'0.29 / W'" nrs="'0.29 / W'" sa=0 sb=0 sd=0}
N 220 -100 220 -130 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 400 -100 0 0 {name=M6 L=4 W=2 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd="'0.29 / W'" nrs="'0.29 / W'" sa=0 sb=0 sd=0}
N 420 -100 420 -130 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 600 -100 0 0 {name=M7 L=8 W=4 nf=1 mult=12 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd="'0.29 / W'" nrs="'0.29 / W'" sa=0 sb=0 sd=0}
N 620 -100 620 -130 {}
N 20 -260 620 -260 {}
C {devices/iopin.sym} 20 -260 0 1 {name=p1 lab=vdd}
N 20 340 620 340 {}
C {devices/iopin.sym} 20 340 0 1 {name=p2 lab=vss}
N 220 -130 220 -260 {}
N 420 -130 420 -260 {}
N 620 -130 620 -260 {}
N 20 230 20 340 {}
N 220 230 220 340 {}
N 420 230 420 340 {}
N 620 230 620 340 {}
N -160 140 20 140 {}
N 20 140 20 170 {}
C {devices/ipin.sym} -160 140 0 0 {name=p3 lab=ibias}
N -40 140 -40 280 {}
N -40 280 380 280 {}
N -40 200 -20 200 {}
N 180 200 180 280 {}
N 380 200 380 280 {}
T {the ibias pin is also the NMOS bias line of the buffers} -280 80 0 0 0.2 0.2 {}
N 220 -70 220 170 {}
N 220 -40 160 -40 {}
N 160 -40 160 -180 {}
N 160 -180 760 -180 {}
N 160 -100 180 -100 {}
N 560 -180 560 -100 {}
N 560 -100 580 -100 {}
C {devices/opin.sym} 760 -180 0 0 {name=p4 lab=vbp1}
N 420 -70 420 170 {}
N 420 -40 360 -40 {}
N 360 -40 360 -100 {}
N 360 -100 380 -100 {}
N 420 40 760 40 {}
C {devices/opin.sym} 760 40 0 0 {name=p5 lab=vbp2}
N 620 -70 620 170 {}
N 620 140 560 140 {}
N 560 140 560 200 {}
N 560 200 580 200 {}
N 620 100 760 100 {}
C {devices/opin.sym} 760 100 0 0 {name=p6 lab=vbn2}
T {Bias for buf_inner: 10 uA in, 2.5 uA per branch} -280 -365 0 0 0.5 0.5 {}
