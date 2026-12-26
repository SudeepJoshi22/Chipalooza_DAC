v {xschem version=3.4.8 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
L 4 -480 -1640 2620 -1640 {}
L 4 2620 -1640 2620 900 {}
L 4 -480 900 2620 900 {}
L 4 -480 -1640 -480 900 {}
C {level_shift12.sym} 0 0 0 0 {name=x1}
N -40 -320 -40 -360 {}
N 40 -320 40 -360 {}
N -40 320 -40 360 {}
N 40 320 40 360 {}
C {devices/lab_pin.sym} -40 -360 0 0 {name=l1 sig_type=std_logic lab=avdd}
C {devices/lab_pin.sym} 40 -360 0 1 {name=l2 sig_type=std_logic lab=dvdd}
C {devices/lab_pin.sym} -40 360 0 0 {name=l3 sig_type=std_logic lab=avss}
C {devices/lab_pin.sym} 40 360 0 1 {name=l4 sig_type=std_logic lab=dvss}
N -280 260 -110 260 {}
C {devices/ipin.sym} -280 260 0 0 {name=p1 lab=d0}
N -280 220 -110 220 {}
C {devices/ipin.sym} -280 220 0 0 {name=p2 lab=d1}
N -280 180 -110 180 {}
C {devices/ipin.sym} -280 180 0 0 {name=p3 lab=d2}
N -280 140 -110 140 {}
C {devices/ipin.sym} -280 140 0 0 {name=p4 lab=d3}
N -280 100 -110 100 {}
C {devices/ipin.sym} -280 100 0 0 {name=p5 lab=d4}
N -280 60 -110 60 {}
C {devices/ipin.sym} -280 60 0 0 {name=p6 lab=d5}
N -280 -20 -110 -20 {}
C {devices/ipin.sym} -280 -20 0 0 {name=p7 lab=d6}
N -280 -60 -110 -60 {}
C {devices/ipin.sym} -280 -60 0 0 {name=p8 lab=d7}
N -280 -100 -110 -100 {}
C {devices/ipin.sym} -280 -100 0 0 {name=p9 lab=d8}
N -280 -140 -110 -140 {}
C {devices/ipin.sym} -280 -140 0 0 {name=p10 lab=d9}
N -280 -180 -110 -180 {}
C {devices/ipin.sym} -280 -180 0 0 {name=p11 lab=d10}
N -280 -220 -110 -220 {}
C {devices/ipin.sym} -280 -220 0 0 {name=p12 lab=d11}
C {dec2to4.sym} 460 -900 0 0 {name=x2}
C {dec3to8.sym} 460 -480 0 0 {name=x3}
C {devices/lab_pin.sym} 460 -1020 0 1 {name=l5 sig_type=std_logic lab=avdd}
C {devices/lab_pin.sym} 460 -780 0 1 {name=l6 sig_type=std_logic lab=avss}
C {devices/lab_pin.sym} 460 -680 0 1 {name=l7 sig_type=std_logic lab=avdd}
C {devices/lab_pin.sym} 460 -280 0 1 {name=l8 sig_type=std_logic lab=avss}
N 110 -220 200 -220 {}
N 200 -220 200 -930 {}
N 200 -930 360 -930 {}
N 110 -180 225 -180 {}
N 225 -180 225 -870 {}
N 225 -870 360 -870 {}
N 110 -140 250 -140 {}
N 250 -140 250 -540 {}
N 250 -540 360 -540 {}
N 110 -100 275 -100 {}
N 275 -100 275 -480 {}
N 275 -480 360 -480 {}
N 110 -60 300 -60 {}
N 300 -60 300 -420 {}
N 300 -420 360 -420 {}
C {string_block_buf.sym} 1200 -100 0 0 {name=x4}
C {string_block_buf.sym} 1200 -420 0 0 {name=x5}
C {string_block_buf.sym} 1200 -740 0 0 {name=x6}
C {string_block_buf.sym} 1200 -1060 0 0 {name=x7}
C {string_end_buf.sym} 1200 -1350 0 0 {name=x8}
C {devices/lab_pin.sym} 1280 -210 0 1 {name=l9 sig_type=std_logic lab=avdd}
C {devices/lab_pin.sym} 1280 10 0 1 {name=l10 sig_type=std_logic lab=avss}
C {devices/lab_pin.sym} 1280 -530 0 1 {name=l11 sig_type=std_logic lab=avdd}
C {devices/lab_pin.sym} 1280 -310 0 1 {name=l12 sig_type=std_logic lab=avss}
C {devices/lab_pin.sym} 1280 -850 0 1 {name=l13 sig_type=std_logic lab=avdd}
C {devices/lab_pin.sym} 1280 -630 0 1 {name=l14 sig_type=std_logic lab=avss}
C {devices/lab_pin.sym} 1280 -1170 0 1 {name=l15 sig_type=std_logic lab=avdd}
C {devices/lab_pin.sym} 1280 -950 0 1 {name=l16 sig_type=std_logic lab=avss}
C {devices/lab_pin.sym} 1280 -1430 0 1 {name=l17 sig_type=std_logic lab=avdd}
C {devices/lab_pin.sym} 1280 -1270 0 1 {name=l18 sig_type=std_logic lab=avss}
N 1140 -210 1140 -310 {}
N 1220 -210 1220 -310 {}
N 1140 -530 1140 -630 {}
N 1220 -530 1220 -630 {}
N 1140 -850 1140 -950 {}
N 1220 -850 1220 -950 {}
N 1140 -1170 1140 -1270 {}
N 1220 -1170 1220 -1270 {}
N 1140 -1220 740 -1220 {}
C {devices/iopin.sym} 740 -1220 0 1 {name=p13 lab=vrefh}
N 1140 10 1140 80 {}
C {devices/lab_pin.sym} 1140 80 0 0 {name=l19 sig_type=std_logic lab=avss}
N 1220 10 1220 80 {}
C {devices/lab_pin.sym} 1220 80 0 1 {name=l20 sig_type=std_logic lab=avss}
T {bottom of string} 1100 105 0 0 0.25 0.25 {}
N 740 -1120 740 -140 {lab=row[7:0]}
C {devices/bus_tap.sym} 740 -330 0 1 {name=l21 lab=[0]}
N 560 -340 730 -340 {}
T {row[0]} 650 -356 0 0 0.2 0.2 {}
C {devices/bus_tap.sym} 740 -370 0 1 {name=l22 lab=[1]}
N 560 -380 730 -380 {}
T {row[1]} 650 -396 0 0 0.2 0.2 {}
C {devices/bus_tap.sym} 740 -410 0 1 {name=l23 lab=[2]}
N 560 -420 730 -420 {}
T {row[2]} 650 -436 0 0 0.2 0.2 {}
C {devices/bus_tap.sym} 740 -450 0 1 {name=l24 lab=[3]}
N 560 -460 730 -460 {}
T {row[3]} 650 -476 0 0 0.2 0.2 {}
C {devices/bus_tap.sym} 740 -490 0 1 {name=l25 lab=[4]}
N 560 -500 730 -500 {}
T {row[4]} 650 -516 0 0 0.2 0.2 {}
C {devices/bus_tap.sym} 740 -530 0 1 {name=l26 lab=[5]}
N 560 -540 730 -540 {}
T {row[5]} 650 -556 0 0 0.2 0.2 {}
C {devices/bus_tap.sym} 740 -570 0 1 {name=l27 lab=[6]}
N 560 -580 730 -580 {}
T {row[6]} 650 -596 0 0 0.2 0.2 {}
C {devices/bus_tap.sym} 740 -610 0 1 {name=l28 lab=[7]}
N 560 -620 730 -620 {}
T {row[7]} 650 -636 0 0 0.2 0.2 {}
N 740 -160 1070 -160 {lab=row[7:0]}
N 740 -480 1070 -480 {lab=row[7:0]}
N 740 -800 1070 -800 {lab=row[7:0]}
N 740 -1120 1070 -1120 {lab=row[7:0]}
C {devices/lab_wire.sym} 830 -1120 0 0 {name=l29 sig_type=std_logic lab=row[7:0]}
N 560 -840 790 -840 {}
N 790 -840 790 -120 {}
N 790 -120 1070 -120 {}
C {devices/lab_wire.sym} 640 -840 0 0 {name=l30 sig_type=std_logic lab=blk0}
N 560 -880 815 -880 {}
N 815 -880 815 -440 {}
N 815 -440 1070 -440 {}
C {devices/lab_wire.sym} 640 -880 0 0 {name=l31 sig_type=std_logic lab=blk1}
N 560 -920 840 -920 {}
N 840 -920 840 -760 {}
N 840 -760 1070 -760 {}
C {devices/lab_wire.sym} 640 -920 0 0 {name=l32 sig_type=std_logic lab=blk2}
N 560 -960 865 -960 {}
N 865 -960 865 -1080 {}
N 865 -1080 1070 -1080 {}
C {devices/lab_wire.sym} 640 -960 0 0 {name=l33 sig_type=std_logic lab=blk3}
N 110 -20 910 -20 {}
N 110 40 940 40 {}
C {devices/lab_wire.sym} 560 -20 0 0 {name=l34 sig_type=std_logic lab=s0}
C {devices/lab_wire.sym} 560 40 0 0 {name=l35 sig_type=std_logic lab=s0b}
N 910 -1330 910 420 {}
N 940 -1000 940 40 {}
N 910 -1330 1070 -1330 {}
N 910 -80 1070 -80 {}
N 940 -40 1070 -40 {}
N 910 -400 1070 -400 {}
N 940 -360 1070 -360 {}
N 910 -720 1070 -720 {}
N 940 -680 1070 -680 {}
N 910 -1040 1070 -1040 {}
N 940 -1000 1070 -1000 {}
N 1460 -1320 1460 260 {}
N 1410 -1090 1410 560 {}
N 1330 -1320 1460 -1320 {}
N 1330 -70 1460 -70 {}
N 1330 -130 1410 -130 {}
N 1330 -390 1460 -390 {}
N 1330 -450 1410 -450 {}
N 1330 -710 1460 -710 {}
N 1330 -770 1410 -770 {}
N 1330 -1030 1460 -1030 {}
N 1330 -1090 1410 -1090 {}
C {r2r6_buf.sym} 2200 460 0 0 {name=x9}
N 2200 280 2200 260 {}
C {devices/lab_pin.sym} 2200 260 0 1 {name=l36 sig_type=std_logic lab=avdd}
N 2200 640 2200 660 {}
C {devices/lab_pin.sym} 2200 660 0 1 {name=l37 sig_type=std_logic lab=avss}
C {buf_inner.sym} 1720 260 0 0 {name=x10}
C {buf_inner.sym} 1720 560 0 0 {name=x11}
N 1460 260 1600 260 {}
N 1410 560 1600 560 {}
C {devices/lab_wire.sym} 1480 260 0 0 {name=l38 sig_type=std_logic lab=bus_a}
C {devices/lab_wire.sym} 1480 560 0 0 {name=l39 sig_type=std_logic lab=bus_b}
N 1840 260 1940 260 {}
N 1940 260 1940 340 {}
N 1940 340 2080 340 {}
N 1840 560 1900 560 {}
N 1900 560 1900 380 {}
N 1900 380 2080 380 {}
C {devices/lab_wire.sym} 1960 340 0 0 {name=l40 sig_type=std_logic lab=va}
C {devices/lab_wire.sym} 1960 380 0 0 {name=l41 sig_type=std_logic lab=vb}
C {devices/lab_pin.sym} 1660 180 0 0 {name=l42 sig_type=std_logic lab=vbp1}
C {devices/lab_pin.sym} 1700 180 0 1 {name=l43 sig_type=std_logic lab=vbp2}
C {devices/lab_pin.sym} 1660 340 0 0 {name=l44 sig_type=std_logic lab=ibias}
C {devices/lab_pin.sym} 1700 340 0 1 {name=l45 sig_type=std_logic lab=vbn2}
C {devices/lab_pin.sym} 1780 180 0 1 {name=l46 sig_type=std_logic lab=avdd}
C {devices/lab_pin.sym} 1780 340 0 1 {name=l47 sig_type=std_logic lab=avss}
C {devices/lab_pin.sym} 1660 480 0 0 {name=l48 sig_type=std_logic lab=vbp1}
C {devices/lab_pin.sym} 1700 480 0 1 {name=l49 sig_type=std_logic lab=vbp2}
C {devices/lab_pin.sym} 1660 640 0 0 {name=l50 sig_type=std_logic lab=ibias}
C {devices/lab_pin.sym} 1700 640 0 1 {name=l51 sig_type=std_logic lab=vbn2}
C {devices/lab_pin.sym} 1780 480 0 1 {name=l52 sig_type=std_logic lab=avdd}
C {devices/lab_pin.sym} 1780 640 0 1 {name=l53 sig_type=std_logic lab=avss}
C {buf_bias.sym} 1720 0 0 0 {name=x12}
N 1540 0 1620 0 {}
C {devices/ipin.sym} 1540 0 0 0 {name=p14 lab=ibias}
C {devices/lab_pin.sym} 1720 -100 0 1 {name=l54 sig_type=std_logic lab=avdd}
C {devices/lab_pin.sym} 1720 100 0 1 {name=l55 sig_type=std_logic lab=avss}
N 1820 -60 1860 -60 {}
C {devices/lab_pin.sym} 1860 -60 0 1 {name=l56 sig_type=std_logic lab=vbp1}
N 1820 -20 1860 -20 {}
C {devices/lab_pin.sym} 1860 -20 0 1 {name=l57 sig_type=std_logic lab=vbp2}
N 1820 60 1860 60 {}
C {devices/lab_pin.sym} 1860 60 0 1 {name=l58 sig_type=std_logic lab=vbn2}
N 910 420 2080 420 {}
N 110 260 200 260 {}
N 200 260 200 800 {}
N 200 800 2040 800 {}
N 2040 800 2040 580 {}
N 2040 580 2080 580 {}
C {devices/lab_wire.sym} 560 800 0 0 {name=l59 sig_type=std_logic lab=f0}
N 110 220 225 220 {}
N 225 220 225 780 {}
N 225 780 2020 780 {}
N 2020 780 2020 560 {}
N 2020 560 2080 560 {}
C {devices/lab_wire.sym} 560 780 0 0 {name=l60 sig_type=std_logic lab=f1}
N 110 180 250 180 {}
N 250 180 250 760 {}
N 250 760 2000 760 {}
N 2000 760 2000 540 {}
N 2000 540 2080 540 {}
C {devices/lab_wire.sym} 560 760 0 0 {name=l61 sig_type=std_logic lab=f2}
N 110 140 275 140 {}
N 275 140 275 740 {}
N 275 740 1980 740 {}
N 1980 740 1980 520 {}
N 1980 520 2080 520 {}
C {devices/lab_wire.sym} 560 740 0 0 {name=l62 sig_type=std_logic lab=f3}
N 110 100 300 100 {}
N 300 100 300 720 {}
N 300 720 1960 720 {}
N 1960 720 1960 500 {}
N 1960 500 2080 500 {}
C {devices/lab_wire.sym} 560 720 0 0 {name=l63 sig_type=std_logic lab=f4}
N 110 60 325 60 {}
N 325 60 325 700 {}
N 325 700 1940 700 {}
N 1940 700 1940 480 {}
N 1940 480 2080 480 {}
C {devices/lab_wire.sym} 560 700 0 0 {name=l64 sig_type=std_logic lab=f5}
N 2320 460 2440 460 {}
C {devices/opin.sym} 2440 460 0 0 {name=p15 lab=out}
C {devices/iopin.sym} -280 -1200 0 1 {name=p16 lab=avdd}
C {devices/iopin.sym} -280 -1160 0 1 {name=p17 lab=avss}
C {devices/iopin.sym} -280 -1120 0 1 {name=p18 lab=dvdd}
C {devices/iopin.sym} -280 -1080 0 1 {name=p19 lab=dvss}
T {segment k = d11..d6 selects taps k and k+1.  Even taps go to bus a, odd taps to bus b.} -300 -1500 0 0 0.35 0.35 {}
T {s0 = d6 = odd segment: the ladder swaps a and b, so only one tap moves per segment step.} -300 -1460 0 0 0.35 0.35 {}
T {d5..d0 divide the step between the two taps.   out = vrefh x code / 4096} -300 -1420 0 0 0.35 0.35 {}
T {12-bit hybrid DAC, 6-bit string + 6-bit R-2R, own buffers between string and ladder} -460 -1625 0 0 0.5 0.5 {}
