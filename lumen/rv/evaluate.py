"""R5: scoring harness for any LUMEN-RV candidate (numpy + scipy). Same baselines and decision logic as VC-1 / VC-T.

Units are paired pseudobulk vectors (pre, post) per (donor, cell type). Everything is leave-one-donor-out (LODO):
the held-out donor's units never touch any fit, including the inner choice of a (R0/B3) and lambda (R1).

Baselines (trivial rules; a candidate FAILs if it loses to ANY of them by the margin, rule 2b):
  B0 carry-forward          pre
  B1 mean shift             pre + mean(post - pre)
  B2 population mean        mean(post)
  B3 shrink                 a*B1 + (1-a)*B2, a by inner LODO (VC-1/VC-T's strongest trivial rule)
  B4 linear-PCA shift       ridge from the baseline's top PCs to the shift (Lee & Ryu 2026 immune benchmark)
Candidates:
  R0   prior with similarity weighting and gene shrinkage (prior.py)
  RV   R0 + R1 residual head on caller-supplied features (residual.py)
Metrics per unit: MSE; Pearson of predicted vs observed shift ("Pearson-delta"); DE sign agreement on the top-k
observed shifts; normalised recovery (0 = B1 mean shift, 1 = replicate ceiling, cell-eval2 vcc-style).
Aggregation: mean over a donor's units, then over donors. Gate: lumen.gate.verdict on mean MSE, reference = the
strongest trivial baseline, plus a one-sided donor sign test and a donor-bootstrap CI of candidate / reference.
"""
from __future__ import annotations
import numpy as np
from scipy import stats

from lumen import gate
from . import prior, residual

TRIVIAL = ("B0", "B1", "B2", "B3", "B4")


def _b4(pre_tr, post_tr, x, k=5, alpha=1.0):
    n = len(pre_tr)
    k = max(1, min(k, n - 1))
    mu = pre_tr.mean(0)
    U, S, Vt = np.linalg.svd(pre_tr - mu, full_matrices=False)
    V = Vt[:k]
    Z = (pre_tr - mu) @ V.T
    sd = Z.std(0) + 1e-8
    Z = Z / sd
    D = post_tr - pre_tr
    W = np.linalg.solve(Z.T @ Z + alpha * n * np.eye(k), Z.T @ (D - D.mean(0)))
    return x + D.mean(0) + (((x - mu) @ V.T) / sd) @ W


def lodo_predictions(U, features=None, r0_opts=None, rv=True, k_resid=8):
    """U: dict(pre, post, donor, ctype). features: (n_units x F) or None. Returns dict name -> (n_units x G)."""
    pre, post, donor, ctype = U["pre"], U["post"], U["donor"], U["ctype"]
    r0_opts = dict(similarity=True, gene_shrink=True, cap=0.25) if r0_opts is None else r0_opts
    n, G = pre.shape
    names = list(TRIVIAL) + ["R0"] + (["RV"] if rv and features is not None else [])
    P = {k: np.zeros((n, G)) for k in names}
    for h in np.unique(donor):
        tr_d = donor != h
        r0_tr = {}                                   # in-fold R0 for training units (for R1 targets)
        for c in np.unique(ctype[donor == h]):
            trc = tr_d & (ctype == c)
            if trc.sum() < 2:
                continue
            ptr, qtr, dtr = pre[trc], post[trc], donor[trc]
            a3 = prior.fit_a(ptr, qtr, dtr)
            a0 = prior.fit_a(ptr, qtr, dtr, **r0_opts)
            for i in np.where((donor == h) & (ctype == c))[0]:
                x = pre[i]
                P["B0"][i] = x
                P["B1"][i] = x + (qtr - ptr).mean(0)
                P["B2"][i] = qtr.mean(0)
                P["B3"][i] = prior.predict(ptr, qtr, dtr, x, a=a3)
                P["B4"][i] = _b4(ptr, qtr, x)
                P["R0"][i] = prior.predict(ptr, qtr, dtr, x, a=a0, **r0_opts)
            if "RV" in P:
                for j in np.where(trc)[0]:            # R0 for each training unit without its own donor
                    inner = trc & (donor != donor[j])
                    if inner.sum() >= 2:
                        r0_tr[j] = prior.predict(pre[inner], post[inner], donor[inner], pre[j], a=a0, **r0_opts)
        if "RV" in P:
            idx = np.array(sorted(r0_tr))
            te = np.where(donor == h)[0]
            if len(idx) >= 4:
                head = residual.ResidualHead(k_resid).fit(features[idx], post[idx] - np.vstack([r0_tr[j] for j in idx]),
                                                          donor[idx])
                P["RV"][te] = P["R0"][te] + head.predict(features[te])
            else:
                P["RV"][te] = P["R0"][te]
    scored = np.array([np.any(P["B2"][i] != 0) for i in range(n)])
    return P, scored


def unit_metrics(pred, pre, post, topk=50):
    mse = ((pred - post) ** 2).mean(1)
    dp, do = pred - pre, post - pre
    def corr(a, b):
        a = a - a.mean(); b = b - b.mean()
        d = np.sqrt((a * a).sum() * (b * b).sum())
        return float((a * b).sum() / d) if d > 0 else 0.0
    pdelta = np.array([corr(dp[i], do[i]) for i in range(len(pre))])
    de = np.array([np.mean(np.sign(dp[i][np.argsort(-np.abs(do[i]))[:topk]]) ==
                           np.sign(do[i][np.argsort(-np.abs(do[i]))[:topk]])) for i in range(len(pre))])
    return dict(mse=mse, pearson_delta=pdelta, de_sign=de)


def by_donor(values, donor):
    ds = np.unique(donor)
    return ds, np.array([values[donor == d].mean() for d in ds])


def normalised_recovery(score, base, ceiling):
    """(score - base) / (ceiling - base): 0 = the B1 mean shift, 1 = replicate ceiling. Works for MSE (ceiling = noise
    floor, lower is better) and correlations (ceiling = replicate corr) alike."""
    den = ceiling - base
    return float((score - base) / den) if den != 0 else float("nan")


def score(U, P, scored, candidate="RV", ceiling_mse=0.0, ceiling_corr=1.0, margin=0.10, min_donors=6,
          n_sources=1, min_sources=1, n_boot=2000, seed=0):
    pre, post, donor = U["pre"][scored], U["post"][scored], U["donor"][scored]
    M = {k: unit_metrics(v[scored], pre, post) for k, v in P.items()}
    donors, _ = by_donor(M["B0"]["mse"], donor)
    agg = {k: {m: float(by_donor(M[k][m], donor)[1].mean()) for m in M[k]} for k in M}
    trivial = {k: agg[k]["mse"] for k in TRIVIAL}
    ref = min(trivial, key=trivial.get)
    out = dict(n_donors=int(len(donors)), n_units=int(scored.sum()), metrics=agg, strongest_trivial=ref)
    if candidate not in M:
        return out
    g = gate.verdict(agg[candidate]["mse"], trivial, ref, n_units=len(donors), n_trials=n_sources,
                     min_units=min_donors, min_trials=min_sources, margin=margin)
    cd = by_donor(M[candidate]["mse"], donor)[1]; rd = by_donor(M[ref]["mse"], donor)[1]
    wins = int((cd < rd).sum())
    p = float(stats.binomtest(wins, len(donors), 0.5, alternative="greater").pvalue)
    rng = np.random.default_rng(seed)
    bs = [cd[s].mean() / rd[s].mean() for s in (rng.integers(0, len(cd), len(cd)) for _ in range(n_boot))]
    out.update(candidate=candidate, verdict=g.verdict, reasons=g.reasons,
               ratio_to_ref=float(agg[candidate]["mse"] / agg[ref]["mse"]),
               ratio_ci95=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))],
               donor_wins=wins, sign_test_p=p,
               nr_mse=normalised_recovery(agg[candidate]["mse"], agg["B1"]["mse"], ceiling_mse),
               nr_pearson_delta=normalised_recovery(agg[candidate]["pearson_delta"], agg["B1"]["pearson_delta"],
                                                    ceiling_corr))
    return out


def delta_retention(E_pre, E_post, donor):
    """Encoder check from Cell-JEPA's weakness (STUDY s1.6): does the embedding keep the therapy change?
    Ratio of mean within-donor pre->post distance to mean between-donor distance among pre embeddings.
    Near 0 = the encoder washes out the change; compare against the same statistic on PCA of the raw input."""
    within = np.linalg.norm(E_post - E_pre, axis=1).mean()
    ds = np.unique(donor)
    cen = np.vstack([E_pre[donor == d].mean(0) for d in ds])
    between = np.mean([np.linalg.norm(cen[i] - cen[j]) for i in range(len(ds)) for j in range(i + 1, len(ds))])
    return float(within / between) if between > 0 else float("nan")
