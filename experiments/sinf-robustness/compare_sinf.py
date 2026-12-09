"""SINF comparison (committed before the run). Runs analyse_bq2 on the new rows, then compares with the old analysis."""
import json, pathlib, sys, subprocess, shutil, tempfile, os
from scipy.stats import kendalltau
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; B = ROOT / "experiments/bq2-regimen"
tmp = pathlib.Path(tempfile.mkdtemp()); shutil.copy(B / "analyse_bq2.py", tmp); shutil.copy(HERE / "bq2_result_sinf05.json", tmp / "bq2_result.json")
subprocess.run([sys.executable, str(tmp / "analyse_bq2.py")], check=True, cwd=str(B))
new = json.load(open(tmp / "bq2_analysis.json")); old = json.load(open(B / "bq2_analysis.json"))
cells = [f"{t}|{f}|base" for t in ("S1", "S4", "S5") for f in ("linear", "threshold1x")]
same1 = sum(old["top3"][c][:1] == new["top3"][c][:1] for c in cells)
taus = {}
for c in cells:
    ro, rn = old["rank"][c], new["rank"][c]
    ko = [r[0] if isinstance(r, list) else r for r in ro]; kn = [r[0] if isinstance(r, list) else r for r in rn]
    common = [k for k in ko if k in kn]
    taus[c] = kendalltau([ko.index(k) for k in common], [kn.index(k) for k in common])[0] if len(common) > 2 else None
tv = sorted(v for v in taus.values() if v is not None); med = tv[len(tv)//2] if tv else None
v = "ROBUST" if same1 >= 5 and med is not None and med >= 0.7 else ("FRAGILE" if same1 <= 3 or (med is not None and med < 0.4) else "PARTIAL")
trial = {k: {"old": old["trial"][k]["n_per_arm"], "new": new["trial"].get(k, {}).get("n_per_arm"), "soc_old": old["trial"][k]["soc"], "soc_new": new["trial"].get(k, {}).get("soc")} for k in old["trial"] if "mixed_thirds" in k}
out = {"rank1_same": same1, "taus": taus, "median_tau": med, "verdict": v, "trial_mixed": trial, "top3_new": {c: new["top3"][c] for c in cells}}
sys.path.insert(0, str(ROOT)); from lumen import provenance
(HERE / "sinf_result.json").write_text(json.dumps(provenance.stamp(out, prereg="experiments/sinf-robustness/PREREG-SINF.md"), indent=1)); print(json.dumps(out, indent=1))
