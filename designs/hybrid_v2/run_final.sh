#!/bin/bash
# Checks of the drawn schematic hybrid12.sch (v2). Run from anywhere: bash designs/hybrid_v2/run_final.sh [jobs, default 3]
# ('@' in the list below = default value)
# Each job is one memory-capped container with one simulator (about 1 GB). About 2 hours with 3 jobs. Finished jobs are skipped:
# delete the .log in results/logs to repeat one. Summary: python3 designs/hybrid_v2/tools/summary.py
cd "$(dirname "$0")/../.." || exit 1
export V=designs/hybrid_v2 L=designs/hybrid_v2/results/logs IIC_MEM=1700m; mkdir -p $L $V/results/pieces $V/results/mismatch
exec 9> $L/.lock; flock -n 9 || { echo "run_final.sh is already running"; exit 1; }
job(){ n=$1; shift; [ -f $L/$n.log ] && return; "$@" > $L/$n.part 2>&1; r=$?; [ $r = 0 ] && mv $L/$n.part $L/$n.log; echo "$(date +%T) rc=$r $n"; }
b(){ scripts/bench.sh $1 $V/hybrid12.yaml "${@:2}"; }
piece(){ hi=$(($1+256)); [ $hi -gt 4095 ] && hi=4095; y=$V/_p$1.yaml; sed "s|^results:.*|results: results/pieces/$1|" $V/hybrid12.yaml > $y; scripts/bench.sh static $y --profile static_buf --lo $1 --hi $hi; r=$?; rm $y; return $r; }
tool(){ k=${5#@}; y=${6#@}; scripts/dk.sh . "SKEW_NS=${SKEW_NS:-0} CORNER=$2 TEMP=$3 AVDD=$4 KEEP=$k python3 $V/tools/$1.py ${y:-$V/hybrid12.yaml} ${*:7}"; }
sk(){ SKEW_NS=$1 tool glitch tt 27 3.3 @ $2 ${*:3}; }
mc(){ scripts/dk.sh . "python3 $V/tools/opmc.py $V/hybrid12.yaml -n 40 -j 1 --corner $1 --temp $2 --avdd $3 --csv $V/results/mismatch/opmc_$1.csv"; }
one(){ read -r n c <<< "$1"; job $n $c; }
export -f job sk b piece tool mc one
{
echo "noise b noise"; echo "idd b idd"; echo "settledirup b settle --dir up"; echo "settledirdown b settle --dir down"; echo "wake b wake"; echo "glitch b glitch"
for c in "ss -40 3.0" "ff 110 3.6"; do for t in blink glitch; do set -- $c; echo "${t}_$1 tool $t $1 $2 $3 @ @ 2047 2048"; done; done
echo "glitch_skew_v2 sk 0.25 @ 2047 2048"; echo "glitch_skew1_v2 sk 1 @ 2047 2048"; echo "glitch_skew1_v1 sk 1 designs/hybrid/hybrid12.yaml 2047 2048"
echo "blink_carries tool blink tt 27 3.3 @ @ 639 640 1151 1152 2304 2303"
echo "glitch_carries tool glitch tt 27 3.3 @ @ 1535 1536 1536 1535 3071 3072"
echo "glitch_639 tool glitch tt 27 3.3 @ @ 639 640 640 639 1151 1152"
echo "glitch_639_v1 tool glitch tt 27 3.3 @ designs/hybrid/hybrid12.yaml 639 640"
echo "glitch_wave_v2 tool glitch tt 27 3.3 $V/results/glitch_v2.txt @ 2047 2048"
echo "glitch_wave_v1 tool glitch tt 27 3.3 $V/results/glitch_v1.txt designs/hybrid/hybrid12.yaml 2047 2048"
for k in $(seq 0 256 3840); do echo "piece_$k piece $k"; done
echo "settle_ss_hh_up b settle --dir up --corner ss_hh --temp 110 --avdd 3.0"; echo "settle_ff_hh_up b settle --dir up --corner ff_hh --temp 110 --avdd 3.6"; echo "settle_ff_hh_down b settle --dir down --corner ff_hh --temp 110 --avdd 3.6"
echo "tt mc tt 27 3.3"; echo "ss mc ss -40 3.0"
} | tr '\n' '\0' | xargs -0 -P ${1:-3} -I{} bash -c 'one "{}"'
