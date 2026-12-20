# PREREG / AMENDMENT-W3-reportability: screen new batches for reportability

**Item.** R-20261220-6, round 414, 2026-12-20 UTC, branch rounds-70-72.
**This run commits and pushes this file and ENDS (rule 12b).** No code is written and no batch is screened in this
run. The test comes first (rule 9b), then the code, both under this amendment's clock.

**New value (rule 9c).** `catalogue_w3.py` screens on design alone — rules 1–7 cover results-posted, prior use, disease,
randomisation, a control arm, enrolment ≥ 20 and a responder-proportion primary endpoint. **No rule asks whether the
trial will ever report.** Round 412 measured that a trial with an industry lead sponsor and at least one US site posts
results 86% of the time (93/108) against 71% for industry alone (104/146) and 55% unscreened (126/231). A frozen
forecast on a trial that never posts costs a slot and yields nothing. This adds the only screening rule the project
has evidence for.

## 1. Decision this changes (rule 7)

What every future W3 batch — and therefore every future G1 batch — contains. It does **not** touch batches 1–2, any
frozen file, any threshold or any forecast.

## 2. The rule, fixed here

A new **rule 8** in `catalogue_w3.py`, applied after rule 7 and before a trial reaches `w3_candidates.csv`:

> **Rule 8 (reportability).** The trial must have a lead sponsor of class `INDUSTRY` **and** at least one listed
> facility in the United States. A trial failing either is recorded in `w3_screen.csv` as
> `8 reportability (no industry sponsor or no US site)` and is not a candidate.

Both facts come from fields already present in the `get_trial_details` payload the connector path writes
(`sponsorCollaboratorsModule.leadSponsor.class`, `contactsLocationsModule.locations[].country`), so no new data source
and no new provenance path is needed. Where `leadSponsor.class` is absent from a committed payload, the trial **fails**
the rule rather than passing by default; the count of such trials is reported with each batch.

**Why these two and not others, decided by round 412 and not revisited here:** phase 3 added +0.013 over industry
sponsorship, which is nothing; enrolment ≥ 200 added +0.079 and missed the 0.85 cut; the US-site filter added +0.149
and cleared it; and adding enrolment on top of the US filter moved the fraction by 0.001 while halving the candidate
pool. The screen therefore takes the two-term rule and no more. Re-tuning it on new counts would be fitting the screen
to the same data twice and is out of scope for any run under this amendment.

## 3. Test before code (rule 9b)

`experiments/lumen-bench/prospective/w3/test_rule8.py`, committed and **verified failing** before
`catalogue_w3.py` is touched. Three branches on a throw-away fixture tree:

- **A.** A trial with an INDUSTRY lead sponsor and a US facility passes rule 8 and reaches the candidates file.
- **B.** A trial identical but for a non-US facility list is screened out with exactly the rule-8 string, and does not
  appear in the candidates file.
- **C.** A trial whose payload has no `leadSponsor.class` key is screened out, not passed, and is counted in the
  reported missing-class tally.

Plus a **regression requirement, binding**: run with the committed 2026-11-28 raw files, the patched script must
reproduce the existing `w3_screen.csv` and `w3_candidates.csv` **byte-identically when rule 8 is disabled by its
flag**, and the script must carry a `--no-rule8` flag for exactly that purpose. Batches 1–2 were screened without this
rule and must stay reproducible.

## 4. Stated in advance — the cost, which is real

- **This narrows what the prospective record is about.** A reportability screen over-weights trials run for US
  registration: larger, industry-run, multinational trials. Those are also the trials a pooled prior predicts best, so
  a record built on them is a **friendlier test of LUMEN than the unscreened one would be**. Every report of a
  screened batch must say so, screened and unscreened batches are reported separately, and no headline pools them.
- It also excludes, by construction, much of the Chinese and investigator-initiated lupus trial landscape — where a
  good deal of current refractory-LN work is happening. The project is choosing scorability over coverage, and the
  preprint must name that choice rather than present the screen as a neutral improvement.
- **The 0.86 rate is a base rate, not a guarantee** (round 412, Supported, n 108; Wilson 0.783–0.914, which does not
  stay above the pre-registered 0.85 cut). A screened 24-trial batch expects 20.7 postings at the point estimate and
  18.8 at the interval's lower bound, so even a screened record may miss a 20-trial gate.
- **Wording about batches 1–2 waits on R-20261220-5.** Whether they are described as slow or as structurally unlikely
  to report is being counted under its own pre-registration; this amendment does not pre-judge it and contains no
  such description.
- FDAAA applicability is not geography: a US site is the proxy round 412 measured, not the legal obligation itself.

**No code before one hour after this file's commit.**
