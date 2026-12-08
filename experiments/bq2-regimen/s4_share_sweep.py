"""Reviewer R-20261208-1 (descriptive-only, post hoc, on committed bq2_result.json): S4-share sweep.
n per arm for all-comers (D1) and marker-excluded (D2, Se 0.8 / Sp 0.7); S1:S5 kept 1:1. Not a pre-registered test."""
import json, math, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
D = json.loads((ROOT / "experiments/bq2-regimen/bq2_result.json").read_text())
BEST = {"linear": "plasma_targeting+antibody_clearance", "threshold1x": "antibody_clearance@80"}
def fr(form, typ, key):
    R = [r for r in D["rows"] if r["calibrated"] and r["form"] == form and r["type"] == typ]
    v = [(r["untreated"] if key == "SOC" else r["reg"][BEST[form]])["upcr_ratio_52w"] for r in R]
    return sum(x <= 0.5 for x in v) / len(v)
def n_arm(p1, p0):
    return None if abs(p1 - p0) < 1e-9 else math.ceil((1.959964 + 0.841621) ** 2 * (p1*(1-p1) + p0*(1-p0)) / (p1-p0) ** 2)
def mix(w, f):
    s = sum(w.values()); return sum(w[t] * f[t] for t in w) / s
out = {}
for form in BEST:
    f = {k: {t: fr(form, t, k) for t in ("S1", "S4", "S5")} for k in ("SOC", "reg")}
    for s in (0.0, 0.05, 0.1, 0.2, 0.25, 0.3, 1/3):
        w1 = {"S4": s, "S1": (1-s)/2, "S5": (1-s)/2}
        w2 = {"S4": s*0.2, "S1": (1-s)/2*0.7, "S5": (1-s)/2*0.7}
        n1 = n_arm(mix(w1, f["reg"]), mix(w1, f["SOC"])); n2 = n_arm(mix(w2, f["reg"]), mix(w2, f["SOC"]))
        out[f"{form}|{s:.3f}"] = {"D1_n": n1, "D2_n": n2, "D2_halves": n2 <= 0.5 * n1}
pathlib.Path(__file__).with_name("s4_share_sweep.json").write_text(json.dumps(out, indent=1))
for k, v in out.items(): print(k, v)
