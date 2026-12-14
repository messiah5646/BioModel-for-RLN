"""BQ2 parts B-C analysis of bq2_result.json, rules fixed in run_bq2.py docstring (ddc7ce4)."""
import json, math, pathlib, statistics as st
from collections import defaultdict
D = json.loads(pathlib.Path(__file__).with_name("bq2_result.json").read_text())
rows = [r for r in D["rows"] if r["calibrated"]]
drop = defaultdict(int)
for r in D["rows"]:
    if not r["calibrated"]: drop[(r["type"], r["form"])] += 1
BASE = D["regimens"]
out = {"dropped_uncalibrated": {f"{k[0]}|{k[1]}": v for k, v in drop.items()}, "rank": {}, "top3": {}}
for typ in ("S1", "S4", "S5"):
    for form in ("linear", "threshold1x"):
        R = [r for r in rows if r["type"] == typ and r["form"] == form]
        names = BASE + ([n + "|hit" for n in BASE] + ["none|hit"] if typ == "S4" else [])
        for pool_name, pool in (("base", BASE), ("all", names)):
            if typ != "S4" and pool_name == "all": continue
            nd = defaultdict(int); ratio = defaultdict(list)
            for r in R:
                d0 = r["untreated"]["damage_104w"]
                pts = {n: (r["reg"][n]["damage_104w"], r["reg"][n]["exposure"]) for n in pool}
                for n, (d, e) in pts.items():
                    ratio[n].append(d / d0)
                    dom = any((d2 <= d and e2 <= e) and (d2 < d or e2 < e) for m, (d2, e2) in pts.items() if m != n)
                    nd[n] += (not dom)
            elig = [n for n in pool if nd[n] >= len(R) / 2]
            ranked = sorted(elig, key=lambda n: st.median(ratio[n]))
            key = f"{typ}|{form}|{pool_name}"
            out["rank"][key] = [(n, round(st.median(ratio[n]), 4), nd[n]) for n in ranked[:8]]
            out["top3"][key] = ranked[:3]
            out.setdefault("n_sets", {})[key] = len(R)
keys = [f"{t}|{f}|base" for t in ("S1", "S4", "S5") for f in ("linear", "threshold1x")]
robust = set(out["top3"][keys[0]]).intersection(*[set(out["top3"][k]) for k in keys[1:]])
out["robust"] = sorted(robust)
# Part C: responder = UPCR(52w)/UPCR(0) <= 0.5; population = sets x types (equal thirds); linear and threshold forms
def frac(form, reg, types):
    R = [r for r in rows if r["form"] == form and r["type"] in types]
    k = sum((r["untreated"] if reg == "SOC" else r["reg"][reg])["upcr_ratio_52w"] <= 0.5 for r in R)
    return k / len(R), len(R)
def n_arm(p1, p2):
    if abs(p1 - p2) < 1e-9: return None
    za, zb = 1.959964, 0.841621
    return math.ceil((za + zb) ** 2 * (p1 * (1 - p1) + p2 * (1 - p2)) / (p1 - p2) ** 2)
cand = out["robust"] or sorted({out["top3"][k][0] for k in keys if out["top3"][k]})
out["trial"] = {}
for reg in cand:
    for form in ("linear", "threshold1x"):
        for pop, types in (("mixed_thirds", ("S1", "S4", "S5")), ("S1", ("S1",)), ("S4_enriched", ("S4",)), ("S5", ("S5",))):
            p0, n = frac(form, "SOC", types); p1, _ = frac(form, reg, types)
            out["trial"][f"{reg}|{form}|{pop}"] = {"soc": round(p0, 3), "arm": round(p1, 3), "n_per_arm": n_arm(p1, p0), "units": n}
from lumen import provenance  # T-r255: stamp output (run_utc, git_head, PREREG time)
out = provenance.stamp(out, prereg="experiments/bq2-regimen/PREREG-BQ2.md")
pathlib.Path(__file__).with_name("bq2_analysis.json").write_text(json.dumps(out, indent=1))
print(json.dumps({k: out[k] for k in ("dropped_uncalibrated", "top3", "robust")}, indent=0))
