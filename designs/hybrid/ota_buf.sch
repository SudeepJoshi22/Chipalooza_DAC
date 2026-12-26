v {xschem version=3.4.8 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
L 4 -540 -620 1540 -620 {}
L 4 1540 -620 1540 470 {}
L 4 -540 470 1540 470 {}
L 4 -540 -620 -540 470 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} -20 -400 0 0 {name=0 L=4 W=28 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 0 -400 0 -430 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} -180 -200 0 0 {name=1 L=2 W=80 nf=1 mult=2 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N -160 -200 -160 -230 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 180 -200 0 1 {name=2 L=2 W=80 nf=1 mult=2 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 160 -200 160 -230 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 620 -400 0 1 {name=7 L=8 W=24 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 600 -400 600 -430 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 980 -400 0 0 {name=8 L=8 W=24 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 1000 -400 1000 -430 {}
N 640 -400 960 -400 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 620 -240 0 1 {name=9 L=1 W=20 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 600 -240 510 -240 {}
C {devices/lab_pin.sym} 510 -240 0 0 {name=l1 sig_type=std_logic lab=avdd}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 980 -240 0 0 {name=10 L=1 W=20 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 1000 -240 1090 -240 {}
C {devices/lab_pin.sym} 1090 -240 0 1 {name=l2 sig_type=std_logic lab=avdd}
N 640 -240 960 -240 {}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 620 0 0 1 {name=5 L=1 W=10 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 600 0 510 0 {}
C {devices/lab_pin.sym} 510 0 0 0 {name=l3 sig_type=std_logic lab=avss}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 980 0 0 0 {name=6 L=1 W=10 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 1000 0 1090 0 {}
C {devices/lab_pin.sym} 1090 0 0 1 {name=l4 sig_type=std_logic lab=avss}
N 640 0 960 0 {}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 620 260 0 1 {name=3 L=16 W=14 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 600 260 600 290 {}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 980 260 0 0 {name=4 L=16 W=14 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 1000 260 1000 290 {}
N 640 260 960 260 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 1260 -300 0 0 {name=E L=0.5 W=4 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 1280 -300 1280 -330 {}
N 0 -500 1280 -500 {}
C {devices/iopin.sym} 0 -500 0 1 {name=p1 lab=avdd}
N 480 400 1000 400 {}
C {devices/iopin.sym} 480 400 0 1 {name=p2 lab=avss}
N 0 -430 0 -500 {}
N 600 -430 600 -500 {}
N 1000 -430 1000 -500 {}
N 1280 -330 1280 -500 {}
N 600 290 600 400 {}
N 1000 290 1000 400 {}
N 0 -370 0 -300 {}
N -160 -230 -160 -300 {}
N -160 -300 160 -300 {}
N 160 -300 160 -230 {}
C {devices/lab_wire.sym} 60 -300 0 0 {name=l5 sig_type=std_logic lab=tail}
N -400 -200 -200 -200 {}
C {devices/ipin.sym} -400 -200 0 0 {name=p3 lab=inp}
N 200 -200 260 -200 {}
N 260 -200 260 -60 {}
N 260 -60 -400 -60 {}
C {devices/ipin.sym} -400 -60 0 0 {name=p4 lab=inn}
N -160 -170 -160 100 {}
N -160 100 600 100 {}
N 160 -170 160 150 {}
N 160 150 1000 150 {}
C {devices/lab_wire.sym} -60 100 0 0 {name=l6 sig_type=std_logic lab=f1}
C {devices/lab_wire.sym} 260 150 0 0 {name=l7 sig_type=std_logic lab=f2}
N 600 -370 600 -270 {}
N 1000 -370 1000 -270 {}
N 600 -210 600 -30 {}
N 1000 -210 1000 -30 {}
N 600 30 600 230 {}
N 1000 30 1000 230 {}
C {devices/lab_wire.sym} 600 -330 0 0 {name=l8 sig_type=std_logic lab=z1}
C {devices/lab_wire.sym} 1000 -330 0 0 {name=l9 sig_type=std_logic lab=z2}
N 600 -120 440 -120 {}
N 440 -120 440 -320 {}
N 440 -320 800 -320 {}
N 800 -320 800 -400 {}
C {devices/lab_wire.sym} 520 -120 0 0 {name=l10 sig_type=std_logic lab=y1}
N 800 -240 800 -270 {}
C {devices/lab_pin.sym} 800 -270 0 1 {name=l11 sig_type=std_logic lab=vbpc}
N 800 0 800 -30 {}
C {devices/lab_pin.sym} 800 -30 0 1 {name=l12 sig_type=std_logic lab=vbnc}
N 800 260 800 230 {}
C {devices/lab_pin.sym} 800 230 0 1 {name=l13 sig_type=std_logic lab=nb}
N 1000 -120 1420 -120 {}
C {devices/opin.sym} 1420 -120 0 0 {name=p5 lab=out}
N 1280 -270 1280 -120 {}
C {devices/lab_pin.sym} 1240 -300 0 0 {name=l14 sig_type=std_logic lab=en}
C {devices/lab_pin.sym} -40 -400 0 0 {name=l15 sig_type=std_logic lab=pb}
C {devices/ipin.sym} -400 200 0 0 {name=p6 lab=pb}
C {devices/ipin.sym} -400 240 0 0 {name=p7 lab=nb}
C {devices/ipin.sym} -400 280 0 0 {name=p8 lab=vbnc}
C {devices/ipin.sym} -400 320 0 0 {name=p9 lab=vbpc}
C {devices/ipin.sym} -400 360 0 0 {name=p10 lab=en}
T {Folded-cascode amplifier, PMOS input (output amplifier, first stage)} -520 -605 0 0 0.5 0.5 {}
