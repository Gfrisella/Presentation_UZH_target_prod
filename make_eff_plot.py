"""Analog-equivalent protons per momentum bin: the protons a plain (unweighted) production needs for the same n_eff."""
import sys
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
from plotstyle import C1, C2, C3, save
N = np.load(HERE / "data/nov4.npz"); PE = N["PE"]; C = ("minbias", "onia", "charm", "beauty")
s1 = sum(N[c + "|p_s1"] for c in C); s2 = sum(N[c + "|p_s2"] for c in C)
neff_chunk = np.where(s2 > 0, s1 ** 2 / np.maximum(s2, 1e-300), 0) / 3      # s2 is the variance of the 3-chunk mean
neff_pool = 27 * neff_chunk
eq = np.where(s1 > 0, neff_pool / (s1 / 4e13), np.nan)                       # protons an analog run needs
fig, ax = plt.subplots(figsize=(8, 5))
ax.stairs(eq, PE, lw=2, color=C1, label="Nov-4 production: analog-equivalent p.o.t.")
for v, lab, col in ((3.0e9 + 3e7 + 1e7, "protons simulated (MB + c + b)", C2), (6.6e10, "2018 FairShip sample", C3), (4e13, "one spill", "0.6")):
    ax.axhline(v, ls="--", lw=1.5, color=col, label=f"{lab}: {v:.1e}")
ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlabel("p at the target exit [GeV]"); ax.set_ylabel("Protons on target")
ax.set_title("Statistics in protons of an unweighted production"); ax.grid(alpha=0.3); ax.legend(fontsize=9, loc="upper left")
ax.set_ylim(1e8, 1e16)
save(fig, HERE / "plots/equiv_pot.png")
for lo in (10, 50, 100, 250):
    m = PE[:-1] >= lo
    print(lo, "neff pool", neff_pool[m].sum(), "phys/p", s1[m].sum() / 4e13, "equiv", neff_pool[m].sum() / (s1[m].sum() / 4e13))
