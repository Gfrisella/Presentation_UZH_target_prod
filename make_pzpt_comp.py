"""pz vs pT at the target exit per component (min. bias, onia, charm, beauty), no cut; train_000..002 averaged -> per spill."""
import h5py, numpy as np
from pathlib import Path
POOL = "/disk/lhcb_data/sqasim/nov4_pool"
ZE = np.geomspace(1e-3, 400, 91); TE = np.linspace(0, 46, 93)
H = np.zeros((4, 90, 92))
for i in range(3):
    with h5py.File(f"{POOL}/train_00{i}.h5", "r") as f:
        n = len(f["weight"])
        for i0 in range(0, n, 20_000_000):
            sl = slice(i0, min(n, i0 + 20_000_000))
            px, py, pz, w = (f[k][sl].astype(np.float64) for k in ("px", "py", "pz", "weight"))
            c = f["component"][sl]
            pt = np.hypot(px, py)
            for k in range(4):
                m = c == k
                H[k] += np.histogram2d(pz[m], pt[m], [ZE, TE], weights=w[m])[0]
            print(i, sl.stop, n, flush=True)
np.savez(Path(__file__).resolve().parent / "data/pzpt_comp.npz", ZE=ZE, TE=TE, H=H / 3)
