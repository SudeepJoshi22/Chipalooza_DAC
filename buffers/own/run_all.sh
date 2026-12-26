#!/bin/bash
rm -rf run_*_*_*
{ for s in S M L; do for p in np n; do echo $s $p 0 1; for k in 1 2 3 4; do echo $s $p $k 15; done; done; done; echo M p 0 1; } | xargs -P6 -L1 python3 buf_explore.py
python3 mc_sum.py
