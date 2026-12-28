v {xschem version=3.4.8 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
L 4 -880 -620 1440 -620 {}
L 4 1440 -620 1440 990 {}
L 4 -880 990 1440 990 {}
L 4 -880 -620 -880 990 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} -400 -280 0 1 {name=SXp L=0.5 W=20 nf=1 mult=4 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N -420 -280 -510 -280 {}
C {devices/lab_pin.sym} -510 -280 0 0 {name=l1 sig_type=std_logic lab=avdd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} -400 -120 0 1 {name=SXn L=0.5 W=20 nf=1 mult=4 model=nfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N -420 -120 -510 -120 {}
C {devices/lab_pin.sym} -510 -120 0 0 {name=l2 sig_type=std_logic lab=avss}
N -420 -250 -420 -150 {}
N -420 -310 -420 -340 {}
N -420 -340 -560 -340 {}
N -560 -340 -560 -60 {}
N -560 -60 -420 -60 {}
N -420 -60 -420 -90 {}
C {devices/lab_pin.sym} -380 -280 0 1 {name=l3 sig_type=std_logic lab=selex_b}
C {devices/lab_pin.sym} -380 -120 0 1 {name=l4 sig_type=std_logic lab=selex}
N -720 -200 -560 -200 {}
C {devices/iopin.sym} -720 -200 0 1 {name=p1 lab=vrefh}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} -120 -400 0 0 {name=SA L=0.5 W=20 nf=1 mult=4 model=pfet_g5v0d10v5 spiceprefix=X
ad="'int((nf+1)/2) * W/nf * 0.29'" pd="'2*int((nf+1)/2) * (W/nf + 0.29)'"
as="'int((nf+2)/2) * W/nf * 0.29'" ps="'2*int((nf+2)/2) * (W/nf + 0.29)'"
nrd=0 nrs=0 sa=0 sb=0 sd=0}
N -100 -400 -100 -430 {}
N -100 -430 -100 -500 {}
C {devices/iopin.sym} -100 -500 0 1 {name=p2 lab=avdd}
C {devices/lab_pin.sym} -140 -400 0 0 {name=l5 sig_type=std_logic lab=selav_b}
N -420 -200 -100 -200 {}
N -100 -370 -100 -160 {}
C {devices/lab_wire.sym} -240 -200 0 0 {name=l6 sig_type=std_logic lab=vtop}
C {sky130_fd_pr/res_high_po.sym} -100 -130 2 0 {name=RD2_0 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} -80 -130 0 1 {name=l7 sig_type=std_logic lab=avss}
C {sky130_fd_pr/res_high_po.sym} -100 -70 2 0 {name=RD2_1 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} -80 -70 0 1 {name=l8 sig_type=std_logic lab=avss}
C {sky130_fd_pr/res_high_po.sym} -100 -10 2 0 {name=RD2_2 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} -80 -10 0 1 {name=l9 sig_type=std_logic lab=avss}
C {sky130_fd_pr/res_high_po.sym} -100 50 2 0 {name=RD2_3 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} -80 50 0 1 {name=l10 sig_type=std_logic lab=avss}
C {sky130_fd_pr/res_high_po.sym} -100 110 2 0 {name=RD2_4 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} -80 110 0 1 {name=l11 sig_type=std_logic lab=avss}
C {sky130_fd_pr/res_high_po.sym} -100 170 2 0 {name=RD2_5 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} -80 170 0 1 {name=l12 sig_type=std_logic lab=avss}
C {sky130_fd_pr/res_high_po.sym} -100 230 2 0 {name=RD2_6 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} -80 230 0 1 {name=l13 sig_type=std_logic lab=avss}
C {sky130_fd_pr/res_high_po.sym} -100 290 2 0 {name=RD2_7 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} -80 290 0 1 {name=l14 sig_type=std_logic lab=avss}
N -100 320 -100 360 {}
C {sky130_fd_pr/res_high_po.sym} -100 390 2 0 {name=RD1_0 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} -80 390 0 1 {name=l15 sig_type=std_logic lab=avss}
C {sky130_fd_pr/res_high_po.sym} -100 450 2 0 {name=RD1_1 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} -80 450 0 1 {name=l16 sig_type=std_logic lab=avss}
C {sky130_fd_pr/res_high_po.sym} -100 510 2 0 {name=RD1_2 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} -80 510 0 1 {name=l17 sig_type=std_logic lab=avss}
C {sky130_fd_pr/res_high_po.sym} -100 570 2 0 {name=RD1_3 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} -80 570 0 1 {name=l18 sig_type=std_logic lab=avss}
C {sky130_fd_pr/res_high_po.sym} -100 630 2 0 {name=RD1_4 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} -80 630 0 1 {name=l19 sig_type=std_logic lab=avss}
C {sky130_fd_pr/res_high_po.sym} -100 690 2 0 {name=RD1_5 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} -80 690 0 1 {name=l20 sig_type=std_logic lab=avss}
C {sky130_fd_pr/res_high_po.sym} -100 750 2 0 {name=RD1_6 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} -80 750 0 1 {name=l21 sig_type=std_logic lab=avss}
C {sky130_fd_pr/res_high_po.sym} -100 810 2 0 {name=RD1_7 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} -80 810 0 1 {name=l22 sig_type=std_logic lab=avss}
N -100 840 -100 920 {}
C {ota_ref.sym} 300 380 0 0 {name=xO}
N -100 340 170 340 {}
C {devices/lab_wire.sym} 60 340 0 0 {name=l23 sig_type=std_logic lab=vr}
C {cs_cell.sym} 940 200 0 0 {name=xC nu=64}
N 430 380 540 380 {}
N 540 380 540 40 {}
N 540 40 1300 40 {}
N 940 110 940 40 {}
C {devices/opin.sym} 1300 40 0 0 {name=p3 lab=vbp}
C {devices/lab_pin.sym} 890 110 0 0 {name=l24 sig_type=std_logic lab=avdd}
C {devices/lab_pin.sym} 990 110 0 1 {name=l25 sig_type=std_logic lab=vcp}
C {devices/lab_pin.sym} 840 170 0 0 {name=l26 sig_type=std_logic lab=avss}
C {devices/lab_pin.sym} 840 230 0 0 {name=l27 sig_type=std_logic lab=avdd}
C {devices/lab_pin.sym} 1040 230 0 1 {name=l28 sig_type=std_logic lab=avss}
N 1040 170 1160 170 {}
N 1160 170 1160 560 {}
N 1160 560 1160 600 {}
N 1300 560 100 560 {}
N 100 560 100 420 {}
N 100 420 170 420 {}
C {devices/opin.sym} 1300 560 0 0 {name=p4 lab=fb}
C {devices/lab_wire.sym} 700 560 0 0 {name=l29 sig_type=std_logic lab=fb}
C {sky130_fd_pr/res_high_po.sym} 1160 630 2 0 {name=RF_0 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1180 630 0 1 {name=l30 sig_type=std_logic lab=avss}
C {sky130_fd_pr/res_high_po.sym} 1160 690 2 0 {name=RF_1 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1180 690 0 1 {name=l31 sig_type=std_logic lab=avss}
C {sky130_fd_pr/res_high_po.sym} 1160 750 2 0 {name=RF_2 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1180 750 0 1 {name=l32 sig_type=std_logic lab=avss}
C {sky130_fd_pr/res_high_po.sym} 1160 810 2 0 {name=RF_3 W=2.85 L=111 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1180 810 0 1 {name=l33 sig_type=std_logic lab=avss}
N 1160 840 1160 920 {}
N -240 920 1160 920 {}
C {devices/iopin.sym} -240 920 0 1 {name=p5 lab=avss}
C {devices/lab_pin.sym} 240 280 0 0 {name=l34 sig_type=std_logic lab=avdd}
C {devices/lab_pin.sym} 300 280 0 1 {name=l35 sig_type=std_logic lab=pb}
C {devices/lab_pin.sym} 360 280 0 1 {name=l36 sig_type=std_logic lab=vbpc}
C {devices/lab_pin.sym} 225 480 0 0 {name=l37 sig_type=std_logic lab=avss}
C {devices/lab_pin.sym} 275 480 0 1 {name=l38 sig_type=std_logic lab=nb}
C {devices/lab_pin.sym} 325 480 0 1 {name=l39 sig_type=std_logic lab=vbnc}
C {devices/lab_pin.sym} 375 480 0 1 {name=l40 sig_type=std_logic lab=en}
C {devices/ipin.sym} -720 100 0 0 {name=p6 lab=selav_b}
C {devices/ipin.sym} -720 140 0 0 {name=p7 lab=selex}
C {devices/ipin.sym} -720 180 0 0 {name=p8 lab=selex_b}
C {devices/ipin.sym} -720 220 0 0 {name=p9 lab=en}
C {devices/ipin.sym} -720 260 0 0 {name=p10 lab=pb}
C {devices/ipin.sym} -720 300 0 0 {name=p11 lab=nb}
C {devices/ipin.sym} -720 340 0 0 {name=p12 lab=vbnc}
C {devices/ipin.sym} -720 380 0 0 {name=p13 lab=vbpc}
C {devices/ipin.sym} -720 420 0 0 {name=p14 lab=vcp}
T {Reference: select avdd or vrefh, halve it, servo sets vbp so that 64 units x 4 R = vref/2} -860 -605 0 0 0.5 0.5 {}
