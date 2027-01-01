# SKY130 inverter characterization

10 fF load, 250 MHz input, 20 ps linear edges. Each data file contains sweep or time, VIN, VOUT and signed supply-source current in SI units.
Reference uses design W/L. Geometry includes extracted junction areas and perimeters. PEX adds six explicit capacitors. No distributed resistance extraction.
VM is the unity-line crossing. VIL and VIH use slope −1. VOH and VOL are evaluated at VIL and VIH. Timing uses 10–90% edges and 50% delays.
Supply energy is integrated from 4 to 8 ns. Switching power subtracts mean endpoint leakage and includes short-circuit power. PDP uses total average power and mean delay.

## TT · 1.8 V · 27 °C

| Metric | Reference | Geometry | PEX |
|---|---:|---:|---:|
| VM_V | 0.869727 | 0.869727 | 0.869727 |
| VIL_V | 0.733967 | 0.733967 | 0.733967 |
| VIH_V | 0.98787 | 0.98787 | 0.98787 |
| VOH_V | 1.74613 | 1.74613 | 1.74613 |
| VOL_V | 0.0763126 | 0.0763126 | 0.0763126 |
| NML_V | 0.657654 | 0.657654 | 0.657654 |
| NMH_V | 0.758258 | 0.758258 | 0.758258 |
| peak_abs_gain | 11.9149 | 11.9149 | 11.9149 |
| rise_ps | 115.522 | 123.906 | 129.306 |
| fall_ps | 73.8334 | 79.2024 | 82.6924 |
| tPHL_ps | 49.0022 | 52.0192 | 54.2273 |
| tPLH_ps | 61.8968 | 65.7369 | 68.5996 |
| delay_ps | 55.4495 | 58.8781 | 61.4134 |
| static_input0_nW | 0.00345122 | 0.00343539 | 0.00343539 |
| static_input1_nW | 0.575852 | 0.575836 | 0.575836 |
| average_uW | 8.9895 | 9.61913 | 10.0543 |
| switching_est_uW | 8.98921 | 9.61884 | 10.054 |
| cycle_fJ | 35.958 | 38.4765 | 40.2172 |
| PDP_aJ | 498.463 | 566.356 | 617.469 |

## SS · 1.62 V · 100 °C

| Metric | Reference | Geometry | PEX |
|---|---:|---:|---:|
| VM_V | 0.852705 | 0.852705 | 0.852705 |
| VIL_V | 0.754216 | 0.754216 | 0.754216 |
| VIH_V | 0.950184 | 0.950184 | 0.950184 |
| VOH_V | 1.56933 | 1.56933 | 1.56933 |
| VOL_V | 0.060049 | 0.060049 | 0.060049 |
| NML_V | 0.694167 | 0.694167 | 0.694167 |
| NMH_V | 0.619148 | 0.619148 | 0.619148 |
| peak_abs_gain | 14.8827 | 14.8827 | 14.8827 |
| rise_ps | 176.53 | 191.336 | 199.558 |
| fall_ps | 141.869 | 153.83 | 160.526 |
| tPHL_ps | 86.3422 | 92.6346 | 96.6131 |
| tPLH_ps | 93.2887 | 100.108 | 104.524 |
| delay_ps | 89.8154 | 96.3713 | 100.569 |
| static_input0_nW | 0.00297712 | 0.00593987 | 0.00593987 |
| static_input1_nW | 0.241229 | 0.244626 | 0.244626 |
| average_uW | 7.32635 | 7.91673 | 8.27013 |
| switching_est_uW | 7.32623 | 7.91661 | 8.27 |
| cycle_fJ | 29.3054 | 31.6669 | 33.0805 |
| PDP_aJ | 658.019 | 762.946 | 831.717 |

## FF · 1.95 V · -40 °C

| Metric | Reference | Geometry | PEX |
|---|---:|---:|---:|
| VM_V | 0.883654 | 0.883654 | 0.883654 |
| VIL_V | 0.693686 | 0.693686 | 0.693686 |
| VIH_V | 1.02608 | 1.02608 | 1.02608 |
| VOH_V | 1.89495 | 1.89495 | 1.89495 |
| VOL_V | 0.0940014 | 0.0940014 | 0.0940014 |
| NML_V | 0.599685 | 0.599685 | 0.599685 |
| NMH_V | 0.868867 | 0.868867 | 0.868867 |
| peak_abs_gain | 8.91674 | 8.91674 | 8.91674 |
| rise_ps | 87.3572 | 92.7715 | 96.8696 |
| fall_ps | 49.2159 | 52.2582 | 54.5856 |
| tPHL_ps | 33.9093 | 35.6867 | 37.2086 |
| tPLH_ps | 45.4732 | 47.8636 | 49.9339 |
| delay_ps | 39.6913 | 41.7751 | 43.5713 |
| static_input0_nW | 0.00385966 | 0.00384019 | 0.00384019 |
| static_input1_nW | 0.434129 | 0.43411 | 0.43411 |
| average_uW | 10.4727 | 11.1028 | 11.611 |
| switching_est_uW | 10.4725 | 11.1026 | 11.6107 |
| cycle_fJ | 41.8907 | 44.4113 | 46.4438 |
| PDP_aJ | 415.674 | 463.822 | 505.904 |
