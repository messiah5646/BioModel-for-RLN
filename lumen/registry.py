"""L4 module registry: what LUMEN ships, at which evidence label and n, and what it would take to change that.

A module may produce headline output only if status == 'shipped', which requires a gate verdict of PASS on a
pre-registered held-out test (lumen.gate). Everything else is printed, if at all, as 'not validated'.
Entries copy claude/where-this-stands.md (round 145; slot map round 181 copies the round-175 refresh); they add no
new claims.

SLOTS (F3, round 181) is the L3 map: one entry per slot of the final form (queue rule 14). A slot is
  shipped  it has a shipped module and may name a headline;
  failed   its question was tested and lost to a trivial baseline (or did not beat it); no output beyond a note;
  gated    not tested to a verdict that ships, or not consumed; output, if any, is labelled 'not validated'.
Every slot states an evidence label (rule 3; counts/procedures as 'Count:'/'Procedural:'), n where the label is
Supported/Established (rule 12), and the one condition that would re-open it.
"""
from __future__ import annotations
from dataclasses import dataclass, asdict

STATUSES = ("shipped", "option-emerging", "standalone", "failed", "not-implemented", "supporting")


@dataclass(frozen=True)
class Module:
    name: str
    layer: str
    status: str
    evidence: str          # label + n, as in where-this-stands
    rounds: str
    consumes: str
    produces: str
    reopen_if: str         # the one thing that would change the status

    def __post_init__(self):
        if self.status not in STATUSES:
            raise ValueError(self.status)
        if self.status == "shipped" and "n " not in self.evidence:
            raise ValueError(f"{self.name}: a shipped module must state n (rule 12)")


REGISTRY = [
    Module("drug_effect.pooled_prior", "drug-effect", "shipped",
           "Supported, n 50 trials time-forward (LN 15, SLE 35); beats null; anchoring adds nothing (n 23 SLE trials)",
           "116, 127, 141, 161", "arm counts (resp/sri4/bicla tables)", "log OR + 95% interval + historical base rate of log OR > 0, calibration not shown (time-forward analogue +0.11, 0.80 vs 0.69, CAL1 n 50; P_benefit dropped r161; r168)",
           "W1 prospective scoring (>= 5 frozen SLE trials) under PREREG-W1-SLE"),
    Module("drug_effect.anchor_molecule_target", "drug-effect", "failed",
           "anchor 31% worse than pooled, Supported n 23 trials (SLE); LN missed margin (20 trials)",
           "86, 116", "arm counts", "log OR", "kept only as frozen M3 secondary"),
    Module("drug_effect.early_update", "drug-effect", "option-emerging",
           "IV-MSE 1.77x carry-forward's, Emerging n 7 trials (RT-1); RT-3/RT-4 UNDERPOWERED; settled (rule 8)",
           "112, 127, 136, 141", "early by-arm read-out", "posterior log OR (flag only)",
           "W1 prospective results, >= 5 frozen trials reporting both visits"),
    Module("control_rate", "drug-effect", "not-implemented",
           "meta-regression did not beat pooled: INCONCLUSIVE 1.06x, n 60 trials; LN FAIL 1.17x, n 20; robust MAP prior FAIL (O2, round 154, n 50 trials)",
           "129, 154", "control arms", "none (pooled, not modelled)",
           "W3 prospective scoring of the frozen O2 predictive at n >= 20 (rule 8, POW1), or a new covariate pre-registered against the pooled rate"),
    Module("patient_state.ifn_setpoint", "patient-state", "standalone",
           "IFN set point Supported n 135 placebo patients; only 6-11% better than carry-forward; no consumer; "
           "the only candidate consumer (IFN-stratified drug effect) cannot be tested on open data: power 0.74 < 0.80 "
           "(G3, round 196)",
           "96, 117, 121, 123, 196", "baseline IFN score", "IFN(t)", "a LUMEN module that consumes f(t) before day 90"),
    Module("cell_state.vc1_learned", "cell-state", "failed",
           "LUMEN-JEPA (PCA+MLP) 1.32x worse than population average, 0/11 wins, Emerging n 11",
           "142, 143", "baseline pseudobulk", "month-3 pseudobulk",
           "an open longitudinal sc set with >= 30 patients (W2 watches)"),
    Module("flare", "flare", "not-implemented",
           "baseline BCMA/IFN/SLEDAI do not order time to flare, Supported negative n 39 patients",
           "122", "clinical history", "none (clinical-only)", "new data type"),
    Module("reset_therapy.design_check", "reset-therapy", "supporting",
           "Hypothetical (simulation, no patient data; CURE4 round 174, 200 sims/scenario); open data: cure not identifiable (n 23 patients, current-status; round 173)",
           "163, 173, 174", "planned n and years of drug-free follow-up", "which cure fractions a design can tell from the matched Weibull long remission (criterion R3; closest-fitting Weibull FP > 0.10 at 13/48 separating designs, audit r175), with frailty caveat",
           "per-patient relapse times with >= 10 y follow-up in an open cohort, or a pre-registered frailty-robust criterion (CURE5)"),
    Module("simulate.trial_assurance", "trial-simulator", "supporting",
           "synthetic checks only (10 tests, round 178); assurance retrospective CAL1(b) INCONCLUSIVE, gap -0.005 CI -0.105 to 0.085, n 50 trials",
           "161, 177, 178", "molecule/target, n per arm, table", "observed-OR spread, assurance (labelled not validated), power at user effects, historical success rate H2",
           "AMENDMENT-W3-assurance prospective look at n 50 (then 100) scored W3+W1 trials: PASS -> shipped with n; FAIL -> assurance dropped"),
    Module("mechanistic_core", "mechanistic", "supporting",
           "lost to a 0-1 parameter rule on six observables and harnesses (rounds 50, 53, 61, 78, 82, 83, 85); used for exchangeability and horizons only",
           "50, 53, 61, 78, 82, 83, 85", "parameters", "identifiability verdicts", "beats persistence out-of-sample on levels"),
    Module("intervention.reachability", "intervention", "supporting",
           "Hypothetical (simulation, C8 round 208): reachability and timing of effector classes on the six-state "
           "core; no patient data; the three load-bearing statements (plasma-cell class needs less strength than "
           "CD19, a 1-year-later start loses >= 1/3 of benefit, no activity gate saves >= 10% exposure within 1.25x "
           "damage) hold in 64/64 sampled parameter sets (G5, round 214); the gate statement depends on damage form "
           "(G6, round 218: holds 64/64 linear, 63/64 threshold A_c=0.5x floor, 47/64 convex, 22/64 and 6/64 "
           "threshold A_c=1x/2x floor), so it holds only if damage accrues at low activity; all of this is for "
           "CD19-directed delivery at 0.2/day - G8 (round 222, 40% of max per class): plasma targeting and antibody "
           "clearance behave like CD19 under linear damage (64/64), and activation blocking at 40% of max passes gating "
           "even under linear damage (R4 0/64), but G9 (round 223-224) shows this is strength-specific: under linear "
           "damage gating pays in 64/64 sets at 20% of max, 64/64 at 40% (15/64 with a 1.10x cutoff), 42/64 at 60%, "
           "0/64 at 80%; magnitudes are "
           "reference-point values",
           "208", "effector class + strength + delivery gate",
           "which activity targets an effector class can hold, the strength needed, and the monotone-damage cost of "
           "starting later; never a patient forecast",
           "an open data type that measures the targeted compartment under a stated intervention (e.g. paired "
           "pre/post long-lived-plasma-cell or autoantibody kinetics, n >= 10 patients), pre-registered against "
           "carry-forward"),
]


SLOT_STATUSES = ("shipped", "failed", "gated")
L3_SLOTS = ("drug_effect", "reset_therapy", "simulate", "control_rate", "patient_state", "cell_state", "flare",
            "mechanistic", "intervention")
LABEL_PREFIXES = ("Established", "Supported", "Emerging", "Hypothetical", "Count:", "Procedural:")


@dataclass(frozen=True)
class Slot:
    name: str
    status: str
    label: str             # evidence label first (rule 3), n where Supported/Established (rule 12)
    modules: tuple         # registry modules in this slot; the first is the one the CLI layer reports
    headline: str          # what `lumen` may headline from this slot, or 'none'
    reopen_if: str


SLOTS = [
    Slot("drug_effect", "shipped",
         "Supported, n 50 trials time-forward (LN 15, SLE 35): pooled prior beats null (round 127); no refinement beats it "
         "(O1/O2/O3, n 50 trials each, rounds 151-154); no early rule validated (RT-1 Emerging, n 7 trials); printed "
         "probability not calibrated (CAL1 Supported, n 50 trials); transfer to IgAN untested: too few open trials "
         "(Count: 11 of 15 results-posted IgAN RCTs extractable, 6 scored after burn-in < 8; G2 round 194); transfer to "
         "DKD not shown (INCONCLUSIVE, n 14 trials: IV-MSE 0.53x null, bootstrap CI vs strongest baseline includes 0; G4 round 198)",
         ("drug_effect.pooled_prior", "drug_effect.anchor_molecule_target", "drug_effect.early_update"),
         "pooled-prior log OR with 95% interval (no --early); with --early: NONE",
         "W1 prospective scoring (>= 5 scored frozen trials; gross errors only, POW1); O1/O3 via W3 at n >= 50"),
    Slot("reset_therapy", "gated",
         "Hypothetical (simulation, CURE4 round 174, no patient data); open data cannot identify cure "
         "(Count: 23 patients, current-status, round 173)",
         ("reset_therapy.design_check",), "none",
         "CURE5 frailty-robust criterion (pre-registered simulation), or open per-patient relapse times with >= 10 y follow-up"),
    Slot("simulate", "gated",
         "Procedural: 10 synthetic checks pass (round 178); assurance not validated (retrospective CAL1(b) INCONCLUSIVE, "
         "n 50 trials)",
         ("simulate.trial_assurance",), "none",
         "AMENDMENT-W3-assurance prospective look at n 50 (then 100) scored W3+W1 trials: PASS -> shipped with n; FAIL -> assurance dropped"),
    Slot("control_rate", "failed",
         "Supported, n 50 trials: robust MAP control-rate prior does not beat pooled (O2 FAIL, round 154); covariates "
         "do not beat pooled (RT-2 INCONCLUSIVE 1.06x, Supported n 60 trials; LN FAIL 1.17x, n 20, round 129)",
         ("control_rate",), "none",
         "W3 prospective scoring of the frozen O2 predictive at n >= 20 (rule 8, POW1)"),
    Slot("patient_state", "failed",
         "Supported, n 135 placebo patients (2 trials): blood IFN is a patient set point, only 6-11% better than own-baseline "
         "carry-forward (rounds 117, 120); no LUMEN module consumes it (round 123); no open stratified data to give the "
         "set point a consumer: Count: 5 open trials/pools with response counts by IFN stratum (455 IFN-low patients), "
         "power 0.74 < 0.80 for an interaction ratio of 2 even pooling all doses (G3, round 196)",
         ("patient_state.ifn_setpoint",), "none",
         "a LUMEN module that consumes the set point, pre-registered against carry-forward"),
    Slot("cell_state", "failed",
         "Emerging, n 11 patients: learned virtual-cell predictor 1.32x worse than the population average, 0/11 wins "
         "(VC-1, round 142); transfer from 18 MS anti-CD20/CD19-CAR-T patients did not help: 1.31x worse than the "
         "shrunk population average, 5/23 wins, Emerging n 23 patients (VC-T, round 187)",
         ("cell_state.vc1_learned",), "none",
         "an open longitudinal single-cell lupus set with >= 30 patients (W2 watches)"),
    Slot("flare", "failed",
         "Supported, n 39 patients (34 flares, one cohort): baseline BCMA, IFN6 and SLEDAI do not order time to flare "
         "(round 122); flare stays clinical-only",
         ("flare",), "none", "a new data type (e.g. open longitudinal urine or kidney data)"),
    Slot("intervention", "gated",
         "Hypothetical (simulation, C8 round 208, no patient data): structural reachability of effector classes on "
         "the six-state core - which activity targets an effector class can hold at any strength, and the "
         "monotone-damage cost of starting later; robust across 64 sampled parameter sets (G5, round 214: R1, R3, "
         "R4 hold in 64/64; Count: sets, not patients); the gated-delivery verdict (R4) depends on damage form: "
         "G6 (round 218) un-parks gated delivery as worth it only if LN damage accrues above an activity threshold "
         "near or above the untreated floor (R4 holds 22/64 at A_c=1x, 6/64 at 2x; 64/64 linear); G8 (round 222) "
         "finds the same for every effector class at 40% of max (R4 < 90% under a threshold form for plasma, "
         "activation-block and antibody-clearance), and activation blocking at weak strength (20-40% of max) passes gating even "
         "under linear damage, not at 60-80% (G9, round 224); with a lagged activity readout (G10, round 227) "
         "gating still pays at a 91-day lag when the damage threshold is 2x the floor (cd19 50/64, plasma 23/64 "
         "sets) but mostly not at 1x (cd19 2/64, plasma 0/64); which damage form is true for human LN is untested; "
         "combinations (G12, round 236, 6 class pairs at 40% of max): every pair beats its better single class in "
         "64/64 sets, but no pair is synergistic on 104-week damage (Bliss, margin 0.02; additive or mixed under "
         "linear damage; under threshold damage at 1x the floor CD19 depletion + activation block is sub-additive, "
         "62/64)",
         ("intervention.reachability",), "none",
         "an open data type measuring the targeted compartment under a stated intervention (n >= 10 patients), "
         "pre-registered against carry-forward; until then the layer is structural only and may not headline"),
    Slot("mechanistic", "failed",
         "Count: lost to a 0-1 parameter rule on six observables and harnesses (rounds 50, 53, 61, 78, 82, 83, 85); "
         "kept only to choose exchangeable evidence and read-out horizons, no numeric output",
         ("mechanistic_core",), "none",
         "beats persistence out-of-sample on levels in a pre-registered test"),
]


def status_of(name: str) -> str:
    """Status of a module, or of a slot's reporting (first) module when given a slot / CLI layer name."""
    for m in REGISTRY:
        if m.name == name:
            return m.status
    for s in SLOTS:
        if s.name == name:
            return status_of(s.modules[0])
    raise KeyError(name)


def final_form_ok() -> list:
    """Problems that stop the rule-14 final-form condition ('every L3 slot shipped, failed or gated with a re-open
    condition'); [] when it holds."""
    probs, mods = [], {m.name: m for m in REGISTRY}
    names = [s.name for s in SLOTS]
    for want in L3_SLOTS:
        if names.count(want) != 1:
            probs.append(f"slot {want}: present {names.count(want)} times")
    owned = [m for s in SLOTS for m in s.modules]
    for m in mods:
        if owned.count(m) != 1:
            probs.append(f"module {m}: in {owned.count(m)} slots")
    for s in SLOTS:
        if s.status not in SLOT_STATUSES:
            probs.append(f"{s.name}: status {s.status}")
        if not s.label.startswith(LABEL_PREFIXES):
            probs.append(f"{s.name}: no evidence label")
        if s.label.startswith(("Supported", "Established")) and "n " not in s.label:
            probs.append(f"{s.name}: Supported/Established without n")
        if not s.reopen_if.strip():
            probs.append(f"{s.name}: no re-open condition")
        unknown = [m for m in s.modules if m not in mods]
        if unknown or not s.modules:
            probs.append(f"{s.name}: modules {unknown or 'none'}")
            continue
        if (s.status == "shipped") != any(mods[m].status == "shipped" for m in s.modules):
            probs.append(f"{s.name}: slot status disagrees with module statuses")
        if s.status != "shipped" and s.headline != "none":
            probs.append(f"{s.name}: headline from a slot that is not shipped")
    return probs


def status_map() -> str:
    """`lumen status`: the L3 map as plain text."""
    lines = ["LUMEN L3 map (queue rule 14). Only 'shipped' slots may headline. Research and simulation only.", ""]
    for s in SLOTS:
        lines += [f"{s.name:<14} {s.status.upper()}",
                  f"  evidence : {s.label}",
                  f"  headline : {s.headline}",
                  f"  modules  : " + ", ".join(f"{m} ({status_of(m)})" for m in s.modules),
                  f"  re-open  : {s.reopen_if}", ""]
    p = final_form_ok()
    lines.append("final-form map check: " + ("OK, every slot shipped, failed or gated with a re-open condition"
                                             if not p else "PROBLEMS: " + "; ".join(p)))
    return "\n".join(lines)


def shipped():
    return [m for m in REGISTRY if m.status == "shipped"]


def as_table():
    return [asdict(m) for m in REGISTRY]


def as_json():
    return {"slots": [asdict(s) for s in SLOTS], "modules": as_table(), "final_form_problems": final_form_ok()}
