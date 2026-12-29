# 02 · SKY130A PMOS layout and characterization

**Hari Prasad L S** · Magic / Netgen / ngspice / KLayout

The simulated mean delay increased by **0.39 ps** after adding ten extracted capacitances.
The full waveform hides most of that change. Compare the rising edges below.

![Full output waveform](graphs/06_Output.png)

![Rising edge comparison](graphs/08_Rising_edge.png)

## Design and verification

The 1.8 V PFET has W = 1 µm and L = 0.15 µm. Ports in order are D, G, S and B.
[Magic DRC](magic.log) reported zero errors. [Netgen LVS](PMOS_01_LVS.log) matched one PFET and four nets against the [reference](PMOS_01_reference.spice).

[Magic layout](PMOS_01.mag) · [GDSII](PMOS_01.gds) · [Extracted SPICE](PMOS_01.spice) · [PEX](PMOS_01_PEX.spice) · [Simulation view](PMOS_01_PEX_sim.spice)

![PMOS layout in KLayout](KLayout.png)

## Simulated results

TT, 27 °C, 1.8 V. The DC sweep uses VSD = 1.8 V. AC and switching use a 5 kΩ pull-down and 1 fF load. Output high is about 0.81 V. Delays use the measured output midpoint. The extracted model includes capacitance only.

| Metric | Pre-layout | Post-layout |
|---|---:|---:|
| Ion (uA) | 200.748 | 200.748 |
| Ioff (pA) | 319.909 | 319.909 |
| Ion/Ioff | 627515 | 627515 |
| &#124;Vth&#124; at 6.667 uA (V) | 0.715801 | 0.715801 |
| Peak gm (uS) | 240.066 | 240.066 |
| Gain at 10 Hz (dB) | -6.09953 | -6.09953 |
| Bandwidth (GHz) | 30.4645 | 27.1585 |
| High (V) | 0.809612 | 0.809612 |
| Low (V) | 1.59954e-06 | 1.59954e-06 |
| Rise (ps) | 13.7596 | 14.7098 |
| Fall (ps) | 18.6495 | 19.7896 |
| tPHL (ps) | 6.60787 | 7.03123 |
| tPLH (ps) | 8.92313 | 9.28 |
| Mean delay (ps) | 7.7655 | 8.15562 |

[Full precision CSV](PMOS_01_METRICS.csv) · [Measurement details](RUN_NOTES.md)

The first simulation had a floating substrate warning. The corrected simulation connects VSUBS to ground through a fifth simulation pin. B and S remain at 1.8 V. The physical cell and LVS reference retain four terminals.

## Reproduce

Open the GDS in KLayout. To rerun extraction and all three simulations, install Magic, netgen-lvs, ngspice, Python, NumPy and Matplotlib. Set PDK_ROOT to the folder containing sky130A. In PMOS_01_grounded.py set root to the absolute directory containing PMOS_01.mag, then run `python3 PMOS_01_grounded.py`. Each run creates a new folder and ZIP.

## Additional plots

![Drain current](graphs/01_Drain_current.png)

![Log current](graphs/02_Log_current.png)

![Transconductance](graphs/03_Transconductance.png)

![Gain](graphs/04_Gain.png)

![Phase](graphs/05_Phase.png)

![Falling edge](graphs/07_Falling_edge.png)

