v {xschem version=3.4.8 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
L 4 -540 -700 2720 -700 {}
L 4 2720 -700 2720 680 {}
L 4 -540 680 2720 680 {}
L 4 -540 -700 -540 680 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} -20 -400 0 0 {name=0 L=4 W=28 nf=1 mult=2 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 0 -400 0 -430 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} -180 -200 0 0 {name=1 L=2 W=80 nf=1 mult=3 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N -160 -200 -160 -230 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 180 -200 0 1 {name=2 L=2 W=80 nf=1 mult=3 model=pfet_g5v0d10v5 spiceprefix=X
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
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 620 200 0 1 {name=5 L=1 W=20 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 600 200 510 200 {}
C {devices/lab_pin.sym} 510 200 0 0 {name=l3 sig_type=std_logic lab=avss}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 980 200 0 0 {name=6 L=1 W=20 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 1000 200 1090 200 {}
C {devices/lab_pin.sym} 1090 200 0 1 {name=l4 sig_type=std_logic lab=avss}
N 640 200 960 200 {}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 620 460 0 1 {name=3 L=16 W=14 nf=1 mult=2 model=nfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 600 460 600 490 {}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 980 460 0 0 {name=4 L=16 W=14 nf=1 mult=2 model=nfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 1000 460 1000 490 {}
N 640 460 960 460 {}
N 0 -500 2540 -500 {}
C {devices/iopin.sym} 0 -500 0 1 {name=p1 lab=avdd}
N 480 600 2540 600 {}
C {devices/iopin.sym} 480 600 0 1 {name=p2 lab=avss}
N 0 -430 0 -500 {}
N 600 -430 600 -500 {}
N 1000 -430 1000 -500 {}
N 600 490 600 600 {}
N 1000 490 1000 600 {}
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
N -160 -170 -160 300 {}
N -160 300 600 300 {}
N 160 -170 160 350 {}
N 160 350 1000 350 {}
C {devices/lab_wire.sym} -60 300 0 0 {name=l6 sig_type=std_logic lab=f1}
C {devices/lab_wire.sym} 260 350 0 0 {name=l7 sig_type=std_logic lab=f2}
N 600 -370 600 -270 {}
N 1000 -370 1000 -270 {}
N 600 -210 600 170 {}
N 600 230 600 430 {}
N 1000 230 1000 430 {}
C {devices/lab_wire.sym} 600 -330 0 0 {name=l8 sig_type=std_logic lab=z1}
C {devices/lab_wire.sym} 1000 -330 0 0 {name=l9 sig_type=std_logic lab=z2}
N 600 -120 440 -120 {}
N 440 -120 440 -320 {}
N 440 -320 800 -320 {}
N 800 -320 800 -400 {}
C {devices/lab_wire.sym} 520 -120 0 0 {name=l10 sig_type=std_logic lab=y1}
N 800 -240 800 -270 {}
C {devices/lab_pin.sym} 800 -270 0 1 {name=l11 sig_type=std_logic lab=vbpc}
N 800 200 800 170 {}
C {devices/lab_pin.sym} 800 170 0 1 {name=l12 sig_type=std_logic lab=vbnc}
N 800 460 800 430 {}
C {devices/lab_pin.sym} 800 430 0 1 {name=l13 sig_type=std_logic lab=nb}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 980 0 0 0 {name=AN L=1 W=2 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 1000 0 1090 0 {}
C {devices/lab_pin.sym} 1090 0 0 1 {name=l14 sig_type=std_logic lab=avss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 1320 0 0 1 {name=AP L=1 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 1300 0 1210 0 {}
C {devices/lab_pin.sym} 1210 0 0 0 {name=l15 sig_type=std_logic lab=avdd}
N 1000 -210 1000 -110 {}
N 1000 -110 1000 -30 {}
N 1000 -110 1560 -110 {}
N 1300 -110 1300 -30 {}
C {devices/opin.sym} 1560 -110 0 0 {name=p5 lab=vgp}
N 1000 30 1000 110 {}
N 1000 110 1000 170 {}
N 1000 110 1560 110 {}
N 1300 30 1300 110 {}
C {devices/opin.sym} 1560 110 0 0 {name=p6 lab=vgn}
C {devices/lab_pin.sym} 960 0 0 0 {name=l16 sig_type=std_logic lab=vabn}
C {devices/lab_pin.sym} 1340 0 0 1 {name=l17 sig_type=std_logic lab=vabp}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 1800 -400 0 0 {name=N3 L=4 W=14 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 1820 -400 1820 -430 {}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 1800 0 0 0 {name=N2 L=1 W=2 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 1820 0 1910 0 {}
C {devices/lab_pin.sym} 1910 0 0 1 {name=l18 sig_type=std_logic lab=avss}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 1800 200 0 0 {name=N1 L=0.7 W=2.5 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 1820 200 1820 230 {}
N 1820 -430 1820 -500 {}
N 1820 -370 1820 -30 {}
N 1820 30 1820 170 {}
N 1820 230 1820 600 {}
C {devices/lab_pin.sym} 1780 -400 0 0 {name=l19 sig_type=std_logic lab=pb}
N 1780 0 1740 0 {}
N 1740 0 1740 -80 {}
N 1740 -80 1820 -80 {}
C {devices/lab_wire.sym} 1820 -200 0 0 {name=l20 sig_type=std_logic lab=vabn}
N 1780 200 1740 200 {}
N 1740 200 1740 120 {}
N 1740 120 1820 120 {}
C {devices/lab_wire.sym} 1820 100 0 0 {name=l21 sig_type=std_logic lab=dn}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 2100 -400 0 0 {name=P1 L=0.5 W=48 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 2120 -400 2120 -430 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 2100 -200 0 0 {name=P2 L=1 W=6 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 2120 -200 2210 -200 {}
C {devices/lab_pin.sym} 2210 -200 0 1 {name=l22 sig_type=std_logic lab=avdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 2100 460 0 0 {name=P3 L=16 W=7 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 2120 460 2120 490 {}
N 2120 -430 2120 -500 {}
N 2120 -370 2120 -230 {}
N 2120 -170 2120 430 {}
N 2120 490 2120 600 {}
C {devices/lab_pin.sym} 2080 460 0 0 {name=l23 sig_type=std_logic lab=nb}
N 2080 -400 2040 -400 {}
N 2040 -400 2040 -320 {}
N 2040 -320 2120 -320 {}
C {devices/lab_wire.sym} 2120 -290 0 0 {name=l24 sig_type=std_logic lab=dp}
N 2080 -200 2040 -200 {}
N 2040 -200 2040 -120 {}
N 2040 -120 2120 -120 {}
C {devices/lab_wire.sym} 2120 100 0 0 {name=l25 sig_type=std_logic lab=vabp}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 2300 -400 0 0 {name=E1 L=0.5 W=4 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 2320 -400 2320 -430 {}
N 2320 -430 2320 -500 {}
C {devices/lab_pin.sym} 2280 -400 0 0 {name=l26 sig_type=std_logic lab=en}
N 2320 -370 2320 -300 {}
C {devices/lab_pin.sym} 2320 -300 0 1 {name=l27 sig_type=std_logic lab=vgp}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 2520 -400 0 0 {name=E4 L=0.5 W=4 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 2540 -400 2540 -430 {}
N 2540 -430 2540 -500 {}
C {devices/lab_pin.sym} 2500 -400 0 0 {name=l28 sig_type=std_logic lab=en}
N 2540 -370 2540 -300 {}
C {devices/lab_pin.sym} 2540 -300 0 1 {name=l29 sig_type=std_logic lab=vabp}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 2300 460 0 0 {name=E2 L=0.5 W=2 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 2320 460 2320 490 {}
N 2320 490 2320 600 {}
C {devices/lab_pin.sym} 2280 460 0 0 {name=l30 sig_type=std_logic lab=enb}
N 2320 430 2320 360 {}
C {devices/lab_pin.sym} 2320 360 0 1 {name=l31 sig_type=std_logic lab=vgn}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 2520 460 0 0 {name=E3 L=0.5 W=2 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 2540 460 2540 490 {}
N 2540 490 2540 600 {}
C {devices/lab_pin.sym} 2500 460 0 0 {name=l32 sig_type=std_logic lab=enb}
N 2540 430 2540 360 {}
C {devices/lab_pin.sym} 2540 360 0 1 {name=l33 sig_type=std_logic lab=vabn}
T {gate bias of AN and AP} 1700 -640 0 0 0.3 0.3 {}
T {power-down switches} 2280 -640 0 0 0.3 0.3 {}
C {devices/lab_pin.sym} -40 -400 0 0 {name=l34 sig_type=std_logic lab=pb}
C {devices/ipin.sym} -400 200 0 0 {name=p7 lab=pb}
C {devices/ipin.sym} -400 240 0 0 {name=p8 lab=nb}
C {devices/ipin.sym} -400 280 0 0 {name=p9 lab=vbnc}
C {devices/ipin.sym} -400 320 0 0 {name=p10 lab=vbpc}
C {devices/ipin.sym} -400 360 0 0 {name=p11 lab=en}
C {devices/ipin.sym} -400 400 0 0 {name=p12 lab=enb}
T {Output amplifier, first stage: folded cascode; AN + AP keep the two output gates apart (class AB)} -520 -685 0 0 0.5 0.5 {}
