#!/bin/bash
# Open xschem (GUI) on a schematic inside the container, straight through WSLg. No image pull, no VNC.
# usage: scripts/gui.sh [folder] [schematic]       default: scripts/gui.sh r2r12 r2r12.sch
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
docker run --rm --user "$(id -u):$(id -g)" \
  -e DISPLAY="${DISPLAY:-:0}" -e LIBGL_ALWAYS_SOFTWARE=1 \
  -v /tmp/.X11-unix:/tmp/.X11-unix \
  -v "$REPO":/foss/designs \
  hpretl/iic-osic-tools:latest --skip bash -lc \
  "cd /foss/designs/${1:-r2r12} && PDK=sky130A xschem --rcfile \$PDK_ROOT/sky130A/libs.tech/xschem/xschemrc ${2:-r2r12.sch}" 2>&1 | grep -v '^\[INFO\]'
