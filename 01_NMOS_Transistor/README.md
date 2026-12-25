# 01 — SKY130 NMOS Transistor Physical Design

A transistor-level physical design and post-layout
characterization project using the open-source SKY130A PDK.

**Author:** HARI PRASAD L S

![NMOS Physical Layout](screenshots/01_MAGIC_FULL_LAYOUT_DRC_ZERO.png)

## Project Overview

This project demonstrates the physical implementation
of a four-terminal NMOS transistor, starting from
manual layout construction through design verification,
GDSII export, parasitic capacitance extraction and
post-layout simulation.

## Design Specifications

| Parameter | Specification |
|---|---|
| Technology | SKY130A - 130 nm |
| Device | sky130_fd_pr__nfet_01v8 |
| Channel width | 0.5 um |
| Channel length | 0.15 um |
| W/L ratio | 3.333 |
| Supply voltage | 1.8 V |
| Process corner | TT |
| Temperature | 27 C |
| Terminals | Drain, Gate, Source, Bulk |

## EDA Tools

- Magic VLSI 8.3
- KLayout 0.28.16
- Netgen LVS 1.5.133
- Ngspice 47+
- SKY130A PDK
- Python, NumPy and Matplotlib

## Physical Layout

![Complete Layout](screenshots/06_MAGIC_LAYOUT_CLOSEUP.png)

### Source and Drain

![Source and Drain](screenshots/04_MAGIC_SOURCE_DRAIN.png)

### Gate Contact

![Gate Contact](screenshots/02_MAGIC_GATE_CONTACT.png)

### Bulk Contact

![Bulk Contact](screenshots/03_MAGIC_BULK_CONTACT.png)

## Design Verification

| Verification | Result |
|---|---|
| Magic DRC | PASS - Zero errors |
| Netgen LVS | PASS - Unique match |
| Extracted devices | 1 NMOS |
| Extracted nets | 4 |
| GDSII export | Successful |
| KLayout visual inspection | Successful |
| Parasitic capacitance extraction | Successful |

LVS was performed against a manually defined
reference transistor netlist.

[View LVS Report](NMOS_01_LVS.log)

## GDSII Visualization

![KLayout GDSII](screenshots/08_KLAYOUT_GDSII_OVERVIEW.png)

![GDSII Geometry](screenshots/09_KLAYOUT_GDSII_CLOSEUP.png)

The exported GDSII was successfully opened and
visually inspected in KLayout.

## Parasitic Capacitance Extraction

| Coupling | Capacitance (fF) |
|---|---:|
| Gate-Source | 0.00481 |
| Gate-Drain | 0.00481 |
| Source-Drain | 0.04589 |
| Drain-Bulk | 0.05626 |
| Source-Bulk | 0.05626 |
| Gate-Bulk | 0.19471 |
| Sum | 0.36274 |

![Parasitic Capacitances](graphs/05_PARASITIC_CAPACITANCES.png)

## DC Characterization

| Parameter | Result |
|---|---:|
| ON current | 248.4935 uA |
| OFF current | 1.908324 pA |
| ON/OFF ratio | 1.302155e8 |
| Threshold voltage | 0.7041755 V |
| Maximum transconductance | 256.7024 uS |

Threshold voltage was measured using a
constant-current criterion of 3.333333 uA.

![Drain Current](graphs/01_ID_VGS.png)

![Log Drain Current](graphs/02_LOG_ID_VGS.png)

![Transconductance](graphs/03_GM_VGS.png)

![Transconductance vs Current](graphs/04_GM_ID.png)

## Pre-layout vs Post-layout Comparison

The reference device and extracted device use
matched transistor and junction geometry.

### DC Comparison

![DC Comparison](graphs/06_DC_COMPARISON.png)

The simulated DC characteristics remain unchanged
after adding the extracted capacitances.

### AC Frequency Response

![AC Gain](graphs/07_AC_GAIN_COMPARISON.png)

![AC Phase](graphs/08_AC_PHASE_COMPARISON.png)

| Parameter | Pre-layout | Post-layout |
|---|---:|---:|
| Low-frequency gain | -1.204 dB | -1.204 dB |
| Bandwidth | 24.797 GHz | 22.930 GHz |

**Bandwidth reduction: 7.53%**

### Transient Switching Response

![Transient Response](graphs/09_TRANSIENT_COMPARISON.png)

![Falling Edge](graphs/10_FALLING_EDGE_ZOOM.png)

![Rising Edge](graphs/11_RISING_EDGE_ZOOM.png)

![Switching Performance](graphs/12_SWITCHING_PERFORMANCE.png)

| Parameter | Pre-layout | Post-layout |
|---|---:|---:|
| Rise time | 16.930 ps | 18.044 ps |
| Fall time | 13.518 ps | 14.444 ps |
| High-to-low delay | 7.745 ps | 8.091 ps |
| Low-to-high delay | 4.810 ps | 5.226 ps |
| Average delay | 6.278 ps | 6.659 ps |

**Average propagation delay increase: 6.07%**

## Reproducing the Simulations

Install the required SKY130A PDK and EDA tools.
Adjust the PDK paths in the scripts if necessary.

Run from this project directory:

    ngspice -b NMOS_01_POST_DC.spice
    ngspice -b NMOS_01_COMPARE_DC.spice
    ngspice -b NMOS_01_COMPARE_AC.spice
    ngspice -b NMOS_01_COMPARE_TRAN.spice

Generate the simulation graphs:

    python3 generate_graphs.py
    python3 generate_comparison_graphs.py

## Project Files

- [Magic Layout](NMOS_01.mag)
- [GDSII File](NMOS_01.gds)
- [Extracted Netlist](NMOS_01.spice)
- [Reference Netlist](NMOS_01_reference.spice)
- [Parasitic Netlist](NMOS_01_PEX.spice)
- [LVS Report](NMOS_01_LVS.log)
- [Performance Metrics](NMOS_01_METRICS.csv)
- [Simulation Graphs](graphs/)
- [Layout Screenshots](screenshots/)

## Engineering Conclusion

Physical layout parasitic capacitances affect
dynamic circuit performance even when the DC
characteristics remain unchanged.

The selected resistive-load testbench demonstrated:

- Zero measurable DC current variation.
- 7.53% bandwidth reduction.
- 6.07% average propagation delay increase.

## Scope and Limitations

The extraction includes additional parasitic
capacitances but not distributed interconnect
resistance.

The bandwidth and switching delay results apply
to the selected resistive-load testbench, not
the intrinsic transistor cutoff frequency.

The results are simulations, not fabricated
silicon measurements.

KLayout was used for visual GDSII inspection.
Independent KLayout DRC/LVS was not performed.

## Project Status

Completed within the defined educational
physical design and characterization scope.
