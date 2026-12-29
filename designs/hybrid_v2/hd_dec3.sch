v {xschem version=3.4.8 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
L 4 -320 -200 2200 -200 {}
L 4 2200 -200 2200 1440 {}
L 4 -320 1440 2200 1440 {}
L 4 -320 -200 -320 1440 {}
T {delay lines: a leads and lags the most, c switches in the middle} -160 -90 0 0 0.3 0.3 {}
C {devices/ipin.sym} -160 0 0 0 {name=p1 lab=a}
C {sky130_stdcells/buf_1.sym} 0 0 0 0 {name=xDa1_0 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N -160 0 -40 0 {}
N 40 0 110 0 {}
C {devices/lab_wire.sym} 70 0 0 0 {name=l1 sig_type=std_logic lab=a_t1_0}
C {sky130_stdcells/buf_1.sym} 170 0 0 0 {name=xDa1_1 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 110 0 130 0 {}
N 210 0 280 0 {}
C {devices/lab_wire.sym} 240 0 0 0 {name=l2 sig_type=std_logic lab=a_t1_1}
C {sky130_stdcells/buf_1.sym} 340 0 0 0 {name=xDa1_2 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 280 0 300 0 {}
N 380 0 450 0 {}
C {devices/lab_wire.sym} 410 0 0 0 {name=l3 sig_type=std_logic lab=a_t1}
C {sky130_stdcells/buf_1.sym} 510 0 0 0 {name=xDa2_0 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 450 0 470 0 {}
N 550 0 620 0 {}
C {devices/lab_wire.sym} 580 0 0 0 {name=l4 sig_type=std_logic lab=a_t2_0}
C {sky130_stdcells/buf_1.sym} 680 0 0 0 {name=xDa2_1 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 620 0 640 0 {}
N 720 0 790 0 {}
C {devices/lab_wire.sym} 750 0 0 0 {name=l5 sig_type=std_logic lab=a_t2_1}
C {sky130_stdcells/buf_1.sym} 850 0 0 0 {name=xDa2_2 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 790 0 810 0 {}
N 890 0 960 0 {}
C {devices/lab_wire.sym} 920 0 0 0 {name=l6 sig_type=std_logic lab=a_t2}
C {sky130_stdcells/buf_1.sym} 1020 0 0 0 {name=xDa3_0 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 960 0 980 0 {}
N 1060 0 1130 0 {}
C {devices/lab_wire.sym} 1090 0 0 0 {name=l7 sig_type=std_logic lab=a_t3_0}
C {sky130_stdcells/buf_1.sym} 1190 0 0 0 {name=xDa3_1 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 1130 0 1150 0 {}
N 1230 0 1300 0 {}
C {devices/lab_wire.sym} 1260 0 0 0 {name=l8 sig_type=std_logic lab=a_t3_1}
C {sky130_stdcells/buf_1.sym} 1360 0 0 0 {name=xDa3_2 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 1300 0 1320 0 {}
N 1400 0 1470 0 {}
C {devices/lab_wire.sym} 1430 0 0 0 {name=l9 sig_type=std_logic lab=a_t3}
C {sky130_stdcells/buf_1.sym} 1530 0 0 0 {name=xDa4_0 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 1470 0 1490 0 {}
N 1570 0 1640 0 {}
C {devices/lab_wire.sym} 1600 0 0 0 {name=l10 sig_type=std_logic lab=a_t4_0}
C {sky130_stdcells/buf_1.sym} 1700 0 0 0 {name=xDa4_1 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 1640 0 1660 0 {}
N 1740 0 1810 0 {}
C {devices/lab_wire.sym} 1770 0 0 0 {name=l11 sig_type=std_logic lab=a_t4_1}
C {sky130_stdcells/buf_1.sym} 1870 0 0 0 {name=xDa4_2 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 1810 0 1830 0 {}
N 1910 0 1980 0 {}
C {devices/lab_wire.sym} 1940 0 0 0 {name=l12 sig_type=std_logic lab=a_t4}
C {devices/ipin.sym} -160 140 0 0 {name=p2 lab=b}
C {sky130_stdcells/buf_1.sym} 0 140 0 0 {name=xDb1_0 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N -160 140 -40 140 {}
N 40 140 110 140 {}
C {devices/lab_wire.sym} 70 140 0 0 {name=l13 sig_type=std_logic lab=b_t1_0}
C {sky130_stdcells/buf_1.sym} 170 140 0 0 {name=xDb1_1 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 110 140 130 140 {}
N 210 140 280 140 {}
C {devices/lab_wire.sym} 240 140 0 0 {name=l14 sig_type=std_logic lab=b_t1_1}
C {sky130_stdcells/buf_1.sym} 340 140 0 0 {name=xDb1_2 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 280 140 300 140 {}
N 380 140 450 140 {}
C {devices/lab_wire.sym} 410 140 0 0 {name=l15 sig_type=std_logic lab=b_t1}
C {sky130_stdcells/buf_1.sym} 510 140 0 0 {name=xDb2_0 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 450 140 470 140 {}
N 550 140 620 140 {}
C {devices/lab_wire.sym} 580 140 0 0 {name=l16 sig_type=std_logic lab=b_t2_0}
C {sky130_stdcells/buf_1.sym} 680 140 0 0 {name=xDb2_1 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 620 140 640 140 {}
N 720 140 790 140 {}
C {devices/lab_wire.sym} 750 140 0 0 {name=l17 sig_type=std_logic lab=b_t2_1}
C {sky130_stdcells/buf_1.sym} 850 140 0 0 {name=xDb2_2 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 790 140 810 140 {}
N 890 140 960 140 {}
C {devices/lab_wire.sym} 920 140 0 0 {name=l18 sig_type=std_logic lab=b_t2}
C {sky130_stdcells/buf_1.sym} 1020 140 0 0 {name=xDb3_0 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 960 140 980 140 {}
N 1060 140 1130 140 {}
C {devices/lab_wire.sym} 1090 140 0 0 {name=l19 sig_type=std_logic lab=b_t3_0}
C {sky130_stdcells/buf_1.sym} 1190 140 0 0 {name=xDb3_1 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 1130 140 1150 140 {}
N 1230 140 1300 140 {}
C {devices/lab_wire.sym} 1260 140 0 0 {name=l20 sig_type=std_logic lab=b_t3_1}
C {sky130_stdcells/buf_1.sym} 1360 140 0 0 {name=xDb3_2 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 1300 140 1320 140 {}
N 1400 140 1470 140 {}
C {devices/lab_wire.sym} 1430 140 0 0 {name=l21 sig_type=std_logic lab=b_t3}
C {devices/ipin.sym} -160 280 0 0 {name=p3 lab=c}
C {sky130_stdcells/buf_1.sym} 0 280 0 0 {name=xDc1_0 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N -160 280 -40 280 {}
N 40 280 110 280 {}
C {devices/lab_wire.sym} 70 280 0 0 {name=l22 sig_type=std_logic lab=c_t1_0}
C {sky130_stdcells/buf_1.sym} 170 280 0 0 {name=xDc1_1 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 110 280 130 280 {}
N 210 280 280 280 {}
C {devices/lab_wire.sym} 240 280 0 0 {name=l23 sig_type=std_logic lab=c_t1_1}
C {sky130_stdcells/buf_1.sym} 340 280 0 0 {name=xDc1_2 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 280 280 300 280 {}
N 380 280 450 280 {}
C {devices/lab_wire.sym} 410 280 0 0 {name=l24 sig_type=std_logic lab=c_t1}
C {sky130_stdcells/buf_1.sym} 510 280 0 0 {name=xDc2_0 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 450 280 470 280 {}
N 550 280 620 280 {}
C {devices/lab_wire.sym} 580 280 0 0 {name=l25 sig_type=std_logic lab=c_t2_0}
C {sky130_stdcells/buf_1.sym} 680 280 0 0 {name=xDc2_1 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 620 280 640 280 {}
N 720 280 790 280 {}
C {devices/lab_wire.sym} 750 280 0 0 {name=l26 sig_type=std_logic lab=c_t2_1}
C {sky130_stdcells/buf_1.sym} 850 280 0 0 {name=xDc2_2 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 790 280 810 280 {}
N 890 280 960 280 {}
C {devices/lab_wire.sym} 920 280 0 0 {name=l27 sig_type=std_logic lab=c_t2}
C {sky130_stdcells/buf_1.sym} 1020 280 0 0 {name=xDcx VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 960 280 980 280 {}
N 1060 280 1130 280 {}
C {devices/lab_pin.sym} 1130 280 0 1 {name=l28 sig_type=std_logic lab=c_m}
T {_or: rises early, falls late      _and: rises late, falls early} -160 380 0 0 0.3 0.3 {}
C {sky130_stdcells/or2_1.sym} 0 480 0 0 {name=xSa_o VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N -130 460 -60 460 {}
C {devices/lab_pin.sym} -130 460 0 0 {name=l29 sig_type=std_logic lab=a}
N -130 500 -60 500 {}
C {devices/lab_pin.sym} -130 500 0 0 {name=l30 sig_type=std_logic lab=a_t4}
N 60 480 130 480 {}
C {devices/lab_pin.sym} 130 480 0 1 {name=l31 sig_type=std_logic lab=a_or}
C {sky130_stdcells/and2_1.sym} 0 600 0 0 {name=xSa_a VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N -130 580 -60 580 {}
C {devices/lab_pin.sym} -130 580 0 0 {name=l32 sig_type=std_logic lab=a}
N -130 620 -60 620 {}
C {devices/lab_pin.sym} -130 620 0 0 {name=l33 sig_type=std_logic lab=a_t4}
N 60 600 130 600 {}
C {devices/lab_pin.sym} 130 600 0 1 {name=l34 sig_type=std_logic lab=a_and}
C {sky130_stdcells/or2_1.sym} 0 720 0 0 {name=xSb_o VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N -130 700 -60 700 {}
C {devices/lab_pin.sym} -130 700 0 0 {name=l35 sig_type=std_logic lab=b_t1}
N -130 740 -60 740 {}
C {devices/lab_pin.sym} -130 740 0 0 {name=l36 sig_type=std_logic lab=b_t3}
N 60 720 130 720 {}
C {devices/lab_pin.sym} 130 720 0 1 {name=l37 sig_type=std_logic lab=b_or}
C {sky130_stdcells/and2_1.sym} 0 840 0 0 {name=xSb_a VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N -130 820 -60 820 {}
C {devices/lab_pin.sym} -130 820 0 0 {name=l38 sig_type=std_logic lab=b_t1}
N -130 860 -60 860 {}
C {devices/lab_pin.sym} -130 860 0 0 {name=l39 sig_type=std_logic lab=b_t3}
N 60 840 130 840 {}
C {devices/lab_pin.sym} 130 840 0 1 {name=l40 sig_type=std_logic lab=b_and}
C {sky130_stdcells/or3_1.sym} 760 500 0 0 {name=xG1 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 630 460 700 460 {}
C {devices/lab_pin.sym} 630 460 0 0 {name=l41 sig_type=std_logic lab=a_or}
N 630 500 700 500 {}
C {devices/lab_pin.sym} 630 500 0 0 {name=l42 sig_type=std_logic lab=b_or}
N 630 540 700 540 {}
C {devices/lab_pin.sym} 630 540 0 0 {name=l43 sig_type=std_logic lab=c_m}
C {sky130_stdcells/buf_4.sym} 1020 500 0 0 {name=xB1 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 820 500 980 500 {}
C {devices/lab_wire.sym} 910 500 0 0 {name=l44 sig_type=std_logic lab=x1}
N 1060 500 1180 500 {}
C {devices/opin.sym} 1180 500 0 0 {name=p4 lab=t1}
C {sky130_stdcells/or2_1.sym} 760 640 0 0 {name=xG2 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 630 620 700 620 {}
C {devices/lab_pin.sym} 630 620 0 0 {name=l45 sig_type=std_logic lab=a_or}
N 630 660 700 660 {}
C {devices/lab_pin.sym} 630 660 0 0 {name=l46 sig_type=std_logic lab=b_or}
C {sky130_stdcells/buf_4.sym} 1020 640 0 0 {name=xB2 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 820 640 980 640 {}
C {devices/lab_wire.sym} 910 640 0 0 {name=l47 sig_type=std_logic lab=x2}
N 1060 640 1180 640 {}
C {devices/opin.sym} 1180 640 0 0 {name=p5 lab=t2}
C {sky130_stdcells/a21o_1.sym} 760 780 0 0 {name=xG3 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 630 740 680 740 {}
C {devices/lab_pin.sym} 630 740 0 0 {name=l48 sig_type=std_logic lab=b_and}
N 630 780 680 780 {}
C {devices/lab_pin.sym} 630 780 0 0 {name=l49 sig_type=std_logic lab=c_m}
N 630 820 680 820 {}
C {devices/lab_pin.sym} 630 820 0 0 {name=l50 sig_type=std_logic lab=a_or}
C {sky130_stdcells/buf_4.sym} 1020 780 0 0 {name=xB3 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 840 780 980 780 {}
C {devices/lab_wire.sym} 910 780 0 0 {name=l51 sig_type=std_logic lab=x3}
N 1060 780 1180 780 {}
C {devices/opin.sym} 1180 780 0 0 {name=p6 lab=t3}
C {sky130_stdcells/buf_1.sym} 760 920 0 0 {name=xG4 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 630 920 720 920 {}
C {devices/lab_pin.sym} 630 920 0 0 {name=l52 sig_type=std_logic lab=a_t2}
C {sky130_stdcells/buf_4.sym} 1020 920 0 0 {name=xB4 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 800 920 980 920 {}
C {devices/lab_wire.sym} 910 920 0 0 {name=l53 sig_type=std_logic lab=x4}
N 1060 920 1180 920 {}
C {devices/opin.sym} 1180 920 0 0 {name=p7 lab=t4}
C {sky130_stdcells/o21a_1.sym} 760 1060 0 0 {name=xG5 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 630 1020 680 1020 {}
C {devices/lab_pin.sym} 630 1020 0 0 {name=l54 sig_type=std_logic lab=b_or}
N 630 1060 680 1060 {}
C {devices/lab_pin.sym} 630 1060 0 0 {name=l55 sig_type=std_logic lab=c_m}
N 630 1100 680 1100 {}
C {devices/lab_pin.sym} 630 1100 0 0 {name=l56 sig_type=std_logic lab=a_and}
C {sky130_stdcells/buf_4.sym} 1020 1060 0 0 {name=xB5 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 840 1060 980 1060 {}
C {devices/lab_wire.sym} 910 1060 0 0 {name=l57 sig_type=std_logic lab=x5}
N 1060 1060 1180 1060 {}
C {devices/opin.sym} 1180 1060 0 0 {name=p8 lab=t5}
C {sky130_stdcells/and2_1.sym} 760 1200 0 0 {name=xG6 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 630 1180 700 1180 {}
C {devices/lab_pin.sym} 630 1180 0 0 {name=l58 sig_type=std_logic lab=a_and}
N 630 1220 700 1220 {}
C {devices/lab_pin.sym} 630 1220 0 0 {name=l59 sig_type=std_logic lab=b_and}
C {sky130_stdcells/buf_4.sym} 1020 1200 0 0 {name=xB6 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 820 1200 980 1200 {}
C {devices/lab_wire.sym} 910 1200 0 0 {name=l60 sig_type=std_logic lab=x6}
N 1060 1200 1180 1200 {}
C {devices/opin.sym} 1180 1200 0 0 {name=p9 lab=t6}
C {sky130_stdcells/and3_1.sym} 760 1340 0 0 {name=xG7 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 630 1300 700 1300 {}
C {devices/lab_pin.sym} 630 1300 0 0 {name=l61 sig_type=std_logic lab=a_and}
N 630 1340 700 1340 {}
C {devices/lab_pin.sym} 630 1340 0 0 {name=l62 sig_type=std_logic lab=b_and}
N 630 1380 700 1380 {}
C {devices/lab_pin.sym} 630 1380 0 0 {name=l63 sig_type=std_logic lab=c_m}
C {sky130_stdcells/buf_4.sym} 1020 1340 0 0 {name=xB7 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 820 1340 980 1340 {}
C {devices/lab_wire.sym} 910 1340 0 0 {name=l64 sig_type=std_logic lab=x7}
N 1060 1340 1180 1340 {}
C {devices/opin.sym} 1180 1340 0 0 {name=p10 lab=t7}
C {devices/iopin.sym} -160 1000 0 1 {name=p11 lab=avdd}
C {devices/iopin.sym} -160 1040 0 1 {name=p12 lab=avss}
T {3 bits to 7 lines: t<j> high when (a b c) >= j.  Make before break: no line drops out while the bits change} -300 -185 0 0 0.5 0.5 {}
