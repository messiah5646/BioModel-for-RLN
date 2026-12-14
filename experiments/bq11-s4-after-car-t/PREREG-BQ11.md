# PREREG-BQ11: does a kidney-locked (S4) loop survive CAR-T? Repeat biopsies after deep B-lineage reset (round 276)

**New value:**
- BQ6 (r258) named the data that would decide the S4 share: "repeat-biopsy activity within serologically quiescent or B-cell-depleted non-responders". It is unavailable after standard therapy.
- After CAR-T, patients are deeply B-cell-depleted and usually serologically quiescent, and several cohorts report repeat biopsies. That is exactly the missing data type.
- Why it matters: audit r255 showed that the BQ2/BQ4-C marker-enrichment designs pay off only if the S4 share is at least 0.25.
- Not a repeat: BQ6 covered standard therapy, and BQ9 counted response, not biopsy activity.

**Declared prior exposure (12b caveat):** while working on BQ9 (r271), I read 2 relevant sources:
- 41612420 (9 repeat biopsies: deposits cleared, "disappearance of cellular crescents")
- 41644365 abstract (biopsies: no B cells, chronic changes dominate)
The primary analysis includes them. A sensitivity analysis excludes them, so it uses sources not seen before this PREREG.

**Question:** among LN patients biopsied again after CAR-T (or another deep B-lineage-depleting cell therapy), what share still has active intrarenal inflammation?

**S4 event (per patient, as the authors report it):** persistent active lesions on the post-therapy biopsy, while peripheral B cells were depleted or serology was in remission. Active lesions mean: endocapillary proliferation, cellular crescents, an NIH activity index of 3 or more, or "persistent active inflammation" in the authors' words. Chronic-only changes, residual deposits without activity, and podocytopathy count as non-events.

**Data (open, PubMed connector only):**
- Case reports are allowed, because each repeat biopsy is a per-patient record.
- Dedupe overlapping reports.
- Searches (fixed):
  - q1 `(CAR-T OR "chimeric antigen receptor") AND lupus AND (biopsy OR "repeat biopsy" OR histolog*)`
  - q2 `"lupus nephritis" AND (CAR OR "T cell engager" OR teclistamab OR blinatumomab) AND (rebiopsy OR "repeat renal biopsy" OR "kidney biopsy")`

**Analysis:** fit_bq11.py, committed with this PREREG. Pooled events / biopsied patients, with an exact 95% Clopper-Pearson CI.

**Verdict rule:**
- UNDERPOWERED: fewer than 15 biopsied patients.
- **S4 SMALL:** upper 95% bound < 0.25. The BQ4-C and S4-marker enrichment designs are deprioritised: BQ2 drops the S4 arm from the design shortlist, and the S4 share stays only as a sensitivity row.
- **S4 SUBSTANTIAL:** lower 95% bound >= 0.25. The BQ4-C marker work is re-prioritised.
- UNRESOLVED: anything else.

**Biases, declared in advance:**
- Repeat biopsies are done more often in responders (protocol biopsies) or in suspected non-responders (for-cause). The direction is unclear.
- CAR-T cohorts are selected.
- A post-CAR-T biopsy is not the same as a biopsy in a standard-therapy non-responder. The result bounds S4 after a full reset, which is the LUMEN definition (an S4 loop is independent of systemic B-lineage input).

**Timing:** harvest no earlier than 1 h + 2 min after this commit (rule 12b).

**Detectability (exact CI upper bounds, before harvest):**
- 0 events: upper bound 0.22 at n 15, 0.17 at n 20.
- 1 event: 0.32 at n 15, 0.25 at n 20, 0.17 at n 30.
- 2 events: 0.32 at n 20, 0.22 at n 30.
- So S4 SMALL needs about 20 or more biopsies with at most 1 event, or 30 with 2.

**Pre-harvest note (round 277, before any BQ11 search; does not change the rule):**
- r273 gives u = S2 + S4 = 0.15 (0.07-0.26). Under LUMEN, S4 does not respond to CAR-T, so S4 <= u, and r273 therefore predicts **S4 SMALL**.
- So BQ11 is a biopsy-based check of a response-based estimate.
- Stakes, computed in experiments/bq2-regimen/u015_split.json along the u line:
  - at u = 0.15, all-comers needs 20-21 per arm, the S4-marker design 13-21, and activity enrichment 13-21, depending on how u splits between S2 and S4;
  - the best design saves at most about 7 patients per arm.
- BQ11 decides which marker to use (activity vs S4). It no longer decides whether a trial is feasible.
