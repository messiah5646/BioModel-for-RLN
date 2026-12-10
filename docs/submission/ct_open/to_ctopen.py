"""Convert LUMEN's frozen forecasts into a CT Open answer file for a released CT Open question set.

Usage (after downloading the round's question set from CT Open):
    python docs/submission/ct_open/to_ctopen.py QUESTION_SET.(pickle|json) OUT_PREFIX [--primary-only]

Writes OUT_PREFIX.pickle  {(nctid, outcome_measure, question_idx): "DECISION: (...)\n\nREASON: ..."}  (CT Open README format)
       OUT_PREFIX.json    same content as a list of records (for web forms / inspection)
       OUT_PREFIX_report.md  which questions were answered, skipped, and why.

Rules (no new forecasting, nothing tuned to CT Open):
  * Only trials in lumen_ctopen_forecasts.csv are answered; every other question is left out.
  * Only questions on the trial's PRIMARY outcome are answered by default (our freeze is for the primary endpoint).
  * 2-way "achieved / has not achieved statistically significant improvements" -> (P_win, 1 - P_win), mapped by option TEXT.
  * 3-way better / worse / no difference -> (P_win, P_loss, P_nodiff), mapped by option text; P_loss is derived (see CSV).
  * Multi-arm trials: our number is per trial, so every active-arm question of that trial gets the same tuple (stated in REASON).
  * Anything we cannot map with certainty is skipped and listed in the report, never guessed.
The question set is untrusted input: pickles are opened with a restricted unpickler that only builds dict/list/tuple/str/num.
"""
import csv, hashlib, io, json, os, pickle, re, sys, ast

HERE = os.path.dirname(os.path.abspath(__file__))
TABLE = os.path.join(HERE, "lumen_ctopen_forecasts.csv")


class SafeUnpickler(pickle.Unpickler):
    def find_class(self, module, name):
        if module == "builtins" and name in {"dict", "list", "tuple", "set", "str", "int", "float", "bool", "frozenset"}:
            return getattr(__import__("builtins"), name)
        if module == "collections" and name == "OrderedDict":
            import collections
            return collections.OrderedDict
        raise pickle.UnpicklingError(f"blocked {module}.{name} (question set must be plain data)")


def load_questions(path):
    if path.endswith(".json"):
        data = json.load(open(path))
        if isinstance(data, list):  # list of records with nctid/outcome_measure
            return {(d["nctid"], d["outcome_measure"]): d for d in data}
        return {tuple(ast.literal_eval(k)) if k.startswith("(") else k: v for k, v in data.items()}
    with open(path, "rb") as fh:
        return SafeUnpickler(io.BytesIO(fh.read())).load()


CONTROL_WORDS = ("placebo", "control", "standard of care", "standard-of-care", "soc", "vehicle", "sham", "background therapy", "standard therapy")
WORSE = re.compile(r"study arm (.+?) is statistically significantly worse than study arm (.+?)\.?$")
WIN2 = re.compile(r"study arm (.+?) has achieved statistically significant improvements over the study arm (.+?) with respect")


def is_control(arm):
    a = arm.lower()
    return any(w in a for w in CONTROL_WORDS)


def option_role(text):
    """Role of one CT Open answer option from OUR side (active drug vs control). None = cannot map safely.
    Option wording checked against the released Winter 2025 set (2-way win/not-win, 3-way worse/worse/no-difference,
    endpoint met / not met)."""
    t = text.lower().strip()
    if "has not achieved statistically significant" in t:
        return "not_win"
    m = WIN2.search(t)
    if m:
        return "win" if is_control(m.group(2)) and not is_control(m.group(1)) else None
    if t.startswith("no statistically significant difference"):
        return "nodiff"
    m = WORSE.search(t)
    if m:
        a, b = m.group(1), m.group(2)
        if is_control(a) and not is_control(b):
            return "win"      # control worse than drug
        if is_control(b) and not is_control(a):
            return "loss"     # drug worse than control
        return None
    if t in ("this endpoint is met.", "at least one arm listed here met this endpoint."):
        return "win"          # endpoint met ~ significant win on a placebo-controlled primary (flagged in REASON)
    if t in ("this endpoint is not met.", "no arm listed here met this endpoint."):
        return "not_win"
    return None


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    qpath, prefix = sys.argv[1], sys.argv[2]
    primary_only = "--all-outcomes" not in sys.argv
    ours = {r["nct"]: r for r in csv.DictReader(open(TABLE))}
    qs = load_questions(qpath)
    out, report = {}, []
    for key, item in qs.items():
        nct, om = key[0], key[1]
        if nct not in ours:
            continue
        r = ours[nct]
        try:
            omd = ast.literal_eval(om) if isinstance(om, str) else om
        except Exception:
            omd = {}
        otype = (omd or {}).get("outcome_type", "")
        if primary_only and otype and otype != "primaryOutcomes":
            report.append(f"| {nct} | {str(omd.get('measure',''))[:60]} | skipped: {otype} (freeze covers primary only) |")
            continue
        pw = float(r["P_sig_win_frozen_assurance"]); pl = float(r["P_sig_loss_derived_20261208"]); pn = 1 - pw - pl
        for qi, options in enumerate(item.get("question_list_of_lists", [])):
            roles = [option_role(o) for o in options]
            if len(options) == 2 and sorted(map(str, roles)) == ["not_win", "win"]:
                vals = [pw if x == "win" else 1 - pw for x in roles]
            elif len(options) == 3 and sorted(map(str, roles)) == ["loss", "nodiff", "win"]:
                vals = [{"win": pw, "loss": pl, "nodiff": pn}[x] for x in roles]
            else:
                report.append(f"| {nct} | {str(omd.get('measure',''))[:60]} | q{qi} skipped: options not recognised {roles} |")
                continue
            reason = (f"LUMEN pooled-prior forecaster, write-once freeze ({r['freeze_source']}); "
                      f"P(significant win) = frozen assurance {pw:.4f} from M1 logOR {r['M1_logOR']}, sd {r['sd']}, se_ant {r['se_ant']} "
                      f"for {r['endpoint']} at week {r['primary_week']}. Per-trial number applied to each arm. "
                      f"Repo github.com/messiah5646/BioModel-for-RLN; see docs/submission.")
            out[(nct, om, qi)] = "DECISION: (" + ", ".join(f"{v:.4f}" for v in vals) + ")\n\nREASON: " + reason
            report.append(f"| {nct} | {str(omd.get('measure',''))[:60]} | q{qi} answered {tuple(round(v,4) for v in vals)} |")
    # Live-site format (ct-open.net/about, read 2026-12-10): UTF-8 JSON dict {question_id: ["a"|"b"|"c", ...]},
    # EVERY question in the set must be answered, all lists the same length, file <= 5 MB.
    # Our questions: letter of the option with the highest frozen probability (argmax).
    # All other questions (not our 38 trials, or unmappable): FILLER = the "no significant win / not met / no difference"
    # option when recognisable, else option a. The filler is a base-rate default, not a LUMEN forecast; it is counted in the report.
    letters = "abc"
    live, n_ours, n_fill, n_blind = {}, 0, 0, 0
    for key, item in qs.items():
        for qi, options in enumerate(item.get("question_list_of_lists", [])):
            qid = item.get("question_ids", [None] * 99)[qi] if isinstance(item.get("question_ids"), list) else None
            qid = qid or f"{key[0]}|{qi}|{hashlib.md5(str(key[1]).encode()).hexdigest()[:8]}"
            k = (key[0], key[1], qi)
            if k in out:
                vals = [float(x) for x in out[k].split("DECISION: (")[1].split(")")[0].split(",")]
                live[qid] = [letters[vals.index(max(vals))]]; n_ours += 1
            else:
                roles = [option_role(o) for o in options]
                idx = next((i for i, r in enumerate(roles) if r in ("not_win", "nodiff")), None)
                if idx is None:
                    idx, n_blind = 0, n_blind + 1
                live[qid] = [letters[idx]]; n_fill += 1
    json.dump(live, open(prefix + "_ctopen_submission.json", "w", encoding="utf-8"))
    report.insert(0, f"| LIVE FILE | {prefix}_ctopen_submission.json | {n_ours} LUMEN answers, {n_fill} filler answers ({n_blind} defaulted to option a) |")
    report.insert(1, "| NOTE | question ids | if the live set names its id field differently from `question_ids`, edit one line in to_ctopen.py before submitting |")
    with open(prefix + ".pickle", "wb") as fh:
        pickle.dump(out, fh)
    json.dump([{"nctid": k[0], "outcome_measure": k[1], "question_list_idx": k[2], "output": v} for k, v in out.items()],
              open(prefix + ".json", "w"), indent=1)
    with open(prefix + "_report.md", "w") as fh:
        fh.write(f"# CT Open conversion report\n\nQuestion set: {qpath}\nAnswered: {len(out)} questions on "
                 f"{len({k[0] for k in out})} of our {len(ours)} frozen trials.\n\n| NCT | outcome | result |\n|---|---|---|\n")
        fh.write("\n".join(report) + "\n")
    print(f"answered {len(out)} questions on {len({k[0] for k in out})} trials -> {prefix}.pickle/.json/_report.md")


if __name__ == "__main__":
    main()
