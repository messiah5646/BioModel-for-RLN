"""C-DATA1 positive control: power of BQ7 part B (per-patient logistic CR ~ CI) to reach 'DAMAGE MATTERS' (upper 95% < 0)
when the true OR per CI point is 0.75 (the PREREG's S2 prediction boundary) or 0.6. No real data."""
import sys, json, pathlib, numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "bq7-damage-rescue"))
from fit_bq7 import logit_pp
rng = np.random.default_rng(262); out = {}
for orr in (0.75, 0.6):
    for n in (30, 60, 100, 200):
        hits = 0; reps = 300
        for _ in range(reps):
            ci = rng.integers(0, 9, n); p = 1/(1+np.exp(-(0.0 + np.log(orr)*(ci-2))))
            rows = [dict(cohort=str(i % 3), ci=int(c), cr=int(rng.random() < q)) for i, (c, q) in enumerate(zip(ci, p))]
            r = logit_pp(rows); hits += (r["hi"] is not None and r["hi"] < 0)
        out[f"OR{orr}_n{n}"] = round(hits/reps, 2)
print(out)
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2])); from lumen import provenance
pathlib.Path(__file__).with_name("power_bq7b.json").write_text(json.dumps(provenance.stamp({"power_damage_matters": out, "reps": 300, "ci": "U{0..8}", "cr_at_ci2": 0.5}), indent=1))
