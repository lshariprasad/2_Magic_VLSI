# SKY130A PMOS layout and characterization

Magic DRC and Netgen LVS passed against the single-device reference. See the logs for details.
GDS export received a header check. Independent GDS inspection remains separate.
The simulation-only PEX view exposes VSUBS as a fifth pin tied to ideal ground. B and S connect to 1.8 V.
The PEX deck includes extracted capacitances. It does not model distributed wire resistance.

TT, 27 °C, 1.8 V. The 1 µm × 0.15 µm reference uses matched diffusion areas and perimeters.
DC sweeps VSG at VSD = 1.8 V. Threshold magnitude uses 1 µA × W/L.
AC and transient use a 5 kΩ pull-down and 1 fF load. AC gate bias is 0.9 V.
Bandwidth is the first 3 dB drop from the gain at 10 Hz. Edge times use 10–90% of measured swing.
Delays use 0.9 V at the input and the measured output midpoint. These are test circuit results.
A NaN indicates an unavailable measurement. See PMOS_01_METRICS.csv and graphs/.
