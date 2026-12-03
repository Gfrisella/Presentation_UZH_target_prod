"""2026 FairShip target station in x-z (y = 0), to scale, from tailtransport.cc build_fairship (FairShip target_config.yaml,
commit 5987c9d): 19 W plates clad in Ta, He gaps, Inconel vessel, steel enclosure, Cu proximity shielding in a vacuum box.
Frame: MuonsAndMatter (target front face z = -2.14 m)."""
import sys
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Patch
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
from plotstyle import save
L = [4.5, 1.8, 1.7, 1.7, 1.8, 1.9, 2.1, 1.9, 2.1, 2.4, 2.8, 3.3, 4.1, 5.6, 8.8, 17.2, 28.7, 28.8, 28.8]
G = [0.45] * 14 + [0.48, 0.5, 0.68, 0.68, 0.0]
s = -2.14; tlen = sum(a + b for a, b in zip(L, G)) / 100
W, LEN, TH, THF, HOLE_R = 1.6, 3.0, 0.25, 0.55, 0.1
zbox = s + tlen + 0.0961 + TH - 0.5 * LEN; zb0, zb1 = zbox - LEN / 2, zbox + LEN / 2
VT, VR, VS = 0.008, 0.2, 0.062; R, CL = 0.125, 0.0015
C = {"W": "#1f3b73", "Ta": "#d55e00", "He": "#d9ecff", "Inconel": "#7b4fb0", "steel": "#8c8c8c", "Cu": "#c98a3c", "vac": "#f6f6f6", "air": "white"}
plt.rcParams.update({"font.size": 11, "axes.titlesize": 11.5, "axes.labelsize": 11, "xtick.labelsize": 10, "ytick.labelsize": 10})
fig, (ax, az) = plt.subplots(1, 2, figsize=(11.2, 4.6), gridspec_kw=dict(width_ratios=[3.4, 1.0]))
def rect(z0, z1, x0, x1, c, **k):
    for a_ in (ax, az): a_.add_patch(Rectangle((z0, x0), z1 - z0, x1 - x0, facecolor=C[c], edgecolor=k.pop("ec", "none"), lw=k.pop("lw", 0), **dict(k)))
rect(zb0, zb1, -W / 2, W / 2, "vac", ec="0.5", lw=0.8)                                   # vacuum box
for x0, x1 in ((-W / 2, -HOLE_R), (HOLE_R, W / 2)): rect(zb0, zb0 + THF, x0, x1, "Cu")   # front wall with the beam hole
rect(zb1 - TH, zb1, -W / 2, W / 2, "Cu")                                                  # back wall
for x0, x1 in ((-W / 2, -W / 2 + TH), (W / 2 - TH, W / 2)): rect(zb0 + THF, zb1 - TH, x0, x1, "Cu")   # side walls
v0, v1 = s - VS - VT, s + tlen + VS + VT
for sg in (1, -1): rect(v0, v1, sg * VR, sg * (VR + VT), "Inconel")                       # vessel wall
rect(v0, v0 + VT, -VR - VT, VR + VT, "Inconel"); rect(v1 - VT, v1, -VR - VT, VR + VT, "Inconel")
rect(v0 + VT, v1 - VT, -VR, VR, "He")
for sg in (1, -1): rect(s, s + tlen, sg * (R + 1e-4), sg * (R + 1e-4 + 0.0669), "steel")   # enclosure
z = s
for a, b in zip(L, G):
    a /= 100; b /= 100
    rect(z, z + a, -R, R, "Ta"); rect(z + CL, z + a - CL, -R + CL, R - CL, "W"); z += a + b
ax.annotate("", xy=(s - 0.02, 0), xytext=(-3.55, 0), arrowprops=dict(arrowstyle="-|>", color="#c8323c", lw=2.5))
ax.text(-3.55, 0.06, "400 GeV p", color="#c8323c", fontsize=10)
ax.annotate("muons recorded behind\nthe target station", xy=(zb1 + 0.03, 0), xytext=(zb1 - 0.05, -1.0), color="#1baf7a", fontsize=9.5, ha="right", va="center",
            arrowprops=dict(arrowstyle="-|>", color="#1baf7a", lw=1.5))
ax.text(s + 0.02, 0.27, "19 W plates (Ta clad), He gaps\n144 cm W on axis, $\\varnothing$ 25 cm", fontsize=9.5, color="#1f3b73", va="bottom")
ax.text(zb0 + 0.02, 0.62, "Cu proximity shielding\nin a vacuum box", fontsize=9.5, color="#8a5a1c")
ax.set_xlim(-3.6, zb1 + 0.05); ax.set_ylim(-1.35, 0.85); ax.set_aspect("equal")
ax.set_xlabel("z [m]"); ax.set_ylabel("x [m]"); ax.set_title("2026 target station (FairShip default), x–z at y = 0, to scale")
Z0, Z1, X0, X1 = s - 0.085, s + 0.105, -0.005, 0.22                                 # zoom: front of the target, upper half
ax.add_patch(Rectangle((Z0, X0), Z1 - Z0, X1 - X0, fill=False, ec="k", lw=1.2))
ax.text(Z0 - 0.02, X1, "zoom", fontsize=9, ha="right", va="top")
az.set_xlim(Z0, Z1); az.set_ylim(X0, X1); az.set_aspect("equal")
az.set_xticks([-2.2, -2.15, -2.1, -2.05]); az.set_xlabel("z [m]")
az.yaxis.tick_right(); az.yaxis.set_label_position("right"); az.set_ylabel("x [m]")
az.set_title("zoom: front of the target", fontsize=10.5)
for zz, xx, tx, c in ((s - 0.08, 0.212, "Inconel vessel 8 mm", "#7b4fb0"), (s + 0.002, 0.158, "steel enclosure", "w"),
                      (s + 0.002, 0.196, "He", "#1f3b73"), (s + 0.005, 0.02, "W", "w")):
    az.text(zz, xx, tx, fontsize=8, color=c, va="center")
az.annotate("Ta 1.5 mm\n+ He gap 4.5 mm", xy=(s + 0.0465, 0.06), xytext=(s - 0.012, 0.085), fontsize=8, color="#d55e00", bbox=dict(fc="w", ec="none", alpha=0.85, pad=1),
            arrowprops=dict(arrowstyle="-|>", color="#d55e00", lw=1), va="center", ha="right")
ax.legend(handles=[Patch(facecolor=C[k], edgecolor="0.5", label=l) for k, l in (("W", "tungsten"), ("Ta", "tantalum cladding"), ("He", "He (16 bar)"),
          ("Inconel", "Inconel vessel"), ("steel", "steel enclosure"), ("Cu", "copper"), ("vac", "vacuum"))], loc="lower left", fontsize=8.5, ncol=4, frameon=False, handlelength=1.2, columnspacing=1.0)
fig.tight_layout(pad=0.3)
fig.savefig(HERE / "plots/target_xz.png", dpi=200); fig.savefig(HERE / "plots/target_xz.pdf")
print("tlen", tlen, "box", zb0, zb1, "vessel", v0, v1)
