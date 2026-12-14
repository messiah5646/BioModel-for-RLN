"""Round 277, descriptive (no new outcome data): trial sizes along r273's u = S2 + S4 = 0.15 line, splitting u between
damage-only (S2) and kidney-locked (S4). Same machinery and design assumptions as s2_s4_grid.py (r263)."""
import json, pathlib, contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
    from s4_share_sweep import fr, n_arm, mix, BEST
out = {}
for form in BEST:
    f = {k: {t: fr(form, t, k) for t in ("S1", "S4", "S5")} for k in ("SOC", "reg")}
    for k in f: f[k]["S2"] = 0.0
    for u in (0.07, 0.15, 0.26):
        for share4 in (0.0, 0.5, 1.0):                 # fraction of u that is S4
            s2 = u*(1-share4); s4 = u*share4; act = 1 - s2 - s4
            w = lambda kS2, kS4, kA: {"S2": s2*kS2, "S4": s4*kS4, "S1": act/2*kA, "S5": act/2*kA}
            n = [n_arm(mix(x, f["reg"]), mix(x, f["SOC"])) for x in (w(1, 1, 1), w(.7, .2, .7), w(.3, .8, .8))]
            out[f"{form}|u={u}|S4share={share4}"] = dict(S2=round(s2, 3), S4=round(s4, 3), D1_n=n[0], D2_n=n[1], D3_n=n[2])
pathlib.Path(__file__).with_name("u015_split.json").write_text(json.dumps(out, indent=1))
for k, v in out.items(): print(k, v)
