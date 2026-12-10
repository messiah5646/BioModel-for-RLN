"""BQ27 (PREREG-BQ27). Written before the SRI-4/BICLA pairing was computed."""
import json, math
import numpy as np, pandas as pd
from scipy import stats
cols = ["trial", "arm", "week", "r_drug", "n_drug", "r_ctrl", "n_ctrl"]
s = pd.read_csv("experiments/lumen-bench/sle/sri4_table.csv", usecols=cols).reset_index()
b = pd.read_csv("experiments/lumen-bench/sle/bicla_table.csv", usecols=cols)
m = s.merge(b, on=["trial", "arm", "week"], suffixes=("_s", "_b"))
m = m.sort_values(["trial", "n_drug_s", "index"], ascending=[True, False, True]).groupby("trial").first().reset_index()
def lor(r, n, rc, nc):
    a, bb, c, d = r, n - r, rc, nc - rc
    if min(a, bb, c, d) == 0: a, bb, c, d = a + .5, bb + .5, c + .5, d + .5
    return math.log(a * d / (bb * c))
m["S"] = [lor(*x) for x in zip(m.r_drug_s, m.n_drug_s, m.r_ctrl_s, m.n_ctrl_s)]
m["B"] = [lor(*x) for x in zip(m.r_drug_b, m.n_drug_b, m.r_ctrl_b, m.n_ctrl_b)]
def summ(df):
    k = len(df); rho = stats.spearmanr(df.S, df.B)[0]; p1 = stats.spearmanr(df.S, df.B, alternative="greater").pvalue
    z = math.atanh(max(min(rho, .9999), -.9999)); se = 1 / math.sqrt(k - 3); lo, hi = math.tanh(z - 1.96 * se), math.tanh(z + 1.96 * se)
    d = df.B - df.S; md, sd = d.mean(), d.std(ddof=1); ci = [md - stats.t.ppf(.975, k - 1) * sd / math.sqrt(k), md + stats.t.ppf(.975, k - 1) * sd / math.sqrt(k)]
    v = "CONCORDANT" if rho >= 0.6 and p1 < 0.05 and ci[0] > -0.3 and ci[1] < 0.3 else ("DISCORDANT" if hi < 0.6 else "INCONCLUSIVE")
    return {"k": k, "spearman": rho, "p_one_sided": p1, "ci95_r": [lo, hi], "mean_diff_B_minus_S": md, "ci95_diff": ci,
            "bland_altman_limits": [md - 1.96 * sd, md + 1.96 * sd], "pearson": stats.pearsonr(df.S, df.B)[0],
            "opposite_sign": int(((df.S > 0) != (df.B > 0)).sum()), "verdict": v}
out = {"primary": summ(m), "without_TULIP1": summ(m[m.trial != "TULIP-1"]),
       "rows": m[["trial", "arm", "week", "S", "B"]].to_dict("records")}
json.dump(out, open("experiments/bq27-sri-bicla/bq27_result.json", "w"), indent=1, default=float)
print(out["primary"]["verdict"], round(out["primary"]["spearman"], 3), "k", out["primary"]["k"])
