"""pz vs pT per component at the target exit (no cut), coarse bins; black contour = bins where that component gives
most of the rate; last panel = which component dominates each bin."""
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LogNorm, ListedColormap
HERE = Path(__file__).resolve().parent
import sys; sys.path.insert(0, str(HERE))
from plotstyle import CMAP
d = np.load(HERE / "data/pzpt_comp.npz")
ZE, TE, H = d["ZE"][::3], d["TE"][:93:4], d["H"]
H = H[:, :90, :92].reshape(4, 30, 3, 23, 4).sum((2, 4))          # 3 pz bins x 4 pT bins (2 GeV)
LAB = ("min. bias", "quarkonia", "charm", "beauty")
COL = ("#1f5fa8", "#1baf7a", "#e07020", "#7b4fb0")
tot = H.sum(0)
dom = np.where(tot > 0, H.argmax(0), -1)
iz = np.where(tot.sum(1) > 0)[0]; it = np.where(tot.sum(0) > 0)[0]
xl, yl = (ZE[iz[0]], ZE[iz[-1] + 1]), (0, TE[it[-1] + 1])
vmax = H.max() / 1e3; vmin = vmax * 1e-10
plt.rcParams.update({"font.size": 13})
fig, axs = plt.subplots(1, 5, figsize=(21, 4.9), sharey=True, constrained_layout=True)
zc, tc = np.sqrt(ZE[1:] * ZE[:-1]), 0.5 * (TE[1:] + TE[:-1])
for k in range(4):
    ax = axs[k]
    pcm = ax.pcolormesh(ZE, TE, np.ma.masked_where(H[k] <= 0, H[k] / 1e3).T, norm=LogNorm(vmin, vmax), cmap=CMAP)
    m = np.pad((dom == k).astype(float), 1)
    ze = np.concatenate([[zc[0] / 2], zc, [zc[-1] * 2]]); te = np.concatenate([[tc[0] - 2], tc, [tc[-1] + 2]])
    ax.set_title(f"{LAB[k]}: {H[k].sum() / 1e3:.2e} kHz ({100 * H[k].sum() / tot.sum():.2g} %)", fontsize=13)
fig.colorbar(pcm, ax=axs[:4], label="Rate [kHz] / bin", pad=0.01, aspect=30)
cm = ListedColormap(COL)
axs[4].pcolormesh(ZE, TE, np.ma.masked_where(dom < 0, dom).T, cmap=cm, vmin=-0.5, vmax=3.5)
axs[4].set_title("dominant component per bin", fontsize=13)
for k in range(4):
    axs[4].plot([], [], "s", color=COL[k], ms=10, label=LAB[k])
axs[4].legend(loc="upper left", fontsize=11, framealpha=0.9)
for ax in axs:
    ax.set_xscale("log"); ax.set_xlim(*xl); ax.set_ylim(*yl); ax.set_xlabel("$p_z$ at the target exit [GeV]")
    ax.axvline(10, color="0.5", ls="--", lw=1)
axs[0].set_ylabel("$p_T$ [GeV]")
fig.savefig(HERE / "plots/pzpt_comp.png", dpi=170); fig.savefig(HERE / "plots/pzpt_comp.pdf")
for k in range(4):
    print(LAB[k], "bins", (dom == k).sum(), "share of rate in them", tot[dom == k].sum() / tot.sum())
# where charm / onia dominate
for k in (1, 2, 3):
    if (dom == k).any():
        i, j = np.where(dom == k); print(LAB[k], "pz", ZE[i.min()], ZE[i.max() + 1], "pt", TE[j.min()], TE[j.max() + 1])
