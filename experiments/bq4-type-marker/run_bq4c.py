"""BQ4 part C (PREREG-BQ4, 1f19f0b 10:54:12 UTC): marker accuracy -> trial size, on BQ2 outputs (no new core runs).
Committed before running; run >= 1 h after the PREREG push (rule 12b). Hypothetical (simulation).

Per-type responder fractions (52-week UPCR <= 0.5 x baseline) are read from experiments/bq2-regimen/bq2_result.json for:
SOC (untreated = background suppression), the best systemic regimen of each damage form (BQ2 r242: linear ->
plasma_targeting+antibody_clearance; threshold1x -> antibody_clearance@80), and for S4 the same regimen + 90-day local hit.
For S1/S5 the local hit acts on a state they do not have, so their 'regimen + hit' equals the regimen (stated, not simulated).
Population equal thirds S1/S4/S5. Marker flags S4 with sensitivity Se, specificity Sp.
D1 all-comers regimen vs SOC; D2 enrol marker-negative only, regimen vs SOC; D3 enrol marker-positive only, regimen + hit vs SOC.
n per arm: normal approximation, alpha 0.05 two-sided, power 0.8. Screened per arm = n / enrolled fraction.
"""
import json, math, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
D = json.loads((ROOT / "experiments/bq2-regimen/bq2_result.json").read_text())
BEST = {"linear": "plasma_targeting+antibody_clearance", "threshold1x": "antibody_clearance@80"}
GRID = (0.6, 0.7, 0.8, 0.9, 1.0)


def resp(form, typ, key):
    R = [r for r in D["rows"] if r["calibrated"] and r["form"] == form and r["type"] == typ]
    if key == "SOC":
        v = [r["untreated"]["upcr_ratio_52w"] for r in R]
    elif key == "hit":
        k = BEST[form] + ("|hit" if typ == "S4" else "")
        v = [r["reg"][k]["upcr_ratio_52w"] for r in R]
    else:
        v = [r["reg"][BEST[form]]["upcr_ratio_52w"] for r in R]
    return sum(x <= 0.5 for x in v) / len(v)


def n_arm(p1, p0):
    if abs(p1 - p0) < 1e-9:
        return None
    za, zb = 1.959964, 0.841621
    return math.ceil((za + zb) ** 2 * (p1 * (1 - p1) + p0 * (1 - p0)) / (p1 - p0) ** 2)


def mix(w, f):
    s = sum(w.values())
    return sum(w[t] * f[t] for t in w) / s if s > 0 else float("nan"), s


def main():
    out = {"label": "Hypothetical (simulation on BQ2 outputs; Count: parameter sets)", "best": BEST, "forms": {}}
    for form in ("linear", "threshold1x"):
        f = {k: {t: resp(form, t, k) for t in ("S1", "S4", "S5")} for k in ("SOC", "reg", "hit")}
        w1 = {t: 1 / 3 for t in ("S1", "S4", "S5")}
        p1, _ = mix(w1, f["reg"]); p0, _ = mix(w1, f["SOC"])
        n1 = n_arm(p1, p0)
        grid = []
        for se in GRID:
            for sp in GRID:
                w2 = {"S4": (1 - se) / 3, "S1": sp / 3, "S5": sp / 3}
                a2, e2 = mix(w2, f["reg"]); b2, _ = mix(w2, f["SOC"])
                w3 = {"S4": se / 3, "S1": (1 - sp) / 3, "S5": (1 - sp) / 3}
                a3, e3 = mix(w3, f["hit"]); b3, _ = mix(w3, f["SOC"])
                n2, n3 = n_arm(a2, b2), n_arm(a3, b3)
                grid.append({"Se": se, "Sp": sp, "D2": {"arm": round(a2, 3), "soc": round(b2, 3), "n": n2, "enrolled_frac": round(e2, 3),
                                                     "screened": None if n2 is None else math.ceil(n2 / e2)},
                             "D3": {"arm": round(a3, 3), "soc": round(b3, 3), "n": n3, "enrolled_frac": round(e3, 3),
                                    "screened": None if n3 is None or e3 == 0 else math.ceil(n3 / e3)},
                             "D2_half_of_D1": n2 is not None and n1 is not None and n2 <= 0.5 * n1})
        out["forms"][form] = {"per_type": f, "D1": {"arm": round(p1, 3), "soc": round(p0, 3), "n": n1}, "grid": grid}
    (pathlib.Path(__file__).with_name("bq4c_result.json")).write_text(json.dumps(out, indent=1))
    for form, v in out["forms"].items():
        print(form, "per-type", v["per_type"], "D1", v["D1"])
        for g in v["grid"]:
            if g["Sp"] in (0.7, 0.9, 1.0) and g["Se"] in (0.6, 0.8, 1.0):
                print(" Se", g["Se"], "Sp", g["Sp"], "D2", g["D2"], "D3", g["D3"], "half", g["D2_half_of_D1"])


if __name__ == "__main__":
    main()
