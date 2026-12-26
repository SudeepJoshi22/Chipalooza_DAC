v {xschem version=3.4.8 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
L 4 -640 -2280 480 -2280 {}
L 4 480 -2280 480 320 {}
L 4 -640 320 480 320 {}
L 4 -640 -2280 -640 320 {}
C {string_slice_nobuf.sym} 0 0 0 0 {name=x1}
C {devices/lab_pin.sym} 80 -110 0 1 {name=l1 sig_type=std_logic lab=vdd}
C {devices/lab_pin.sym} 80 110 0 1 {name=l2 sig_type=std_logic lab=vss}
N -60 110 -60 180 {}
C {devices/iopin.sym} -60 180 0 1 {name=p1 lab=rlo}
N 20 110 20 180 {}
C {devices/ipin.sym} 20 180 0 0 {name=p2 lab=selp}
C {devices/bus_tap.sym} -430 -50 0 0 {name=l3 lab=[0]}
N -420 -60 -130 -60 {}
T {row[0]} -400 -76 0 0 0.2 0.2 {}
N -130 -20 -200 -20 {}
N -130 20 -240 20 {}
N -130 60 -280 60 {}
N 130 -30 220 -30 {}
N 130 30 270 30 {}
C {string_slice_nobuf.sym} 0 -280 0 0 {name=x2}
C {devices/lab_pin.sym} 80 -390 0 1 {name=l4 sig_type=std_logic lab=vdd}
C {devices/lab_pin.sym} 80 -170 0 1 {name=l5 sig_type=std_logic lab=vss}
N -60 -110 -60 -170 {}
N 20 -110 20 -170 {}
C {devices/bus_tap.sym} -430 -330 0 0 {name=l6 lab=[1]}
N -420 -340 -130 -340 {}
T {row[1]} -400 -356 0 0 0.2 0.2 {}
N -130 -300 -200 -300 {}
N -130 -260 -240 -260 {}
N -130 -220 -280 -220 {}
N 130 -310 220 -310 {}
N 130 -250 270 -250 {}
C {string_slice_nobuf.sym} 0 -560 0 0 {name=x3}
C {devices/lab_pin.sym} 80 -670 0 1 {name=l7 sig_type=std_logic lab=vdd}
C {devices/lab_pin.sym} 80 -450 0 1 {name=l8 sig_type=std_logic lab=vss}
N -60 -390 -60 -450 {}
N 20 -390 20 -450 {}
C {devices/bus_tap.sym} -430 -610 0 0 {name=l9 lab=[2]}
N -420 -620 -130 -620 {}
T {row[2]} -400 -636 0 0 0.2 0.2 {}
N -130 -580 -200 -580 {}
N -130 -540 -240 -540 {}
N -130 -500 -280 -500 {}
N 130 -590 220 -590 {}
N 130 -530 270 -530 {}
C {string_slice_nobuf.sym} 0 -840 0 0 {name=x4}
C {devices/lab_pin.sym} 80 -950 0 1 {name=l10 sig_type=std_logic lab=vdd}
C {devices/lab_pin.sym} 80 -730 0 1 {name=l11 sig_type=std_logic lab=vss}
N -60 -670 -60 -730 {}
N 20 -670 20 -730 {}
C {devices/bus_tap.sym} -430 -890 0 0 {name=l12 lab=[3]}
N -420 -900 -130 -900 {}
T {row[3]} -400 -916 0 0 0.2 0.2 {}
N -130 -860 -200 -860 {}
N -130 -820 -240 -820 {}
N -130 -780 -280 -780 {}
N 130 -870 220 -870 {}
N 130 -810 270 -810 {}
C {string_slice_nobuf.sym} 0 -1120 0 0 {name=x5}
C {devices/lab_pin.sym} 80 -1230 0 1 {name=l13 sig_type=std_logic lab=vdd}
C {devices/lab_pin.sym} 80 -1010 0 1 {name=l14 sig_type=std_logic lab=vss}
N -60 -950 -60 -1010 {}
N 20 -950 20 -1010 {}
C {devices/bus_tap.sym} -430 -1170 0 0 {name=l15 lab=[4]}
N -420 -1180 -130 -1180 {}
T {row[4]} -400 -1196 0 0 0.2 0.2 {}
N -130 -1140 -200 -1140 {}
N -130 -1100 -240 -1100 {}
N -130 -1060 -280 -1060 {}
N 130 -1150 220 -1150 {}
N 130 -1090 270 -1090 {}
C {string_slice_nobuf.sym} 0 -1400 0 0 {name=x6}
C {devices/lab_pin.sym} 80 -1510 0 1 {name=l16 sig_type=std_logic lab=vdd}
C {devices/lab_pin.sym} 80 -1290 0 1 {name=l17 sig_type=std_logic lab=vss}
N -60 -1230 -60 -1290 {}
N 20 -1230 20 -1290 {}
C {devices/bus_tap.sym} -430 -1450 0 0 {name=l18 lab=[5]}
N -420 -1460 -130 -1460 {}
T {row[5]} -400 -1476 0 0 0.2 0.2 {}
N -130 -1420 -200 -1420 {}
N -130 -1380 -240 -1380 {}
N -130 -1340 -280 -1340 {}
N 130 -1430 220 -1430 {}
N 130 -1370 270 -1370 {}
C {string_slice_nobuf.sym} 0 -1680 0 0 {name=x7}
C {devices/lab_pin.sym} 80 -1790 0 1 {name=l19 sig_type=std_logic lab=vdd}
C {devices/lab_pin.sym} 80 -1570 0 1 {name=l20 sig_type=std_logic lab=vss}
N -60 -1510 -60 -1570 {}
N 20 -1510 20 -1570 {}
C {devices/bus_tap.sym} -430 -1730 0 0 {name=l21 lab=[6]}
N -420 -1740 -130 -1740 {}
T {row[6]} -400 -1756 0 0 0.2 0.2 {}
N -130 -1700 -200 -1700 {}
N -130 -1660 -240 -1660 {}
N -130 -1620 -280 -1620 {}
N 130 -1710 220 -1710 {}
N 130 -1650 270 -1650 {}
C {string_slice_nobuf.sym} 0 -1960 0 0 {name=x8}
C {devices/lab_pin.sym} 80 -2070 0 1 {name=l22 sig_type=std_logic lab=vdd}
C {devices/lab_pin.sym} 80 -1850 0 1 {name=l23 sig_type=std_logic lab=vss}
N -60 -1790 -60 -1850 {}
N 20 -1790 20 -1850 {}
C {devices/bus_tap.sym} -430 -2010 0 0 {name=l24 lab=[7]}
N -420 -2020 -130 -2020 {}
T {row[7]} -400 -2036 0 0 0.2 0.2 {}
N -130 -1980 -200 -1980 {}
N -130 -1940 -240 -1940 {}
N -130 -1900 -280 -1900 {}
N 130 -1990 220 -1990 {}
N 130 -1930 270 -1930 {}
N -60 -2070 -60 -2140 {}
C {devices/iopin.sym} -60 -2140 0 1 {name=p3 lab=rhi}
N 20 -2070 20 -2140 {}
C {devices/opin.sym} 20 -2140 0 0 {name=p4 lab=sel}
N -200 -1980 -200 180 {}
N -200 180 -460 180 {}
C {devices/ipin.sym} -460 180 0 0 {name=p5 lab=blk}
N -240 -1940 -240 220 {}
N -240 220 -460 220 {}
C {devices/ipin.sym} -460 220 0 0 {name=p6 lab=s0}
N -280 -1900 -280 260 {}
N -280 260 -460 260 {}
C {devices/ipin.sym} -460 260 0 0 {name=p7 lab=s0b}
N 220 -1990 220 100 {}
N 220 100 340 100 {}
C {devices/iopin.sym} 340 100 0 0 {name=p8 lab=b}
N 270 -1930 270 140 {}
N 270 140 340 140 {}
C {devices/iopin.sym} 340 140 0 0 {name=p9 lab=a}
C {devices/ipin.sym} -460 -2140 0 0 {name=p10 lab=row[7:0]}
N -460 -2140 -430 -2140 {lab=row[7:0]}
N -430 -2140 -430 -30 {lab=row[7:0]}
C {devices/iopin.sym} -460 -2060 0 1 {name=p11 lab=vdd}
C {devices/iopin.sym} -460 -2020 0 1 {name=p12 lab=vss}
T {String block: 8 slices = 16 segments} -620 -2265 0 0 0.5 0.5 {}
