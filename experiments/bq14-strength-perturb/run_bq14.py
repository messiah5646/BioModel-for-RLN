"""BQ14 (round 309): rank-1 stability under per-class strength mis-scaling. Committed with PREREG-BQ14 before any run."""
import json, pathlib, sys, subprocess, shutil, tempfile
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; B = ROOT / "experiments/bq2-regimen"
sys.path.insert(0, str(B)); import run_bq2 as rb
BASE = dict(rb.MAXS); old = json.load(open(B / "bq2_analysis.json"))
cells = [f"{t}|{f}|base" for t in ("S1", "S4", "S5") for f in ("linear", "threshold1x")]
def analyse(rows_file):
    tmp = pathlib.Path(tempfile.mkdtemp()); shutil.copy(B / "analyse_bq2.py", tmp); shutil.copy(rows_file, tmp / "bq2_result.json")
    subprocess.run([sys.executable, str(tmp / "analyse_bq2.py")], check=True, capture_output=True); return json.load(open(tmp / "bq2_analysis.json"))
combo = lambda r: tuple(sorted(set(x.split("@")[0] for x in r.replace(">", "+").split("+"))))
if __name__ == "__main__":
    rng = np.random.default_rng(20261209); draws = []
    for d in range(20):
        fac = {k: float(np.exp(rng.uniform(np.log(1/3), 0.0))) for k in BASE}
        rb.MAXS.clear(); rb.MAXS.update({k: BASE[k]*fac[k] for k in BASE}); rb.REG.clear(); rb.REG.update(rb.regimens())
        rb.OUT = HERE / "rows_tmp.json"; rb.main(64); a = analyse(rb.OUT)
        draws.append({"factors": fac, "top1": {c: (a["top3"][c] or [None])[0] for c in cells}})
        print(d, fac, flush=True)
    (HERE / "rows_tmp.json").unlink()
    ref = {c: old["top3"][c][0] for c in cells}
    same = {c: sum(dr["top1"][c] == ref[c] for dr in draws)/len(draws) for c in cells}
    same_combo = {c: sum(dr["top1"][c] is not None and combo(dr["top1"][c]) == combo(ref[c]) for dr in draws)/len(draws) for c in cells}
    v = "ROBUST" if sum(x >= 0.8 for x in same.values()) >= 5 else ("FRAGILE" if sum(x < 0.5 for x in same.values()) >= 3 else "PARTIAL")
    out = {"ref_top1": ref, "same_top1": same, "same_combo": same_combo, "verdict": v, "draws": draws}
    sys.path.insert(0, str(ROOT)); from lumen import provenance
    (HERE / "bq14_result.json").write_text(json.dumps(provenance.stamp(out, prereg="experiments/bq14-strength-perturb/PREREG-BQ14.md"), indent=1))
    print(json.dumps({k: out[k] for k in ("same_top1", "same_combo", "verdict")}, indent=1))
