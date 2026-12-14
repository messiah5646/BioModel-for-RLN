"""CAC analysis (committed with the PREREG before harvest, round 296)."""
import sys, json, csv, pathlib, math
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments/bq6-s4-share")); from pool_bq6 import dl_pool
if __name__ == "__main__":
    AR = sys.argv[1] if len(sys.argv) > 1 else "arms.tsv"; rows = list(csv.DictReader(open(HERE / AR), delimiter="\t")); x = [int(r["x"]) for r in rows]; n = [int(r["n"]) for r in rows]
    m = json.load(open(HERE / "model_ctrl.json")); model = m["by_type"]["none"]["r364"]
    if len(rows) < 3 or sum(n) < 300: res = {"k": len(rows), "n": sum(n), "verdict": "UNDERPOWERED", "model": model}
    else:
        p = dl_pool(x, n); lo, hi = p["lo"], p["hi"]
        v = "OVER-RESOLVES" if model > hi else ("PLAUSIBLE" if model < lo else "INSIDE")
        res = {"k": len(rows), "n": sum(n), "pool": p, "model": model, "model_mix": m["mix"]["r364"], "verdict": v}
    print(json.dumps(res))
    sys.path.insert(0, str(ROOT)); from lumen import provenance
    (HERE / AR.replace("arms", "cac_result").replace(".tsv", ".json")).write_text(json.dumps(provenance.stamp({"rows": rows, "result": res}, prereg="experiments/cac-control-arm/PREREG-CAC.md"), indent=1))
