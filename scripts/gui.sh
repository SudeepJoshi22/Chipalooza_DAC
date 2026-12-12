#!/bin/bash
# Open xschem (GUI) inside the pinned image (scripts/env.sh), through WSLg or a Linux X server.
# usage: scripts/gui.sh designs/<name>/<name>.sch     open (or create, if the file does not exist yet) a schematic
#        scripts/gui.sh <folder> <schematic>          same, older two-argument form
#        scripts/gui.sh                               the r2r12 example
# Start a new design with scripts/new_design.sh <name>: it makes the folder, a schematic with the pins and the YAML.
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO="$(cd "$HERE/.." && pwd)"
source "$HERE/env.sh"
if [ $# -eq 1 ]; then DIR="$(dirname "$1")"; SCH="$(basename "$1")"; else DIR="${1:-r2r12}"; SCH="${2:-r2r12.sch}"; fi
case "$DIR" in /*) DIR="$(realpath --relative-to="$REPO" "$DIR")" ;; esac     # absolute path -> relative to the repo
if [ ! -d "$REPO/$DIR" ]; then echo "folder $DIR does not exist (new design? run scripts/new_design.sh <name>)"; exit 1; fi
docker run --rm --user "$(id -u):$(id -g)" --memory "$IIC_MEM" --memory-swap "$IIC_MEM" \
  -e DISPLAY="${DISPLAY:-:0}" -e LIBGL_ALWAYS_SOFTWARE=1 \
  -v /tmp/.X11-unix:/tmp/.X11-unix \
  -v "$REPO":/foss/designs \
  "$IIC_IMAGE" --skip bash -lc \
  "cd '/foss/designs/$DIR' && PDK=sky130A xschem --rcfile \$PDK_ROOT/sky130A/libs.tech/xschem/xschemrc '$SCH'" \
  2>&1 | grep --line-buffered -v '^\[INFO\]'
exit "${PIPESTATUS[0]}"
