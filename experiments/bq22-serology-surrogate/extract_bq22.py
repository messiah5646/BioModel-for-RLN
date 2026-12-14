"""BQ22 Part B/C (PREREG-BQ22 + addenda 1-2). Written before any value was read. Run: python3 extract_bq22.py"""
import gzip, json, math, statistics, sys
from scipy import stats
import numpy as np
J = {t["protocolSection"]["identificationModule"]["nctId"]: t for t in json.load(gzip.open("data/real/ctgov/lupus_with_results.json.gz"))}
# nct: (serology title substr, serology class/time substr or None, format, response title substr, drug arm substr, control arm substr)
SPEC = {
 "NCT00282347": ("Change From Baseline in Anti-double-stranded DNA", None, "a", "Complete Renal Response (CRR), a Partial", "Rituximab", "Placebo"),
 "NCT00774852": ("Positive at Baseline and Negative at Week 104", None, "c", "Number of Participants With Complete Response", "Abatacept", "Placebo"),
 "NCT01196091": ("Anti-dsDNA) Level", None, "a", "SLE Responder Index Response at Week 52", "Every 2 Weeks", "Placebo"),
 "NCT01205438": ("Anti-dsDNA) Level", None, "a", "SLE Responder Index Response at Week 52", "Every 2 Weeks", "Placebo"),
 "NCT02437890": ("Actual Values of Anti-double-stranded", "Week 24", "b", "Achieved a Response at Week 24 According to the Modified", "225 mg q2w", "Placebo"),
 "NCT02550652": ("Change From Baseline in Anti-Double Stranded", None, "a", "Complete Renal Response (CRR) at Week 52", "OBINUTUZUMAB", "PLACEBO"),
 "NCT03252587": ("Antibody Levels at Week 32", None, "a", "Responder I", "12 mg", "Placebo"),
 "NCT04221477": ("Log-transformed Anti-double-stranded", None, "a", "Complete Renal Response (CRR)", "Obinutuzumab", "Placebo"),
}
def om(t, sub, primary_first=True):
    ms = [m for m in t["resultsSection"]["outcomeMeasuresModule"]["outcomeMeasures"] if sub.lower() in m["title"].lower()]
    ms.sort(key=lambda m: m["type"] != "PRIMARY")
    return ms[0] if ms else None
def gid(m, sub):
    g = [x["id"] for x in m["groups"] if sub.lower() in x["title"].lower() and ":" not in x["title"]]
    return g[0] if g else None
def denom(m, g):
    for c in m["denoms"][0]["counts"]:
        if c["groupId"] == g: return float(c["value"])
def meas(m, g, cls=None):
    for c in m.get("classes", []):
        if cls and cls.lower() not in (c.get("title") or "").lower(): continue
        for cat in c["categories"]:
            for x in cat["measurements"]:
                if x["groupId"] == g: return x
def prop(m, g):
    x = meas(m, g); v = float(x["value"]); n = denom(m, g)
    unit = (m.get("unitOfMeasure") or "").lower()
    return (v / 100 if ("percent" in unit or "percentage" in unit or m["paramType"] == "NUMBER" and v > n) else v / n), n
def sd(m, x, n):
    disp = (m.get("dispersionType") or "").upper(); s = x.get("spread")
    if s not in (None, "", "NA"):
        s = float(s); return s * math.sqrt(n) if "ERROR" in disp else s
    lo, hi = x.get("lowerLimit"), x.get("upperLimit")
    if lo not in (None, "NA") and hi not in (None, "NA"): return (float(hi) - float(lo)) / 3.92 * math.sqrt(n)
rows, dropped = [], {}
for nct, (ss, cls, fmt, rs, da, ca) in SPEC.items():
    t = J.get(nct)
    try:
        R = om(t, rs); gD, gC = gid(R, da), gid(R, ca)
        pD, nD = prop(R, gD); pC, nC = prop(R, gC); dR = pD - pC
        S = om(t, ss); hD, hC = gid(S, da), gid(S, ca)
        if fmt == "c":
            a, nA = prop(S, hD); b, nB = prop(S, hC)
            A, B = a * nA, b * nB; cA, cB = nA - A, nB - B
            if min(A, B, cA, cB) == 0: A, B, cA, cB = A + .5, B + .5, cA + .5, cB + .5
            dS = math.log((A / cA) / (B / cB)) * math.sqrt(3) / math.pi
        else:
            xD, xC = meas(S, hD, cls), meas(S, hC, cls); n1, n2 = denom(S, hD), denom(S, hC)
            s1, s2 = sd(S, xD, n1), sd(S, xC, n2)
            pooled = math.sqrt(((n1 - 1) * s1 ** 2 + (n2 - 1) * s2 ** 2) / (n1 + n2 - 2))
            dS = -(float(xD["value"]) - float(xC["value"])) / pooled   # lowering anti-dsDNA = favourable = positive
        rows.append({"nct": nct, "fmt": fmt, "dS": dS, "dR": dR, "nD": nD, "nC": nC, "S_title": S["title"], "R_title": R["title"]})
    except Exception as e:
        dropped[nct] = repr(e)[:120]
k = len(rows); out = {"k": k, "dropped": dropped, "rows": rows}
if k < 8:
    out["verdict"] = "UNDERPOWERED"
else:
    x = np.array([r["dS"] for r in rows]); y = np.array([r["dR"] for r in rows])
    rho, p2 = stats.spearmanr(x, y); p1 = p2 / 2 if rho > 0 else 1 - p2 / 2
    z = math.atanh(max(min(rho, 0.9999), -0.9999)); se = 1 / math.sqrt(k - 3)
    lo, hi = math.tanh(z - 1.96 * se), math.tanh(z + 1.96 * se)
    v = "SUPPORTED" if rho >= 0.6 and p1 < 0.05 else ("NOT-SUPPORTED" if hi < 0.77 else "INCONCLUSIVE")
    loo_fit, loo_null = [], []
    for i in range(k):
        m = np.ones(k, bool); m[i] = False
        b1, b0 = np.polyfit(x[m], y[m], 1); loo_fit.append(abs(b0 + b1 * x[i] - y[i])); loo_null.append(abs(y[m].mean() - y[i]))
    out.update(spearman=rho, p_one_sided=p1, ci95=[lo, hi], verdict=v, pearson=stats.pearsonr(x, y)[0],
               loo_mae_fit=statistics.mean(loo_fit), loo_mae_null=statistics.mean(loo_null))
json.dump(out, open("experiments/bq22-serology-surrogate/bq22_result.json", "w"), indent=1, default=float)
print(out.get("verdict"), "k", k, "dropped", list(dropped))
