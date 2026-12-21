# PREREG-BQ32 — can the flagship forecaster be tested today, on trials it has never seen?

**Round 424, 2026-12-21 UTC, branch rounds-70-72. New big question (queue rule 9f), entered as BQ32 after the round-423
numbering check (highest in use: BQ31).**
**This run commits and pushes this file and ENDS (rule 12b). No screen is run and no forecast is scored in this run.**
**Earliest run: 03:30 UTC 2026-12-21.**

## 0. New value (rule 9c), and why this question and not another

The preprint's own abstract says outside replication on more trials is the fastest real test, and rounds 399–422 have
now established why: the prospective record cannot be scored for years. 0 of 39 frozen trials have posted results, 0 have
published one, the shortfall is structural rather than a delay (round 415), and the screen that would fix it removes
every LN trial (round 417). Every path the project has taken to a real test ends in 2028 or later.

There is one path it has not taken. The committed snapshot `data/real/ctgov/lupus_with_results.json.gz` holds **232
lupus trials with posted results**, and the union of every NCT id appearing in any LUMEN table or candidate file is
**97**. So **159 trials with posted results have never been used by this project** — a held-out set that exists today.
If even a fraction carry an extractable responder proportion against a control arm, the flagship claim can be tested
now instead of in 2029.

**Disclosed, because it matters:** the 159 figure was computed tonight, before this file was written. It is an id-set
intersection, not an outcome, and no response value, arm size or effect estimate has been read from any held-out trial.
The quantity this round pre-registers is the **screenable** count and the scoring result, neither of which has been
computed. Anyone checking can re-run the intersection in one command; it is in §2.

## 1. Decision this changes (rule 7)

Whether the project keeps waiting. If ≥ 20 held-out trials are screenable, the prospective record stops being the only
real test of the forecaster and a retrospective held-out test becomes the primary evidence for the flagship claim —
which changes what the preprint leads with and what the next twenty rounds are for. If fewer than 20 are screenable, the
waiting is confirmed as unavoidable and that confirmation is itself worth having, because it closes the last cheap
alternative.

## 2. Population and the held-out definition, fixed here

- **Candidate pool:** the 232 studies in `data/real/ctgov/lupus_with_results.json.gz` (committed; no download).
- **LUMEN-used ids:** every `NCT\d{8}` appearing in `experiments/lumen-bench/resp_table.csv`,
  `resp_table_plus_pub.csv`, `sle/sri4_table.csv`, `sle/bicla_table.csv`, `regdocs/rt4_rows.csv`,
  `newtrials/candidates_frozen.csv`, `newtrials/ctgov_candidates.csv`. **Held out = in the pool, absent from that
  union.** Any file added to that list later invalidates this PREREG rather than extending it.
- **No trial is added by hand**, and the fitting tables are not touched.

## 3. Screen, applied before any outcome is read

A held-out trial is **screenable** only if all five hold, checked from `protocolSection` and the `resultsSection`
structure alone:

1. randomised, interventional, phase 2 or 3;
2. systemic lupus or lupus nephritis as a condition;
3. at least one placebo / standard-of-care / no-intervention arm;
4. enrolment ≥ 20;
5. a primary outcome that is a **responder proportion** — matched by the same regular expression
   `catalogue_w3.py` already uses (`respon|remission|\bSRI\b|SRI-?\d|BICLA|\bCRR\b|\bPRR\b|\bORR\b`), with the same
   `NONDA` exclusions — **and** a `resultsSection.outcomeMeasures` entry for that outcome carrying counts or a
   proportion with a denominator for both the drug and the control arm.

Rules 1–4 mirror `catalogue_w3.py` deliberately, so the screen is the project's existing one and not a new instrument.
**The screen is run and its count reported before any responder value is extracted**, and the count is reported even if
it is zero.

## 4. The test, if ≥ 20 trials screen

- **Forecast:** LUMEN's shipped pooled prior M1, computed **programmatically** from the fitting tables only, never by
  my judgement, for each screened trial's drug-vs-control log OR.
- **Trivial baselines, both mandatory:** M0, a null forecast of log OR 0; and the **historical base rate**, the
  fitting tables' own unweighted mean log OR. A rule that does not beat both is not a result.
- **Metric:** mean squared error in log OR, with a paired bootstrap (10,000 draws, seed 20261221) on the differences.
- **Verdicts:** **HELD-OUT-SUPPORT** if M1's MSE is ≥ 10% below *both* baselines and the paired bootstrap CI for both
  differences excludes 0. **NO-HELD-OUT-SUPPORT** if M1 fails either baseline. **INCONCLUSIVE** if it beats both point
  estimates but a CI includes 0 — which round 167's power work says is the likely outcome at small n, and which is
  stated here so it cannot be read later as a disappointment.
- **Power floor (rule 9(iv)):** below 20 screened trials the test is **not run at all** and the round reports the
  screen count only. A 10% MSE margin without a CI false-alarms up to ~45% of the time at n 5–21 (round 167), so no
  partial version of this test is worth running.

## 5. Stated in advance, against interest

- **This is a retrospective test, and it is weaker than the prospective one in a way no analysis can repair.** These
  trials were completed and posted before tonight; the pooled prior was built by people and processes with access to
  the same literature. A pass here is evidence that the prior generalises to trials outside its fitting set, **not**
  evidence of genuine foresight, and it must never be reported as prospective validation or pooled with the frozen
  record. The frozen forecasts remain the real test.
- **Posted ≠ comparable.** CT.gov outcome tables report whatever the sponsor chose, at whatever visit; the screen
  takes the pre-registered primary outcome and its registered visit or nothing, and mismatches are dropped and counted
  rather than mapped.
- **The 159 are posting-selected.** By round 412's own measurement, trials that post are disproportionately
  industry-run with US sites — so a held-out set drawn from posted trials over-represents exactly the trials a pooled
  prior fits best. **This biases the test toward a pass**, and a HELD-OUT-SUPPORT verdict must carry that sentence.
- **Extraction is the weak link.** Reading a responder proportion out of a CT.gov outcome table is error-prone, and I
  am the one doing it. Every extracted pair is written to a committed CSV with its trial id, outcome title and visit,
  so a reader can check any row against the registry rather than taking my word for it.
- **A failure here would matter more than a pass**, and is the more likely outcome: it would say the shipped prior does
  not generalise beyond the trials it was built on, which would be the most consequential negative result this project
  has produced. That is reported exactly as it comes.

*Research and simulation only. Not clinical or drug-development guidance.*
