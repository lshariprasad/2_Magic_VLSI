# 03 · SKY130 CMOS inverter

A full-custom inverter built in Magic with the SKY130A 1.8 V devices. The PMOS measures 1.0 × 0.15 µm and the NMOS 0.5 × 0.15 µm (W × L). The ports are VIN, VOUT, VDD and GND in that order.

**Magic reported zero DRC errors.** Netgen matched both devices and all four nets to the reference circuit. [LVS report](verification/CMOS_INVERTER_01_LVS.log) · [Magic log](verification/magic.log) · [GDSII](layout/CMOS_INVERTER_01.gds)

![Timing and power across three operating points](images/01_PVT_comparison.png)

## Where the delay comes from

At TT, 1.8 V and 27 °C, extracted junction geometry added 3.43 ps to the reference delay. Six explicit capacitors added a further 2.54 ps. The total increase was 10.76%. The post-layout model includes capacitive extraction only. Distributed interconnect resistance is outside the scope of this run.

| Post-layout condition | Mean delay | Average supply power | Energy per cycle |
|---|---:|---:|---:|
| TT · 1.80 V · 27 °C | 61.41 ps | 10.05 µW | 40.22 fJ |
| SS · 1.62 V · 100 °C | 100.57 ps | 8.27 µW | 33.08 fJ |
| FF · 1.95 V · −40 °C | 43.57 ps | 11.61 µW | 46.44 fJ |

The three points vary process, temperature and supply together. The results apply to a 10 fF load and a 250 MHz input with 20 ps edges.

[Full measurements and definitions](simulation/README.md) · [CSV](simulation/metrics.csv) · [SPICE decks and raw data](simulation/)

## Layout and TT waveforms

![KLayout view of the exported inverter](images/02_KLayout.png)

| Voltage transfer | Gain |
|---|---|
| ![Transfer](images/03_Voltage_transfer.png) | ![Gain](images/04_Gain.png) |
| ![Switching](images/05_Switching.png) | ![Supply power](images/08_Supply_power.png) |
| ![Rise](images/06_Rising_edge.png) | ![Fall](images/07_Falling_edge.png) |

## Reproduce the simulations

Install ngspice, Python 3, NumPy, Matplotlib and the SKY130A PDK. Set PDK_ROOT to the directory containing sky130A. Run from this project directory.

```bash
cd simulation
export PDK_ROOT=/usr/local/share/pdk
python3 CMOS_INVERTER_01.py --pvt
```

The script creates a new results directory. The archived decks use the original model path. Regenerate them with the command above if your installation differs.
