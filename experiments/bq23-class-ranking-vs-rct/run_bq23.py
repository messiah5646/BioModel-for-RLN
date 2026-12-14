"""BQ23 Part C (PREREG-BQ23). Written before the pooled comparison was computed."""
import json, math
import pandas as pd
from scipy import stats
d = pd.read_csv("experiments/lumen-bench/resp_table_plus_pub.csv")
d["dist"] = (d.week - 52).abs()
one = d.reset_index().sort_values(["dist", "index"]).groupby("trial").first()
MAP = {"CD20": "B", "CD80/86": "A", "CD40": "A"}
def rd(r):
    p1, p0 = r.r_drug / r.n_drug, r.r_ctrl / r.n_ctrl
    return p1 - p0, p1 * (1 - p1) / r.n_drug + p0 * (1 - p0) / r.n_ctrl
def pool(g, random=True):
    y, v = zip(*[rd(r) for r in g.itertuples()]); w = [1 / x for x in v]
    fe = sum(a * b for a, b in zip(w, y)) / sum(w)
    tau2 = 0.0
    if random and len(y) > 1:
        Q = sum(a * (b - fe) ** 2 for a, b in zip(w, y)); C = sum(w) - sum(a * a for a in w) / sum(w)
        tau2 = max(0.0, (Q - (len(y) - 1)) / C)
    w2 = [1 / (x + tau2) for x in v]
    return sum(a * b for a, b in zip(w2, y)) / sum(w2), 1 / sum(w2), tau2
def compare(tab, random=True):
    eB, vB, tB = pool(tab[tab.c == "B"], random); eA, vA, tA = pool(tab[tab.c == "A"], random)
    diff, se = eB - eA, math.sqrt(vB + vA); z = diff / se
    p_pos, p_neg = stats.norm.sf(z), stats.norm.cdf(z)
    v = "CONSISTENT" if diff > 0 and p_pos < 0.05 else ("CONTRADICTED" if diff < 0 and p_neg < 0.05 else "NOT-DISCRIMINATING")
    return {"B_pooled": eB, "A_pooled": eA, "tau2_B": tB, "tau2_A": tA, "diff": diff, "se": se, "p_one_sided_pos": p_pos, "verdict": v}
one["c"] = one.target.map(MAP)
core = one.dropna(subset=["c"])
out = {"trials": {t: {"c": r.c, "week": int(r.week), "rd": rd(r)[0]} for t, r in core.iterrows()},
       "primary": compare(core), "fixed_effect": compare(core, False),
       "loo": {t: compare(core.drop(t))["diff"] for t in core.index}}
baff = one[one.target == "BAFF"]
for lab in ("B", "A"):
    out[f"BAFF_as_{lab}"] = compare(pd.concat([core, baff.assign(c=lab)]))
for t in ("PALIZADE",):
    if t in one.index: out[t + "_rd"] = rd(one.loc[t])[0]
json.dump(out, open("experiments/bq23-class-ranking-vs-rct/bq23_result.json", "w"), indent=1, default=float)
print(out["primary"]["verdict"], round(out["primary"]["diff"], 3))
