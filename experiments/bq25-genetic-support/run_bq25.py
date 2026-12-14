"""BQ25 Part C (PREREG-BQ25). Written before linking scores to outcomes."""
import json, math
import numpy as np, pandas as pd
from scipy import stats
S = json.load(open("experiments/bq25-genetic-support/gen_scores.json"))["target_scores"]
def pooled(df):
    out = {}
    for t, g in df.groupby("target"):
        if t not in S: continue
        y, w = [], []
        for r in g.itertuples():
            a, b, c, d = r.r_drug, r.n_drug - r.r_drug, r.r_ctrl, r.n_ctrl - r.r_ctrl
            if min(a, b, c, d) == 0: a, b, c, d = a + .5, b + .5, c + .5, d + .5
            y.append(math.log(a * d / (b * c))); w.append(1 / (1 / a + 1 / b + 1 / c + 1 / d))
        out[t] = sum(x * v for x, v in zip(y, w)) / sum(w)
    return out
def test(eff, label):
    ts = sorted(eff); x = np.array([S[t] for t in ts]); y = np.array([eff[t] for t in ts]); k = len(ts)
    rho, _ = stats.spearmanr(x, y); p1 = stats.spearmanr(x, y, alternative="greater").pvalue
    z = math.atanh(max(min(rho, .9999), -.9999)); se = 1 / math.sqrt(k - 3); lo, hi = math.tanh(z - 1.96 * se), math.tanh(z + 1.96 * se)
    v = "SUPPORTED" if rho >= 0.3 and p1 < 0.05 else ("NOT-SUPPORTED" if hi < 0.4 else "INCONCLUSIVE")
    pos = y[x > 0]; zer = y[x == 0]
    lf, ln = [], []
    for i in range(k):
        m = np.ones(k, bool); m[i] = False; b1, b0 = np.polyfit(x[m], y[m], 1); lf.append(abs(b0 + b1 * x[i] - y[i])); ln.append(abs(y[m].mean() - y[i]))
    return {"label": label, "k": k, "spearman": rho, "p_one_sided": p1, "ci95": [lo, hi], "verdict": v,
            "mean_logOR_score_pos": float(pos.mean()) if len(pos) else None, "k_pos": int(len(pos)),
            "mean_logOR_score_zero": float(zer.mean()) if len(zer) else None, "k_zero": int(len(zer)),
            "loo_mae_fit": float(np.mean(lf)), "loo_mae_null": float(np.mean(ln)),
            "per_target": {t: {"score": S[t], "logOR": eff[t]} for t in ts}}
sri = pd.read_csv("experiments/lumen-bench/sle/sri4_table.csv")
allt = pd.concat([sri, pd.read_csv("experiments/lumen-bench/sle/bicla_table.csv"), pd.read_csv("experiments/lumen-bench/resp_table.csv")])
out = {"primary_sri4": test(pooled(sri), "SRI-4"), "secondary_all": test(pooled(allt), "SRI-4 + BICLA + LN")}
json.dump(out, open("experiments/bq25-genetic-support/bq25_result.json", "w"), indent=1, default=float)
print(out["primary_sri4"]["verdict"], round(out["primary_sri4"]["spearman"], 3), "k", out["primary_sri4"]["k"], "| all", out["secondary_all"]["verdict"])
