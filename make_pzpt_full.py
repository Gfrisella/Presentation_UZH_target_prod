"""Full pz vs pT map at the target exit, no cut (train_000..002, averaged -> per spill), and the min / max values."""
import h5py, numpy as np
from pathlib import Path
POOL = "/disk/lhcb_data/sqasim/nov4_pool"
ZE = np.geomspace(1e-3, 400, 91); TE = np.linspace(0, 46, 93)
H = np.zeros((90, 92)); N = np.zeros((90, 92)); stats = dict(pz_min=1e9, pz_max=-1e9, pt_max=0, n=0, w=0., n_pzneg=0, w_pzneg=0., n_out=0, w_out=0.)
for i in range(3):
    with h5py.File(f"{POOL}/train_00{i}.h5", "r") as f:
        n = len(f["weight"])
        for i0 in range(0, n, 20_000_000):
            sl = slice(i0, min(n, i0 + 20_000_000))
            px, py, pz, w = (f[k][sl].astype(np.float64) for k in ("px", "py", "pz", "weight"))
            pt = np.hypot(px, py)
            stats["pz_min"] = min(stats["pz_min"], pz.min()); stats["pz_max"] = max(stats["pz_max"], pz.max()); stats["pt_max"] = max(stats["pt_max"], pt.max())
            stats["n"] += len(w); stats["w"] += w.sum()
            neg = pz <= ZE[0]; stats["n_pzneg"] += neg.sum(); stats["w_pzneg"] += w[neg].sum()
            out = (pt >= TE[-1]) | (pz >= ZE[-1]); stats["n_out"] += out.sum(); stats["w_out"] += w[out].sum()
            H += np.histogram2d(pz, pt, [ZE, TE], weights=w)[0]; N += np.histogram2d(pz, pt, [ZE, TE])[0]
            print(i, sl.stop, flush=True)
np.savez(Path(__file__).resolve().parent / "data/pzpt_full.npz", ZE=ZE, TE=TE, H=H / 3, N=N / 3, **{k: np.float64(v) for k, v in stats.items()})
print(stats)
