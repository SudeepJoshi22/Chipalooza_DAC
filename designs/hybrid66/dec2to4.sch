v {xschem version=3.4.8 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
L 4 -120 -640 900 -640 {}
L 4 900 -640 900 360 {}
L 4 -120 360 900 360 {}
L 4 -120 -640 -120 360 {}
C {devices/ipin.sym} 0 160 0 0 {name=p1 lab=a0}
C {sky130_stdcells/inv_4.sym} 100 160 0 0 {name=x1 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
N 0 160 60 160 {}
N 30 160 30 200 {}
N 30 200 260 200 {}
N 260 200 260 -500 {}
N 140 160 300 160 {}
N 300 160 300 -500 {}
T {a0} 248 -525 0 0 0.2 0.2 {}
T {/a0} 288 -525 0 0 0.2 0.2 {}
C {devices/ipin.sym} 0 240 0 0 {name=p2 lab=a1}
C {sky130_stdcells/inv_4.sym} 100 240 0 0 {name=x2 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
N 0 240 60 240 {}
N 30 240 30 280 {}
N 30 280 340 280 {}
N 340 280 340 -500 {}
N 140 240 380 240 {}
N 380 240 380 -500 {}
T {a1} 328 -525 0 0 0.2 0.2 {}
T {/a1} 368 -525 0 0 0.2 0.2 {}
C {sky130_stdcells/nand2_1.sym} 520 0 0 0 {name=x3 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
N 300 -20 460 -20 {}
N 380 20 460 20 {}
C {sky130_stdcells/inv_4.sym} 680 0 0 0 {name=x4 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
N 580 0 640 0 {}
N 720 0 800 0 {}
C {devices/opin.sym} 800 0 0 0 {name=p3 lab=y0}
C {sky130_stdcells/nand2_1.sym} 520 -140 0 0 {name=x5 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
N 260 -160 460 -160 {}
N 380 -120 460 -120 {}
C {sky130_stdcells/inv_4.sym} 680 -140 0 0 {name=x6 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
N 580 -140 640 -140 {}
N 720 -140 800 -140 {}
C {devices/opin.sym} 800 -140 0 0 {name=p4 lab=y1}
C {sky130_stdcells/nand2_1.sym} 520 -280 0 0 {name=x7 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
N 300 -300 460 -300 {}
N 340 -260 460 -260 {}
C {sky130_stdcells/inv_4.sym} 680 -280 0 0 {name=x8 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
N 580 -280 640 -280 {}
N 720 -280 800 -280 {}
C {devices/opin.sym} 800 -280 0 0 {name=p5 lab=y2}
C {sky130_stdcells/nand2_1.sym} 520 -420 0 0 {name=x9 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
N 260 -440 460 -440 {}
N 340 -400 460 -400 {}
C {sky130_stdcells/inv_4.sym} 680 -420 0 0 {name=x10 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
N 580 -420 640 -420 {}
N 720 -420 800 -420 {}
C {devices/opin.sym} 800 -420 0 0 {name=p6 lab=y3}
C {devices/iopin.sym} 0 -500 0 1 {name=p7 lab=vdd}
C {devices/iopin.sym} 0 -460 0 1 {name=p8 lab=vss}
T {2 to 4 decoder: y_k is high when a = k} -100 -625 0 0 0.5 0.5 {}
