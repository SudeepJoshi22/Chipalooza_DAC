#!/bin/bash
# Run the DAC bench inside IIC-OSIC-TOOLS.   usage: scripts/bench.sh <command> <design.yaml> [options]
#   e.g. scripts/bench.sh typical designs/golden/faulty.yaml        (see bench/README.md)
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
exec "$REPO/scripts/dk.sh" . "python3 bench/bench.py $(printf '%q ' "$@")"
