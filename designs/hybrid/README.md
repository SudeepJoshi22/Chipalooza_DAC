# hybrid12: 12-bit current-steering DAC

**Version 1. The main design is now [designs/hybrid_v2](../hybrid_v2/README.md)**, which keeps this principle and is about 4 times faster. This page explains how both
work; amplifier details and results are those of v1.

A 12-bit voltage-output DAC in Sky130 for Chipalooza Challenge #4. It takes a 12-bit code and
gives code / 4096 x vref at the output, where vref is the 3.3 V supply or an external pin.

**Status:** schematic complete and simulated. No layout yet, so every number here is from simulation.

```bash
scripts/gui.sh designs/hybrid/hybrid12.sch        # open the schematic (e = go into a block, Ctrl+e = back)
```

## How it works
![Block diagram](img/arch_overview.svg)

The DAC adds up small equal currents. The code decides how many are switched on, resistors turn the sum into a voltage, and an amplifier
doubles it.

| Code bits | Made by | Each one is worth |
|---|---|---|
| d11..d6 | 63 equal cells; one more switches on every 64 codes | 64 LSB |
| d5, d4 | 2 smaller cells | 32 and 16 LSB |
| d3..d0 | 4 cells of one unit, scaled down by the R-2R ladder | 8, 4, 2 and 1 LSB |

It is called a hybrid because it mixes equal cells, binary cells and a ladder. Making all 12 bits from equal cells would take
4095 of them. A plain 12-bit R-2R ladder would need resistors that match far better than Sky130 offers.

### Example: code 1000
![Worked example for code 1000](img/arch_example.svg)

One unit is 0.504 uA. A big cell is 4 units, d5 is 2 units and d4 is 1 unit. The d3 cell is also 1 unit, but the ladder halves it.

### The current cell and the ladder
![Current cell and R-2R ladder](img/arch_cell_ladder.svg)

- **Current source:** a long transistor. Mismatch between these sets the DNL, so they take the most area.
- **Cascode:** keeps the source's voltage steady when the output moves, so the current stays the same.
- **Two switches:** send the current to the ladder or to ground. It never turns off, which keeps glitches small.
- **Ladder:** lets the four smallest bits use normal-sized cells, not tiny ones that would match badly.

**Why the steps do not go backwards:** the 63 big cells are only ever added as the code rises, never swapped. A plain binary DAC
swaps one large cell for many small ones at mid-scale, and that is where backward steps usually appear.

### The reference
![Reference servo](img/arch_reference.svg)

Resistors on a chip can be 10 to 20 % off, but they are all off together. The servo uses the same kind of resistor to set the cell
current, so the error cancels and only matching remains.

### The output amplifier
The core only swings to vref/2, which leaves the current cells enough voltage to work. The amplifier (`amp2`) doubles this and drives
the load. It cannot quite reach the supply: see the weak spot below.

## Results
Final version, transistor level, 100 kohm || 30 pF load.

| | Result | Limit |
|---|---|---|
| INL, typical / with mismatch | 0.04 / 1.96 LSB | 4 LSB |
| DNL with mismatch, below the top codes | -0.70 / +0.76 LSB | 1 LSB |
| DNL, last few codes | -0.95 typical, -0.98 worst simulated | 1 LSB |
| Offset / gain with mismatch | 8.2 mV / 0.60 % | 10 mV / 1 % |
| Settling, full scale | 3.7 us | 20 us |
| Glitch at mid-scale | 1.3 LSB | 10 LSB |
| Noise | 33.9 uV rms | 50 uV rms |
| Supply current on / off | 340 / 0.007 uA | none |
| Area, estimate | about 0.14 mm2 (0.12 to 0.19) | slot size not published |

"With mismatch" is mean +- 3 sigma of 40 simulated chips at the slow corner, -40 C, 3.0 V. The other rows are typical, 27 C, 3.3 V. The
-0.98 is a single mismatch chip simulated before the last resistor change. Details: [RESULTS.md](RESULTS.md).

**Weak spot:** the output stops about 9 mV below the supply, so the last 9 to 27 codes are squeezed together. It passes, with
almost no margin.

## The schematic sheets
| Sheet | What it is |
|---|---|
| `hybrid12` | top level, all pins ([picture](img/hybrid12.png)) |
| `hd_array` | the 63 big cells in an 8 x 8 grid, the 6 small cells and the ladder ([picture](img/hd_array.png)) |
| `cs_cell` | the current cell; start reading here ([picture](img/cs_cell.png)) |
| `hd_ucell` | a current cell with its on/off logic ([picture](img/hd_ucell.png)) |
| `r2r4` | the R-2R ladder ([picture](img/r2r4.png)) |
| `hd_ref`, `ota_ref` | the reference servo and its amplifier ([picture](img/hd_ref.png), [picture](img/ota_ref.png)) |
| `amp2`, `ota_buf` | the output amplifier and its first stage ([picture](img/amp2.png), [picture](img/ota_buf.png)) |
| `hd_bias` | bias currents and voltages from the 10 uA pin ([picture](img/hd_bias.png)) |
| `hd_dec3`, `hd_ls` | decoder and level shifter ([picture](img/hd_dec3.png), [picture](img/hd_ls.png)) |

## Run it
```bash
scripts/bench.sh netlist designs/hybrid/hybrid12.yaml              # schematic -> netlist
scripts/bench.sh noise designs/hybrid/hybrid12.yaml                # one test, one to four minutes
bash designs/hybrid/run_final.sh                                   # all checks, one hour or more, up to 5 GB of memory
```

## Read more
- [DESIGN.md](DESIGN.md): sizes and the reasons for them, how to change the design, open decisions
- [design_selection.md](../../docs/design_selection.md): why this design and not the string + R-2R one
- `tools/draw_readme.py` draws the diagrams on this page

The idea comes from Wang, Zhang and Shi, "A 4.7-mW 12-bit 100-MS/s Hybrid DAC" (IEEE, 2018), resized for Sky130 and for a slow DAC.
