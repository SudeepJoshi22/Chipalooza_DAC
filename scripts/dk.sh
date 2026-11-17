#!/bin/bash
# Run a command inside the iic-osic-tools container with the repo root mounted at /foss/designs.
# usage: scripts/dk.sh <subdir-relative-to-repo> '<command>'     e.g.  scripts/dk.sh r2r12 'python3 gen_sch.py'
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SUB="${1:-.}"; shift
exec docker run --rm -v "$REPO":/foss/designs hpretl/iic-osic-tools:latest --skip bash -lc "export PDK=sky130A; cd /foss/designs/$SUB && $*" 2>&1 | grep -v '^\[INFO\]'
