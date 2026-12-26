v {xschem version=3.4.8 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
L 4 -120 -1200 980 -1200 {}
L 4 980 -1200 980 440 {}
L 4 -120 440 980 440 {}
L 4 -120 -1200 -120 440 {}
C {devices/ipin.sym} 0 160 0 0 {name=p1 lab=a0}
C {sky130_stdcells/inv_4.sym} 100 160 0 0 {name=x1 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
N 0 160 60 160 {}
N 30 160 30 200 {}
N 30 200 260 200 {}
N 260 200 260 -1060 {}
N 140 160 300 160 {}
N 300 160 300 -1060 {}
T {a0} 248 -1085 0 0 0.2 0.2 {}
T {/a0} 288 -1085 0 0 0.2 0.2 {}
C {devices/ipin.sym} 0 240 0 0 {name=p2 lab=a1}
C {sky130_stdcells/inv_4.sym} 100 240 0 0 {name=x2 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
N 0 240 60 240 {}
N 30 240 30 280 {}
N 30 280 340 280 {}
N 340 280 340 -1060 {}
N 140 240 380 240 {}
N 380 240 380 -1060 {}
T {a1} 328 -1085 0 0 0.2 0.2 {}
T {/a1} 368 -1085 0 0 0.2 0.2 {}
C {devices/ipin.sym} 0 320 0 0 {name=p3 lab=a2}
C {sky130_stdcells/inv_4.sym} 100 320 0 0 {name=x3 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
N 0 320 60 320 {}
N 30 320 30 360 {}
N 30 360 420 360 {}
N 420 360 420 -1060 {}
N 140 320 460 320 {}
N 460 320 460 -1060 {}
T {a2} 408 -1085 0 0 0.2 0.2 {}
T {/a2} 448 -1085 0 0 0.2 0.2 {}
C {sky130_stdcells/nand3_1.sym} 600 0 0 0 {name=x4 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
N 300 -40 540 -40 {}
N 380 0 540 0 {}
N 460 40 540 40 {}
C {sky130_stdcells/inv_4.sym} 760 0 0 0 {name=x5 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
N 660 0 720 0 {}
N 800 0 880 0 {}
C {devices/opin.sym} 880 0 0 0 {name=p4 lab=y0}
C {sky130_stdcells/nand3_1.sym} 600 -140 0 0 {name=x6 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
N 260 -180 540 -180 {}
N 380 -140 540 -140 {}
N 460 -100 540 -100 {}
C {sky130_stdcells/inv_4.sym} 760 -140 0 0 {name=x7 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
N 660 -140 720 -140 {}
N 800 -140 880 -140 {}
C {devices/opin.sym} 880 -140 0 0 {name=p5 lab=y1}
C {sky130_stdcells/nand3_1.sym} 600 -280 0 0 {name=x8 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
N 300 -320 540 -320 {}
N 340 -280 540 -280 {}
N 460 -240 540 -240 {}
C {sky130_stdcells/inv_4.sym} 760 -280 0 0 {name=x9 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
N 660 -280 720 -280 {}
N 800 -280 880 -280 {}
C {devices/opin.sym} 880 -280 0 0 {name=p6 lab=y2}
C {sky130_stdcells/nand3_1.sym} 600 -420 0 0 {name=x10 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
N 260 -460 540 -460 {}
N 340 -420 540 -420 {}
N 460 -380 540 -380 {}
C {sky130_stdcells/inv_4.sym} 760 -420 0 0 {name=x11 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
N 660 -420 720 -420 {}
N 800 -420 880 -420 {}
C {devices/opin.sym} 880 -420 0 0 {name=p7 lab=y3}
C {sky130_stdcells/nand3_1.sym} 600 -560 0 0 {name=x12 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
N 300 -600 540 -600 {}
N 380 -560 540 -560 {}
N 420 -520 540 -520 {}
C {sky130_stdcells/inv_4.sym} 760 -560 0 0 {name=x13 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
N 660 -560 720 -560 {}
N 800 -560 880 -560 {}
C {devices/opin.sym} 880 -560 0 0 {name=p8 lab=y4}
C {sky130_stdcells/nand3_1.sym} 600 -700 0 0 {name=x14 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
N 260 -740 540 -740 {}
N 380 -700 540 -700 {}
N 420 -660 540 -660 {}
C {sky130_stdcells/inv_4.sym} 760 -700 0 0 {name=x15 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
N 660 -700 720 -700 {}
N 800 -700 880 -700 {}
C {devices/opin.sym} 880 -700 0 0 {name=p9 lab=y5}
C {sky130_stdcells/nand3_1.sym} 600 -840 0 0 {name=x16 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
N 300 -880 540 -880 {}
N 340 -840 540 -840 {}
N 420 -800 540 -800 {}
C {sky130_stdcells/inv_4.sym} 760 -840 0 0 {name=x17 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
N 660 -840 720 -840 {}
N 800 -840 880 -840 {}
C {devices/opin.sym} 880 -840 0 0 {name=p10 lab=y6}
C {sky130_stdcells/nand3_1.sym} 600 -980 0 0 {name=x18 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
N 260 -1020 540 -1020 {}
N 340 -980 540 -980 {}
N 420 -940 540 -940 {}
C {sky130_stdcells/inv_4.sym} 760 -980 0 0 {name=x19 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
N 660 -980 720 -980 {}
N 800 -980 880 -980 {}
C {devices/opin.sym} 880 -980 0 0 {name=p11 lab=y7}
C {devices/iopin.sym} 0 -1060 0 1 {name=p12 lab=vdd}
C {devices/iopin.sym} 0 -1020 0 1 {name=p13 lab=vss}
T {3 to 8 decoder: y_k is high when a = k} -100 -1185 0 0 0.5 0.5 {}
