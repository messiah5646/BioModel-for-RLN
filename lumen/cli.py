"""lumen CLI.
  lumen forecast MOLECULE TARGET [--table ln|sri4|bicla] [--early WEEK R_DRUG N_DRUG R_CTRL N_CTRL] [--anchor] [--holdout TRIAL]
  lumen reset-check N YEARS [--data exact|current-status]   can a single-arm reset study tell cure from long remission (simulation)
  lumen simulate MOLECULE TARGET --n-per-arm N [--table ln|sri4|bicla] [--effects E ...] [--sims S] [--seed K]
                      fast-forward a planned two-arm trial: observed-OR spread, assurance (not validated), power
  lumen control [--modality M ...] [--targets T ...] [--harm off|cumulative|reversible] [--json]   structural reachability of effector classes on the
  lumen control --gate-check --modality M [--strength S] [--damage-form linear|threshold|convex] [--ac-mult K] [--delay D] [--json]   R4 gate study on the reference set (G6-G10; Hypothetical)
                      six-state core (simulation, Hypothetical, never a headline): which activity targets an
                      effector class can hold at any strength, and the damage cost of starting later
  lumen status [--json]  the L3 map: each slot shipped / failed / gated, evidence label + n, re-open condition
  lumen verify        md5 of every frozen input
  lumen gates [--json] [--save]  re-open gate watcher: which CT.gov-countable re-open conditions are crossed
                      (registry status/design fields only; no outcome values). --save writes experiments/gates/gates_DATE.json
  lumen gates --eta [--raw DIR] [--json] [--save]  when each frozen-set gate can plausibly cross (KM of lupus
                      completion->results lag, status fields only; optimistic). --raw reads committed fetch.sh pages
  lumen score rec1|g1 --arms CSV [--json] [--save OUT_JSON]  pre-committed prospective scorer (PREREG-REC1 s6-s9,
                      PREREG-G1 s7-s8) on an extracted arm-count table; --save writes a write-once stamped result
  lumen score w1ln|w1sle --arms CSV [--json] [--save OUT_JSON]  pre-committed IV-MSE scorer (PREREG-W1-2026-11-21
                      scoring rule, PREREG-W1-SLE s5-s10); arm CSV adds endpoint, week [, visit_role, results_first_posted]
  lumen extract w1ln|w1sle|rec1|w3|g1 --raw CTGOV_JSON [--json] [--save OUT_CSV]  pre-committed CT.gov results ->
                      arm CSV for `lumen score` (committed rules; flagged rows in column review); --save writes the CSV
                      and OUT.report.json write-once. No network: --raw is a local fetch.sh download
Research and simulation only. Not clinical guidance.
"""
from __future__ import annotations
import argparse, json, sys
from .layers import drug_effect, reset_therapy, simulate, intervention
from . import registry, provenance, gates, repro, gate_eta, score, score_w1, extract


def main(argv=None):
    ap = argparse.ArgumentParser(prog="lumen")
    sub = ap.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("forecast")
    f.add_argument("molecule"); f.add_argument("target")
    f.add_argument("--table", default="ln", choices=sorted(drug_effect.TABLES))
    f.add_argument("--holdout"); f.add_argument("--anchor", action="store_true")
    f.add_argument("--early", nargs=5, type=float, metavar=("WEEK", "R_DRUG", "N_DRUG", "R_CTRL", "N_CTRL"))
    f.add_argument("--use-early-update", action="store_true")
    r = sub.add_parser("reset-check")
    r.add_argument("n", type=int); r.add_argument("years", type=float)
    r.add_argument("--data", default="exact", choices=("exact", "current-status"))
    s = sub.add_parser("simulate")
    s.add_argument("molecule"); s.add_argument("target")
    s.add_argument("--n-per-arm", type=int, required=True)
    s.add_argument("--table", default="ln", choices=sorted(drug_effect.TABLES))
    s.add_argument("--effects", nargs="+", type=float)
    s.add_argument("--sims", type=int, default=20000); s.add_argument("--seed", type=int, default=20261128)
    ct = sub.add_parser("control")
    ct.add_argument("--modality", nargs="+", default=list(intervention.MODALITIES))
    ct.add_argument("--targets", nargs="+", type=float, default=[0.5, 0.3, 0.1])
    ct.add_argument("--json", action="store_true")
    ct.add_argument("--harm", default="off", choices=("off", "cumulative", "reversible"))
    ct.add_argument("--gate-check", action="store_true", help="R4 gate study (G6-G10) for the first --modality")
    ct.add_argument("--strength", type=float, default=0.2)
    ct.add_argument("--damage-form", default="linear", choices=("linear", "threshold", "convex"))
    ct.add_argument("--ac-mult", type=float, default=1.0)
    ct.add_argument("--delay", type=float, default=0.0)
    st = sub.add_parser("status"); st.add_argument("--json", action="store_true")
    sub.add_parser("verify")
    g = sub.add_parser("gates"); g.add_argument("--json", action="store_true"); g.add_argument("--save", action="store_true")
    g.add_argument("--eta", action="store_true"); g.add_argument("--raw")
    rp = sub.add_parser("repro"); rp.add_argument("--json", action="store_true"); rp.add_argument("--save", action="store_true")
    rp.add_argument("--ref", default="HEAD"); rp.add_argument("--only", nargs="*")
    sc = sub.add_parser("score"); sc.add_argument("which", choices=("rec1", "g1", "w1ln", "w1sle"))
    sc.add_argument("--arms", required=True); sc.add_argument("--json", action="store_true")
    sc.add_argument("--save", metavar="OUT_JSON")
    ex = sub.add_parser("extract"); ex.add_argument("which", choices=extract.SETS)
    ex.add_argument("--raw", required=True); ex.add_argument("--json", action="store_true")
    ex.add_argument("--save", metavar="OUT_CSV")
    x = ap.parse_args(argv)
    if x.cmd == "forecast":
        out = drug_effect.forecast(x.molecule, x.target, x.table, x.early, x.holdout, x.anchor, x.use_early_update)
    elif x.cmd == "reset-check":
        out = reset_therapy.check(x.n, x.years, x.data)
    elif x.cmd == "simulate":
        out = simulate.run(x.molecule, x.target, x.n_per_arm, x.table, x.effects, x.sims, x.seed)
    elif x.cmd == "control":
        if x.gate_check:
            r = intervention.gate_check(x.modality[0], x.strength, x.damage_form, x.ac_mult, x.delay)
            print(json.dumps(r, indent=1) if x.json else intervention.gate_check_text(r))
            return 0
        rep = intervention.report(modalities=tuple(x.modality), targets=tuple(x.targets))
        if x.harm != "off":
            from .layers import harm
            rep = harm.annotate(rep, x.harm)
        if not x.json:
            txt = intervention.text(rep)
            if x.harm != "off":
                txt += "\n" + "\n".join(harm.text_lines(rep))
            print(txt); return 0
        out = rep
    elif x.cmd == "status":
        if not x.json:
            print(registry.status_map())
            return 0 if not registry.final_form_ok() else 1
        out = registry.as_json()
    elif x.cmd == "gates" and x.eta:
        rep = gate_eta.run(x.raw)
        if x.save:
            d = provenance.REPO / "experiments" / "gates"; d.mkdir(exist_ok=True)
            provenance.write_once(d / f"eta_{rep['today']}.json", provenance.stamp(rep))
        if not x.json:
            print(gate_eta.text(rep)); return 0
        out = rep
    elif x.cmd == "gates":
        rep = gates.report()
        if x.save:
            d = provenance.REPO / "experiments" / "gates"; d.mkdir(exist_ok=True)
            provenance.write_once(d / f"gates_{rep['checked_utc'][:10]}.json", provenance.stamp(rep))
        if not x.json:
            print(gates.text(rep)); return 0
        out = rep
    elif x.cmd == "score" and x.which in ("w1ln", "w1sle"):
        arms = score_w1.read_arms(x.arms)
        rep = score_w1.score_w1ln(arms) if x.which == "w1ln" else score_w1.score_w1sle(arms)
        rep["arms_csv"] = x.arms; rep["arms_md5"] = provenance.md5(x.arms)
        if x.save:
            provenance.write_once(x.save, provenance.stamp(rep, prereg=rep["prereg"].split(" ")[0]))
        if not x.json:
            print(score_w1.text(rep)); return 0
        out = rep
    elif x.cmd == "score":
        arms = score.read_arms(x.arms)
        rep = score.score_rec1(arms) if x.which == "rec1" else score.score_g1(arms)
        rep["arms_csv"] = x.arms; rep["arms_md5"] = provenance.md5(x.arms)
        if x.save:
            pre = "experiments/lumen-v3/PREREG-REC1.md" if x.which == "rec1" else "experiments/g1-reasoning/PREREG-G1.md"
            provenance.write_once(x.save, provenance.stamp(rep, prereg=pre))
        if not x.json:
            print(score.text(rep, x.which)); return 0
        out = rep
    elif x.cmd == "extract":
        rep = extract.extract_set(x.which, x.raw)
        if x.save:
            import pathlib
            outp = pathlib.Path(x.save)
            provenance.write_once_text(outp, extract.rows_csv(rep["rows"]))
            provenance.write_once(outp.with_name(outp.stem + ".report.json"), provenance.stamp(rep))
        if not x.json:
            print(extract.text(rep)); return 0
        out = rep
    elif x.cmd == "repro":
        rep = repro.report(ref=x.ref, only=x.only)
        if x.save:
            d = provenance.REPO / "experiments" / "repro"; d.mkdir(exist_ok=True)
            provenance.write_once(d / f"repro_{rep['checked_utc'][:10]}_{rep['ref'][:7]}.json", provenance.stamp(rep))
        if not x.json:
            print(repro.text(rep)); return 0 if rep["n_fail"] == 0 else 1
        out = rep
    else:
        out = provenance.verify_all()
    json.dump(out, sys.stdout, indent=1); print()
    return 0 if x.cmd != "verify" or all(out.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
