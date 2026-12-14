"""RT1 (round 306): fit s_inf on the CAC arms, validate on the r264 rescue ORR. Committed with PREREG-RT1 before any run."""
import json, pathlib, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments/bq13-late-response")); import model_pred as m
sys.path.insert(0, str(ROOT / "experiments/bq2-regimen")); import run_bq2 as rb
s, b = m.s, m.b; TARGET, LO, HI = 0.507, 0.441, 0.572; OBS, OLO, OHI = 0.70, 0.51, 0.86
GRID = [round(0.30 + 0.05*k, 2) for k in range(11)]
def ctl(a):
    i, st, si = a; p, y0 = b.typed(st, "none"); p["s_inf"] = si; return si, m.ratios(p, y0, [])[0] <= 0.5
def bq2_at(si):
    _t = rb.typed
    def typed(p_set, typ):
        p, y0 = _t(p_set, typ); p["s_inf"] = si; return p, y0
    rb.typed = typed; rb.OUT = HERE / f"bq2_result_sinf{int(si*100)}.json"; rb.main(64); rb.typed = _t
    return json.load(open(rb.OUT))
if __name__ == "__main__":
    rng = np.random.default_rng(s.g5.SEED); sets = [s.g5.draw(rng, ref=(i == 0))[0] for i in range(64)]
    with ProcessPoolExecutor() as ex: res = list(ex.map(ctl, [(i, st, si) for i, st in enumerate(sets) for si in GRID]))
    share = {si: round(float(np.mean([r for g, r in res if g == si])), 3) for si in GRID}
    fit = min(GRID, key=lambda si: abs(share[si] - TARGET)); out = {"grid_share": share, "fit_s_inf": fit, "fit_share": share[fit]}
    if not (LO <= share[fit] <= HI):
        out["verdict"] = "FIT FAILED"
    else:
        D = bq2_at(fit)
        def fr(form, typ):
            R = [r for r in D["rows"] if r["calibrated"] and r["form"] == form and r["type"] == typ]
            return sum(r["reg"]["cd19_depletion@80"]["upcr_ratio_52w"] <= 0.5 for r in R) / len(R)
        pred = {}
        for form in ("linear", "threshold1x"):
            f = {t: fr(form, t) for t in ("S1", "S4", "S5")}
            for s2 in (0.0, 0.14, 0.23, 0.36, 0.67):
                for a in (0.0, 0.25):
                    pred[f"{form}|S2={s2}|S4frac={a}"] = round((1-s2)*(a*f["S4"] + (1-a)/2*(f["S1"] + f["S5"])), 3)
        pr = pred["linear|S2=0.36|S4frac=0.0"]; ok = OLO <= pr <= OHI and abs(pr - OBS) < abs(TARGET - OBS)
        out.update(pred_primary=pr, pred_all=pred, baseline_err=round(abs(TARGET-OBS), 3), model_err=round(abs(pr-OBS), 3),
                   verdict="CALIBRATED-VALIDATED" if ok else "NOT VALIDATED")
    sys.path.insert(0, str(ROOT)); from lumen import provenance
    (HERE / "rt1_result.json").write_text(json.dumps(provenance.stamp(out, prereg="experiments/rt1-calibrate-validate/PREREG-RT1.md"), indent=1)); print(json.dumps(out, indent=1))
