#!/bin/bash
# Full static sweeps of the 12-bit series_r (about 7 GB per ngspice run: one run at a time, needs WSL memory >= 12 GB,
# see C:\Users\<you>\.wslconfig). Runs in the background and survives closing the terminal.
#   designs/series_r/run_static.sh            1) 4-code timing test, 2) static_buf 0..4095, 3) static_core 0..4095
#   tail -f designs/series_r/results/run_static.log      progress
# Results: designs/series_r/results/static_buf|static_core/tt_27C_3.3V/ (metrics.json, plot.png, data.txt)
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$REPO" || exit 1
MEM_GB=$(awk '/MemTotal/ {printf "%d", $2/1024/1024}' /proc/meminfo)
if [ "$MEM_GB" -lt 11 ]; then
  echo "WSL has ${MEM_GB} GB; series_r needs about 7 GB per run plus headroom. Set memory=12GB in .wslconfig, run"
  echo "'wsl --shutdown' in PowerShell, reopen WSL, and try again."; exit 1
fi
export IIC_MEM=10g          # container cap: one ngspice of ~7 GB fits, WSL keeps ~2 GB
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
