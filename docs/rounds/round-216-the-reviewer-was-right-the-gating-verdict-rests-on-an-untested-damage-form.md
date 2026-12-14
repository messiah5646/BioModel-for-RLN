# Round 216: the reviewer was right - the gating verdict rests on an untested damage form, so gated delivery is now parked "conditional on damage form"

Scheduled run 2026-12-07 13:24 UTC. Items: R-20261207-1 (REVIEWER FLAG, PRIORITY) and R-20261207-2 (reviewer minor,
wording only), from claude/REVIEW-2026-12-07.md.

**Decision this can change:** the stated reason gated delivery is parked. It changes from "robust / structural" to
"conditional on an untested assumption". The slot status does not change until RT-20261207-1 (G6) runs.

## Was the reviewer right? Yes.
- Round 208's R4 says an activity gate buys little because damage accrues in the long low-activity tail. That
  follows from the core's own equation: dD/dt is linear in activity A, with no threshold.
- Round 212 declared harm linear in exposure, with equal k across classes. So "harm saved equals exposure saved" was
  true **by construction**, and the round could not have found otherwise. Its own ASSUMPTION text said this; its
  headline did not.
- Round 214 (G5) varied rates by x0.5 to x2 but never the damage form. "Rest on a robust structural reason" was
  therefore too strong.

## Fixes applied (Procedural)
- Round 212: title and headline now say harm saved equals exposure saved "with harm declared linear in exposure (by
  construction)", and a correction box was added (repo and project copies). The file name keeps the old wording,
  because renaming would remove the project copy.
- Round 214: "rest on a robust structural reason" was replaced by "robust to the sampled rates, conditional on the
  untested assumption that damage accrues linearly in activity with no threshold". The old phrase survives only as
  quoted, withdrawn text.
- Registry `intervention` text (module and slot) now carries the same condition (v4.16 md5 row; 26 status-map tests
  pass).
- RESEARCH-LEDGER "Conditional / gated delivery" row: status **PARKED - conditional on damage form (untested)**. The
  re-open condition "until a toxicity axis exists" is replaced by the RT-20261207-1 (G6) result, because C10 cannot
  re-open it.
- where-this-stands (project) and Notion (Where this stands, Round log, Daily Log) were corrected the same way.
- Verify: `grep -rn 'robust structural reason\|saves harm only in proportion' docs/ lumen/` now hits only the
  correction text in round 214 (and the review itself in the project).
- R-20261207-2: added to the round-208 doc and the ledger: "R1-R5 and the parking decision are a C-item outcome, not
  pre-registered; G5 (r214) is the pre-registered check, with reference values known when its cut-offs were set". Rule 9b
  now says a C item that yields a park/ship decision records it as not pre-registered until a PREREG'd check runs.
  **Reviewer right.**

## Own error found this run
The 12:24 UTC run reported "nothing decision-relevant to run" and committed nothing. But the reviewer's three items
(commit f0c1381, pushed 12:23:33) were already in the queue it pulled. That run's check searched the wrong pattern
and missed them. The no-op was wrong. No data or result was affected; the items were taken one run late.

**Decision changed:** the gated-delivery parking reason is now "conditional on the damage form (untested)". There is
no slot or label change.

Next queue item: RT-20261207-1 (G6), the damage-form sensitivity of the gating verdict. Its PREREG and tests come first;
the analysis follows at least one hour later.
