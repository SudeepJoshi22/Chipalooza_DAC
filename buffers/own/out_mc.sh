#!/bin/bash
# output buffer mismatch: 40 chips each of size S and M
for s in S M; do for k in $(seq 1 40); do echo $s $k; done; done | xargs -P7 -L1 bash -c 'd=mc_$0_$1; mkdir -p $d; cp out_buf.py $d; cd $d; SEED=$1 python3 out_buf.py $0 4 4p 10k' > mc.txt; rm -rf mc_*_*
python3 -c "
import numpy as np
for s in 'SM':
    x=np.array([list(map(float,l.split()[2:])) for l in open('mc.txt') if l.startswith('MC '+s)]); print(s,len(x),'chips  offset sigma at 0.1V/mid/top: %.2f %.2f %.2f mV, worst %.1f mV | added curvature median %.2f, worst %.2f LSB'%(*x[:,:3].std(0,ddof=1),abs(x[:,:3]).max(),np.median(x[:,3]),x[:,3].max()))"; rm mc.txt
