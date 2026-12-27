v {xschem version=3.4.8 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
L 4 -500 -360 1400 -360 {}
L 4 1400 -360 1400 1310 {}
L 4 -500 1310 1400 1310 {}
L 4 -500 -360 -500 1310 {}
C {ota_buf.sym} 0 0 0 0 {name=xOTA}
N -360 -40 -130 -40 {}
C {devices/ipin.sym} -360 -40 0 0 {name=p1 lab=in}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 760 0 0 0 {name=O1 L=0.5 W=20 nf=1 mult=5 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 780 0 780 -30 {}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 760 320 0 0 {name=O2 L=8 W=14 nf=1 mult=3 model=nfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 780 320 780 350 {}
N 130 0 740 0 {}
C {devices/lab_wire.sym} 260 0 0 0 {name=l1 sig_type=std_logic lab=vo1}
N 780 -240 780 -30 {}
C {devices/iopin.sym} 780 -240 0 1 {name=p2 lab=avdd}
N 780 30 780 220 {}
N 780 220 780 290 {}
N 780 350 780 800 {}
C {devices/lab_pin.sym} 740 320 0 0 {name=l2 sig_type=std_logic lab=nba}
C {sky130_fd_pr/cap_mim_m3_1.sym} 480 70 0 0 {name=CC model=cap_mim_m3_1 W=30 L=30 MF=4 spiceprefix=X}
N 480 0 480 40 {}
C {sky130_fd_pr/res_high_po.sym} 480 160 2 0 {name=RZ W=1 L=4 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 500 160 0 1 {name=l3 sig_type=std_logic lab=avss}
N 480 100 480 130 {}
C {devices/lab_wire.sym} 480 115 0 0 {name=l4 sig_type=std_logic lab=zc}
N 480 190 480 220 {}
N 480 220 1260 220 {}
C {devices/opin.sym} 1260 220 0 0 {name=p3 lab=out}
C {sky130_fd_pr/res_high_po.sym} 1080 250 2 0 {name=RF2_0 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1100 250 0 1 {name=l5 sig_type=std_logic lab=avss}
C {sky130_fd_pr/res_high_po.sym} 1080 310 2 0 {name=RF2_1 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1100 310 0 1 {name=l6 sig_type=std_logic lab=avss}
C {sky130_fd_pr/res_high_po.sym} 1080 370 2 0 {name=RF2_2 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1100 370 0 1 {name=l7 sig_type=std_logic lab=avss}
C {sky130_fd_pr/res_high_po.sym} 1080 430 2 0 {name=RF2_3 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1100 430 0 1 {name=l8 sig_type=std_logic lab=avss}
N 1080 460 1080 500 {}
C {sky130_fd_pr/res_high_po.sym} 1080 530 2 0 {name=RF1_0 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1100 530 0 1 {name=l9 sig_type=std_logic lab=avss}
C {sky130_fd_pr/res_high_po.sym} 1080 590 2 0 {name=RF1_1 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1100 590 0 1 {name=l10 sig_type=std_logic lab=avss}
C {sky130_fd_pr/res_high_po.sym} 1080 650 2 0 {name=RF1_2 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1100 650 0 1 {name=l11 sig_type=std_logic lab=avss}
C {sky130_fd_pr/res_high_po.sym} 1080 710 2 0 {name=RF1_3 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1100 710 0 1 {name=l12 sig_type=std_logic lab=avss}
N 1080 740 1080 800 {}
N 1080 480 -220 480 {}
N -220 480 -220 40 {}
N -220 40 -130 40 {}
C {devices/lab_wire.sym} 300 480 0 0 {name=l13 sig_type=std_logic lab=fb}
N 640 800 1080 800 {}
C {devices/iopin.sym} 640 800 0 1 {name=p4 lab=avss}
C {devices/lab_pin.sym} -60 -100 0 0 {name=l14 sig_type=std_logic lab=avdd}
C {devices/lab_pin.sym} 0 -100 0 1 {name=l15 sig_type=std_logic lab=pba}
C {devices/lab_pin.sym} 60 -100 0 1 {name=l16 sig_type=std_logic lab=vbpc}
C {devices/lab_pin.sym} -75 100 0 0 {name=l17 sig_type=std_logic lab=avss}
C {devices/lab_pin.sym} -25 100 0 1 {name=l18 sig_type=std_logic lab=nba}
C {devices/lab_pin.sym} 25 100 0 1 {name=l19 sig_type=std_logic lab=vbnc}
C {devices/lab_pin.sym} 75 100 0 1 {name=l20 sig_type=std_logic lab=en}
T {bias gating: amplifier off when en = 0} -360 900 0 0 0.3 0.3 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 0 1020 0 1 {name=GNp L=0.5 W=4 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N -20 1020 -110 1020 {}
C {devices/lab_pin.sym} -110 1020 0 0 {name=l21 sig_type=std_logic lab=avdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 0 1180 0 1 {name=GNn L=0.5 W=2 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N -20 1180 -110 1180 {}
C {devices/lab_pin.sym} -110 1180 0 0 {name=l22 sig_type=std_logic lab=avss}
N -20 1050 -20 1150 {}
N -20 990 -20 960 {}
N -20 960 -160 960 {}
N -160 960 -160 1240 {}
N -160 1240 -20 1240 {}
N -20 1240 -20 1210 {}
C {devices/lab_pin.sym} 20 1020 0 1 {name=l23 sig_type=std_logic lab=enb}
C {devices/lab_pin.sym} 20 1180 0 1 {name=l24 sig_type=std_logic lab=en}
N -360 1100 -160 1100 {}
C {devices/ipin.sym} -360 1100 0 0 {name=p5 lab=nb}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 180 1220 0 0 {name=GN0 L=0.5 W=2 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 200 1220 200 1250 {}
N -20 1100 320 1100 {}
C {devices/lab_pin.sym} 320 1100 0 1 {name=l25 sig_type=std_logic lab=nba}
N 200 1190 200 1100 {}
C {devices/lab_pin.sym} 160 1220 0 0 {name=l26 sig_type=std_logic lab=enb}
C {devices/lab_pin.sym} 200 1250 0 1 {name=l27 sig_type=std_logic lab=avss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 840 1020 0 1 {name=GPp L=0.5 W=4 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 820 1020 730 1020 {}
C {devices/lab_pin.sym} 730 1020 0 0 {name=l28 sig_type=std_logic lab=avdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 840 1180 0 1 {name=GPn L=0.5 W=2 nf=1 mult=1 model=nfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 820 1180 730 1180 {}
C {devices/lab_pin.sym} 730 1180 0 0 {name=l29 sig_type=std_logic lab=avss}
N 820 1050 820 1150 {}
N 820 990 820 960 {}
N 820 960 680 960 {}
N 680 960 680 1240 {}
N 680 1240 820 1240 {}
N 820 1240 820 1210 {}
C {devices/lab_pin.sym} 860 1020 0 1 {name=l30 sig_type=std_logic lab=enb}
C {devices/lab_pin.sym} 860 1180 0 1 {name=l31 sig_type=std_logic lab=en}
N 520 1100 680 1100 {}
C {devices/ipin.sym} 520 1100 0 0 {name=p6 lab=pb}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 1020 980 0 0 {name=GP0 L=0.5 W=4 nf=1 mult=1 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N 1040 980 1040 950 {}
N 820 1100 1160 1100 {}
C {devices/lab_pin.sym} 1160 1100 0 1 {name=l32 sig_type=std_logic lab=pba}
N 1040 1010 1040 1100 {}
C {devices/lab_pin.sym} 1000 980 0 0 {name=l33 sig_type=std_logic lab=en}
C {devices/lab_pin.sym} 1040 950 0 1 {name=l34 sig_type=std_logic lab=avdd}
C {devices/ipin.sym} -360 200 0 0 {name=p7 lab=vbnc}
C {devices/ipin.sym} -360 240 0 0 {name=p8 lab=vbpc}
C {devices/ipin.sym} -360 280 0 0 {name=p9 lab=en}
C {devices/ipin.sym} -360 320 0 0 {name=p10 lab=enb}
T {Output amplifier, gain 2: folded cascode, class-A output stage, Miller compensation} -480 -345 0 0 0.5 0.5 {}
