# PREREG-G11: does published LN evidence show graded or flat kidney risk in the low-proteinuria range?

Round 231, 2026-12-08, written and pushed BEFORE the search below is run. Analysis in a later run, >= 1 h after this push
(rule 12b). Triggered by T (live, 2026-12-08 04:26 UTC: "use as much as credits and do research till then"); the queue was empty.

## 1. Decision at stake
Gated delivery is UN-PARKED but only if LN damage accrues above an activity threshold (G6/G8/G10), and a direct shape test
needs ~2,000-4,000 patients (C11). Published LN cohorts may still say which way the evidence leans: if long-term kidney risk
keeps falling across low proteinuria levels (below ~0.8 g/day), that favours a no-threshold (linear-like) damage form; if risk
is flat across the low levels and rises only above them, that favours a threshold form.
- **LEANS-LINEAR** -> ledger/registry: "published LN evidence leans against a damage threshold (Emerging, n sources/patients);
  gated delivery stays un-parked but its prior is weak".
- **LEANS-THRESHOLD** -> "published LN evidence is compatible with a damage threshold near X g/day (Emerging, n)".
- **UNINFORMATIVE** -> no change; ledger records the count.

## 2. Search (PubMed connector only; fixed now)
1. `lupus nephritis proteinuria kidney survival`
2. `lupus nephritis proteinuria eGFR decline`
3. `lupus nephritis complete renal response long-term outcome`
4. `lupus nephritis proteinuria trajectory`
5. `lupus nephritis partial response kidney outcome`
Date 2000-2026, up to 40 results each, sorted by relevance. Plus the 16 PMIDs already screened in round 219 (COUNT-RESULT.md).

## 3. Eligibility (from abstract; open full text via the PubMed connector only if the abstract says the needed comparison exists)
LN patients (any age); proteinuria (or UPCR) at a landmark 3-24 months after induction, or time-averaged; long-term kidney outcome
(eGFR decline >= 30/40%, doubling of creatinine, CKD stage 3+, ESKD, or eGFR slope); AND a comparison that resolves the LOW range:
either >= 2 categories both below 0.8 g/day (e.g. < 0.3 vs 0.3-0.8, or < 0.5 vs 0.5-0.8) with outcome per category, or a
continuous model (spline / per-unit) with an explicit statement about the shape below 0.8 g/day, or complete vs partial response
where both groups are below 0.8 g/day at the landmark... (CR vs PR comparisons whose PR group spans > 0.8 g/day are NOT eligible).

## 4. Classification per eligible source (fixed now)
- **graded**: risk is lower in the lowest low-range category than in the next one (HR/OR/event rate in the stated direction,
  as reported by the authors; significance not required but recorded), or the authors state risk keeps falling / no safe threshold.
- **flat**: authors report no difference between the low-range categories, or a model with a plateau below a cut-off.
- **unclear**: anything else.
Recorded: PMID, DOI, n, landmark, categories, outcome, class, quote of <= 25 words. Two passes; disagreements -> unclear.

## 5. Decision rule (fixed now)
- Fewer than 3 classifiable (graded or flat) sources, or total n < 300 across them -> **UNINFORMATIVE**.
- Otherwise LEANS-LINEAR if graded >= 2/3 of classifiable sources; LEANS-THRESHOLD if flat >= 2/3; else UNINFORMATIVE.
Label ceiling: Emerging (observational, published summaries, proteinuria is a marker of activity AND damage, not the model's A).

## 6. Prior exposure (disclosed)
Round 219 read 16 abstracts, including PMID 42047336 (AMP LN, n 172), whose abstract says lower 12-month proteinuria levels had
better outcomes and that no single threshold ensured protection. So this test is 12b-timed, not blind. Sensitivity: the verdict
is also reported without 42047336.

## 7. Trivial baseline
"No evidence either way" (UNINFORMATIVE) is the default unless the rule above is met.

## 8. What this cannot tell
Causality; whether proteinuria tracks the model's immune activity A or damage itself; anything about non-LN kidney disease.

## New value (rule 9c, added 2026-12-08 before analysis; descriptive-only, does not restart the 1-h clock)
G6-G10 showed gated delivery pays only under threshold damage, and C11 showed a direct test needs ~2,000-4,000 patients (not open). Round 219 only counted how many papers address damage shape. G11 is the first check of which direction published low-range (<0.8 g/day) outcome data point, so it can move the ledger's gated-delivery prior; no existing item does this.
