#!/bin/bash
# Run one command inside the pinned IIC-OSIC-TOOLS image (scripts/env.sh), repo root mounted at /foss/designs.
# usage: scripts/dk.sh <subdir-relative-to-repo> '<command>'     e.g.  scripts/dk.sh r2r12 'python3 gen_sch.py'
# Memory is capped at IIC_MEM (scripts/env.sh). The container is removed after the command. Files it writes belong to you (--user). Exit status = the command's.
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO="$(cd "$HERE/.." && pwd)"
source "$HERE/env.sh"
SUB="${1:-.}"; shift
docker run --rm --user "$(id -u):$(id -g)" --memory "$IIC_MEM" --memory-swap "$IIC_MEM" \
  -v "$REPO":/foss/designs "$IIC_IMAGE" \
  --skip bash -lc "cd /foss/designs/$SUB && $*" 2>&1 | grep --line-buffered -v '^\[INFO\]'
rc="${PIPESTATUS[0]}"
[ "$rc" = 137 ] && echo "dk.sh: container killed (exit 137): it hit the memory cap IIC_MEM=$IIC_MEM (scripts/env.sh)" >&2
exit "$rc"
