# Magic VLSI physical design lab
**Hari Prasad L S** · 1 completed project · 12 simulation graphs · 14 layout captures · SKY130A

[Explore the physical design](01_NMOS_Transistor/) · [Download ZIP](https://github.com/lshariprasad/2_Magic_VLSI/archive/refs/heads/main.zip) · [Xschem waveform lab](https://github.com/lshariprasad/1_Xschem)

From transistor layout to physical verification and post-layout characterization. Each completed project includes original layout files, extracted netlists, simulation decks and recorded results.

| Screenshot | Experiment | Design question | Results |
|---|---|---|---|
| [<img src="01_NMOS_Transistor/screenshots/01_MAGIC_FULL_LAYOUT_DRC_ZERO.png" width="185" alt="Complete NMOS layout in Magic">](01_NMOS_Transistor/screenshots/01_MAGIC_FULL_LAYOUT_DRC_ZERO.png) | [01 · SKY130 NMOS physical layout](01_NMOS_Transistor/) | How do diffusion, polysilicon and contacts form a four-terminal transistor? | [Layout](01_NMOS_Transistor/#physical-layout) · [LVS](01_NMOS_Transistor/NMOS_01_LVS.log) |

## NMOS — layout and waveform gallery

| Screenshot | Analysis | Design question | Explore |
|---|---|---|---|
| [<img src="01_NMOS_Transistor/screenshots/08_KLAYOUT_GDSII_OVERVIEW.png" width="185" alt="Exported GDSII in KLayout">](01_NMOS_Transistor/screenshots/08_KLAYOUT_GDSII_OVERVIEW.png) | GDSII visualization | Does the exported geometry retain the device and contact structure? | [GDSII](01_NMOS_Transistor/#gdsii-visualization) |
| [<img src="01_NMOS_Transistor/graphs/05_PARASITIC_CAPACITANCES.png" width="185" alt="Extracted coupling capacitances">](01_NMOS_Transistor/graphs/05_PARASITIC_CAPACITANCES.png) | Parasitic extraction | Which terminal pairs contribute additional capacitance? | [PEX](01_NMOS_Transistor/#parasitic-capacitance-extraction) |
| [<img src="01_NMOS_Transistor/graphs/01_ID_VGS.png" width="185" alt="Drain current versus gate voltage">](01_NMOS_Transistor/graphs/01_ID_VGS.png) | DC characterization | How does gate voltage control drain current? | [DC](01_NMOS_Transistor/#dc-characterization) |
| [<img src="01_NMOS_Transistor/graphs/06_DC_COMPARISON.png" width="185" alt="Matched pre-layout and post-layout DC curves">](01_NMOS_Transistor/graphs/06_DC_COMPARISON.png) | DC comparison | Why do added capacitances leave steady-state current unchanged? | [Compare](01_NMOS_Transistor/#dc-comparison) |
| [<img src="01_NMOS_Transistor/graphs/07_AC_GAIN_COMPARISON.png" width="185" alt="AC gain comparison">](01_NMOS_Transistor/graphs/07_AC_GAIN_COMPARISON.png) | AC frequency response | How does layout capacitance change amplifier bandwidth? | [Waveforms](01_NMOS_Transistor/#ac-frequency-response) |
| [<img src="01_NMOS_Transistor/graphs/09_TRANSIENT_COMPARISON.png" width="185" alt="Transient switching comparison">](01_NMOS_Transistor/graphs/09_TRANSIENT_COMPARISON.png) | Transient response | How do parasitics affect switching delay? | [Waveforms](01_NMOS_Transistor/#transient-switching-response) |

## Verification and performance

| Metric | Result |
|---|---|
| Magic DRC | 0 errors |
| Netgen LVS | Unique match |
| KLayout | GDSII visually inspected |
| Additional extracted capacitance sum | 0.36274 fF |
| Bandwidth (pre → post) | 24.797 → 22.930 GHz |
| Average propagation delay (pre → post) | 6.278 → 6.659 ps |

[Performance CSV](01_NMOS_Transistor/NMOS_01_METRICS.csv) · [All graphs](01_NMOS_Transistor/graphs/) · [All screenshots](01_NMOS_Transistor/screenshots/)

## Project roadmap

| No. | Experiment | Status |
|---|---|---|
| 01 | [NMOS transistor](01_NMOS_Transistor/) | Completed |
| 02 | PMOS transistor | Upcoming |
| 03 | CMOS inverter | Planned |
| 04 | CMOS NAND gate | Planned |
| 05 | CMOS NOR gate | Planned |
| 06 | CMOS XOR gate | Planned |
| 07 | Transmission gate | Planned |
| 08 | CMOS ring oscillator | Planned |
| 09 | 6T SRAM cell | Planned |
| 10 | CMOS full adder | Planned |

## Reading the results

Thumbnails open the original screenshots and recorded simulation plots. The NMOS comparison uses matched transistor and junction geometry. The extracted network includes additional capacitances, not distributed interconnect resistance. Bandwidth and delay refer to the selected resistive-load testbench, not intrinsic transistor speed. KLayout inspection is visual; DRC and LVS were performed using Magic and Netgen respectively.

## Running the experiments

Use Magic with the SKY130A technology configuration, Netgen for LVS, KLayout for GDSII visualization and ngspice for simulation. Python, NumPy and Matplotlib generate the plots. Adjust local PDK paths before running the supplied scripts. The PDK is not bundled.

See the [project documentation](01_NMOS_Transistor/#reproducing-the-simulations) for commands. Results are simulated, not fabricated silicon measurements. No interactive viewer is currently provided.


## [02 · SKY130 PMOS transistor](02_PMOS_Transistor/)

Magic DRC passed · Netgen LVS matched · 10 extracted capacitors · [Simulation results](02_PMOS_Transistor/PMOS_01_METRICS.csv)

![PMOS rising edge](02_PMOS_Transistor/graphs/08_Rising_edge.png)
