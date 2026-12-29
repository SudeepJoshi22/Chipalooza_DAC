v {xschem version=3.4.8 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
L 4 -320 -120 2160 -120 {}
L 4 2160 -120 2160 1340 {}
L 4 -320 1340 2160 1340 {}
L 4 -320 -120 -320 1340 {}
C {sky130_stdcells/nor3_1.sym} 0 0 0 0 {name=xN0 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N -150 -40 -60 -40 {}
C {devices/ipin.sym} -150 -40 0 0 {name=p1 lab=e0}
N -150 0 -60 0 {}
C {devices/ipin.sym} -150 0 0 0 {name=p2 lab=e1}
N -150 40 -60 40 {}
C {devices/ipin.sym} -150 40 0 0 {name=p3 lab=e2}
N 60 0 130 0 {}
C {devices/lab_pin.sym} 130 0 0 1 {name=l1 sig_type=std_logic lab=n0}
C {sky130_stdcells/nor3_1.sym} 0 160 0 0 {name=xN1 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N -150 120 -60 120 {}
C {devices/ipin.sym} -150 120 0 0 {name=p4 lab=e3}
N -150 160 -60 160 {}
C {devices/ipin.sym} -150 160 0 0 {name=p5 lab=e4}
N -150 200 -60 200 {}
C {devices/ipin.sym} -150 200 0 0 {name=p6 lab=e5}
N 60 160 130 160 {}
C {devices/lab_pin.sym} 130 160 0 1 {name=l2 sig_type=std_logic lab=n1}
C {sky130_stdcells/nor3_1.sym} 0 320 0 0 {name=xN2 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N -150 280 -60 280 {}
C {devices/ipin.sym} -150 280 0 0 {name=p7 lab=e6}
N -150 320 -60 320 {}
C {devices/ipin.sym} -150 320 0 0 {name=p8 lab=e7}
N -150 360 -60 360 {}
C {devices/ipin.sym} -150 360 0 0 {name=p9 lab=e8}
N 60 320 130 320 {}
C {devices/lab_pin.sym} 130 320 0 1 {name=l3 sig_type=std_logic lab=n2}
C {sky130_stdcells/nor3_1.sym} 0 480 0 0 {name=xN3 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N -150 440 -60 440 {}
C {devices/ipin.sym} -150 440 0 0 {name=p10 lab=e9}
N -150 480 -60 480 {}
C {devices/ipin.sym} -150 480 0 0 {name=p11 lab=e10}
N -150 520 -60 520 {}
C {devices/ipin.sym} -150 520 0 0 {name=p12 lab=e11}
N 60 480 130 480 {}
C {devices/lab_pin.sym} 130 480 0 1 {name=l4 sig_type=std_logic lab=n3}
C {sky130_stdcells/nand2_1.sym} 420 80 0 0 {name=xA0 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 290 60 360 60 {}
C {devices/lab_pin.sym} 290 60 0 0 {name=l5 sig_type=std_logic lab=n0}
N 290 100 360 100 {}
C {devices/lab_pin.sym} 290 100 0 0 {name=l6 sig_type=std_logic lab=n1}
N 480 80 550 80 {}
C {devices/lab_pin.sym} 550 80 0 1 {name=l7 sig_type=std_logic lab=a0}
C {sky130_stdcells/nand2_1.sym} 420 400 0 0 {name=xA1 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 290 380 360 380 {}
C {devices/lab_pin.sym} 290 380 0 0 {name=l8 sig_type=std_logic lab=n2}
N 290 420 360 420 {}
C {devices/lab_pin.sym} 290 420 0 0 {name=l9 sig_type=std_logic lab=n3}
N 480 400 550 400 {}
C {devices/lab_pin.sym} 550 400 0 1 {name=l10 sig_type=std_logic lab=a1}
C {sky130_stdcells/or2_1.sym} 780 80 0 0 {name=xO VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 650 60 720 60 {}
C {devices/lab_pin.sym} 650 60 0 0 {name=l11 sig_type=std_logic lab=a0}
N 650 100 720 100 {}
C {devices/lab_pin.sym} 650 100 0 0 {name=l12 sig_type=std_logic lab=a1}
N 840 80 910 80 {}
C {devices/lab_pin.sym} 910 80 0 1 {name=l13 sig_type=std_logic lab=p}
T {pulse stretcher: the taps keep st high until the slowest path is quiet} -150 680 0 0 0.3 0.3 {}
C {devices/lab_pin.sym} -100 760 0 0 {name=l14 sig_type=std_logic lab=p}
C {sky130_stdcells/buf_1.sym} 0 760 0 0 {name=xS1 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N -100 760 -40 760 {}
N 40 760 110 760 {}
C {devices/lab_wire.sym} 60 760 0 0 {name=l15 sig_type=std_logic lab=p_1}
C {sky130_stdcells/buf_1.sym} 170 760 0 0 {name=xS2 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 110 760 130 760 {}
N 210 760 280 760 {}
C {devices/lab_wire.sym} 230 760 0 0 {name=l16 sig_type=std_logic lab=p_2}
C {sky130_stdcells/buf_1.sym} 340 760 0 0 {name=xS3 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 280 760 300 760 {}
N 380 760 450 760 {}
C {devices/lab_wire.sym} 400 760 0 0 {name=l17 sig_type=std_logic lab=p_3}
C {sky130_stdcells/buf_1.sym} 510 760 0 0 {name=xS4 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 450 760 470 760 {}
N 550 760 620 760 {}
C {devices/lab_wire.sym} 570 760 0 0 {name=l18 sig_type=std_logic lab=p_4}
C {sky130_stdcells/buf_1.sym} 680 760 0 0 {name=xS5 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 620 760 640 760 {}
N 720 760 790 760 {}
C {devices/lab_wire.sym} 740 760 0 0 {name=l19 sig_type=std_logic lab=p_5}
C {sky130_stdcells/buf_1.sym} 850 760 0 0 {name=xS6 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 790 760 810 760 {}
N 890 760 960 760 {}
C {devices/lab_wire.sym} 910 760 0 0 {name=l20 sig_type=std_logic lab=p_6}
C {sky130_stdcells/buf_1.sym} 1020 760 0 0 {name=xS7 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 960 760 980 760 {}
N 1060 760 1130 760 {}
C {devices/lab_wire.sym} 1080 760 0 0 {name=l21 sig_type=std_logic lab=p_7}
C {sky130_stdcells/buf_1.sym} 1190 760 0 0 {name=xS8 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 1130 760 1150 760 {}
N 1230 760 1300 760 {}
C {devices/lab_wire.sym} 1250 760 0 0 {name=l22 sig_type=std_logic lab=p_8}
C {sky130_stdcells/buf_1.sym} 0 900 0 0 {name=xS9 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
C {devices/lab_pin.sym} -100 900 0 0 {name=l23 sig_type=std_logic lab=p_8}
N -100 900 -40 900 {}
N 40 900 110 900 {}
C {devices/lab_wire.sym} 60 900 0 0 {name=l24 sig_type=std_logic lab=p_9}
C {sky130_stdcells/buf_1.sym} 170 900 0 0 {name=xS10 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 110 900 130 900 {}
N 210 900 280 900 {}
C {devices/lab_wire.sym} 230 900 0 0 {name=l25 sig_type=std_logic lab=p_10}
C {sky130_stdcells/buf_1.sym} 340 900 0 0 {name=xS11 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 280 900 300 900 {}
N 380 900 450 900 {}
C {devices/lab_wire.sym} 400 900 0 0 {name=l26 sig_type=std_logic lab=p_11}
C {sky130_stdcells/buf_1.sym} 510 900 0 0 {name=xS12 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 450 900 470 900 {}
N 550 900 620 900 {}
C {devices/lab_wire.sym} 570 900 0 0 {name=l27 sig_type=std_logic lab=p_12}
C {sky130_stdcells/buf_1.sym} 680 900 0 0 {name=xS13 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 620 900 640 900 {}
N 720 900 790 900 {}
C {devices/lab_wire.sym} 740 900 0 0 {name=l28 sig_type=std_logic lab=p_13}
C {sky130_stdcells/buf_1.sym} 850 900 0 0 {name=xS14 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 790 900 810 900 {}
N 890 900 960 900 {}
C {devices/lab_wire.sym} 910 900 0 0 {name=l29 sig_type=std_logic lab=p_14}
C {sky130_stdcells/buf_1.sym} 1020 900 0 0 {name=xS15 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 960 900 980 900 {}
N 1060 900 1130 900 {}
C {devices/lab_wire.sym} 1080 900 0 0 {name=l30 sig_type=std_logic lab=p_15}
C {sky130_stdcells/buf_1.sym} 1190 900 0 0 {name=xS16 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 1130 900 1150 900 {}
N 1230 900 1300 900 {}
C {devices/lab_wire.sym} 1250 900 0 0 {name=l31 sig_type=std_logic lab=p_16}
C {sky130_stdcells/buf_1.sym} 0 1040 0 0 {name=xS17 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
C {devices/lab_pin.sym} -100 1040 0 0 {name=l32 sig_type=std_logic lab=p_16}
N -100 1040 -40 1040 {}
N 40 1040 110 1040 {}
C {devices/lab_wire.sym} 60 1040 0 0 {name=l33 sig_type=std_logic lab=p_17}
C {sky130_stdcells/buf_1.sym} 170 1040 0 0 {name=xS18 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 110 1040 130 1040 {}
N 210 1040 280 1040 {}
C {devices/lab_wire.sym} 230 1040 0 0 {name=l34 sig_type=std_logic lab=p_18}
C {sky130_stdcells/buf_1.sym} 340 1040 0 0 {name=xS19 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 280 1040 300 1040 {}
N 380 1040 450 1040 {}
C {devices/lab_wire.sym} 400 1040 0 0 {name=l35 sig_type=std_logic lab=p_19}
C {sky130_stdcells/buf_1.sym} 510 1040 0 0 {name=xS20 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 450 1040 470 1040 {}
N 550 1040 620 1040 {}
C {devices/lab_wire.sym} 570 1040 0 0 {name=l36 sig_type=std_logic lab=p_20}
C {sky130_stdcells/buf_1.sym} 680 1040 0 0 {name=xS21 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 620 1040 640 1040 {}
N 720 1040 790 1040 {}
C {devices/lab_wire.sym} 740 1040 0 0 {name=l37 sig_type=std_logic lab=p_21}
C {sky130_stdcells/buf_1.sym} 850 1040 0 0 {name=xS22 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 790 1040 810 1040 {}
N 890 1040 960 1040 {}
C {devices/lab_wire.sym} 910 1040 0 0 {name=l38 sig_type=std_logic lab=p_22}
C {sky130_stdcells/or3_1.sym} 780 400 0 0 {name=xT VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 650 360 720 360 {}
C {devices/lab_pin.sym} 650 360 0 0 {name=l39 sig_type=std_logic lab=p_4}
N 650 400 720 400 {}
C {devices/lab_pin.sym} 650 400 0 0 {name=l40 sig_type=std_logic lab=p_13}
N 650 440 720 440 {}
C {devices/lab_pin.sym} 650 440 0 0 {name=l41 sig_type=std_logic lab=p_22}
N 840 400 910 400 {}
C {devices/lab_pin.sym} 910 400 0 1 {name=l42 sig_type=std_logic lab=st}
C {sky130_stdcells/nor3_1.sym} 1140 240 0 0 {name=xG VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 1010 200 1080 200 {}
C {devices/lab_pin.sym} 1010 200 0 0 {name=l43 sig_type=std_logic lab=a0}
N 1010 240 1080 240 {}
C {devices/lab_pin.sym} 1010 240 0 0 {name=l44 sig_type=std_logic lab=a1}
N 1010 280 1080 280 {}
C {devices/lab_pin.sym} 1010 280 0 0 {name=l45 sig_type=std_logic lab=st}
N 1200 240 1270 240 {}
C {devices/lab_pin.sym} 1270 240 0 1 {name=l46 sig_type=std_logic lab=g0}
C {sky130_stdcells/buf_2.sym} 1500 240 0 0 {name=xB1 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 1370 240 1460 240 {}
C {devices/lab_pin.sym} 1370 240 0 0 {name=l47 sig_type=std_logic lab=g0}
N 1540 240 1630 240 {}
C {devices/lab_pin.sym} 1630 240 0 1 {name=l48 sig_type=std_logic lab=g1}
C {sky130_stdcells/buf_8.sym} 1860 240 0 0 {name=xB2 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 1730 240 1820 240 {}
C {devices/lab_pin.sym} 1730 240 0 0 {name=l49 sig_type=std_logic lab=g1}
N 1900 240 1990 240 {}
C {devices/opin.sym} 1990 240 0 0 {name=p13 lab=g}
C {devices/iopin.sym} -150 1220 0 1 {name=p14 lab=avdd}
C {devices/iopin.sym} -150 1260 0 1 {name=p15 lab=avss}
T {Any edge makes g low at once; g goes high again when the decoders are quiet} -300 -105 0 0 0.5 0.5 {}
