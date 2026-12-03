import sys
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LogNorm
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
from plotstyle import CMAP, save
d = np.load(HERE / "data/pzpt.npz")
fig, ax = plt.subplots(figsize=(8, 6.5))
pcm = ax.pcolormesh(d["ZE"], d["TE"], np.ma.masked_where(d["H"] <= 0, d["H"] / 1e3).T, norm=LogNorm(), cmap=CMAP)
ax.set_xscale("log"); ax.set_xlabel("$p_z$ at the target exit [GeV]"); ax.set_ylabel("$p_T$ [GeV]")
ax.set_title(f"All muons at the target exit, no cut ({d['w'] / 3:.3g} / spill)")
fig.colorbar(pcm, ax=ax, label="Rate [kHz] / bin")
ax.axvline(10, color="w", ls="--", lw=1.2)
save(fig, HERE / "plots/pzpt.png")
print(d["w"] / 3, d["w_out"] / 3, d["n_out"])
