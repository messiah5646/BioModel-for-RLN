"""BQ15 analysis (committed with the PREREG before harvest, round 312)."""
import sys, json, csv, pathlib
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments/bq6-s4-share")); from pool_bq6 import dl_pool
rows = list(csv.DictReader(open(HERE / "arms.tsv"), delimiter="\t")); x = [int(r["x"]) for r in rows]; n = [int(r["n"]) for r in rows]
if len(rows) < 2 or sum(n) < 30: res = {"k": len(rows), "n": sum(n), "verdict": "UNDERPOWERED"}
else:
    p = dl_pool(x, n); v = "CONTRADICTED" if p["hi"] < 0.90 else ("CONSISTENT" if p["lo"] >= 0.80 else "UNRESOLVED"); res = {"pool": p, "verdict": v}
print(json.dumps(res)); sys.path.insert(0, str(ROOT)); from lumen import provenance
(HERE / "bq15_result.json").write_text(json.dumps(provenance.stamp({"rows": rows, "result": res}, prereg="experiments/bq15-antibody-clearance/PREREG-BQ15.md"), indent=1))
