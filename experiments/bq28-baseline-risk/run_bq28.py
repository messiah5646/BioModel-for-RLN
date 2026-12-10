"""BQ28 (PREREG-BQ28). Written before the drug-vs-control logit relation was computed."""
import json, math
import numpy as np, pandas as pd
def prep(path):
    d = pd.read_csv(path).reset_index(); d["dist"] = (d.week - 52).abs()
    d = d.sort_values(["trial", "dist", "n_drug", "index"], ascending=[True, True, False, True]).groupby("trial").first().reset_index()
    def lg(r, n): r, n = r + .5, n + 1; p = r / n; return math.log(p / (1 - p)), 1 / (n * p * (1 - p))
    d[["xc", "vc"]] = [lg(r, n) for r, n in zip(d.r_ctrl, d.n_ctrl)]
    d[["yd", "vd"]] = [lg(r, n) for r, n in zip(d.r_drug, d.n_drug)]
    return d
def slope(d):
    x, y = d.xc.values, d.yd.values; vo = x.var(ddof=1); lam = max((vo - d.vc.mean()) / vo, 0.05)
    b = np.polyfit(x, y, 1)[0]; return b / lam, b, lam
def analyse(path):
    d = prep(path); bc, b, lam = slope(d); rng = np.random.default_rng(1); bs = []
    for _ in range(2000):
        i = rng.integers(0, len(d), len(d)); bs.append(slope(d.iloc[i])[0])
    lo, hi = np.percentile(bs, [2.5, 97.5])
    v = "CEILING" if hi < 1 else ("CONSTANT-OR" if lo <= 1 <= hi and lo >= 0.75 and hi <= 1.25 else "INCONCLUSIVE")
    pc = 1 / (1 + np.exp(-d.xc)); pd_ = 1 / (1 + np.exp(-d.yd)); rd_slope = np.polyfit(pc, pd_ - pc, 1)[0]
    return {"k": len(d), "slope_corrected": bc, "slope_raw": b, "lambda": lam, "ci95": [lo, hi], "verdict": v, "rd_vs_control_slope": rd_slope,
            "control_rate_range": [float(pc.min()), float(pc.max())]}
out = {"primary_sri4": analyse("experiments/lumen-bench/sle/sri4_table.csv"), "secondary_bicla": analyse("experiments/lumen-bench/sle/bicla_table.csv")}
json.dump(out, open("experiments/bq28-baseline-risk/bq28_result.json", "w"), indent=1, default=float)
print(out["primary_sri4"]["verdict"], round(out["primary_sri4"]["slope_corrected"], 3), [round(x, 3) for x in out["primary_sri4"]["ci95"]])
