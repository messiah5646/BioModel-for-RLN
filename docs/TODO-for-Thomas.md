- 2026-12-09 (r295): Review whether LUMEN's built-in flare decay (untreated patients improve on their own) matches what you see clinically in placebo arms. It decides how the model's drug effects should be read.
- 2026-12-09 (r301): DECISION NEEDED: two pre-registered checks (n 219, then 287; 300 needed) both find real placebo+SOC arms at 47-51% kidney response vs LUMEN's 72%. Recalibrate the model's standard-care strength now (s_inf about 0.5; roughly doubles model drug effects at week 52) or wait for full-text data? Default: wait. (r304: the regimen rankings are unaffected either way; only trial sizes change, about 2.5x smaller if recalibrated.) **r308: answered by test. Recalibration alone does not validate (rescue prediction unchanged), so no action is needed from T.**

- 2026-12-18 (round 387): the Clinical Trials connector cannot replace scripts/provenance/fetch.sh for the W3/G1 registry pipeline (NOT-EQUIVALENT: 5 of 15 fields absent from the search payload; the registry first-posted date is absent from every connector path). The W3 re-pull, the batch-K freeze and the G1 batch freezes stay blocked until clinicaltrials.gov egress is allowed from the cloud shell. Nothing for you to do unless you want to open that host; the weekly results check through the connector keeps running.

## 2026-12-20 (round 417) — the reportability screen removes every lupus-nephritis trial

Round 412 measured that a lupus trial with an industry lead sponsor and at least one US site posts results 86% of the
time (93/108) against 55% unscreened (126/231). Round 414 pre-registered that as rule 8 of the W3 screen, for new
batches only, and round 417 implemented it with the test written first and the old screen reproduced byte-identically.

Then the cost came out larger than the amendment's own warning. Applied to the committed 2026-11-28 universe, rule 8
cuts the candidate pool from **22 trials to 5**, and **all four lupus-nephritis candidates are cut**
(NCT07678203, NCT07340463, NCT03673748, NCT07937501). No trial failed on a missing sponsor field, so the cut is real
and not a data artefact. Round 415 found the same thing from the other side: only 17 of the 39 already-frozen trials
have a US site at all.

**The decision, which is yours and not a screening parameter.** On today's registrations the project can have a
prospective record that is scorable, or one that is about refractory LN. Not both.

- **(a) Keep rule 8 on** — the pre-registered default, in force now. Future batches are small, SLE-weighted and much
  more likely to report. The LN forecaster's prospective test becomes a test on SLE trials, which must be said plainly
  in the preprint.
- **(b) Turn rule 8 off for renal trials** — keep coverage of the LN landscape, accept that most of those trials will
  never post arm-level results, and accept that the prospective record may stay unscorable into the 2030s.
- **(c) Split the record** — screened and unscreened batches tracked and reported separately, never pooled. More
  bookkeeping, and the unscreened half still may never score.

The loop will not change this on its own: reversing a pre-registered rule because its measured cost was unwelcome is
exactly the fitting the amendment forbade. Until you say otherwise, rule 8 stays on.

