"""BQ26 (PREREG-BQ26). Written before the high-vs-low contrast was computed."""
import json, math
import numpy as np, pandas as pd
from scipy import stats
O = json.load(open("experiments/bq26-dose-response/dose_order.json"))
F = {"sri4": "experiments/lumen-bench/sle/sri4_table.csv", "bicla": "experiments/lumen-bench/sle/bicla_table.csv", "ln": "experiments/lumen-bench/resp_table.csv"}
rows = []
for tab, trials in O.items():
    if tab not in F: continue
    d = pd.read_csv(F[tab]).reset_index()
    for t, (lo, hi) in trials.items():
        g = d[d.trial == t].copy(); g["dist"] = (g.week - 52).abs(); g = g.sort_values(["dist", "index"])
        L = g[g.arm == lo]; H = g[g.arm == hi]
        if L.empty or H.empty: rows.append({"trial": t, "tab": tab, "missing": True}); continue
        L, H = L.iloc[0], H.iloc[0]
        a, b, c, e = H.r_drug, H.n_drug - H.r_drug, L.r_drug, L.n_drug - L.r_drug
        if min(a, b, c, e) == 0: a, b, c, e = a + .5, b + .5, c + .5, e + .5
        rows.append({"trial": t, "tab": tab, "y": math.log(a * e / (b * c)), "v": 1 / a + 1 / b + 1 / c + 1 / e, "week": int(H.week)})
ok = [r for r in rows if "y" in r]
def dl(rs):
    y = np.array([r["y"] for r in rs]); v = np.array([r["v"] for r in rs]); w = 1 / v; fe = (w * y).sum() / w.sum()
    Q = (w * (y - fe) ** 2).sum(); C = w.sum() - (w ** 2).sum() / w.sum(); t2 = max(0.0, (Q - (len(y) - 1)) / C) if len(y) > 1 else 0.0
    w2 = 1 / (v + t2); mu = (w2 * y).sum() / w2.sum(); se = math.sqrt(1 / w2.sum()); return mu, se, t2
mu, se, t2 = dl(ok); p1 = stats.norm.sf(mu / se); lo, hi = mu - 1.96 * se, mu + 1.96 * se
v = "DOSE-RESPONSE" if mu > 0 and p1 < 0.05 else ("FLAT" if hi < 0.2 else "INCONCLUSIVE")
y = np.array([r["y"] for r in ok]); sev = np.sqrt([r["v"] for r in ok])
egger = stats.linregress(1 / sev, y / sev)
out = {"k": len(ok), "missing": [r["trial"] for r in rows if r.get("missing")], "pooled_logOR": mu, "se": se, "ci95": [lo, hi], "tau2": t2,
       "p_one_sided": p1, "verdict": v, "n_high_better": int((y > 0).sum()),
       "sle_only": dl([r for r in ok if r["tab"] != "ln"])[:2], "ln_only": dl([r for r in ok if r["tab"] == "ln"])[:2],
       "loo": {r["trial"]: dl([q for q in ok if q is not r])[0] for r in ok}, "egger_intercept": egger.intercept, "egger_p": egger.intercept_stderr and 2 * stats.t.sf(abs(egger.intercept / egger.intercept_stderr), len(ok) - 2),
       "rows": rows}
json.dump(out, open("experiments/bq26-dose-response/bq26_result.json", "w"), indent=1, default=float)
print(v, round(mu, 3), [round(lo, 3), round(hi, 3)], "k", len(ok), "missing", out["missing"])
