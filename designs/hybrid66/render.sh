#!/bin/bash
# Render every sheet (or the ones given) to img/<sheet>.png. Run: scripts/dk.sh designs/hybrid66 'bash render.sh'
export PDK=sky130A; mkdir -p img
ls ${@:-*.sch} | xargs -P6 -I{} sh -c 'b=$(basename {} .sch)
  timeout 20 xschem -q -x --rcfile $PDK_ROOT/sky130A/libs.tech/xschem/xschemrc --command "xschem zoom_full; xschem print svg $PWD/img/$b.svg 2400 1700" $PWD/{} >/dev/null 2>&1
  python3 -c "import cairosvg,sys; cairosvg.svg2png(url=sys.argv[1],write_to=sys.argv[2],output_width=2400,background_color=\"white\")" img/$b.svg img/$b.png && rm -f img/$b.svg'
