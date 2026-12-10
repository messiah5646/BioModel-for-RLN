"""Synthetic single-cell data with known structure, for code checks and positive / negative controls.

Nothing here is biology. Cells are Poisson counts around a log-mean built from
  cell-type profile + donor offset + donor programme score x programme loading (+ therapy effect after treatment).
kind='pos' plants a baseline-dependent response (post shift scales with the donor's pre-treatment programme score),
which a population average cannot copy; kind='neg' makes the response identical for every donor, so nothing should
beat the pooled shift (B1) / shrink (B3).
"""
from __future__ import annotations
from dataclasses import dataclass
import numpy as np


@dataclass
class SynthCells:
    counts: np.ndarray        # cells x genes, int32
    genes: np.ndarray         # gene names
    donor: np.ndarray         # per cell
    ctype: np.ndarray         # per cell
    tp: np.ndarray            # 'pre' | 'post'
    therapy: np.ndarray       # per cell ('' for pre)
    programme: np.ndarray     # per donor latent score (truth, for checks only)


def make_cells(n_donors=24, n_genes=400, n_types=5, cells_per_unit=60, kind="pos", seed=0,
               response=1.0, therapy="cd19_cart", lib_mean=2000, world=0):
    """`world` fixes the biology (type profiles, programme loading, therapy effects); `seed` draws donors and cells.
    Pretraining and evaluation share a world and differ in donors, as atlas and lupus cohorts share biology."""
    w = np.random.default_rng(10_000 + world)
    r = np.random.default_rng(seed)
    genes = np.array([f"G{i:04d}" for i in range(n_genes)])
    base = w.normal(-7.0, 1.2, (n_types, n_genes))                # log fraction per type
    load = w.normal(0, 0.6, n_genes) * (w.random(n_genes) < 0.15)   # programme loading (sparse)
    tdelta = w.normal(0, 0.25, (n_types, n_genes)) * (w.random((n_types, n_genes)) < 0.2)
    resp = w.normal(0, 0.8, n_genes) * (w.random(n_genes) < 0.1)    # baseline-dependent response direction
    prog = r.normal(0, 1, n_donors)
    rows = {k: [] for k in ("counts", "donor", "ctype", "tp", "therapy")}
    for d in range(n_donors):
        off = r.normal(0, 0.15, n_genes)
        for t in range(n_types):
            for tp in ("pre", "post"):
                mu = base[t] + off + prog[d] * load
                if tp == "post":
                    scale = prog[d] if kind == "pos" else 1.0
                    mu = mu + tdelta[t] + response * scale * resp
                p = np.exp(mu); p /= p.sum()
                lib = r.poisson(lib_mean, cells_per_unit) + 50
                rows["counts"].append(r.poisson(np.outer(lib, p)).astype(np.int32))
                rows["donor"] += [f"D{d:03d}"] * cells_per_unit
                rows["ctype"] += [f"T{t}"] * cells_per_unit
                rows["tp"] += [tp] * cells_per_unit
                rows["therapy"] += [therapy if tp == "post" else ""] * cells_per_unit
    return SynthCells(np.vstack(rows["counts"]), genes, np.array(rows["donor"]), np.array(rows["ctype"]),
                      np.array(rows["tp"]), np.array(rows["therapy"]), prog)


def lognorm(counts, target=1e4):
    """log1p counts-per-10k (the convention of VC-1 / VC-T)."""
    c = np.asarray(counts, float)
    return np.log1p(c / np.maximum(c.sum(1, keepdims=True), 1) * target)


def pseudobulk(X, donor, ctype, tp, min_cells=10):
    """Mean of log-normalised cells per (donor, ctype, tp). Returns (keys, matrix) with keys (donor, ctype, tp)."""
    keys, rows = [], []
    df = np.rec.fromarrays([donor, ctype, tp], names="d,c,t")
    for key in sorted(set(zip(donor, ctype, tp))):
        m = (df.d == key[0]) & (df.c == key[1]) & (df.t == key[2])
        if m.sum() >= min_cells:
            keys.append(key); rows.append(X[m].mean(0))
    return keys, np.vstack(rows)


def units(X, donor, ctype, tp, min_cells=10):
    """Paired pre/post pseudobulk units: returns dict(pre, post, donor, ctype) aligned by row."""
    keys, M = pseudobulk(X, donor, ctype, tp, min_cells)
    idx = {k: i for i, k in enumerate(keys)}
    pre, post, dd, cc = [], [], [], []
    for (d, c, t), i in idx.items():
        if t == "pre" and (d, c, "post") in idx:
            pre.append(M[i]); post.append(M[idx[(d, c, "post")]]); dd.append(d); cc.append(c)
    return dict(pre=np.vstack(pre), post=np.vstack(post), donor=np.array(dd), ctype=np.array(cc))
