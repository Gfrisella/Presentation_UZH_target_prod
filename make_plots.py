"""Plots for the Nov-4 production deck, from data/{nov4,ref2018,had}.npz. Rates per spill of 4e13 p.o.t."""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LogNorm

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from plotstyle import C1, C2, C3, CMAP, save  # noqa: E402

D = HERE / "data"
P = HERE / "plots"
P.mkdir(exist_ok=True)
N = dict(np.load(D / "nov4.npz"))
R = dict(np.load(D / "ref2018.npz"))
H = dict(np.load(D / "had.npz"))
PE, TE = N["PE"], N["TE"]
COMPS = ("minbias", "onia", "charm", "beauty")
LAB = {"minbias": "min. bias", "onia": "quarkonia", "charm": "charm", "beauty": "beauty"}
COL = {"minbias": C1, "onia": "#1baf7a", "charm": C2, "beauty": "#7b4fb0"}
GROUPS = ["π", "K", "η ω ρ φ η'", "γ → μμ", "quarkonia", "charm (+τ)", "beauty", "other"]
nums = {}


def tot(d, c, k="p_s1"):
    return d[f"{c}|{k}"]


# ---------------------------------------------------------------- 1. components
fig, ax = plt.subplots(figsize=(8, 5))
fl = [N[f"{c}|tot"][0] for c in COMPS]
rows = [N[f"{c}|tot"][2] for c in COMPS]
T = sum(fl)
b = ax.bar([LAB[c] for c in COMPS], fl, color=[COL[c] for c in COMPS])
for bi, f, r in zip(b, fl, rows):
    ax.text(bi.get_x() + bi.get_width() / 2, f * 1.3, f"{f:.2e} / spill\n{100 * f / T:.1f} %, {27 * r / 1e9:.2f}e9 rows",
            ha="center", va="bottom", color="0.35", fontsize=11)
ax.set_yscale("log"); ax.set_ylim(1e6, 1e12)
ax.set_ylabel("Muons / spill"); ax.set_title(f"Muons made with E > 10 GeV (total {T:.3g} / spill)")
ax.grid(alpha=0.3, axis="y")
save(fig, P / "comp_flux.png")
nums["total"] = T; nums["comp"] = dict(zip(COMPS, fl)); nums["rows_per_chunk"] = dict(zip(COMPS, rows))

# ---------------------------------------------------------------- 2. x-y at the exit
XE = N["XE"]
xy = sum(N[f"{c}|xy"] for c in COMPS)
fig, ax = plt.subplots(figsize=(8, 6.5))
Hm = np.ma.masked_where(xy <= 0, xy / 1e3)
pcm = ax.pcolormesh(XE * 100, XE * 100, Hm.T, norm=LogNorm(), cmap=CMAP)
ax.add_patch(plt.Circle((0, 0), 5, fill=False, ls="--", color="w", lw=1.5))
ax.set_aspect("equal"); ax.set_xlabel("x [cm]"); ax.set_ylabel("y [cm]")
ax.set_title("Muons at the target exit z = −0.45 cm: x vs y (weighted)")
fig.colorbar(pcm, ax=ax, label="Rate [kHz] / bin")
save(fig, P / "xy_exit.png")

# ---------------------------------------------------------------- 3. parents and processes
g_all = sum(N[f"{c}|grp_s1"] for c in COMPS)
g25 = sum(N[f"{c}|grp25_s1"] for c in COMPS)
fig, ax = plt.subplots(figsize=(8, 5))
y = np.arange(len(GROUPS))
ax.barh(y + 0.2, g_all, 0.4, color=C1, label=f"all (E > 10 GeV): {g_all.sum():.2e}")
ax.barh(y - 0.2, g25, 0.4, color=C2, label=f"p > 25 GeV: {g25.sum():.2e}")
for yi, a, c in zip(y, g_all, g25):
    ax.text(a * 1.15, yi + 0.2, f"{100 * a / g_all.sum():.1f} %", va="center", fontsize=10, color="0.35")
    if c > 0:
        ax.text(c * 1.15, yi - 0.2, f"{100 * c / g25.sum():.1f} %", va="center", fontsize=10, color="0.35")
ax.set_yticks(y); ax.set_yticklabels(GROUPS); ax.invert_yaxis()
ax.set_xscale("log"); ax.set_xlim(1e5, 3e11); ax.set_xlabel("Muons / spill")
ax.set_title("Muon parents (all components)"); ax.legend(loc="lower right"); ax.grid(alpha=0.3, axis="x")
save(fig, P / "parents.png")
nums["parents_all"] = dict(zip(GROUPS, (g_all / g_all.sum()).round(4).tolist()))
nums["parents_25"] = dict(zip(GROUPS, (g25 / g25.sum()).round(4).tolist()))

GEN = {1: "long-lived decay\n(π, K, K_L, hyperons)", 2: "prompt decay\n(Pythia event)", 3: "γ → μμ\n(conversion)",
       4: "e⁺e⁻ → μμ", 5: "muon of the\nPythia event", 6: "other", 7: "prompt decay\nin the cascade",
       8: "φ → μμ\n(min. bias)"}
gen = sum(N[f"{c}|gen"] for c in COMPS)
fig, ax = plt.subplots(figsize=(8, 5))
ks = [k for k in GEN if gen[k] > 0]
assert abs(sum(gen[k] for k in ks) / gen.sum() - 1) < 1e-9, "process codes missing from GEN"
ax.barh(range(len(ks)), [gen[k] for k in ks], color=C1)
for i, k in enumerate(ks):
    ax.text(gen[k] * 1.15, i, f"{100 * gen[k] / gen.sum():.2f} %", va="center", fontsize=10, color="0.35")
ax.set_yticks(range(len(ks))); ax.set_yticklabels([GEN[k] for k in ks], fontsize=10); ax.invert_yaxis()
ax.set_xscale("log"); ax.set_xlim(1e5, 3e11); ax.set_xlabel("Muons / spill")
ax.set_title("How the muon is made (process code)"); ax.grid(alpha=0.3, axis="x")
save(fig, P / "gen.png")
nums["gen"] = {GEN[k].replace("\n", " "): float(gen[k] / gen.sum()) for k in ks}

# ---------------------------------------------------------------- 4. spectra
fig, axs = plt.subplots(1, 2, figsize=(15, 5.5))
for c in COMPS:
    w = N[f"{c}|p_s1"]
    axs[0].stairs(w / np.diff(PE), PE, lw=2, color=COL[c], label=f"{LAB[c]}: {w.sum():.2e}")
    wt = N[f"{c}|pt_s1"]
    axs[1].stairs(wt / np.diff(TE), TE, lw=2, color=COL[c], label=LAB[c])
axs[0].set_xscale("log"); axs[0].set_yscale("log"); axs[0].set_xlabel("p at the target exit [GeV]")
axs[0].set_ylabel("Muons / spill / GeV"); axs[0].set_title("Momentum at the target exit (p > 10 GeV)")
axs[1].set_yscale("log"); axs[1].set_xlabel("$p_T$ [GeV]"); axs[1].set_ylabel("Muons / spill / GeV")
axs[1].set_title("Transverse momentum at the target exit (all)")
for a in axs:
    a.grid(alpha=0.3); a.legend()
save(fig, P / "spectra.png")
fr = {}
for c in COMPS:
    w = N[f"{c}|p_s1"]
    fr[c] = [float(w[PE[:-1] >= x].sum() / sum(N[f'{k}|p_s1'][PE[:-1] >= x].sum() for k in COMPS)) for x in (10, 50.5, 100, 200)]
nums["share_above_p"] = fr

# ---------------------------------------------------------------- 5. p-pT map and statistics
s1 = sum(N[f"{c}|2d_s1"] for c in COMPS)
fig, ax = plt.subplots(figsize=(8, 6.5))
pcm = ax.pcolormesh(PE, TE, np.ma.masked_where(s1 <= 0, s1 / 1e3).T, norm=LogNorm(), cmap=CMAP)
ax.set_xscale("log"); ax.set_xlabel("p [GeV]"); ax.set_ylabel("$p_T$ [GeV]")
ax.set_title("Target exit, p > 10 GeV: p vs $p_T$ (weighted)")
fig.colorbar(pcm, ax=ax, label="Rate [kHz] / bin")
save(fig, P / "p_pt.png")

fig, ax = plt.subplots(figsize=(8, 5))
s1p = sum(N[f"{c}|p_s1"] for c in COMPS); s2p = sum(N[f"{c}|p_s2"] for c in COMPS); nrow = sum(N[f"{c}|p_n"] for c in COMPS)
neff = np.where(s2p > 0, s1p ** 2 / np.maximum(s2p, 1e-300), 0)
nmu = s1p  # real muons per spill
ax.stairs(27 * nrow, PE, lw=2, color=C1, label=f"stored rows (whole sample): {27 * nrow.sum():.3g}")
ax.stairs(9 * neff, PE, lw=2, color=C2, label="$n_{eff} = (\\sum w)^2/\\sum w^2$ (whole sample)")
ax.stairs(nmu, PE, lw=2, color=C3, ls="--", label=f"real muons per spill: {nmu.sum():.3g}")
ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlabel("p at the target exit [GeV]"); ax.set_ylabel("per bin")
ax.set_title("Rows, effective statistics and real muons"); ax.grid(alpha=0.3); ax.legend(fontsize=10)
save(fig, P / "neff.png")
nums["neff_hi"] = {f"{PE[i]:.0f}-{PE[i+1]:.0f}": [float(nrow[i]), float(neff[i]), float(nmu[i])] for i in range(len(PE) - 1) if PE[i] > 150}

fig, ax = plt.subplots(figsize=(8, 5))
LWE = N["LWE"]
for c in COMPS:
    ax.stairs(N[f"{c}|logw"], LWE, lw=2, color=COL[c], label=LAB[c])
ax.set_yscale("log"); ax.set_xlabel("log$_{10}$(weight)  [real muons per row per spill]"); ax.set_ylabel("Rows / chunk")
ax.set_title("Weight per stored muon"); ax.grid(alpha=0.3); ax.legend()
save(fig, P / "logw.png")

# ---------------------------------------------------------------- 6. charm / beauty hadrons (Pythia 6 cascade)
NAMES = {411: "D$^\\pm$", 421: "D$^0$", 431: "D$_s$", 4122: "Λ$_c$", 4132: "Ξ$_c^0$", 4232: "Ξ$_c^+$", 4332: "Ω$_c$",
         511: "B$^0$", 521: "B$^\\pm$", 531: "B$_s$", 5122: "Λ$_b$", 5132: "Ξ$_b^-$", 5232: "Ξ$_b^0$", 5332: "Ω$_b$", 541: "B$_c$"}
fig, ax = plt.subplots(figsize=(8, 5))
ax.stairs(H["charmc_p_first"] / np.diff(PE), PE, lw=2, color=C1, label=f"first p–nucleon collision: {H['charmc_src'][0]:.2e}")
ax.stairs(H["charmc_p_casc"] / np.diff(PE), PE, lw=2, color=C2, label=f"cascade (p, n, π, K ≥ 34 GeV): {H['charmc_src'][1]:.2e}")
ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlim(10, 400); ax.set_xlabel("p of the charm hadron [GeV]")
ax.set_ylabel("Charm hadrons / proton / GeV"); ax.set_title("Charm hadrons, E > 10 GeV (Pythia 6, PoorE791)")
ax.grid(alpha=0.3); ax.legend()
save(fig, P / "charm_src.png")
nums["charm_src"] = H["charmc_src"].tolist(); nums["beauty_src"] = H["beautyc_src"].tolist()

fig, ax = plt.subplots(figsize=(8, 5))
for tag, col, off in (("charmc", C1, 0),):
    pdg, w = H[f"{tag}_pdg"], H[f"{tag}_pdgw"]
    o = np.argsort(-w)
    ax.bar([NAMES.get(int(pdg[i]), str(pdg[i])) for i in o], w[o], color=col)
    for j, i in enumerate(o):
        ax.text(j, w[i] * 1.2, f"{100 * w[i] / w.sum():.1f} %", ha="center", fontsize=10, color="0.35")
ax.set_yscale("log"); ax.set_ylabel("Hadrons (+ anti) / proton, E > 10 GeV")
ax.set_title(f"Charm species: {H['charmc_pdgw'].sum():.2e} per proton"); ax.grid(alpha=0.3, axis="y")
save(fig, P / "charm_species.png")
nums["charm_per_p"] = float(H["charmc_pdgw"].sum()); nums["beauty_per_p"] = float(H["beautyc_pdgw"].sum())
nums["charm_species"] = {str(int(k)): float(v) for k, v in zip(H["charmc_pdg"], H["charmc_pdgw"])}
nums["beauty_species"] = {str(int(k)): float(v) for k, v in zip(H["beautyc_pdg"], H["beautyc_pdgw"])}

# ---------------------------------------------------------------- 7. comparison with the 2018 506 M sample
fig, axs = plt.subplots(1, 2, figsize=(15, 5.5))
m25 = PE[:-1] >= 25 * 0.999
newp = sum(N[f"{c}_prod|p_s1"] for c in COMPS); refp = sum(R[f"{c}|p_s1"] for c in COMPS)
axs[0].stairs((newp / np.diff(PE))[m25], PE[np.r_[m25, True]], lw=2, color=C1, label=f"Nov-4: {newp[m25].sum():.3g} / spill")
axs[0].stairs((refp / np.diff(PE))[m25], PE[np.r_[m25, True]], lw=2, color=C2, label=f"2018 (506 M): {refp[m25].sum():.3g} / spill")
axs[0].set_xscale("log"); axs[0].set_yscale("log"); axs[0].set_xlabel("p at production [GeV]"); axs[0].set_ylabel("Muons / spill / GeV")
axs[0].set_title("Production momentum, p > 25 GeV, all components"); axs[0].legend(); axs[0].grid(alpha=0.3)
rat = {}
for c in COMPS:
    a, b_ = N[f"{c}_prod|p_s1"], R[f"{c}|p_s1"]
    ea, eb = N[f"{c}_prod|p_s2"], R[f"{c}|p_s2"]
    # coarse bins for the ratio
    edges = np.array([25, 40, 63, 100, 160, 250, 400])
    idx = np.searchsorted(PE, edges)
    A = np.add.reduceat(a, idx[:-1])[: len(edges) - 1]; B = np.add.reduceat(b_, idx[:-1])[: len(edges) - 1]
    EA = np.add.reduceat(ea, idx[:-1])[: len(edges) - 1]; EB = np.add.reduceat(eb, idx[:-1])[: len(edges) - 1]
    r = np.where(B > 0, A / np.maximum(B, 1e-300), np.nan)
    er = r * np.sqrt(EA / np.maximum(A, 1e-300) ** 2 + EB / np.maximum(B, 1e-300) ** 2)
    xc = np.sqrt(edges[:-1] * edges[1:]) * {"minbias": 0.97, "onia": 0.99, "charm": 1.01, "beauty": 1.03}[c]
    if c != "beauty":
        axs[1].errorbar(xc, r, er, fmt="o-", color=COL[c], lw=1.5, ms=5, capsize=3,
                        label=f"{LAB[c]}: {a[m25].sum() / b_[m25].sum():.2f}")
    rat[c] = dict(total=float(a[m25].sum() / b_[m25].sum()), bins=r.tolist(), err=er.tolist())
rt = newp[m25].sum() / refp[m25].sum()
axs[1].axhline(1, color=C3, lw=1); axs[1].axhline(rt, color=C3, ls="--", lw=1, label=f"all: {rt:.2f}")
axs[1].set_xscale("log"); axs[1].set_ylim(0, 2.5); axs[1].set_xlabel("p at production [GeV]"); axs[1].set_ylabel("Nov-4 / 2018")
axs[1].set_title("Ratio per component (p > 25 GeV)"); axs[1].legend(ncol=2, fontsize=11); axs[1].grid(alpha=0.3)
save(fig, P / "cmp_p.png")
nums["ratio_2018"] = rat; nums["ratio_2018_all"] = float(rt)

fig, axs = plt.subplots(1, 2, figsize=(15, 5.5))
newt = sum(N[f"{c}_prod|p25pt_s1"] for c in COMPS); reft = sum(R[f"{c}|p25pt_s1"] for c in COMPS)
axs[0].stairs(newt / np.diff(TE), TE, lw=2, color=C1, label="Nov-4 (exit $p_T$)")
axs[0].stairs(reft / np.diff(TE), TE, lw=2, color=C2, label="2018 (production $p_T$)")
axs[0].set_yscale("log"); axs[0].set_xlabel("$p_T$ [GeV]"); axs[0].set_ylabel("Muons / spill / GeV")
axs[0].set_title("Transverse momentum, p > 25 GeV"); axs[0].legend(); axs[0].grid(alpha=0.3)
ax2 = axs[0].twinx()
ax2.plot(0.5 * (TE[1:] + TE[:-1]), np.where(reft > 0, newt / np.maximum(reft, 1e-300), np.nan), "o", color=C3, ms=3)
ax2.set_ylim(0, 3); ax2.set_ylabel("Nov-4 / 2018", color=C3)
gn = sum(N[f"{c}_prod|grp25_s1"] for c in COMPS); gr = sum(R[f"{c}|grp25_s1"] for c in COMPS)
y = np.arange(len(GROUPS))
axs[1].barh(y - 0.2, gn, 0.4, color=C1, label="Nov-4"); axs[1].barh(y + 0.2, gr, 0.4, color=C2, label="2018")
for yi, a, b_ in zip(y, gn, gr):
    if b_ > 0:
        axs[1].text(max(a, b_) * 1.3, yi, f"× {a / b_:.2f}", va="center", fontsize=11, color="0.25")
axs[1].set_yticks(y); axs[1].set_yticklabels(GROUPS); axs[1].invert_yaxis(); axs[1].set_xscale("log")
axs[1].set_xlim(1e3, 1e11); axs[1].set_xlabel("Muons / spill, p > 25 GeV"); axs[1].set_title("By parent: Nov-4 vs 2018")
axs[1].legend(loc="lower right"); axs[1].grid(alpha=0.3, axis="x")
save(fig, P / "cmp_pt_grp.png")
nums["grp_ratio"] = {g: (float(a / b_) if b_ > 0 else None) for g, a, b_ in zip(GROUPS, gn, gr)}

fig, ax = plt.subplots(figsize=(8, 5))
for d, lab, col, key in ((N, "Nov-4", C1, "_prod"), (R, "2018", C2, "")):
    mp = sum(d[f"{c}{key}|p_mup"] for c in COMPS); mm = sum(d[f"{c}{key}|p_mum"] for c in COMPS)
    edges = np.array([25, 40, 63, 100, 160, 250, 400]); idx = np.searchsorted(PE, edges)
    A = np.add.reduceat(mp, idx[:-1])[:6]; B = np.add.reduceat(mm, idx[:-1])[:6]
    ax.plot(np.sqrt(edges[:-1] * edges[1:]), A / B, "o-", color=col, lw=2, label=lab)
ax.set_xscale("log"); ax.set_xlabel("p at production [GeV]"); ax.set_ylabel("μ$^+$ / μ$^-$")
ax.set_title("Charge ratio, p > 25 GeV"); ax.grid(alpha=0.3); ax.legend()
save(fig, P / "charge.png")

json.dump(nums, open(D / "numbers.json", "w"), indent=1, default=float)
print(json.dumps(nums, indent=1, default=float))

# ---------------------------------------------------------------- 8. fate after the shield (shell transport summary, 3220 train seeds)
FATE = [("leave the target\n(E > 10 GeV)", 4.69e10), ("stop before z = 30.6 m\n(in the shield)", 4.382e10),
        ("reach z = 30.6 m", 3.107e9), ("stop between\n30.6 and 82 m", 6.754e8), ("reach 82 m outside,\nstraight", 2.417e9),
        ("reach 82 m outside,\nbounced on the rock", 1.484e7), ("cross the veto only", 2.495e4),
        ("in the SST1 acceptance", 1.092e4 + 8166 + 1.28e4)]
fig, ax = plt.subplots(figsize=(8, 5))
ax.barh(range(len(FATE)), [v for _, v in FATE], color=[C3, C1, C3, C1, C1, C1, C2, C2])
for i, (_, v) in enumerate(FATE):
    ax.text(v * 1.3, i, f"{v:.3g}", va="center", fontsize=11, color="0.25")
ax.set_yticks(range(len(FATE))); ax.set_yticklabels([k for k, _ in FATE], fontsize=10); ax.invert_yaxis()
ax.set_xscale("log"); ax.set_xlim(1e3, 1e13); ax.set_xlabel("Muons / spill")
ax.set_title("Fate of the Nov-4 muons (cuda-muons, TRY6, 3220 seeds)"); ax.grid(alpha=0.3, axis="x")
save(fig, P / "fate.png")
