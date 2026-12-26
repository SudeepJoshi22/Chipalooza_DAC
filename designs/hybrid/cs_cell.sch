v {xschem version=3.4.8 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
L 4 -400 -220 900 -220 {}
L 4 900 -220 900 660 {}
L 4 -400 660 900 660 {}
L 4 -400 -220 -400 660 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 0 0 0 0 {name=S1 L=20 W=2.4 nf=1 mult="'nu'" model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 20 0 20 -30 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 0 160 0 0 {name=S2 L=20 W=2.4 nf=1 mult="'nu'" model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 20 160 110 160 {}
C {devices/lab_pin.sym} 110 160 0 1 {name=l1 sig_type=std_logic lab=avdd}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 0 320 0 0 {name=C L=1 W=2 nf=1 mult="'nu'" model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 20 320 110 320 {}
C {devices/lab_pin.sym} 110 320 0 1 {name=l2 sig_type=std_logic lab=avdd}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} -120 480 0 0 {name=A L=0.5 W=1 nf=1 mult="'nu'" model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 160 480 0 1 {name=B L=0.5 W=1 nf=1 mult="'nu'" model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 20 -100 20 -30 {}
C {devices/iopin.sym} 20 -100 0 1 {name=p1 lab=avdd}
N 20 30 20 130 {}
C {devices/lab_wire.sym} 20 80 0 0 {name=l3 sig_type=std_logic lab=x1}
N 20 190 20 290 {}
C {devices/lab_wire.sym} 20 240 0 0 {name=l4 sig_type=std_logic lab=x2}
N -240 0 -20 0 {}
C {devices/ipin.sym} -240 0 0 0 {name=p2 lab=vbp}
N -80 0 -80 160 {}
N -80 160 -20 160 {}
N -240 320 -20 320 {}
C {devices/ipin.sym} -240 320 0 0 {name=p3 lab=vcp}
N 20 350 20 410 {}
N -100 450 -100 410 {}
N -100 410 140 410 {}
N 140 410 140 450 {}
C {devices/lab_wire.sym} 60 410 0 0 {name=l5 sig_type=std_logic lab=p}
N -100 480 140 480 {}
C {devices/lab_pin.sym} 20 480 0 1 {name=l6 sig_type=std_logic lab=avdd}
N -240 480 -140 480 {}
C {devices/ipin.sym} -240 480 0 0 {name=p4 lab=sw}
N 180 480 260 480 {}
C {devices/ipin.sym} 260 480 0 1 {name=p5 lab=swb}
N -100 510 -100 580 {}
C {devices/opin.sym} -100 580 0 0 {name=p6 lab=out}
N 140 510 140 580 {}
C {devices/iopin.sym} 140 580 0 0 {name=p7 lab=dump}
T {S1 + S2 = one source device, twice the length} 220 0 0 0 0.25 0.25 {}
T {sw low: current to out.  swb low: current to dump} 220 390 0 0 0.25 0.25 {}
T {Current cell, weight nu: source pair, cascode, switch pair} -380 -205 0 0 0.5 0.5 {}
