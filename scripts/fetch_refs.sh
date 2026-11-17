#!/bin/bash
# Clone the open IP we measure/reuse into ref/ (not committed).
cd "$(dirname "${BASH_SOURCE[0]}")/.." && mkdir -p ref && cd ref
for r in sky130_ef_ip__rdac3v_8bit sky130_rodovalho_ip__lpopamp sky130_ef_ip__samplehold; do
  [ -d $r ] || git clone --depth 1 https://github.com/fossi-foundation/$r
done
