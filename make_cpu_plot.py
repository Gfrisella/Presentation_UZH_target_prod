"""CPU time per production type: per-slice times measured in the farm validation run (3 Nov 2026,
/disk/lhcb_data/sqasim/tpc_validation/log, same settings as the Nov-4 production, one core per slice),
scaled to the production sizes (slices x protons)."""
import glob, re, sys
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
from plotstyle import C1, C2, C3, save
LOG = "/disk/lhcb_data/sqasim/tpc_validation/log"

def gen(pat):
    r = []
    for f in glob.glob(f"{LOG}/{pat}"):
        m = re.search(r"slice \d+: (\d+) events.*?total (\d+) s", open(f, errors="ignore").read())
        if m: r.append(float(m.group(2)) / float(m.group(1)))
    return np.array(r)

def hf(pat):
    r = []
    for f in glob.glob(f"{LOG}/{pat}"):
        t = open(f, errors="ignore").read()
        a = re.search(r"slice \d+: (\d+) protons.*?total (\d+) s", t); b = re.search(r"hadrons -> .*?; (\d+) s", t)
        if a and b: r.append((float(a.group(2)) + float(b.group(1))) / float(a.group(1)))
    return np.array(r)

T = {"min. bias": (gen("mbF_*.log"), 6000, 5e5), "quarkonia": (gen("onF_*.log"), 2500, 2e7),
     "charm": (hf("charm_*.log"), 3000, 1e4), "beauty": (hf("beauty_*.log"), 400, 2.5e4)}
COL = {"min. bias": C1, "quarkonia": "#1baf7a", "charm": C2, "beauty": "#7b4fb0"}
names = list(T)
per_p = np.array([T[k][0].mean() for k in names]); per_p_e = np.array([T[k][0].std() for k in names])
coreh = np.array([T[k][0].mean() * T[k][1] * T[k][2] / 3600 for k in names])
per_slice = np.array([T[k][0].mean() * T[k][2] / 60 for k in names])
fig, axs = plt.subplots(1, 2, figsize=(15, 5.5))
b = axs[0].bar(names, coreh, color=[COL[k] for k in names])
for bi, c, k in zip(b, coreh, names):
    axs[0].text(bi.get_x() + bi.get_width() / 2, c * 1.04, f"{c:,.0f} core-h\n{T[k][1]} slices × {T[k][2]:.1e} p", ha="center", va="bottom", fontsize=11, color="0.3")
axs[0].set_ylabel("CPU core-hours"); axs[0].set_ylim(0, coreh.max() * 1.3)
axs[0].set_title(f"CPU time per production (total {coreh.sum():,.0f} core-hours)"); axs[0].grid(alpha=0.3, axis="y")
b = axs[1].bar(names, per_p * 1e3, yerr=per_p_e * 1e3, color=[COL[k] for k in names], capsize=4)
for bi, v, s in zip(b, per_p * 1e3, per_slice):
    axs[1].text(bi.get_x() + bi.get_width() / 2, v * 1.25, f"{v:.3g} ms\n({s:.0f} min / slice)", ha="center", va="bottom", fontsize=11, color="0.3")
axs[1].set_yscale("log"); axs[1].set_ylim(0.05, 500); axs[1].set_ylabel("CPU time per proton [ms]")
axs[1].set_title("CPU time per simulated proton (one core)"); axs[1].grid(alpha=0.3, axis="y")
save(fig, HERE / "plots" / "cpu.png")
for k, a, c, s in zip(names, per_p, coreh, per_slice): print(k, len(T[k][0]), f"{a*1e3:.3g} ms/p", f"{c:.0f} core-h", f"{s:.0f} min/slice")
print("total", coreh.sum())
