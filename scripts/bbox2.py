import pya
ly=pya.Layout(); ly.read("/foss/designs/ref/sky130_ef_ip__samplehold/gds/sky130_ef_ip__samplehold.gds.gz")
for c in ly.each_cell():
    if c.name in ("follower_amp","sky130_ef_ip__samplehold"):
        b=c.dbbox(); print(c.name, round(b.width(),1),"x",round(b.height(),1),"=",round(b.width()*b.height()),"um2")
