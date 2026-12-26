v {xschem version=3.4.8 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
L 4 -160 -880 1260 -880 {}
L 4 1260 -880 1260 130 {}
L 4 -160 130 1260 130 {}
L 4 -160 -880 -160 130 {}
C {sky130_fd_pr/res_high_po.sym} 0 -60 0 0 {name=R1 W=2.5 L=30.378 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} -20 -60 0 0 {name=l1 sig_type=std_logic lab=vss}
N 0 0 0 -30 {}
C {sky130_fd_pr/res_high_po.sym} 0 -140 0 0 {name=R2 W=2.5 L=30.378 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} -20 -140 0 0 {name=l2 sig_type=std_logic lab=vss}
N 0 -90 0 -110 {}
C {sky130_fd_pr/res_high_po.sym} 0 -220 0 0 {name=R3 W=2.5 L=30.378 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} -20 -220 0 0 {name=l3 sig_type=std_logic lab=vss}
N 0 -170 0 -190 {}
C {sky130_fd_pr/res_high_po.sym} 0 -300 0 0 {name=R4 W=2.5 L=30.378 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} -20 -300 0 0 {name=l4 sig_type=std_logic lab=vss}
N 0 -250 0 -270 {}
N 0 -330 0 -360 {}
C {sky130_fd_pr/res_high_po.sym} 0 -420 0 0 {name=R5 W=2.5 L=30.378 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} -20 -420 0 0 {name=l5 sig_type=std_logic lab=vss}
N 0 -360 0 -390 {}
C {sky130_fd_pr/res_high_po.sym} 0 -500 0 0 {name=R6 W=2.5 L=30.378 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} -20 -500 0 0 {name=l6 sig_type=std_logic lab=vss}
N 0 -450 0 -470 {}
C {sky130_fd_pr/res_high_po.sym} 0 -580 0 0 {name=R7 W=2.5 L=30.378 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} -20 -580 0 0 {name=l7 sig_type=std_logic lab=vss}
N 0 -530 0 -550 {}
C {sky130_fd_pr/res_high_po.sym} 0 -660 0 0 {name=R8 W=2.5 L=30.378 model=res_high_po spiceprefix=X mult=1}
C {devices/lab_pin.sym} -20 -660 0 0 {name=l8 sig_type=std_logic lab=vss}
N 0 -610 0 -630 {}
N 0 -690 0 -720 {}
N 0 60 0 0 {}
C {devices/iopin.sym} 0 60 0 1 {name=p1 lab=rlo}
N 0 -720 0 -760 {}
C {devices/iopin.sym} 0 -760 0 1 {name=p2 lab=rhi}
C {tg_x1.sym} 900 0 0 0 {name=x1}
C {tg_x1.sym} 900 -360 0 0 {name=x2}
C {devices/lab_pin.sym} 940 -40 0 1 {name=l9 sig_type=std_logic lab=vdd}
C {devices/lab_pin.sym} 940 40 0 1 {name=l10 sig_type=std_logic lab=vss}
C {devices/lab_pin.sym} 940 -400 0 1 {name=l11 sig_type=std_logic lab=vdd}
C {devices/lab_pin.sym} 940 -320 0 1 {name=l12 sig_type=std_logic lab=vss}
N 0 0 840 0 {}
N 0 -360 840 -360 {}
C {devices/lab_wire.sym} 200 0 0 0 {name=l13 sig_type=std_logic lab=tap_even}
C {devices/lab_wire.sym} 200 -360 0 0 {name=l14 sig_type=std_logic lab=tap_odd}
N 960 0 1080 0 {}
C {devices/iopin.sym} 1080 0 0 0 {name=p3 lab=a}
N 960 -360 1080 -360 {}
C {devices/iopin.sym} 1080 -360 0 0 {name=p4 lab=b}
C {sky130_stdcells/nand2_1.sym} 420 -460 0 0 {name=x3 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
C {sky130_stdcells/inv_2.sym} 620 -460 0 0 {name=x4 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
N 180 -480 360 -480 {}
C {devices/ipin.sym} 180 -480 0 0 {name=p5 lab=row}
N 180 -440 360 -440 {}
C {devices/ipin.sym} 180 -440 0 0 {name=p6 lab=blk}
N 480 -460 580 -460 {}
N 530 -460 530 -510 {}
N 530 -510 900 -510 {}
N 900 -510 900 -400 {}
N 660 -460 760 -460 {}
N 760 -460 760 -280 {}
N 760 -280 900 -280 {}
N 900 -280 900 -320 {}
N 760 -460 760 -570 {}
N 760 -570 1080 -570 {}
C {devices/opin.sym} 1080 -570 0 0 {name=p7 lab=sel}
C {devices/lab_wire.sym} 700 -460 0 0 {name=l15 sig_type=std_logic lab=sel}
C {sky130_stdcells/a22oi_1.sym} 420 -150 0 0 {name=x5 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
C {sky130_stdcells/inv_2.sym} 660 -150 0 0 {name=x6 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
N 180 -170 340 -170 {}
C {devices/ipin.sym} 180 -170 0 0 {name=p8 lab=s0b}
N 180 -130 340 -130 {}
C {devices/ipin.sym} 180 -130 0 0 {name=p9 lab=selp}
N 180 -90 340 -90 {}
C {devices/ipin.sym} 180 -90 0 0 {name=p10 lab=s0}
C {devices/lab_pin.sym} 340 -210 0 0 {name=l16 sig_type=std_logic lab=sel}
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
T {odd tap on when sel = row and blk} 1000 -300 0 0 0.25 0.25 {}
T {String slice: 2 segments, even tap to bus a, odd tap to bus b} -140 -865 0 0 0.5 0.5 {}
