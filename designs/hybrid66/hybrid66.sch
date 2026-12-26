v {xschem version=3.4.8 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
L 4 -580 -1080 1900 -1080 {}
L 4 1900 -1080 1900 1040 {}
L 4 -580 1040 1900 1040 {}
L 4 -580 -1080 -580 1040 {}
C {hybrid66_nobuf.sym} 600 0 0 0 {name=x1}
N -400 220 460 220 {}
C {devices/ipin.sym} -400 220 0 0 {name=p1 lab=d0}
N -400 180 460 180 {}
C {devices/ipin.sym} -400 180 0 0 {name=p2 lab=d1}
N -400 140 460 140 {}
C {devices/ipin.sym} -400 140 0 0 {name=p3 lab=d2}
N -400 100 460 100 {}
C {devices/ipin.sym} -400 100 0 0 {name=p4 lab=d3}
N -400 60 460 60 {}
C {devices/ipin.sym} -400 60 0 0 {name=p5 lab=d4}
N -400 20 460 20 {}
C {devices/ipin.sym} -400 20 0 0 {name=p6 lab=d5}
N -400 -20 460 -20 {}
C {devices/ipin.sym} -400 -20 0 0 {name=p7 lab=d6}
N -400 -60 460 -60 {}
C {devices/ipin.sym} -400 -60 0 0 {name=p8 lab=d7}
N -400 -100 460 -100 {}
C {devices/ipin.sym} -400 -100 0 0 {name=p9 lab=d8}
N -400 -140 460 -140 {}
C {devices/ipin.sym} -400 -140 0 0 {name=p10 lab=d9}
N -400 -180 460 -180 {}
C {devices/ipin.sym} -400 -180 0 0 {name=p11 lab=d10}
N -400 -220 460 -220 {}
C {devices/ipin.sym} -400 -220 0 0 {name=p12 lab=d11}
C {devices/lab_pin.sym} 620 -280 0 0 {name=l1 sig_type=std_logic lab=avdd}
C {devices/lab_pin.sym} 680 -280 0 1 {name=l2 sig_type=std_logic lab=dvdd}
C {devices/lab_pin.sym} 620 280 0 0 {name=l3 sig_type=std_logic lab=avss}
C {devices/lab_pin.sym} 680 280 0 1 {name=l4 sig_type=std_logic lab=dvss}
C {level_shifter.sym} -100 -640 0 0 {name=x2}
N -400 -630 -250 -630 {}
C {devices/ipin.sym} -400 -630 0 0 {name=p13 lab=ref_sel}
C {devices/lab_pin.sym} -250 -670 0 0 {name=l5 sig_type=std_logic lab=avdd}
C {devices/lab_pin.sym} -250 -650 0 0 {name=l6 sig_type=std_logic lab=dvdd}
C {devices/lab_pin.sym} -250 -610 0 0 {name=l7 sig_type=std_logic lab=dvss}
C {tg_x100.sym} 420 -780 0 0 {name=x3}
C {tg_x100.sym} 420 -520 0 0 {name=x4}
C {devices/lab_pin.sym} 460 -820 0 1 {name=l8 sig_type=std_logic lab=avdd}
C {devices/lab_pin.sym} 460 -740 0 1 {name=l9 sig_type=std_logic lab=avss}
C {devices/lab_pin.sym} 460 -560 0 1 {name=l10 sig_type=std_logic lab=avdd}
C {devices/lab_pin.sym} 460 -480 0 1 {name=l11 sig_type=std_logic lab=avss}
N 50 -670 240 -670 {}
N 420 -820 420 -850 {}
N 420 -850 240 -850 {}
N 240 -850 240 -450 {}
N 240 -450 420 -450 {}
N 420 -450 420 -480 {}
C {devices/lab_wire.sym} 130 -670 0 0 {name=l12 sig_type=std_logic lab=rs}
N 50 -650 300 -650 {}
N 420 -740 420 -720 {}
N 420 -720 300 -720 {}
N 300 -720 300 -580 {}
N 300 -580 420 -580 {}
N 420 -580 420 -560 {}
C {devices/lab_wire.sym} 130 -650 0 0 {name=l13 sig_type=std_logic lab=rsb}
C {devices/lab_pin.sym} 360 -780 0 0 {name=l14 sig_type=std_logic lab=avdd}
N -400 -520 360 -520 {}
C {devices/iopin.sym} -400 -520 0 1 {name=p14 lab=vrefh}
N 480 -780 540 -780 {}
N 540 -780 540 -520 {}
N 480 -520 540 -520 {}
N 540 -520 540 -280 {}
C {devices/lab_wire.sym} 540 -400 0 0 {name=l15 sig_type=std_logic lab=vtop}
T {ref_sel = 0: string top = avdd,  1: vrefh} 560 -800 0 0 0.25 0.25 {}
C {out_buffer.sym} 1400 0 0 0 {name=x5}
C {out_bias.sym} 1400 -400 0 0 {name=x6}
C {devices/lab_pin.sym} 1460 -80 0 1 {name=l16 sig_type=std_logic lab=avdd}
C {devices/lab_pin.sym} 1460 80 0 1 {name=l17 sig_type=std_logic lab=avss}
C {devices/lab_pin.sym} 1400 -500 0 1 {name=l18 sig_type=std_logic lab=avdd}
C {devices/lab_pin.sym} 1400 -300 0 1 {name=l19 sig_type=std_logic lab=avss}
N 740 0 1280 0 {}
C {devices/lab_wire.sym} 860 0 0 0 {name=l20 sig_type=std_logic lab=out_unbuf}
N 1520 0 1760 0 {}
C {devices/opin.sym} 1760 0 0 0 {name=p15 lab=out}
N 1520 -440 1560 -440 {}
C {devices/lab_pin.sym} 1560 -440 0 1 {name=l21 sig_type=std_logic lab=vbp1}
N 1520 -400 1560 -400 {}
C {devices/lab_pin.sym} 1560 -400 0 1 {name=l22 sig_type=std_logic lab=vbp2}
N 1520 -360 1560 -360 {}
C {devices/lab_pin.sym} 1560 -360 0 1 {name=l23 sig_type=std_logic lab=vbn2}
C {devices/lab_pin.sym} 1340 -80 0 0 {name=l24 sig_type=std_logic lab=vbp1}
C {devices/lab_pin.sym} 1380 -80 0 1 {name=l25 sig_type=std_logic lab=vbp2}
C {devices/lab_pin.sym} 1340 80 0 0 {name=l26 sig_type=std_logic lab=ibias}
C {devices/lab_pin.sym} 1380 80 0 1 {name=l27 sig_type=std_logic lab=vbn2}
N 1000 -440 1280 -440 {}
C {devices/ipin.sym} 1000 -440 0 0 {name=p16 lab=ibias}
C {tg_x1.sym} 1400 280 0 0 {name=x7}
C {devices/lab_pin.sym} 1440 240 0 1 {name=l28 sig_type=std_logic lab=avdd}
C {devices/lab_pin.sym} 1440 320 0 1 {name=l29 sig_type=std_logic lab=avss}
N 920 0 920 460 {}
N 920 460 1760 460 {}
C {devices/opin.sym} 1760 460 0 0 {name=p17 lab=out_unbuf}
N 920 280 1340 280 {}
N 1460 280 1640 280 {}
N 1640 280 1640 0 {}
T {bypass, on when buf_byp = 1} 1480 200 0 0 0.2 0.2 {}
C {level_shifter.sym} -100 560 0 0 {name=x8}
N -400 570 -250 570 {}
C {devices/ipin.sym} -400 570 0 0 {name=p18 lab=ena}
C {devices/lab_pin.sym} -250 530 0 0 {name=l30 sig_type=std_logic lab=avdd}
C {devices/lab_pin.sym} -250 550 0 0 {name=l31 sig_type=std_logic lab=dvdd}
C {devices/lab_pin.sym} -250 590 0 0 {name=l32 sig_type=std_logic lab=dvss}
C {level_shifter.sym} -100 760 0 0 {name=x9}
N -400 770 -250 770 {}
C {devices/ipin.sym} -400 770 0 0 {name=p19 lab=buf_byp}
C {devices/lab_pin.sym} -250 730 0 0 {name=l33 sig_type=std_logic lab=avdd}
C {devices/lab_pin.sym} -250 750 0 0 {name=l34 sig_type=std_logic lab=dvdd}
C {devices/lab_pin.sym} -250 790 0 0 {name=l35 sig_type=std_logic lab=dvss}
C {sky130_stdcells/and2_1.sym} 320 550 0 0 {name=x10 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
C {sky130_stdcells/inv_4.sym} 520 550 0 0 {name=x11 VGND=avss VNB=avss VPB=avdd VPWR=avdd prefix=sky130_fd_sc_hvl__}
N 50 530 260 530 {}
N 50 750 160 750 {}
N 160 750 160 570 {}
N 160 570 260 570 {}
N 380 550 480 550 {}
C {devices/lab_wire.sym} 425 550 0 0 {name=l36 sig_type=std_logic lab=en}
C {devices/lab_wire.sym} 640 550 0 0 {name=l37 sig_type=std_logic lab=enb}
N 430 550 430 610 {}
N 430 610 1160 610 {}
N 1160 610 1160 -400 {}
N 1160 -400 1280 -400 {}
N 1160 40 1280 40 {}
N 560 550 1100 550 {}
N 1100 550 1100 -360 {}
N 1100 -360 1280 -360 {}
N 50 730 1400 730 {}
N 1400 730 1400 320 {}
C {devices/lab_wire.sym} 700 730 0 0 {name=l38 sig_type=std_logic lab=byp}
N 160 750 1240 750 {}
N 1240 750 1240 220 {}
N 1240 220 1400 220 {}
N 1400 220 1400 240 {}
C {devices/lab_wire.sym} 700 750 0 0 {name=l39 sig_type=std_logic lab=bypb}
C {devices/iopin.sym} -400 -960 0 1 {name=p20 lab=avdd}
C {devices/iopin.sym} -400 -920 0 1 {name=p21 lab=avss}
C {devices/iopin.sym} -400 -880 0 1 {name=p22 lab=dvdd}
C {devices/iopin.sym} -400 -840 0 1 {name=p23 lab=dvss}
C {devices/ipin.sym} -400 900 0 0 {name=p24 lab=tst0}
C {devices/ipin.sym} -400 940 0 0 {name=p25 lab=tst1}
C {devices/ipin.sym} -400 980 0 0 {name=p26 lab=tst2}
T {tst0..tst2 reserved, not connected} -360 930 0 0 0.25 0.25 {}
T {12-bit hybrid DAC: 6-bit string + 6-bit R-2R core, reference select, output buffer, bypass} -560 -1065 0 0 0.5 0.5 {}
