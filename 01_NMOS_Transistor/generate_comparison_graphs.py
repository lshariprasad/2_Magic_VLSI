import numpy as np
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from pathlib import Path

out = Path("graphs")
out.mkdir(exist_ok=True)

plt.rcParams.update({
    "figure.figsize": (12, 7),
    "font.size": 12,
    "axes.grid": True,
    "grid.alpha": 0.25
})

def finish(name):
    plt.tight_layout()
    plt.savefig(out / name, dpi=300)
    plt.close()

def compare(x, pre, post):
    plt.plot(x, pre, linewidth=2,
             label="Pre-layout")
    plt.plot(x, post, "--", linewidth=2,
             label="Post-layout")
    plt.legend()

# Load simulation data
dc = np.loadtxt(
    "NMOS_01_COMPARE_DC.dat", skiprows=1
)

ac = np.loadtxt(
    "NMOS_01_COMPARE_AC.dat", skiprows=1
)

tran = np.loadtxt(
    "NMOS_01_COMPARE_TRAN.dat", skiprows=1
)

print("DC data shape:", dc.shape)
print("AC data shape:", ac.shape)
print("Transient data shape:", tran.shape)

assert dc.shape[1] == 5
assert ac.shape[1] == 5
assert tran.shape[1] == 4

# 06 - DC drain current comparison
plt.figure()
compare(
    dc[:, 0],
    dc[:, 1]*1e6,
    dc[:, 2]*1e6
)
plt.xlabel("Gate-source voltage (V)")
plt.ylabel("Drain current (uA)")
plt.title("Pre-layout vs Post-layout - DC Characteristics")
finish("06_DC_COMPARISON.png")

# 07 - AC frequency response
plt.figure()
compare(ac[:, 0], ac[:, 1], ac[:, 2])
plt.xscale("log")
plt.axvline(
    24.79735e9,
    linestyle=":",
    label="Pre BW: 24.797 GHz"
)
plt.axvline(
    22.92975e9,
    linestyle=":",
    label="Post BW: 22.930 GHz"
)
plt.xlabel("Frequency (Hz)")
plt.ylabel("Voltage gain (dB)")
plt.title("Pre-layout vs Post-layout - Frequency Response")
plt.legend()
finish("07_AC_GAIN_COMPARISON.png")

# 08 - AC phase comparison
plt.figure()
compare(ac[:, 0], ac[:, 3], ac[:, 4])
plt.xscale("log")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Phase (degrees)")
plt.title("Pre-layout vs Post-layout - Phase Response")
finish("08_AC_PHASE_COMPARISON.png")

# 09 - Full transient waveform
plt.figure()
plt.plot(
    tran[:, 0]*1e9,
    tran[:, 1],
    label="Input"
)
compare(
    tran[:, 0]*1e9,
    tran[:, 2],
    tran[:, 3]
)
plt.xlabel("Time (ns)")
plt.ylabel("Voltage (V)")
plt.title("Pre-layout vs Post-layout - Transient Response")
plt.legend()
finish("09_TRANSIENT_COMPARISON.png")

# 10 - Falling edge zoom
plt.figure()
compare(
    tran[:, 0]*1e12,
    tran[:, 2],
    tran[:, 3]
)
plt.xlim(995, 1050)
plt.xlabel("Time (ps)")
plt.ylabel("Output voltage (V)")
plt.title("Falling Edge - Parasitic Delay Comparison")
finish("10_FALLING_EDGE_ZOOM.png")

# 11 - Rising edge zoom
plt.figure()
compare(
    tran[:, 0]*1e12,
    tran[:, 2],
    tran[:, 3]
)
plt.xlim(3005, 3060)
plt.xlabel("Time (ps)")
plt.ylabel("Output voltage (V)")
plt.title("Rising Edge - Parasitic Delay Comparison")
finish("11_RISING_EDGE_ZOOM.png")

# 12 - Switching performance
labels = ["Rise", "Fall", "TPHL", "TPLH", "TPD"]

pre = [
    16.92977,
    13.51827,
    7.745322,
    4.810207,
    6.277765
]

post = [
    18.04436,
    14.44419,
    8.091463,
    5.226406,
    6.658934
]

x = np.arange(len(labels))

plt.figure()

b1 = plt.bar(
    x-0.18, pre, 0.36,
    label="Pre-layout"
)

b2 = plt.bar(
    x+0.18, post, 0.36,
    label="Post-layout"
)

plt.bar_label(b1, fmt="%.2f", padding=3)
plt.bar_label(b2, fmt="%.2f", padding=3)

plt.xticks(x, labels)
plt.ylim(0, 22)
plt.ylabel("Time (ps)")
plt.title("SKY130 NMOS - Switching Performance Comparison")
plt.legend()

finish("12_SWITCHING_PERFORMANCE.png")

print("================================")
print("COMPARISON GRAPHS GENERATED")
print("================================")

for path in sorted(out.glob("*.png")):
    print(path)

print("Total graphs:", len(list(out.glob("*.png"))))
