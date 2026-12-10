"""R1: residual head over the R0 prior (LUMEN-RV layer 1). numpy only.

Target: r = post - R0(pre), where R0 for each training unit is itself fitted without that unit's donor (so the head
never learns from an in-sample prior). The residual is projected on its top-k principal directions (low rank).
Features are reduced to their top-kf principal components (fitted on training units only) and a ridge map
components -> residual scores is fitted. (kf, lambda) are chosen together by inner leave-one-donor-out over KF x
LAMBDAS, where lambda = +inf means "predict zero residual", i.e. fall back to R0; it is kept unless another setting
cuts the inner error by MIN_GAIN (1%); among the rest, ties go to the smaller model.
So the head can only move away from the prior where held-out donors say it helps.

Why principal-component regression and not plain standardised ridge: with tens of feature dimensions and ~20
donors, standardising every dimension gives noise directions the same weight as signal, and the inner choice then
falls back to R0 even when a planted signal exists (found on the synthetic positive control, 2026-12-10).
Features are whatever the caller supplies: encoder embeddings of baseline cells (R2), therapy vectors (R3),
cell-type one-hot.
"""
from __future__ import annotations
import numpy as np

LAMBDAS = (0.01, 0.1, 1.0, 10.0, np.inf)
KF = (2, 4, 8, 16)
MIN_GAIN = 0.01   # declared: the head must beat "zero residual" by 1% of inner-LODO error to be used at all


def _fit(F, Rr, lam, kf, k):
    if np.isinf(lam):
        return dict(inf=True)
    mu_f = F.mean(0)
    Fc = F - mu_f
    _, sf, Vf = np.linalg.svd(Fc, full_matrices=False)
    kf = max(1, min(kf, int((sf > 1e-8 * max(sf[0], 1e-12)).sum())))
    Vf = Vf[:kf]
    Z = Fc @ Vf.T
    sz = Z.std(0) + 1e-8
    Z = Z / sz
    mu_r = Rr.mean(0)
    _, _, Vt = np.linalg.svd(Rr - mu_r, full_matrices=False)
    V = Vt[:k]
    Y = (Rr - mu_r) @ V.T
    W = np.linalg.solve(Z.T @ Z + lam * len(Z) * np.eye(kf), Z.T @ Y)
    return dict(inf=False, mu_f=mu_f, Vf=Vf, sz=sz, W=W, V=V)


def _apply(m, F):
    if m["inf"]:
        return np.zeros((len(F), 1))
    # the residual mean is NOT added back: the prior carries the average; the head adds only what features explain
    return ((((F - m["mu_f"]) @ m["Vf"].T) / m["sz"]) @ m["W"]) @ m["V"]


def choose(F, Rr, donor, k=8):
    donors = np.unique(donor)
    if len(donors) < 4:
        return np.inf, KF[0]
    grid = [(lam, kf) for kf in KF for lam in LAMBDAS if not (np.isinf(lam) and kf != KF[0])]
    err = {g: 0.0 for g in grid}
    for h in donors:
        tr, te = donor != h, donor == h
        kk = max(1, min(k, int(tr.sum()) - 1))
        for g in grid:
            m = _fit(F[tr], Rr[tr], g[0], g[1], kk)
            err[g] += float(((Rr[te] - _apply(m, F[te])) ** 2).mean())
    # a departure from the prior must cut inner-LODO error by >= MIN_GAIN, else fall back to R0
    best = min(grid, key=lambda g: (round(err[g], 12), g[1], -g[0]))
    if err[best] > (1 - MIN_GAIN) * err[(np.inf, KF[0])]:
        return np.inf, KF[0]
    return best


class ResidualHead:
    def __init__(self, k=8):
        self.k = k

    def fit(self, F, Rr, donor):
        self.lam, self.kf = choose(F, Rr, donor, self.k)
        self.m = _fit(F, Rr, self.lam, self.kf, max(1, min(self.k, len(F) - 1)))
        return self

    def predict(self, F):
        return _apply(self.m, F)
