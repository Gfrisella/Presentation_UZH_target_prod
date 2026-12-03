"""Step 4 of the like-for-like table: FairShip 2026 target vs ECN3 Mo+W target, same 64 x 20 000 Pythia 8.223 events
(farm validation runs /disk/lhcb_data/sqasim/tpc_validation/tail mbF / mbM; complete mode, FTFP_BERT, roulette, split 10).
Muon momentum at production (as steps 1-3 of the table); totals for p_prod > 25 GeV."""
import glob
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
HERE = Path(__file__).resolve().parent
T = "/disk/lhcb_data/sqasim/tpc_validation/tail"
PE = np.geomspace(10, 400, 14)
PE = np.unique(np.concatenate([[10, 25], np.geomspace(25, 400, 11)]))
GR = {"all": None, "π": [211], "K": [321, 130, 310], "η ω ρ φ η'": [221, 223, 113, 333, 331], "γ → μμ": [22]}
COL = {"all": "k", "π": "#1f5fa8", "K": "#e07020", "η ω ρ φ η'": "#1baf7a", "γ → μμ": "#7b4fb0"}

def load(tag):
    ev, P, W, PA = 0.0, [], [], []
    for f in sorted(glob.glob(f"{T}/{tag}_[0-9]*.npz")):
        d = np.load(f); ev += float(d["events"])
        P.append(d["p_prod"]); W.append(d["w_decay"] / float(d["rep"])); PA.append(np.abs(d["parent"]))
    return ev, np.concatenate(P), np.concatenate(W), np.concatenate(PA)

res = {}
for tag in ("mbF", "mbM"):
    ev, p, w, pa = load(tag)
    for g, sel in GR.items():
        m = np.ones(len(w), bool) if sel is None else np.isin(pa, sel)
        res[tag, g] = (np.histogram(p[m], PE, weights=w[m])[0] / ev, np.histogram(p[m], PE, weights=w[m] ** 2)[0] / ev ** 2,
                       w[m & (p > 25)].sum() / ev, (w[m & (p > 25)] ** 2).sum() / ev ** 2)
    print(tag, "events", ev)
np.savez(HERE / "data/target_ratio.npz", PE=PE, **{f"{t}|{g}|{k}": v for (t, g), vals in res.items() for k, v in zip(("s1", "s2", "tot", "tot2"), vals)})

plt.rcParams.update({"font.size": 12})
fig, axs = plt.subplots(1, 2, figsize=(14, 5.2), constrained_layout=True)
pc = np.sqrt(PE[1:] * PE[:-1])
for tag, ls, lab in (("mbF", "-", "FairShip 2026 target (144 cm W)"), ("mbM", "--", "ECN3 Mo + W target (78 cm W)")):
    s1 = res[tag, "all"][0]
    axs[0].stairs(s1 / np.diff(PE), PE, ls=ls, lw=2, color="#1f5fa8" if tag == "mbF" else "#e07020", label=f"{lab}: {res[tag, 'all'][2]:.3e} / p above 25 GeV")
axs[0].set_xscale("log"); axs[0].set_yscale("log"); axs[0].set_xlabel("p at production [GeV]")
axs[0].set_ylabel("muons / proton / GeV"); axs[0].set_title("Min. bias muons, same Pythia 8.223 events"); axs[0].legend(fontsize=10.5); axs[0].grid(alpha=0.3)
for g in GR:
    a1, a2, at, at2 = res["mbF", g]; b1, b2, bt, bt2 = res["mbM", g]
    ok = (a1 > 0) & (b1 > 0)
    r = np.where(ok, a1 / np.where(b1 > 0, b1, 1), np.nan)
    er = r * np.sqrt(a2 / np.maximum(a1, 1e-300) ** 2 + b2 / np.maximum(b1, 1e-300) ** 2)
    R = at / bt; eR = R * np.sqrt(at2 / at ** 2 + bt2 / bt ** 2)
    axs[1].errorbar(pc * (1 + 0.02 * list(GR).index(g)), r, er, fmt="o-" if g == "all" else "o", ms=4 if g != "all" else 6, lw=2 if g == "all" else 1,
                    color=COL[g], capsize=2, label=f"{g}: {R:.3f} ± {eR:.3f} (p > 25)")
    print(g, round(R, 3), round(eR, 3))
axs[1].axhline(1, color="0.5", lw=1); axs[1].axvline(25, color="0.5", ls="--", lw=1)
axs[1].set_xscale("log"); axs[1].set_ylim(0, 1.6); axs[1].set_xlabel("p at production [GeV]"); axs[1].set_ylabel("FairShip / Mo+W")
axs[1].set_title("Step 4: effect of the new target (by parent)"); axs[1].legend(fontsize=10, ncol=2, loc="upper left"); axs[1].grid(alpha=0.3)
for a_ in axs: a_.set_xlim(25, 400)
axs[0].set_ylim(1e-10, 3e-5)
fig.savefig(HERE / "plots/target_ratio.png", dpi=170); fig.savefig(HERE / "plots/target_ratio.pdf")
