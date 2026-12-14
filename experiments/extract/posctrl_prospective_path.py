"""C7 (round 207) positive control of the PROSPECTIVE path of lumen/extract.py on real CT.gov JSON.
For every (trial, visit) in the committed P3 tables (sri4_table.csv, bicla_table.csv), build a frozen-style target
(endpoint, that week, the committed arm titles as frozen active labels, no frozen control label -> placebo rule) and
run extract_trial on the committed snapshot. Count rows whose counts equal the committed table, rows flagged for
review, and committed rows the prospective path could not produce. Historical data already analysed in P3; no frozen
trial involved. Usage: python3 -I experiments/extract/posctrl_prospective_path.py (from the repo root)."""
import csv, gzip, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from lumen import extract as X, provenance

REPO = provenance.REPO
D = {s["protocolSection"]["identificationModule"]["nctId"]: s
     for s in json.load(gzip.open(REPO / "data/real/ctgov/lupus_with_results.json.gz"))}
res = {"what": "C7 positive control: prospective extract_trial vs committed P3 tables (Count only)", "tables": {}}
for ep, tab in (("SRI-4", "sri4_table.csv"), ("BICLA", "bicla_table.csv")):
    rows = list(csv.DictReader(open(REPO / "experiments/lumen-bench/sle" / tab)))
    by = {}
    for r in rows:
        by.setdefault((r["nct"], int(r["week"])), []).append(r)
    c = {"committed_rows": len(rows), "same_counts": 0, "same_counts_flagged": 0, "different_counts": [],
         "not_produced": []}
    for (nct, wk), rs in sorted(by.items()):
        tgt = {"endpoint": ep, "week": wk, "controls": [],
               "arms": [{"arm_index": i, "active_label": r["arm"], "control_label": "__none__"} for i, r in enumerate(rs)]}
        out = X.extract_trial(D[nct], tgt)
        got = {x["arm_index"]: x for x in out["rows"]}
        for i, r in enumerate(rs):
            g = got.get(i)
            if g is None:
                why = [u["reason"] for u in out["unscorable"] if u.get("arm_index") == i]
                c["not_produced"].append(f"{nct} wk{wk} {r['arm'][:40]}: {why[:1]}"); continue
            same = (g["r_active"], g["n_active"], g["r_control"], g["n_control"]) == \
                   tuple(int(r[k]) for k in ("r_drug", "n_drug", "r_ctrl", "n_ctrl"))
            if same:
                c["same_counts"] += 1; c["same_counts_flagged"] += bool(g["review"])
            else:
                c["different_counts"].append(f"{nct} wk{wk} {r['arm'][:40]}: got {g['r_active']}/{g['n_active']} vs "
                                             f"{g['r_control']}/{g['n_control']}; committed {r['r_drug']}/{r['n_drug']} vs "
                                             f"{r['r_ctrl']}/{r['n_ctrl']}; review '{g['review']}'")
    res["tables"][tab] = c
provenance.write_once(REPO / "experiments/extract/posctrl_result.json", provenance.stamp(res))
for t, c in res["tables"].items():
    print(t, {k: (v if isinstance(v, int) else len(v)) for k, v in c.items()})
    for x in c["different_counts"] + c["not_produced"]:
        print("  ", x)
