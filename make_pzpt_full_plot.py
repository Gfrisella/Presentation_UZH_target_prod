"""Full pz vs pT map at the target exit: every stored muon, no cut, axes span all non-empty bins."""
import sys
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LogNorm
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
from plotstyle import CMAP, save
d = np.load(HERE / "data/pzpt_full.npz")
ZE, TE, H = d["ZE"], d["TE"], d["H"]
fig, ax = plt.subplots(figsize=(8, 6.5))
pcm = ax.pcolormesh(ZE, TE, np.ma.masked_where(H <= 0, H / 1e3).T, norm=LogNorm(), cmap=CMAP)
iz = np.where(H.sum(1) > 0)[0]; it = np.where(H.sum(0) > 0)[0]
ax.set_xscale("log"); ax.set_xlim(ZE[iz[0]], ZE[iz[-1] + 1]); ax.set_ylim(TE[it[0]], TE[it[-1] + 1])
ax.set_xlabel("$p_z$ at the target exit [GeV]"); ax.set_ylabel("$p_T$ [GeV]")
ax.set_title(f"All muons at the target exit, no cut ({H.sum() / 1e3:.3g} kHz)")
ax.axvline(10, color="w", ls="--", lw=1.2)
fig.colorbar(pcm, ax=ax, label="Rate [kHz] / bin")
save(fig, HERE / "plots/pzpt.png")
print("pz", ZE[iz[0]], ZE[iz[-1] + 1], "pt", TE[it[0]], TE[it[-1] + 1], "sum", H.sum(), "weight in file", d["w"] / 3)
