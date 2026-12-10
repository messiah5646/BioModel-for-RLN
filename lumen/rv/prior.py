"""R0: the pooled prior for a post-therapy cell state (LUMEN-RV layer 0). numpy only.

Form, per cell type c and held-out unit with baseline x (pre pseudobulk):
    R0(x) = a_c * (x + s_c) + (1 - a_c) * m_c
  s_c  pooled post-minus-pre shift over training donors   (B1 when unweighted, unshrunk)
  m_c  pooled post-therapy mean over training donors       (B2 when unweighted)
  a_c  mixing weight chosen on a grid by inner leave-one-donor-out (B3 when the two options below are off)
Two options borrowed from the 2026 Virtual Cell Challenge winner (Illumina CellularAI; STUDY doc s1.3):
  similarity  training donors weighted by kernel similarity of their baseline to x, with no donor above `cap`
  gene_shrink each gene's shift is multiplied by m^2 / (m^2 + se^2), so weakly supported genes predict no change
With both off R0 equals B3 exactly (tested), so R0 can never be a disguised new model: it is B3 plus two switches.
"""
from __future__ import annotations
import numpy as np

GRID = np.round(np.arange(0, 1.0001, 0.05), 2)


def _weights(pre_train, x, similarity, cap):
    n = len(pre_train)
    if not similarity or n < 3:
        return np.full(n, 1.0 / n)
    d2 = ((pre_train - x) ** 2).sum(1)
    h2 = np.median(d2) + 1e-12
    w = np.exp(-d2 / h2)
    w /= w.sum()
    for _ in range(50):                       # water-fill the cap
        over = w > cap
        if not over.any():
            break
        excess = (w[over] - cap).sum(); w[over] = cap
        under = ~over
        w[under] += excess * w[under] / w[under].sum()
    return w / w.sum()


def _components(pre_tr, post_tr, x, similarity, cap, gene_shrink):
    w = _weights(pre_tr, x, similarity, cap)
    D = post_tr - pre_tr
    s = (w[:, None] * D).sum(0)
    m = (w[:, None] * post_tr).sum(0)
    if gene_shrink and len(D) >= 3:
        neff = 1.0 / (w ** 2).sum()
        var = (w[:, None] * (D - s) ** 2).sum(0) * neff / max(neff - 1, 1)
        se2 = var / neff
        s = s * s ** 2 / (s ** 2 + se2 + 1e-12)
    return s, m


def fit_a(pre, post, donor, similarity=False, cap=0.25, gene_shrink=False):
    """Choose a on GRID by inner leave-one-donor-out MSE over the given (single cell type) training units."""
    donors = np.unique(donor)
    if len(donors) < 3:
        return 0.0
    err = np.zeros(len(GRID))
    for h in donors:
        tr, te = donor != h, donor == h
        for i in np.where(te)[0]:
            s, m = _components(pre[tr], post[tr], pre[i], similarity, cap, gene_shrink)
            for k, g in enumerate(GRID):
                err[k] += np.mean((g * (pre[i] + s) + (1 - g) * m - post[i]) ** 2)
    return float(GRID[int(np.argmin(err))])


def predict(pre_tr, post_tr, donor_tr, x, a=None, similarity=False, cap=0.25, gene_shrink=False):
    """R0 prediction for one baseline vector x from training units of the same cell type."""
    if a is None:
        a = fit_a(pre_tr, post_tr, donor_tr, similarity, cap, gene_shrink)
    s, m = _components(pre_tr, post_tr, x, similarity, cap, gene_shrink)
    return a * (x + s) + (1 - a) * m
