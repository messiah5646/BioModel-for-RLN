"""Cell -> token sequence for the R2 encoder. numpy only.

Two views of the same cell (CellOS, STUDY s1.5):
  expression view  the cell's top-L expressed genes, values binned per cell into quantile bins (scGPT / Cell-JEPA)
  surprisal view   the top-L genes by z-score against the training corpus' per-gene mean and sd, i.e. what is unusual
                   for this cell rather than what is merely abundant
Token 0 is PAD, token 1 is CLS; gene g has token g + 2. Value bin 0 is PAD/zero, bin 1 is MASK, 2..n_bins+1 real.
"""
from __future__ import annotations
import numpy as np

PAD, CLS = 0, 1
VPAD, VMASK = 0, 1


class GeneStats:
    """Running per-gene mean / sd over the pretraining corpus (Welford), for the surprisal view."""
    def __init__(self, n_genes):
        self.n = 0; self.mean = np.zeros(n_genes); self.m2 = np.zeros(n_genes)

    def update(self, X):
        """Batched merge (Chan et al.): exact, and fast enough for millions of cells."""
        X = np.asarray(X, float)
        nb = len(X)
        if nb == 0:
            return self
        mb = X.mean(0); m2b = ((X - mb) ** 2).sum(0)
        n = self.n + nb; d = mb - self.mean
        self.mean = self.mean + d * nb / n
        self.m2 = self.m2 + m2b + d ** 2 * self.n * nb / n
        self.n = n
        return self

    @property
    def sd(self):
        return np.sqrt(self.m2 / max(self.n - 1, 1)) + 1e-3

    def to_dict(self):
        return dict(n=self.n, mean=self.mean.tolist(), m2=self.m2.tolist())

    @classmethod
    def from_dict(cls, d):
        g = cls(len(d["mean"])); g.n = d["n"]; g.mean = np.array(d["mean"]); g.m2 = np.array(d["m2"]); return g


class CellTokenizer:
    def __init__(self, n_genes, max_len=256, n_bins=51, stats: GeneStats | None = None):
        self.n_genes, self.max_len, self.n_bins, self.stats = n_genes, max_len, n_bins, stats

    @property
    def vocab_size(self):
        return self.n_genes + 2

    @property
    def n_value_tokens(self):
        return self.n_bins + 2

    def _bins(self, v):
        if len(v) == 0:
            return v.astype(int)
        q = np.quantile(v, np.linspace(0, 1, self.n_bins + 1)[1:-1])
        return np.digitize(v, q) + 2

    def encode(self, X, view="expression"):
        """X: (cells x n_genes) log-normalised. Returns dict genes (B, L+1), vbin (B, L+1), value (B, L+1) float,
        mask (B, L+1) bool (True = real token). Position 0 is CLS."""
        X = np.asarray(X, float)
        B, L = len(X), self.max_len
        genes = np.zeros((B, L + 1), np.int64); vbin = np.zeros((B, L + 1), np.int64)
        value = np.zeros((B, L + 1), np.float32); mask = np.zeros((B, L + 1), bool)
        genes[:, 0] = CLS; mask[:, 0] = True
        for i, x in enumerate(X):
            nz = np.flatnonzero(x > 0)
            if view == "surprisal":
                if self.stats is None:
                    raise ValueError("surprisal view needs GeneStats")
                key = ((x - self.stats.mean) / self.stats.sd)[nz]
            else:
                key = x[nz]
            sel = nz[np.argsort(-key, kind="stable")[:L]]
            k = len(sel)
            genes[i, 1:k + 1] = sel + 2
            value[i, 1:k + 1] = x[sel]
            vbin[i, 1:k + 1] = self._bins(x[sel])
            mask[i, 1:k + 1] = True
        return dict(genes=genes, vbin=vbin, value=value, mask=mask)
