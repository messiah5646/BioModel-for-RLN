"""SINF (round 302): BQ2 re-run with s_inf = 0.5 for every set. Committed with PREREG-SINF before any run."""
import json, pathlib, sys, os
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments/bq2-regimen")); import run_bq2 as b
_typed = b.typed
def typed(p_set, typ):
    p, y0 = _typed(p_set, typ); p["s_inf"] = 0.5; return p, y0
b.typed = typed
if __name__ == "__main__":
    b.OUT = HERE / "bq2_result_sinf05.json"; b.main(64)
