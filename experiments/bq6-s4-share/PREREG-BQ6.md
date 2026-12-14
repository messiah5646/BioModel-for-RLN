# PREREG-BQ6: how common is the kidney-locked (S4) type among non-responding LN? (round 256)

**New value:** audit r255 showed BQ2 "stratify first" and the BQ4 marker payoff hinge on one unmeasured number, the S4 share
(marker halves trial n only at S4 share >= 0.25-0.3; at 0 an all-comers trial needs ~10/arm). No round has estimated it
(grep: repeat/protocol biopsy appears only in BQ1's per-patient rule, n 6, and the BQ4 evidence pack, which is about urine
markers). BQ6 uses a different, larger open literature: repeat kidney biopsy in clinical non-responders.

## Question and competing explanations
Among LN patients with persistent proteinuria after induction, what fraction show ongoing histological activity on a repeat
biopsy (S4 or incomplete systemic control, S1/S5) versus chronic damage only (S2)?
- p_act = fraction with activity (NIH AI >= 2, or authors' "active lesions"/"persistent activity"). Because standard induction
  does not guarantee systemic control, p_act is an UPPER BOUND on the S4 share.
- p_act_q = the same fraction restricted to patients reported as serologically quiescent (normal C3/C4 and anti-dsDNA) at the
  repeat biopsy: the closest open proxy for S4 itself (local activity despite systemic control).

## Data (open only; harvest starts >= 1 h after this push, rule 12b)
PubMed via the connector (abstracts; open PMC full text where the connector returns it). Queries fixed now:
1. "lupus nephritis" AND ("repeat biopsy" OR "repeat renal biopsy" OR "protocol biopsy" OR "second biopsy" OR "rebiopsy")
2. "lupus nephritis" AND ("persistent proteinuria" OR "non-responders" OR refractory) AND biopsy AND (activity OR chronicity)
Inclusion: >= 5 patients with persistent proteinuria (>= 0.5 g/g or authors' non-response/partial response) at a repeat
biopsy >= 6 months after induction start, with the number showing activity reported. One row per study (largest cohort if
overlapping). Exclusion: biopsies only in complete responders; flare biopsies; paediatric-only mixed with adults inseparably.

## Analysis (fixed now)
Random-effects logit pool (DerSimonian-Laird) of p_act with 95% CI; same for p_act_q where >= 2 studies report it; also
the chronicity-only fraction (S2 share). Sensitivity: exclude studies with < 10 non-responders; AI >= 2 vs authors' label.

## Decision rule
- Fewer than 3 studies or < 40 non-responders in total -> UNDERPOWERED (S4 share stays the key unknown).
- Upper 95% CI of p_act < 0.25 -> S4 share < 0.25: BQ2 verdict changes to "all-comers; a type marker does not pay" and
  BQ4-C is downgraded (marker gain <= ~1/3 of n).
- Lower 95% CI of p_act_q >= 0.25 (>= 2 studies) -> "stratify first" stands, now with an empirical S4 share (Emerging, n).
- Otherwise -> UNRESOLVED: report the bound; BQ2/BQ4-C stay conditional.
Labels: Emerging at most (observational, non-randomised, selection into rebiopsy). Not clinical guidance.

## Synthesis
One line in BIG-QUESTIONS (BQ6), DISCOVERY-REGISTRY (H-04/H-10 and BQ4 line), and the r255 sweep table read at the estimate.
