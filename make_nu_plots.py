"""Neutrino slides: Zurich Nov-9 production vs FairShip GSimple 2026 (A. Iuliano), from Neutrino_flux_gsimple2026."""
import sys
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
from plotstyle import C1, C2, C3, save
N = Path("/disk/gfs_lhcb/gfrise/Study_on_Veto_System/Neutrino_flux_gsimple2026")
d = np.load(N / "compare_hists.npz", allow_pickle=True)
EB = d["E_edges"]; sels = list(d["sels"]); flav = [int(f) for f in d["flav"]]
print(sels, flav)
G, S, V = d["gsimple2026"], d["shahrukh"], d["veto2018"]
NAME = {14: "ν$_\\mu$", -14: "$\\bar\\nu_\\mu$", 12: "ν$_e$", -12: "$\\bar\\nu_e$", 16: "ν$_\\tau$", -16: "$\\bar\\nu_\\tau$"}
isel = sels.index("all")
dE = np.diff(EB)
fig, axs = plt.subplots(1, 2, figsize=(15, 5.5))
for f, ls in ((14, "-"), (12, "--"), (16, ":")):
    j = flav.index(f)
    axs[0].stairs(S[isel, j, :, 0] / dE, EB, lw=2, color=C1, ls=ls, label=f"{NAME[f]} Zurich Nov-9: {S[isel, j, :, 0].sum():.2e}")
    axs[0].stairs(G[isel, j, :, 0] / dE, EB, lw=2, color=C2, ls=ls, label=f"{NAME[f]} GSimple 2026: {G[isel, j, :, 0].sum():.2e}")
axs[0].set_xscale("log"); axs[0].set_yscale("log"); axs[0].set_xlabel("E$_\\nu$ [GeV]"); axs[0].set_ylabel("Neutrinos / spill / GeV")
axs[0].set_title("Neutrino flux, E > 1 GeV, θ < 0.3 rad"); axs[0].legend(fontsize=9, ncol=1); axs[0].grid(alpha=0.3)
ec = np.sqrt(EB[1:] * EB[:-1])
cols = {14: C1, -14: "#5b9bd5", 12: C2, -12: "#f0a060", 16: "#1baf7a", -16: "#7b4fb0"}
# coarse rebin x3 for the ratio
for f in flav:
    j = flav.index(f)
    g = G[isel, j, :, 0].reshape(10, 3).sum(1); s = S[isel, j, :, 0].reshape(10, 3).sum(1)
    eg = G[isel, j, :, 1].reshape(10, 3).sum(1); es = S[isel, j, :, 1].reshape(10, 3).sum(1)
    r = np.where(s > 0, g / np.maximum(s, 1e-300), np.nan)
    er = r * np.sqrt(eg / np.maximum(g, 1e-300) ** 2 + es / np.maximum(s, 1e-300) ** 2)
    x = np.sqrt(EB[:-1:3] * EB[3::3])
    ok = (er / np.maximum(r, 1e-9) < 0.15) & (x < 250)
    axs[1].errorbar(x[ok], r[ok], er[ok], fmt="o-", color=cols[f], ms=4, capsize=2, lw=1.5, label=f"{NAME[f]}: {g.sum() / s.sum():.2f}")
axs[1].axhline(1, color=C3, lw=1); axs[1].set_xscale("log"); axs[1].set_ylim(0, 2)
axs[1].set_xlabel("E$_\\nu$ [GeV]"); axs[1].set_ylabel("GSimple 2026 / Zurich Nov-9"); axs[1].set_title("Ratio per flavour (all directions)")
axs[1].legend(ncol=3, fontsize=10); axs[1].grid(alpha=0.3)
save(fig, HERE / "plots" / "nu_cmp.png")
for s_ in sels:
    i = sels.index(s_)
    print(s_, {f: round(G[i, flav.index(f), :, 0].sum() / S[i, flav.index(f), :, 0].sum(), 3) for f in flav})

# ---- same comparison without the charm/beauty cascade: min. bias only (data/nu_mb.npz from make_nu_mb_hists.py)
m = np.load(HERE / "data" / "nu_mb.npz")
EBm = m["E_edges"]; flm = [int(f) for f in m["flav"]]; Gm, Sm = m["gsimple_mb"], m["zurich_mb"]; dEm = np.diff(EBm)
fig, axs = plt.subplots(1, 2, figsize=(15, 5.5))
for f, ls in ((14, "-"), (-14, "-."), (12, "--"), (-12, ":")):
    j = flm.index(f)
    axs[0].stairs(Sm[j, :, 0] / dEm, EBm, lw=2, color=C1, ls=ls, label=f"{NAME[f]} Zurich Nov-9: {Sm[j, :, 0].sum():.2e}")
    axs[0].stairs(Gm[j, :, 0] / dEm, EBm, lw=2, color=C2, ls=ls, label=f"{NAME[f]} GSimple 2026: {Gm[j, :, 0].sum():.2e}")
axs[0].set_xscale("log"); axs[0].set_yscale("log"); axs[0].set_xlabel("E$_\\nu$ [GeV]"); axs[0].set_ylabel("Neutrinos / spill / GeV")
axs[0].set_title("Min. bias only (no cascade), E > 1 GeV, θ < 0.3 rad"); axs[0].legend(fontsize=9, ncol=1); axs[0].grid(alpha=0.3)
for f in (14, -14, 12, -12):
    j = flm.index(f)
    g = Gm[j, :, 0].reshape(10, 3).sum(1); s = Sm[j, :, 0].reshape(10, 3).sum(1)
    eg = Gm[j, :, 1].reshape(10, 3).sum(1); es = Sm[j, :, 1].reshape(10, 3).sum(1)
    r = np.where(s > 0, g / np.maximum(s, 1e-300), np.nan)
    er = r * np.sqrt(eg / np.maximum(g, 1e-300) ** 2 + es / np.maximum(s, 1e-300) ** 2)
    x = np.sqrt(EBm[:-1:3] * EBm[3::3])
    ok = (er / np.maximum(r, 1e-9) < 0.15) & (x < 250)
    axs[1].errorbar(x[ok], r[ok], er[ok], fmt="o-", color=cols[f], ms=4, capsize=2, lw=1.5, label=f"{NAME[f]}: {g.sum() / s.sum():.2f}")
axs[1].axhline(1, color=C3, lw=1); axs[1].set_xscale("log"); axs[1].set_ylim(0, 2)
axs[1].set_xlabel("E$_\\nu$ [GeV]"); axs[1].set_ylabel("GSimple 2026 / Zurich Nov-9"); axs[1].set_title("Ratio per flavour, min. bias only")
axs[1].legend(ncol=2, fontsize=10); axs[1].grid(alpha=0.3)
save(fig, HERE / "plots" / "nu_cmp_mb.png")
