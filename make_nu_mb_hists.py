"""Neutrino flux WITHOUT the charm/beauty cascade: GSimple 2026 min. bias part (wgt == 1) vs Zurich Nov-9 min. bias
(nuMB files, hf == 0, i.e. heavy-flavour descendants removed). E > 1 GeV, theta < 0.3 rad, all directions, per spill of 4e13.
    NU_GSIMPLE=<nu_gsimple2026.h5> NU_PROD=<Nov-9 neutrino production>/tail python3 make_nu_mb_hists.py  -> data/nu_mb.npz"""
import glob, os
from pathlib import Path
import h5py
import numpy as np
EB = np.geomspace(1, 400, 31); FLAV = [14, -14, 12, -12, 16, -16]; SPILL = 4e13
HERE = Path(__file__).resolve().parent


def acc(h, pdg, E, th, w):
    m0 = (E > 1) & (th < 0.3)
    for j, f in enumerate(FLAV):
        m = m0 & (pdg == f)
        h[j, :, 0] += np.histogram(E[m], EB, weights=w[m])[0]
        h[j, :, 1] += np.histogram(E[m], EB, weights=w[m] ** 2)[0]


G = np.zeros((len(FLAV), len(EB) - 1, 2))
with h5py.File(os.environ["NU_GSIMPLE"]) as f:
    n = f["E"].shape[0]
    for i in range(0, n, 4_000_000):
        s = slice(i, i + 4_000_000)
        mb = np.abs(f["wgt"][s] - 1) < 1e-4                      # GSimple: Mbias rows have wgt 1, cascade 1.575-1.684
        px, py, pz = (f[k][s][mb].astype(np.float64) for k in ("px", "py", "pz"))
        acc(G, f["pdg"][s][mb], f["E"][s][mb].astype(np.float64), np.arctan2(np.hypot(px, py), pz), f["weight"][s][mb].astype(np.float64))
S = np.zeros_like(G); prot = 0.0
files = sorted(glob.glob(os.path.join(os.environ["NU_PROD"], "nuMB_nu_*.npz")))
for fn in files:
    z = np.load(fn); prot += float(z["events"]) * float(z["rep"])
    m = (z["hf"] == 0) & (z["pz"] > 0)
    px, py, pz = z["px"][m], z["py"][m], z["pz"][m]
    acc(S, z["pdg"][m], np.sqrt(px ** 2 + py ** 2 + pz ** 2), np.arctan2(np.hypot(px, py), pz), z["w_decay"][m])
S[..., 0] *= SPILL / prot; S[..., 1] *= (SPILL / prot) ** 2
np.savez(HERE / "data" / "nu_mb.npz", E_edges=EB, flav=FLAV, gsimple_mb=G, zurich_mb=S)
print(f"{len(files)} Zurich files, {prot:.3g} protons")
for j, f in enumerate(FLAV):
    print(f, f"GSimple {G[j, :, 0].sum():.3g}  Zurich {S[j, :, 0].sum():.3g}  ratio {G[j, :, 0].sum() / max(S[j, :, 0].sum(), 1e-300):.3f}")
