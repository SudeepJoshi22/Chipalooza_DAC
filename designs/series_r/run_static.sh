#!/bin/bash
# Full static sweeps of the 12-bit series_r. One ngspice run needs more than 10 GB (killed at a 10 GB cap; ~15 GB
# estimated from the 8-bit block), so this needs a machine with >= 20 GB. Runs in the background, one run at a time.
#   designs/series_r/run_static.sh            1) 4-code timing test, 2) static_buf 0..4095, 3) static_core 0..4095
#   tail -f designs/series_r/results/run_static.log      progress
# Results: designs/series_r/results/static_buf|static_core/tt_27C_3.3V/ (metrics.json, plot.png, data.txt)
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$REPO" || exit 1
MEM_GB=$(awk '/MemTotal/ {printf "%d", $2/1024/1024}' /proc/meminfo)
if [ "$MEM_GB" -lt 20 ]; then
  echo "This machine has ${MEM_GB} GB; one series_r run needs about 15 GB. Use a machine with >= 20 GB."; exit 1
fi
export IIC_MEM=$((MEM_GB - 3))g     # container cap: leave 3 GB for the system
mkdir -p designs/series_r/results
LOG=designs/series_r/results/run_static.log
nohup bash -c '
  set -x
  date
  time scripts/bench.sh static designs/series_r/series_r.yaml --lo 2046 --hi 2049 -j 1 --timeout 3600 || exit 1
  date
  time scripts/bench.sh static designs/series_r/series_r.yaml --profile static_buf  -j 1 --timeout 400000
  date
  time scripts/bench.sh static designs/series_r/series_r.yaml --profile static_core -j 1 --timeout 400000
  date
' > "$LOG" 2>&1 &
echo "started (pid $!), log: $LOG"
