"""BQ24 Part B/C (PREREG-BQ24). Written before any event count was read."""
import gzip, json, math, sys, collections
import numpy as np
from scipy import stats
sys.path.insert(0, "experiments/bq24-harm-by-class"); from classmap import cls_of, is_control, usable, EXCLUDE_TRIALS
J = json.load(gzip.open("data/real/ctgov/lupus_with_results.json.gz"))
rows = []
for t in J:
    ae = t["resultsSection"].get("adverseEventsModule")
    if not ae or t["protocolSection"]["identificationModule"]["nctId"] in EXCLUDE_TRIALS: continue
    G = [g for g in ae.get("eventGroups", []) if usable(g["title"])]; ctl = [g["id"] for g in G if is_control(g["title"])]; drug = [g["id"] for g in G if not is_control(g["title"])]
    c = cls_of(" ".join(i.get("name", "") for i in t["protocolSection"].get("armsInterventionsModule", {}).get("interventions", [])))
    if not (ctl and drug and c and c != "multi"): continue
    gi = {g["id"]: g for g in G}
    nD = sum(gi[i].get("seriousNumAtRisk") or 0 for i in drug); nC = sum(gi[i].get("seriousNumAtRisk") or 0 for i in ctl)
    if not (nD and nC): continue
    sD = sum(gi[i].get("seriousNumAffected") or 0 for i in drug); sC = sum(gi[i].get("seriousNumAffected") or 0 for i in ctl)
    iD = iC = 0
    for e in ae.get("seriousEvents", []):
        if (e.get("organSystem") or "").lower().startswith("infections"):
            for s in e.get("stats", []):
                if s["groupId"] in drug: iD += s.get("numAffected") or 0
                if s["groupId"] in ctl: iC += s.get("numAffected") or 0
    rows.append({"nct": t["protocolSection"]["identificationModule"]["nctId"], "cls": c, "nD": nD, "nC": nC, "saeD": sD, "saeC": sC, "infD": iD, "infC": iC})
def lrr(a, n1, b, n0):
    a, b = a + .5, b + .5; n1, n0 = n1 + 1, n0 + 1
    return math.log((a / n1) / (b / n0)), 1 / a - 1 / n1 + 1 / b - 1 / n0
def dl(y, v):
    y, v = np.array(y), np.array(v); w = 1 / v; fe = (w * y).sum() / w.sum(); Q = (w * (y - fe) ** 2).sum()
    C = w.sum() - (w ** 2).sum() / w.sum(); tau2 = max(0.0, (Q - (len(y) - 1)) / C) if len(y) > 1 else 0.0
    w2 = 1 / (v + tau2); mu = (w2 * y).sum() / w2.sum(); return mu, math.sqrt(1 / w2.sum()), tau2
def analyse(key):
    k = collections.Counter(r["cls"] for r in rows); use = [r for r in rows if k[r["cls"]] >= 4]
    ys = [lrr(r[key + "D"], r["nD"], r[key + "C"], r["nC"]) for r in use]
    y = np.array([a for a, _ in ys]); v = np.array([b for _, b in ys]); g = np.array([r["cls"] for r in use])
    _, _, tau2 = dl(y, v); w = 1 / (v + tau2); mu = (w * y).sum() / w.sum()
    cls = sorted(set(g)); Qb = sum(w[g == c].sum() * ((w[g == c] * y[g == c]).sum() / w[g == c].sum() - mu) ** 2 for c in cls)
    p = stats.chi2.sf(Qb, len(cls) - 1)
    per = {}
    for c in cls + [c for c in k if k[c] < 4]:
        m = [i for i, r in enumerate(rows) if r["cls"] == c]; yy = [lrr(rows[i][key + "D"], rows[i]["nD"], rows[i][key + "C"], rows[i]["nC"]) for i in m]
        e, se, t2 = dl([a for a, _ in yy], [b for _, b in yy])
        per[c] = {"k": len(m), "n": sum(rows[i]["nD"] + rows[i]["nC"] for i in m), "RR": math.exp(e), "lo": math.exp(e - 1.96 * se), "hi": math.exp(e + 1.96 * se), "tau2": t2}
    loo = {}
    for c in cls:
        mm = g != c; cl2 = sorted(set(g[mm])); w2 = w[mm]; y2 = y[mm]; g2 = g[mm]; mu2 = (w2 * y2).sum() / w2.sum()
        Q2 = sum(w2[g2 == d].sum() * ((w2[g2 == d] * y2[g2 == d]).sum() / w2[g2 == d].sum() - mu2) ** 2 for d in cl2); loo[c] = stats.chi2.sf(Q2, len(cl2) - 1)
    return {"k_trials": len(use), "Q_between": Qb, "df": len(cls) - 1, "p": p, "tau2": tau2, "per_class": per, "loo_p": loo,
            "verdict": "SEPARABLE" if p < 0.05 else "NOT-SEPARABLE"}
out = {"n_rows": len(rows), "primary_any_sae": analyse("sae"), "secondary_serious_infection": analyse("inf"), "rows": rows}
json.dump(out, open("experiments/bq24-harm-by-class/bq24_result.json", "w"), indent=1, default=float)
print(out["primary_any_sae"]["verdict"], round(out["primary_any_sae"]["p"], 3), "| infection", out["secondary_serious_infection"]["verdict"])
