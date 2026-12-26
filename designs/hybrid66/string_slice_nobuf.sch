v {xschem version=3.4.8 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
L 4 -160 -800 1260 -800 {}
L 4 1260 -800 1260 130 {}
L 4 -160 130 1260 130 {}
L 4 -160 -800 -160 130 {}
C {sky130_fd_pr/res_high_po.sym} 0 -60 0 0 {name=R1 W=14.5 L=21.039 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} -20 -60 0 0 {name=l1 sig_type=std_logic lab=vss}
N 0 0 0 -30 {}
N 0 -90 0 -320 {}
C {sky130_fd_pr/res_high_po.sym} 0 -380 0 0 {name=R2 W=14.5 L=21.039 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} -20 -380 0 0 {name=l2 sig_type=std_logic lab=vss}
N 0 -320 0 -350 {}
N 0 -410 0 -640 {}
N 0 60 0 0 {}
C {devices/iopin.sym} 0 60 0 1 {name=p1 lab=rlo}
N 0 -640 0 -680 {}
C {devices/iopin.sym} 0 -680 0 1 {name=p2 lab=rhi}
C {tg_x20.sym} 900 0 0 0 {name=x1}
C {tg_x20.sym} 900 -320 0 0 {name=x2}
C {devices/lab_pin.sym} 940 -40 0 1 {name=l3 sig_type=std_logic lab=vdd}
C {devices/lab_pin.sym} 940 40 0 1 {name=l4 sig_type=std_logic lab=vss}
C {devices/lab_pin.sym} 940 -360 0 1 {name=l5 sig_type=std_logic lab=vdd}
C {devices/lab_pin.sym} 940 -280 0 1 {name=l6 sig_type=std_logic lab=vss}
N 0 0 840 0 {}
N 0 -320 840 -320 {}
C {devices/lab_wire.sym} 200 0 0 0 {name=l7 sig_type=std_logic lab=tap_even}
C {devices/lab_wire.sym} 200 -320 0 0 {name=l8 sig_type=std_logic lab=tap_odd}
N 960 0 1080 0 {}
C {devices/iopin.sym} 1080 0 0 0 {name=p3 lab=a}
N 960 -320 1080 -320 {}
C {devices/iopin.sym} 1080 -320 0 0 {name=p4 lab=b}
C {sky130_stdcells/nand2_1.sym} 420 -420 0 0 {name=x3 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
C {sky130_stdcells/inv_2.sym} 620 -420 0 0 {name=x4 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
N 180 -440 360 -440 {}
C {devices/ipin.sym} 180 -440 0 0 {name=p5 lab=row}
N 180 -400 360 -400 {}
C {devices/ipin.sym} 180 -400 0 0 {name=p6 lab=blk}
N 480 -420 580 -420 {}
N 530 -420 530 -470 {}
N 530 -470 900 -470 {}
N 900 -470 900 -360 {}
N 660 -420 760 -420 {}
N 760 -420 760 -240 {}
N 760 -240 900 -240 {}
N 900 -240 900 -280 {}
N 760 -420 760 -530 {}
N 760 -530 1080 -530 {}
C {devices/opin.sym} 1080 -530 0 0 {name=p7 lab=sel}
C {devices/lab_wire.sym} 700 -420 0 0 {name=l9 sig_type=std_logic lab=sel}
C {sky130_stdcells/a22oi_1.sym} 420 -150 0 0 {name=x5 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
C {sky130_stdcells/inv_2.sym} 660 -150 0 0 {name=x6 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
N 180 -170 340 -170 {}
C {devices/ipin.sym} 180 -170 0 0 {name=p8 lab=s0b}
N 180 -130 340 -130 {}
C {devices/ipin.sym} 180 -130 0 0 {name=p9 lab=selp}
N 180 -90 340 -90 {}
C {devices/ipin.sym} 180 -90 0 0 {name=p10 lab=s0}
C {devices/lab_pin.sym} 340 -210 0 0 {name=l10 sig_type=std_logic lab=sel}
N 500 -150 620 -150 {}
N 560 -150 560 -200 {}
N 560 -200 900 -200 {}
N 900 -200 900 -40 {}
N 700 -150 760 -150 {}
N 760 -150 760 80 {}
N 760 80 900 80 {}
N 900 80 900 40 {}
C {devices/iopin.sym} 180 60 0 1 {name=p11 lab=vdd}
C {devices/iopin.sym} 300 60 0 1 {name=p12 lab=vss}
T {even tap on when (sel and /s0) or (selp and s0)} 400 50 0 0 0.25 0.25 {}
T {odd tap on when sel = row and blk} 1000 -260 0 0 0.25 0.25 {}
T {String slice: 2 segments, even tap to bus a, odd tap to bus b} -140 -785 0 0 0.5 0.5 {}
