v {xschem version=3.4.8 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
L 4 -500 -360 1640 -360 {}
L 4 1640 -360 1640 1310 {}
L 4 -500 1310 1640 1310 {}
L 4 -500 -360 -500 1310 {}
C {ota_ab.sym} 0 0 0 0 {name=xOTA}
N -360 -40 -150 -40 {}
C {devices/ipin.sym} -360 -40 0 0 {name=p1 lab=in}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 900 -40 0 0 {name=O1 L=0.5 W=20 nf=1 mult=20 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 920 -40 920 -70 {}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 900 440 0 0 {name=O2 L=0.7 W=10 nf=1 mult=2 model=nfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 920 440 920 470 {}
N 150 -40 880 -40 {}
C {devices/lab_wire.sym} 300 -40 0 0 {name=l1 sig_type=std_logic lab=vgp}
N 150 40 320 40 {}
N 320 40 320 440 {}
N 320 440 880 440 {}
C {devices/lab_wire.sym} 400 440 0 0 {name=l2 sig_type=std_logic lab=vgn}
N 920 -70 920 -240 {}
C {devices/iopin.sym} 920 -240 0 1 {name=p2 lab=avdd}
N 920 -10 920 200 {}
N 920 200 920 410 {}
N 920 470 920 800 {}
N 480 200 1500 200 {}
C {devices/opin.sym} 1500 200 0 0 {name=p3 lab=out}
C {sky130_fd_pr/cap_mim_m3_1.sym} 480 30 0 0 {name=CP model=cap_mim_m3_1 W=27 L=27 MF=1 spiceprefix=X}
N 480 -40 480 0 {}
C {sky130_fd_pr/res_high_po.sym} 480 120 2 0 {name=RP W=1 L=22 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 500 120 0 1 {name=l3 sig_type=std_logic lab=avss}
N 480 60 480 90 {}
C {devices/lab_wire.sym} 480 75 0 0 {name=l4 sig_type=std_logic lab=zp}
N 480 150 480 200 {}
C {sky130_fd_pr/cap_mim_m3_1.sym} 640 370 2 0 {name=CN model=cap_mim_m3_1 W=27 L=27 MF=1 spiceprefix=X}
C {sky130_fd_pr/res_high_po.sym} 640 270 0 0 {name=RN W=1 L=22 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 620 270 0 0 {name=l5 sig_type=std_logic lab=avss}
N 640 200 640 240 {}
N 640 300 640 340 {}
C {devices/lab_wire.sym} 640 320 0 0 {name=l6 sig_type=std_logic lab=zn}
N 640 400 640 440 {}
C {sky130_fd_pr/res_high_po.sym} 1180 230 2 0 {name=RF2_0 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1200 230 0 1 {name=l7 sig_type=std_logic lab=avss}
C {sky130_fd_pr/res_high_po.sym} 1180 290 2 0 {name=RF2_1 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1200 290 0 1 {name=l8 sig_type=std_logic lab=avss}
C {sky130_fd_pr/res_high_po.sym} 1180 350 2 0 {name=RF2_2 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1200 350 0 1 {name=l9 sig_type=std_logic lab=avss}
C {sky130_fd_pr/res_high_po.sym} 1180 410 2 0 {name=RF2_3 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1200 410 0 1 {name=l10 sig_type=std_logic lab=avss}
N 1180 440 1180 500 {}
C {sky130_fd_pr/res_high_po.sym} 1180 530 2 0 {name=RF1_0 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1200 530 0 1 {name=l11 sig_type=std_logic lab=avss}
C {sky130_fd_pr/res_high_po.sym} 1180 590 2 0 {name=RF1_1 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1200 590 0 1 {name=l12 sig_type=std_logic lab=avss}
C {sky130_fd_pr/res_high_po.sym} 1180 650 2 0 {name=RF1_2 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1200 650 0 1 {name=l13 sig_type=std_logic lab=avss}
C {sky130_fd_pr/res_high_po.sym} 1180 710 2 0 {name=RF1_3 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1200 710 0 1 {name=l14 sig_type=std_logic lab=avss}
N 1180 740 1180 800 {}
C {sky130_fd_pr/cap_mim_m3_1.sym} 1360 320 0 0 {name=CF model=cap_mim_m3_1 W=21 L=21 MF=1 spiceprefix=X}
N 1360 200 1360 290 {}
N 1360 350 1360 490 {}
N 1360 490 1180 490 {}
N 1180 490 -260 490 {}
N -260 490 -260 40 {}
N -260 40 -150 40 {}
C {devices/lab_wire.sym} -100 490 0 0 {name=l15 sig_type=std_logic lab=fb}
N 640 800 1180 800 {}
C {devices/iopin.sym} 640 800 0 1 {name=p4 lab=avss}
C {devices/lab_pin.sym} -60 -100 0 0 {name=l16 sig_type=std_logic lab=avdd}
C {devices/lab_pin.sym} 0 -100 0 1 {name=l17 sig_type=std_logic lab=pba}
C {devices/lab_pin.sym} 60 -100 0 1 {name=l18 sig_type=std_logic lab=vbpc}
C {devices/lab_pin.sym} -100 100 0 0 {name=l19 sig_type=std_logic lab=avss}
C {devices/lab_pin.sym} -50 100 0 1 {name=l20 sig_type=std_logic lab=nba}
C {devices/lab_pin.sym} 0 100 0 1 {name=l21 sig_type=std_logic lab=vbnc}
C {devices/lab_pin.sym} 50 100 0 1 {name=l22 sig_type=std_logic lab=en}
C {devices/lab_pin.sym} 100 100 0 1 {name=l23 sig_type=std_logic lab=enb}
T {bias gating: amplifier off when en = 0} -360 900 0 0 0.3 0.3 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 0 1020 0 1 {name=GNp L=0.5 W=4 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N -20 1020 -110 1020 {}
C {devices/lab_pin.sym} -110 1020 0 0 {name=l24 sig_type=std_logic lab=avdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 0 1180 0 1 {name=GNn L=0.5 W=2 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N -20 1180 -110 1180 {}
C {devices/lab_pin.sym} -110 1180 0 0 {name=l25 sig_type=std_logic lab=avss}
N -20 1050 -20 1150 {}
N -20 990 -20 960 {}
N -20 960 -160 960 {}
N -160 960 -160 1240 {}
N -160 1240 -20 1240 {}
N -20 1240 -20 1210 {}
C {devices/lab_pin.sym} 20 1020 0 1 {name=l26 sig_type=std_logic lab=enb}
C {devices/lab_pin.sym} 20 1180 0 1 {name=l27 sig_type=std_logic lab=en}
N -360 1100 -160 1100 {}
C {devices/ipin.sym} -360 1100 0 0 {name=p5 lab=nb}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 180 1220 0 0 {name=GN0 L=0.5 W=2 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 200 1220 200 1250 {}
N -20 1100 320 1100 {}
C {devices/lab_pin.sym} 320 1100 0 1 {name=l28 sig_type=std_logic lab=nba}
N 200 1190 200 1100 {}
C {devices/lab_pin.sym} 160 1220 0 0 {name=l29 sig_type=std_logic lab=enb}
C {devices/lab_pin.sym} 200 1250 0 1 {name=l30 sig_type=std_logic lab=avss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 840 1020 0 1 {name=GPp L=0.5 W=4 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 820 1020 730 1020 {}
C {devices/lab_pin.sym} 730 1020 0 0 {name=l31 sig_type=std_logic lab=avdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 840 1180 0 1 {name=GPn L=0.5 W=2 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 820 1180 730 1180 {}
C {devices/lab_pin.sym} 730 1180 0 0 {name=l32 sig_type=std_logic lab=avss}
N 820 1050 820 1150 {}
N 820 990 820 960 {}
N 820 960 680 960 {}
N 680 960 680 1240 {}
N 680 1240 820 1240 {}
N 820 1240 820 1210 {}
C {devices/lab_pin.sym} 860 1020 0 1 {name=l33 sig_type=std_logic lab=enb}
C {devices/lab_pin.sym} 860 1180 0 1 {name=l34 sig_type=std_logic lab=en}
N 520 1100 680 1100 {}
C {devices/ipin.sym} 520 1100 0 0 {name=p6 lab=pb}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 1020 980 0 0 {name=GP0 L=0.5 W=4 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 1040 980 1040 950 {}
N 820 1100 1160 1100 {}
C {devices/lab_pin.sym} 1160 1100 0 1 {name=l35 sig_type=std_logic lab=pba}
N 1040 1010 1040 1100 {}
C {devices/lab_pin.sym} 1000 980 0 0 {name=l36 sig_type=std_logic lab=en}
C {devices/lab_pin.sym} 1040 950 0 1 {name=l37 sig_type=std_logic lab=avdd}
C {devices/ipin.sym} -360 560 0 0 {name=p7 lab=vbnc}
C {devices/ipin.sym} -360 600 0 0 {name=p8 lab=vbpc}
C {devices/ipin.sym} -360 640 0 0 {name=p9 lab=en}
C {devices/ipin.sym} -360 680 0 0 {name=p10 lab=enb}
T {Output amplifier, gain 2: folded cascode + class-AB output stage} -480 -345 0 0 0.5 0.5 {}
