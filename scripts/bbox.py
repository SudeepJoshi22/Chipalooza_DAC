import pya
for name,path in [("lpopamp","/foss/designs/ref/sky130_rodovalho_ip__lpopamp/gds/lpopamp.gds")]:
    ly=pya.Layout(); ly.read(path); top=ly.top_cell()
    b=top.dbbox(); print(name, top.name, round(b.width(),1), "x", round(b.height(),1), "um =", round(b.width()*b.height()), "um2")
