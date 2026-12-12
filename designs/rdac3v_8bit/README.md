# rdac3v_8bit: imported reference design (8-bit resistor-string DAC)

Unmodified copy of the xschem sources of **sky130_ef_ip__rdac3v_8bit**, imported 2026-12-12 as the starting point
for a 12-bit version. Apache 2.0 (see `LICENSE`, copied from the source repo).

| Files | Source | Commit |
|---|---|---|
| everything except `follower_amp.*` | github.com/RTimothyEdwards/sky130_ef_ip__rdac3v_8bit, `xschem/` | 73f0e42 |
| `follower_amp.sch`, `follower_amp.sym` (output buffer) | github.com/efabless/sky130_ef_ip__samplehold, `xschem/` (submodule `ip/` of the above) | 18c0872 |

Not copied: `run_extract_sch.sh`, the `cace/`, `mag/`, `gds/`, `lvs/` folders. `sky130_ef_ip__rdac3v_8bit_tb.sch` is
the original testbench, kept for reference; the bench does not use it.

Check that the copy is exact: the netlist made by `scripts/bench.sh netlist designs/rdac3v_8bit/rdac3v_8bit.yaml`
has the same 161 device lines as a netlist made from the original repo (compared 2026-12-12).

## Hierarchy
```
sky130_ef_ip__rdac3v_8bit   top: 2 x dac_half, 4 x dac_column_dummy, 8 x level_shifter, b7 switch pair, follower_amp
  dac_half                  16 x dac_column (128 resistors), b3..b6 switch tree
    dac_column              8 unit resistors (res_high_po_0p35, L 3.16) + b0..b2 switch tree, + 2 edge dummy resistors
  dac_column_dummy          same resistors, every switch off; layout edge dummies, no current flows
  passtrans                 transmission gate (g5v0d10v5, NMOS W0.65 / PMOS W1, L0.5); pins: vdd enab out in ena vss
  level_shifter             sky130_fd_sc_hvl lsbuflv2hv_1 + inverters (dvdd -> vdd)
  follower_amp              output buffer, self-biased, enabled by ena
```

## Bench use
`rdac3v_8bit.yaml` maps the pins (`Vlow` is tied to 0 V through `fixed_nets`) and includes the hvl standard-cell
models the level shifters need. Netlisting and raw simulation work. The spec profiles in `bench/spec_v3.yaml` use
12-bit code ranges (128..3967), so the bench's static metrics for this 8-bit design are meaningless; read
`results/static_buf/*/data.txt` directly. A 12-bit version derived from this gets the normal bench.

## Finding (2026-12-12): output stuck near 0 V in simulation, cause = buffer input diode
With the current PDK (open_pdks 1689ac3f, image 2026.09) the output is 4..8 mV for every code. Cause, confirmed by
an operating point at code 128:
- `follower_amp` has a protection diode `XD1` (diode_pw2nd_05v5, `area=2.025e11 perim=1.8e6`) from vss to its input.
  In this PDK it leaks about 2.9 uA, which loads the selected tap through the switch tree and pulls the whole
  string down (string midpoint 0.17 V instead of 1.65 V).
- The same operating point with that one diode removed: midpoint 1.650 V, selected tap 1.6629 V = 129 x 3.3/256
  (the block's code 0 sits 1 LSB above Vlow, as documented), so the rest of the block works.
- The `level_shifter` input diodes have the same area but sit on driven inputs, so they do no harm here.
Not changed in this copy: what to do with that diode (size, keep, remove) is a design decision.
