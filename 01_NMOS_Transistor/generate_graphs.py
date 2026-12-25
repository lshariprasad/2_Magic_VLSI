import numpy as np
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from pathlib import Path

out = Path("graphs")
out.mkdir(exist_ok=True)

data = np.loadtxt(
    "NMOS_01_POST_DC.dat",
    skiprows=1
)

vgs = data[:, 0]
idrain = data[:, 1]
gm = data[:, 2]

plt.rcParams.update({
    "figure.figsize": (11, 7),
    "font.size": 12,
    "axes.grid": True,
    "grid.alpha": 0.25
})

def finish(filename):
    plt.tight_layout()
    plt.savefig(out / filename, dpi=300)
    plt.close()

# 01 - Drain current
plt.figure()
plt.plot(vgs, idrain * 1e6, linewidth=2)
plt.axvline(
    0.7041755,
    linestyle="--",
    label="Vth = 0.70418 V"
)
plt.xlabel("Gate-source voltage Vgs (V)")
plt.ylabel("Drain current Id (uA)")
plt.title("SKY130 NMOS - Post-layout Id vs Vgs")
plt.legend()
finish("01_ID_VGS.png")

# 02 - Logarithmic drain current
plt.figure()
plt.semilogy(
    vgs,
    np.maximum(idrain, 1e-30),
    linewidth=2
)
plt.xlabel("Gate-source voltage Vgs (V)")
plt.ylabel("Drain current Id (A)")
plt.title("SKY130 NMOS - Logarithmic Id vs Vgs")
finish("02_LOG_ID_VGS.png")

# 03 - Transconductance
plt.figure()
plt.plot(vgs, gm * 1e6, linewidth=2)
plt.scatter(
    1.533,
    256.7024,
    label="Maximum gm = 256.702 uS"
)
plt.xlabel("Gate-source voltage Vgs (V)")
plt.ylabel("Transconductance gm (uS)")
plt.title("SKY130 NMOS - Transconductance")
plt.legend()
finish("03_GM_VGS.png")

# 04 - Transconductance efficiency
plt.figure()
valid = idrain > 0
plt.plot(
    vgs[valid],
    gm[valid] / idrain[valid],
    linewidth=2
)
plt.xlabel("Gate-source voltage Vgs (V)")
plt.ylabel("gm/Id (1/V)")
plt.title("SKY130 NMOS - Transconductance Efficiency")
finish("04_GM_ID.png")

# 05 - Extracted capacitances
names = ["Cgs", "Cgd", "Csd", "Cdb", "Csb", "Cgb"]

caps = [
    0.00481,
    0.00481,
    0.04589,
    0.05626,
    0.05626,
    0.19471
]

plt.figure()
bars = plt.bar(names, caps)
plt.bar_label(bars, fmt="%.5f", padding=4)
plt.ylim(0, max(caps) * 1.2)
plt.ylabel("Extracted capacitance (fF)")
plt.title("SKY130 NMOS - Parasitic Capacitances")
finish("05_PARASITIC_CAPACITANCES.png")

print("================================")
print("ALL FIVE GRAPHS GENERATED")
print("================================")

for path in sorted(out.glob("*.png")):
    print(path)

