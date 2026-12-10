"""BQ20 (round 336): does BQ19's CLASS-NEUTRAL verdict survive short-lived plasma cells (d_Pl x m, m = 3, 10; S1R grid)?
SIMULATION ONLY (Hypothetical). Pre-registered in PREREG-BQ20.md; committed with it before any run. Reuses run_bq19 unchanged
except that d_Pl is multiplied by m for every type (as S1R did for S1)."""
from __future__ import annotations
import json, pathlib, statistics, subprocess, sys, datetime
from concurrent.futures import ProcessPoolExecutor
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]
for p in ("experiments/bq19-matched-class", "experiments/bq2-regimen", "experiments/g5-robust", ""):
    sys.path.insert(0, str(ROOT / p))
import run_bq19 as q, run_bq2 as b, run_g5 as g5   # noqa: E402
MS = (3, 10)
_typed = b.typed

def one(args):
    i, p_set, typ, form, m = args
    def typed_m(ps, t, _m=m):
        p, y0 = _typed(ps, t); p["d_Pl"] = p["d_Pl"] * _m; return p, y0
    b.typed = typed_m
    try:
        r = q.one((i, p_set, typ, form))
    finally:
        b.typed = _typed
    r["m"] = m
    return r

def summarise(rows):
    cells = {}; reached = {c: 0 for c in q.CLASSES}
    for r in rows:
        if r["calibrated"]:
            for c in q.CLASSES:
                reached[c] += r["s"][c] is not None
    for t in b.TYPES:
        for f in b.FORMS:
            rs = [r for r in rows if r["type"] == t and r["form"] == f and r["calibrated"]]
            cell = {}
            for k in [c + "|" + d for c in q.CLASSES for d in ("sus", "6m")]:
                v = [r["reg"][k]["damage_104w"] / r["soc"]["damage_104w"] for r in rs if k in r["reg"]]
                if len(v) >= 32:
                    cell[k] = {"n": len(v), "med_dmg_ratio": statistics.median(v),
                               "resp52": sum(r["reg"][k]["upcr_ratio_52w"] <= 0.5 for r in rs if k in r["reg"]) / len(v)}
            cells[f"{t}|{f}"] = cell
    best, margin = {}, 0
    for name, cell in cells.items():
        sus = sorted((v["med_dmg_ratio"], k.split("|")[0]) for k, v in cell.items() if k.endswith("|sus"))
        best[name] = sus[0][1] if sus else None
        if len(sus) > 1 and sus[0][0] <= 0.9 * sus[1][0]:
            margin += 1
    vals = [x for x in best.values() if x]
    top = max(set(vals), key=vals.count) if vals else None
    nbest = vals.count(top) if top else 0
    verdict = f"CLASS-MATTERS ({top})" if nbest >= 5 and margin >= 4 else "CLASS-NEUTRAL"
    return {"cells": cells, "best_sustained": best, "best_count": nbest, "margin_cells": margin,
            "reached_target": reached, "verdict": verdict}

def main():
    rng = np.random.default_rng(g5.SEED)
    sets = [g5.draw(rng, ref=(i == 0))[0] for i in range(64)]
    jobs = [(i, s, t, f, m) for m in MS for i, s in enumerate(sets) for t in b.TYPES for f in b.FORMS]
    with ProcessPoolExecutor() as ex:
        rows = list(ex.map(one, jobs, chunksize=2))
    out = {f"m={m}": summarise([r for r in rows if r["m"] == m]) for m in MS}
    vs = [out[f"m={m}"]["verdict"] for m in MS]
    overall = "ROBUST" if all(v == "CLASS-NEUTRAL" for v in vs) else "CONDITIONAL"
    head = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True, cwd=ROOT).stdout.strip()
    res = {"label": "Hypothetical (simulation; Count: parameter sets)", "by_m": out, "overall": overall,
           "run_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "git_head": head}
    (HERE / "bq20_result.json").write_text(json.dumps(res, indent=1))
    print(overall, {m: (out[f"m={m}"]["verdict"], out[f"m={m}"]["reached_target"]) for m in MS}, flush=True)

if __name__ == "__main__":
    main()
