v {xschem version=3.4.8 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
L 4 -420 -540 1120 -540 {}
L 4 1120 -540 1120 400 {}
L 4 -420 400 1120 400 {}
L 4 -420 -540 -420 400 {}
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
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 200 -100 0 0 {name=M5 L=8 W=4 nf=1 mult=4 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd="'0.29 / W'" nrs="'0.29 / W'" sa=0 sb=0 sd=0}
N 220 -100 220 -130 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 400 -100 0 0 {name=M6 L=4 W=2 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd="'0.29 / W'" nrs="'0.29 / W'" sa=0 sb=0 sd=0}
N 420 -100 420 -130 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 600 -100 0 0 {name=M7 L=8 W=4 nf=1 mult=4 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd="'0.29 / W'" nrs="'0.29 / W'" sa=0 sb=0 sd=0}
N 620 -100 620 -130 {}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} -140 240 0 0 {name=M8 L=0.5 W=4 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd="'0.29 / W'" nrs="'0.29 / W'" sa=0 sb=0 sd=0}
N -120 240 -120 270 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 700 -300 0 0 {name=M9 L=0.5 W=4 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd="'0.29 / W'" nrs="'0.29 / W'" sa=0 sb=0 sd=0}
N 720 -300 720 -330 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 860 -60 0 0 {name=M10 L=0.5 W=4 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd="'0.29 / W'" nrs="'0.29 / W'" sa=0 sb=0 sd=0}
N 880 -60 880 -90 {}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 860 200 0 0 {name=M11 L=0.5 W=4 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd="'0.29 / W'" nrs="'0.29 / W'" sa=0 sb=0 sd=0}
N 880 200 880 230 {}
N 120 -420 880 -420 {}
C {devices/iopin.sym} 120 -420 0 1 {name=p1 lab=vdd}
N -120 340 880 340 {}
C {devices/iopin.sym} -120 340 0 1 {name=p2 lab=vss}
N 220 -130 220 -420 {}
N 420 -130 420 -420 {}
N 620 -130 620 -420 {}
N 720 -330 720 -420 {}
N 880 -90 880 -420 {}
N 20 230 20 340 {}
N 220 230 220 340 {}
N 420 230 420 340 {}
N 620 230 620 340 {}
N -120 270 -120 340 {}
N 880 230 880 340 {}
N -240 140 20 140 {}
N 20 140 20 170 {}
C {devices/ipin.sym} -240 140 0 0 {name=p3 lab=ibias}
N -120 210 -120 140 {}
N -40 140 -40 280 {}
N -40 280 380 280 {}
N -40 200 -20 200 {}
N 180 200 180 280 {}
N 380 200 380 280 {}
N 220 -70 220 170 {}
N 220 -40 160 -40 {}
N 160 -40 160 -180 {}
N 160 -180 1000 -180 {}
N 160 -100 180 -100 {}
N 560 -180 560 -100 {}
N 560 -100 580 -100 {}
C {devices/opin.sym} 1000 -180 0 0 {name=p4 lab=vbp1}
N 720 -270 720 -180 {}
N 420 -70 420 170 {}
N 420 -40 360 -40 {}
N 360 -40 360 -100 {}
N 360 -100 380 -100 {}
N 420 40 1000 40 {}
C {devices/opin.sym} 1000 40 0 0 {name=p5 lab=vbp2}
N 880 -30 880 40 {}
N 620 -70 620 170 {}
N 620 140 560 140 {}
N 560 140 560 200 {}
N 560 200 580 200 {}
N 620 100 1000 100 {}
C {devices/opin.sym} 1000 100 0 0 {name=p6 lab=vbn2}
N 880 170 880 100 {}
C {devices/lab_pin.sym} -160 240 0 0 {name=l1 sig_type=std_logic lab=enb}
C {devices/lab_pin.sym} 680 -300 0 0 {name=l2 sig_type=std_logic lab=en}
C {devices/lab_pin.sym} 840 -60 0 0 {name=l3 sig_type=std_logic lab=en}
C {devices/lab_pin.sym} 840 200 0 0 {name=l4 sig_type=std_logic lab=enb}
C {devices/ipin.sym} -240 -100 0 0 {name=p7 lab=en}
C {devices/ipin.sym} -240 -60 0 0 {name=p8 lab=enb}
T {ibias is also the NMOS bias line of out_buffer} -300 70 0 0 0.2 0.2 {}
T {Bias for out_buffer: 10 uA in, 2.5 uA per branch; en = 0 pulls every bias line to its off level} -400 -525 0 0 0.5 0.5 {}
