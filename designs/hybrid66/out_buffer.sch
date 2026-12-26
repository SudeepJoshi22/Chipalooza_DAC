v {xschem version=3.4.8 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
L 4 -600 -520 1580 -520 {}
L 4 1580 -520 1580 350 {}
L 4 -600 350 1580 350 {}
L 4 -600 -520 -600 350 {}
C {sky130_fd_pr/nfet_05v0_nvt.sym} -320 -60 0 0 {name=M1 L=4 W=20 nf=1 mult=2 model=nfet_05v0_nvt spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd="'0.29 / W'" nrs="'0.29 / W'" sa=0 sb=0 sd=0}
C {sky130_fd_pr/nfet_05v0_nvt.sym} -20 -60 0 1 {name=M2 L=4 W=20 nf=1 mult=2 model=nfet_05v0_nvt spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd="'0.29 / W'" nrs="'0.29 / W'" sa=0 sb=0 sd=0}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} -190 60 0 0 {name=M3 L=2 W=4 nf=1 mult=2 model=nfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd="'0.29 / W'" nrs="'0.29 / W'" sa=0 sb=0 sd=0}
N -170 60 -170 90 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 120 -60 0 0 {name=M4 L=4 W=20 nf=1 mult=4 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd="'0.29 / W'" nrs="'0.29 / W'" sa=0 sb=0 sd=0}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 420 -60 0 1 {name=M5 L=4 W=20 nf=1 mult=4 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd="'0.29 / W'" nrs="'0.29 / W'" sa=0 sb=0 sd=0}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 250 -180 0 0 {name=M6 L=8 W=4 nf=1 mult=8 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd="'0.29 / W'" nrs="'0.29 / W'" sa=0 sb=0 sd=0}
N 270 -180 270 -210 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 640 -340 0 1 {name=M7 L=8 W=4 nf=1 mult=8 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd="'0.29 / W'" nrs="'0.29 / W'" sa=0 sb=0 sd=0}
N 620 -340 620 -370 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 880 -340 0 0 {name=M8 L=8 W=4 nf=1 mult=8 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd="'0.29 / W'" nrs="'0.29 / W'" sa=0 sb=0 sd=0}
N 900 -340 900 -370 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 640 -200 0 1 {name=M9 L=1 W=10 nf=1 mult=2 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd="'0.29 / W'" nrs="'0.29 / W'" sa=0 sb=0 sd=0}
N 620 -200 530 -200 {}
C {devices/lab_pin.sym} 530 -200 0 0 {name=l1 sig_type=std_logic lab=vdd}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 880 -200 0 0 {name=M10 L=1 W=10 nf=1 mult=2 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd="'0.29 / W'" nrs="'0.29 / W'" sa=0 sb=0 sd=0}
N 900 -200 990 -200 {}
C {devices/lab_pin.sym} 990 -200 0 1 {name=l2 sig_type=std_logic lab=vdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 640 0 0 1 {name=M11 L=1 W=10 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd="'0.29 / W'" nrs="'0.29 / W'" sa=0 sb=0 sd=0}
N 620 0 530 0 {}
C {devices/lab_pin.sym} 530 0 0 0 {name=l3 sig_type=std_logic lab=vss}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 880 0 0 0 {name=M12 L=1 W=10 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd="'0.29 / W'" nrs="'0.29 / W'" sa=0 sb=0 sd=0}
N 900 0 990 0 {}
C {devices/lab_pin.sym} 990 0 0 1 {name=l4 sig_type=std_logic lab=vss}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 640 160 0 1 {name=M13 L=8 W=4 nf=1 mult=4 model=nfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd="'0.29 / W'" nrs="'0.29 / W'" sa=0 sb=0 sd=0}
N 620 160 620 190 {}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 880 160 0 0 {name=M14 L=8 W=4 nf=1 mult=4 model=nfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd="'0.29 / W'" nrs="'0.29 / W'" sa=0 sb=0 sd=0}
N 900 160 900 190 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 1280 -100 0 0 {name=M15 L=0.5 W=10 nf=1 mult=16 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd="'0.29 / W'" nrs="'0.29 / W'" sa=0 sb=0 sd=0}
N 1300 -100 1300 -130 {}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 1280 160 0 0 {name=M16 L=2 W=4 nf=1 mult=16 model=nfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd="'0.29 / W'" nrs="'0.29 / W'" sa=0 sb=0 sd=0}
N 1300 160 1300 190 {}
N 270 -400 1300 -400 {}
C {devices/iopin.sym} 270 -400 0 1 {name=p1 lab=vdd}
N -170 240 1300 240 {}
C {devices/iopin.sym} -170 240 0 1 {name=p2 lab=vss}
N 620 -370 620 -400 {}
N 900 -370 900 -400 {}
N 1300 -130 1300 -400 {}
N 270 -210 270 -400 {}
N -170 90 -170 240 {}
N 620 190 620 240 {}
N 900 190 900 240 {}
N 1300 190 1300 240 {}
N -300 -60 -40 -60 {}
C {devices/lab_pin.sym} -170 -60 0 1 {name=l5 sig_type=std_logic lab=vss}
N 140 -60 400 -60 {}
C {devices/lab_pin.sym} 270 -60 0 1 {name=l6 sig_type=std_logic lab=vdd}
N -300 -30 -300 -10 {}
N -300 -10 -40 -10 {}
N -40 -10 -40 -30 {}
N -170 30 -170 -10 {}
N 140 -90 140 -120 {}
N 140 -120 400 -120 {}
N 400 -120 400 -90 {}
N 270 -150 270 -120 {}
N -300 -90 -300 -285 {}
N -300 -285 620 -285 {}
N -40 -90 -40 -255 {}
N -40 -255 900 -255 {}
C {devices/lab_wire.sym} -200 -285 0 0 {name=l7 sig_type=std_logic lab=pa}
C {devices/lab_wire.sym} 20 -255 0 0 {name=l8 sig_type=std_logic lab=pb}
N 400 -30 400 80 {}
N 400 80 620 80 {}
N 140 -30 140 105 {}
N 140 105 900 105 {}
C {devices/lab_wire.sym} 460 80 0 0 {name=l9 sig_type=std_logic lab=na}
C {devices/lab_wire.sym} 180 105 0 0 {name=l10 sig_type=std_logic lab=nb}
N 620 -310 620 -230 {}
N 900 -310 900 -230 {}
N 620 -170 620 -30 {}
N 900 -170 900 -30 {}
N 620 30 620 130 {}
N 900 30 900 130 {}
N 660 -340 860 -340 {}
N 700 -340 700 -370 {}
C {devices/lab_pin.sym} 700 -370 0 1 {name=l11 sig_type=std_logic lab=vbp1}
N 660 -200 860 -200 {}
N 700 -200 700 -230 {}
C {devices/lab_pin.sym} 700 -230 0 1 {name=l12 sig_type=std_logic lab=vbp2}
N 660 0 860 0 {}
N 700 0 700 -30 {}
C {devices/lab_pin.sym} 700 -30 0 1 {name=l13 sig_type=std_logic lab=vbn2}
N 660 160 860 160 {}
N 620 -100 780 -100 {}
N 780 -100 780 160 {}
C {devices/lab_wire.sym} 680 -100 0 0 {name=l14 sig_type=std_logic lab=x}
N 900 -100 1260 -100 {}
C {devices/lab_wire.sym} 960 -100 0 0 {name=l15 sig_type=std_logic lab=o1}
C {sky130_fd_pr/res_xhigh_po.sym} 1100 -50 0 0 {name=R1 W=1 L=4.6 model=res_xhigh_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1080 -50 0 0 {name=l16 sig_type=std_logic lab=vss}
N 1100 -100 1100 -80 {}
C {sky130_fd_pr/cap_mim_m3_1.sym} 1100 20 0 0 {name=C1 model=cap_mim_m3_1 W=31 L=31 MF=2 spiceprefix=X}
N 1100 -20 1100 -10 {}
N 1100 50 1100 80 {}
N 1100 80 1300 80 {}
N 1300 -70 1300 130 {}
N 1300 80 1460 80 {}
C {devices/opin.sym} 1460 80 0 0 {name=p3 lab=out}
N 1400 80 1400 300 {}
N 1400 300 -400 300 {}
N -400 300 -400 -60 {}
N -400 -60 -340 -60 {}
N 470 300 470 -60 {}
N 470 -60 440 -60 {}
C {devices/lab_wire.sym} -300 300 0 0 {name=l17 sig_type=std_logic lab=out}
N 0 -60 100 -60 {}
N 50 -60 50 200 {}
N 50 200 -460 200 {}
C {devices/ipin.sym} -460 200 0 0 {name=p4 lab=in}
C {devices/lab_pin.sym} -210 60 0 0 {name=l18 sig_type=std_logic lab=vbn1}
C {devices/lab_pin.sym} 1260 160 0 0 {name=l19 sig_type=std_logic lab=vbn1}
C {devices/lab_pin.sym} 230 -180 0 0 {name=l20 sig_type=std_logic lab=vbp1}
C {devices/ipin.sym} -460 -400 0 0 {name=p5 lab=vbp1}
C {devices/ipin.sym} -460 -360 0 0 {name=p6 lab=vbp2}
C {devices/ipin.sym} -460 -320 0 0 {name=p7 lab=vbn1}
C {devices/ipin.sym} -460 -280 0 0 {name=p8 lab=vbn2}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 1160 -250 0 0 {name=M17 L=0.5 W=4 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd="'0.29 / W'" nrs="'0.29 / W'" sa=0 sb=0 sd=0}
N 1180 -250 1180 -280 {}
N 1180 -280 1180 -400 {}
N 1180 -220 1180 -100 {}
C {devices/lab_pin.sym} 1140 -250 0 0 {name=l21 sig_type=std_logic lab=en}
C {devices/ipin.sym} -460 -240 0 0 {name=p9 lab=en}
T {Output buffer with power-down: native NMOS + PMOS input pairs, folded cascode, common-source output} -580 -505 0 0 0.5 0.5 {}
