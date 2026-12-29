#!/bin/bash
# Wide simulation set of the drawn schematic (v2 with self-timed latches): corners, supplies, external reference, many mismatch chips.
#   bash designs/hybrid_v2/run_pvt.sh [jobs, default 3]     up to 1.8 GB per job; finished jobs are skipped; logs in results/pvt
#   python3 designs/hybrid_v2/tools/summary_pvt.py          collects them into log/pvt_results.txt
cd "$(dirname "$0")/../.." || exit 1
export V=designs/hybrid_v2 L=designs/hybrid_v2/results/pvt IIC_MEM=1900m; mkdir -p $L
exec 9> $L/.lock; flock -n 9 || { echo "run_pvt.sh is already running"; exit 1; }
job(){ n=$1; shift; [ -f $L/$n.log ] && return; "$@" > $L/$n.part 2>&1; r=$?; [ $r = 0 ] && mv $L/$n.part $L/$n.log; echo "$(date +%T) rc=$r $n"; }
# every job uses the committed reference netlist (same circuit as the drawing) and its own results folder
b(){ y=$V/_v$n.yaml; sed "s|^results:.*|results: results/pvt/$n|" $V/hybrid12_ref.yaml > $y; scripts/bench.sh $1 $y "${@:2}"; r=$?; rm $y; return $r; }
gl(){ scripts/dk.sh . "SKEW_NS=$1 CORNER=$2 TEMP=$3 AVDD=$4 python3 $V/tools/glitch.py $V/hybrid12_ref.yaml ${*:5}"; }
mc(){ scripts/dk.sh . "python3 $V/tools/opmc.py $V/hybrid12_ref.yaml -n $4 --seed0 $5 -j 1 --corner $1 --temp $2 --avdd $3 --csv $L/mc_$1_$5.csv"; }
one(){ read -r n c <<< "$1"; export n; job $n $c; }
export -f job b gl mc one
SS="--corner ss --temp -40 --avdd 3.0"; SH="--corner ss_hh --temp 110 --avdd 3.0"; FH="--corner ff_hh --temp 110 --avdd 3.6"; FC="--corner ff_ll --temp -40 --avdd 3.6"
{
# timing of the final version
echo "settle_tt_up b settle --dir up"; echo "settle_tt_dn b settle --dir down"
echo "glitch_tt gl 0 tt 27 3.3 2047 2048 2048 2047 639 640 1919 1920"; echo "glitch_skew1 gl 1 tt 27 3.3 2047 2048"; echo "glitch_skew3 gl 3 tt 27 3.3 2047 2048"
echo "glitch_ss gl 0 ss -40 3.0 2047 2048 1919 1920"; echo "glitch_ff gl 0 ff 110 3.6 2047 2048 1919 1920"
# last 64 codes and 64 codes over the range, at the corners
i=0; for c in "$SS" "$SH" "$FH" "$FC" "--corner sf --temp 110 --avdd 3.0" "--corner fs --temp -40 --avdd 3.0"; do i=$((i+1)); echo "top_$i b static --profile static_buf --lo 4031 --hi 4095 $c"; echo "line_$i b static --profile static_buf --step 63 $c"; done
# external reference: 1.0, 2.0, 3.0 V
for v in 1.0 2.0 3.0; do echo "vref_$v b static --profile static_buf --step 63 --ref_sel 1 --vrefh $v"; done
echo "vref_1.0_steps b static --profile static_buf --lo 1984 --hi 2112 --ref_sel 1 --vrefh 1.0"; echo "vref_1.0_ss b static --profile static_buf --step 63 --ref_sel 1 --vrefh 1.0 $SS"
echo "vref_1.0_settle b settle --dir up --ref_sel 1 --vrefh 1.0"; echo "vref_1.0_noise b noise --ref_sel 1 --vrefh 1.0"
# settling, wake-up, noise, current at the corners
i=0; for c in "$SS" "$SH" "$FH" "$FC"; do i=$((i+1)); echo "settle_up_$i b settle --dir up $c"; echo "settle_dn_$i b settle --dir down $c"; echo "wake_$i b wake $c"; echo "noise_$i b noise $c"; echo "idd_$i b idd $c"; done
# bias current 8 and 12 uA, load to mid-supply, 125 C, digital supply limits
for q in "ib8 --ibias 8e-6" "ib12 --ibias 12e-6" "mid --load mid" "hot125 --temp 125" "ib8ss --ibias 8e-6 $SS" "ib12hot --ibias 12e-6 $FH"; do n=${q%% *}; o=${q#* }; echo "x_${n}_line b static --profile static_buf --step 63 $o"; echo "x_${n}_top b static --profile static_buf --lo 4031 --hi 4095 $o"; echo "x_${n}_settle b settle --dir up $o"; done
echo "wake_top b wake --code 4000"
# mismatch: 200 chips typical, 200 at the worst corner (in packs of 20, new seeds)
for s in $(seq 1 20 181); do echo "mc_tt_$s mc tt 27 3.3 20 $s"; echo "mc_ss_$s mc ss -40 3.0 20 $s"; done
} | tr '\n' '\0' | xargs -0 -P ${1:-3} -I{} bash -c 'one "{}"'
