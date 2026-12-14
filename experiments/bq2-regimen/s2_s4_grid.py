"""Round 263, descriptive-only sensitivity on committed bq2_result.json (no new core runs; not a pre-registered test).
Adds the one empirical input LUMEN has: BQ6 (r258) found 64% (33-86%) of non-responders still histologically active,
so the damage-only share S2 = 1 - p_act = 0.36 (0.14-0.67). Declared assumption: S2 patients reach UPCR ratio <= 0.5 with
probability 0 under SOC and under any regimen (damage floor). Active share is split S4 = a * active, S1 = S5 = (1-a)/2 * active.
D1 all-comers; D2 S4-marker design as r255 (Se 0.8 removes 80% of S4; Sp 0.7 keeps 70% of the rest, S2 included);
D3 activity-marker enrichment (keeps 80% of active patients, 30% of damage-only S2): the BQ4 activity-vs-chronicity criterion."""
import json, pathlib
import contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
    from s4_share_sweep import fr, n_arm, mix, BEST
out = {}
for form in BEST:
    f = {k: {t: fr(form, t, k) for t in ("S1", "S4", "S5")} for k in ("SOC", "reg")}
    for k in f: f[k]["S2"] = 0.0
    for s2 in (0.0, 0.14, 0.36, 0.67):
        for a in (0.0, 0.25, 0.5):
            act = 1 - s2
            w1 = {"S2": s2, "S4": a*act, "S1": (1-a)/2*act, "S5": (1-a)/2*act}
            w2 = {"S2": s2*0.7, "S4": a*act*0.2, "S1": (1-a)/2*act*0.7, "S5": (1-a)/2*act*0.7}
            w3 = {"S2": s2*0.3, "S4": a*act*0.8, "S1": (1-a)/2*act*0.8, "S5": (1-a)/2*act*0.8}
            n1 = n_arm(mix(w1, f["reg"]), mix(w1, f["SOC"])); n2 = n_arm(mix(w2, f["reg"]), mix(w2, f["SOC"])); n3 = n_arm(mix(w3, f["reg"]), mix(w3, f["SOC"]))
            out[f"{form}|S2={s2}|S4frac={a}"] = {"D1_n": n1, "D2_n": n2, "D3_n": n3}
import sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2])); from lumen import provenance
pathlib.Path(__file__).with_name("s2_s4_grid.json").write_text(json.dumps(provenance.stamp({"grid": out}), indent=1))
for k, v in out.items(): print(k, v)
