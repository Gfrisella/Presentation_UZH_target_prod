"""Histograms for the Nov-4 production deck (read-only on existing files).

    python3 make_hists.py nov4  -> data/nov4.npz   (train_000..002: 3 spills, averaged)
    python3 make_hists.py ref   -> data/ref2018.npz (506 M 2018 FairShip sample, weights x 0.8 -> per 4e13)
    python3 make_hists.py had   -> data/had.npz    (charm / beauty hadrons of the Pythia 6 cascade)
All weights per spill of 4e13 p.o.t.
"""
import glob
import sys
from pathlib import Path

import h5py
import numpy as np

OUT = Path(__file__).resolve().parent / "data"
OUT.mkdir(exist_ok=True)
POOL = "/disk/lhcb_data/sqasim/nov4_pool"
REF = "/disk/lhcb_data/sqasim/reference-2018-fairship-506M/reference_2018.h5"
RAW = "/disk/lhcb_data/sqasim/nov4_raw/tail"

PE = np.geomspace(10, 400, 40)
TE = np.linspace(0, 4, 41)
XE = np.linspace(-0.3, 0.3, 61)
LWE = np.linspace(-6, 8, 57)
QQ = [443, 100443, 553, 100553, 200553]
CHARM = [411, 421, 431, 4122, 4132, 4232, 4332]
GROUPS = {"pi": [211], "K": [321, 130, 310], "eta/omega/rho/phi/eta'": [221, 223, 113, 333, 331], "gamma": [22],
          "quarkonia": QQ, "charm": CHARM + [15], "beauty": [511, 521, 531, 5122], "other": []}
NG = len(GROUPS)


def group_of(par):
    a = np.abs(par)
    g = np.full(len(a), NG - 1)
    for i, (k, v) in enumerate(GROUPS.items()):
        if v:
            g[np.isin(a, v)] = i
    return g


class Acc(dict):
    def add(self, k, v):
        self[k] = self.get(k, 0) + v


def fill(acc, pre, p, pt, w, q, grp, pp=None, x=None, y=None, gen=None):
    """pre: component prefix. p, pt: momentum used for spectra; pp: production momentum (for the p>25 table)."""
    for k, wk in (("s1", w), ("s2", w * w), ("n", np.ones_like(w))):
        acc.add(f"{pre}|p_{k}", np.histogram(p, PE, weights=wk)[0])
        acc.add(f"{pre}|pt_{k}", np.histogram(pt, TE, weights=wk)[0])
        acc.add(f"{pre}|p25pt_{k}", np.histogram(pt[p >= 25], TE, weights=wk[p >= 25])[0])
        acc.add(f"{pre}|2d_{k}", np.histogram2d(p, pt, [PE, TE], weights=wk)[0])
        acc.add(f"{pre}|grp25_{k}", np.bincount(grp[p >= 25], weights=wk[p >= 25], minlength=NG))
        acc.add(f"{pre}|grp_{k}", np.bincount(grp, weights=wk, minlength=NG))
    for ch, m in (("mum", q > 0), ("mup", q < 0)):
        acc.add(f"{pre}|p_{ch}", np.histogram(p[m], PE, weights=w[m])[0])
    acc.add(f"{pre}|tot", np.array([w.sum(), (w * w).sum(), len(w)]))
    acc.add(f"{pre}|logw", np.histogram(np.log10(np.maximum(w, 1e-30)), LWE)[0])
    if pp is not None:
        for k, wk in (("s1", w), ("s2", w * w), ("n", np.ones_like(w))):
            acc.add(f"{pre}|pprod_{k}", np.histogram(pp, PE, weights=wk)[0])
    if x is not None:
        acc.add(f"{pre}|xy", np.histogram2d(x, y, [XE, XE], weights=w)[0])
    if gen is not None:
        acc.add(f"{pre}|gen", np.bincount(gen.astype(np.int64), weights=w, minlength=10)[:10])


def nov4():
    acc = Acc()
    chunks = [f"{POOL}/train_00{i}.h5" for i in range(3)]
    for fn in chunks:
        with h5py.File(fn, "r") as f:
            n = len(f["weight"])
            for i0 in range(0, n, 10_000_000):
                sl = slice(i0, min(n, i0 + 10_000_000))
                px, py, pz = (f[k][sl].astype(np.float64) for k in ("px", "py", "pz"))
                w = f["weight"][sl]
                comp, gen, par, q = f["component"][sl], f["gen"][sl], f["parent"][sl], f["pdg"][sl]
                pp = f["p_prod"][sl].astype(np.float64)
                x, y = f["x"][sl], f["y"][sl]
                pt = np.hypot(px, py)
                p = np.sqrt(pt ** 2 + pz ** 2)
                grp = group_of(par)
                for c, name in enumerate(("minbias", "onia", "charm", "beauty")):
                    m = comp == c
                    fill(acc, name, p[m], pt[m], w[m], q[m], grp[m], pp=pp[m], x=x[m], y=y[m], gen=gen[m])
                    # production momentum version, for the comparison with 2018 (momentum at production)
                    fill(acc, name + "_prod", pp[m], pt[m], w[m], q[m], grp[m])
                print(fn, sl.stop, n, flush=True)
    res = {k: np.asarray(v) / len(chunks) for k, v in acc.items()}
    for k in list(res):        # w^2 sums: averaging 3 spills -> divide by 3^2 (variance of the mean)
        if "_s2" in k:
            res[k] = res[k] / len(chunks)
        if k.endswith("_n") or "|tot" in k:
            pass
    np.savez_compressed(OUT / "nov4.npz", PE=PE, TE=TE, XE=XE, LWE=LWE, nchunks=len(chunks), **res)


def ref():
    acc = Acc()
    CLS = {"minbias": (768.75, 7.6875), "charm": (326.16, 3.2616), "beauty": (9.37, 0.0937)}
    with h5py.File(REF, "r") as f:
        n = len(f["weight"])
        for i0 in range(0, n, 20_000_000):
            sl = slice(i0, min(n, i0 + 20_000_000))
            px, py, pz = (f[k][sl].astype(np.float64) for k in ("px", "py", "pz"))
            w = f["weight"][sl].astype(np.float64) * 0.8          # per 5e13 -> per 4e13
            wf, mo, q = f["w_fairship"][sl], f["mother"][sl], f["pdg"][sl]
            pt = np.hypot(px, py)
            p = np.sqrt(pt ** 2 + pz ** 2)
            grp = group_of(mo)
            for comp, vals in CLS.items():
                m = np.zeros(len(w), bool)
                for v in vals:
                    m |= np.abs(wf - v) < 0.01 * v
                if comp == "minbias":
                    parts = (("minbias", m & ~np.isin(np.abs(mo), QQ)), ("onia", m & np.isin(np.abs(mo), QQ)))
                else:
                    parts = ((comp, m),)
                for c2, mm in parts:
                    fill(acc, c2, p[mm], pt[mm], w[mm], q[mm], grp[mm])
            print(sl.stop, n, flush=True)
    np.savez_compressed(OUT / "ref2018.npz", PE=PE, TE=TE, **{k: np.asarray(v) for k, v in acc.items()})


def had():
    res = {}
    for tag in ("charmc", "beautyc"):
        files = sorted(glob.glob(f"{RAW}/{tag}_had_*.npz"))
        ev, sp, src, pdgw, pw = 0.0, Acc(), Acc(), Acc(), Acc()
        for fn in files:
            d = np.load(fn)
            ev += float(d["events"])
            pdg, w, s = np.abs(d["pdg"]), d["w"], d["src"]
            p = np.sqrt(d["px"] ** 2 + d["py"] ** 2 + d["pz"] ** 2)
            for a in np.unique(pdg):
                pdgw.add(int(a), w[pdg == a].sum())
            src.add("first", w[s == 0].sum()); src.add("cascade", w[s > 0].sum())
            pw.add("first", np.histogram(p[s == 0], PE, weights=w[s == 0])[0])
            pw.add("cascade", np.histogram(p[s > 0], PE, weights=w[s > 0])[0])
        res[f"{tag}_events"] = ev
        res[f"{tag}_pdg"] = np.array(sorted(pdgw))
        res[f"{tag}_pdgw"] = np.array([pdgw[k] / ev for k in sorted(pdgw)])
        res[f"{tag}_src"] = np.array([src["first"] / ev, src["cascade"] / ev])
        res[f"{tag}_p_first"] = pw["first"] / ev
        res[f"{tag}_p_casc"] = pw["cascade"] / ev
        print(tag, len(files), ev, flush=True)
    np.savez_compressed(OUT / "had.npz", PE=PE, **res)


if __name__ == "__main__":
    {"nov4": nov4, "ref": ref, "had": had}[sys.argv[1]]()
