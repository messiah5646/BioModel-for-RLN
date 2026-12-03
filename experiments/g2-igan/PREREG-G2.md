# PREREG-G2: does the shipped pooled relative-effect prior transfer to IgA nephropathy?

1. **Item / round / date.** G2 (Generated 2026-12-03), round 192, 2026-12-03 UTC. This run commits the step-1 catalogue
   and this file and ENDS (rule 12b). Outcome extraction and scoring happen in a LATER run, >= 1 h after this push.

2. **Decision this can change (rule 7):** the claim scope of the shipped `drug_effect` slot (lumen/registry.py label)
   and the preprint. PASS -> registry label and preprint add "method transfers to IgAN (Supported or Emerging per
   rule 12, n trials, G2)". FAIL -> both say "lupus-only; did not transfer to IgAN (n trials, G2)". INCONCLUSIVE ->
   "transfer to IgAN not shown (n trials, G2)". UNDERPOWERED -> "transfer to IgAN untested: too few open trials (Count)".
   Every branch edits the label, so the decision is live.

3. **What has already been seen.** Step 1 (this run) read only registry DESIGN metadata (NCT id, arm types,
   intervention names, primary-outcome titles, dates, enrollment, hasResults flag) via CT.gov API v2 with a field list
   that excludes the results module (raw/IgA_nephropathy.json md5 01a62e14cd3692610181d01ddf179188,
   raw/ANCA_vasculitis.json md5 d10ccb6d188ca874d53ae29d1263b2f9). No outcome value was opened. **Disclosure:** the
   analyst (a model with training data to June 2026) knows the headline results of several of these trials
   (e.g. NefIgArd, PROTECT, APPLAUSE interim, the older MMF trials). Status: **12b-timed (earlier knowledge not
   excludable)**, as for every retrospective LUMEN test.

4. **Data / units.** The 15 IgAN trials in CATALOGUE-G2.md (step 1): randomized, CT.gov results posted, placebo or
   standard-of-care control (incl. ACEi/ARB background-only and irbesartan comparator arms), proteinuria or eGFR
   primary. Mixed LN/IgAN basket trials (NCT04564339, NCT05097989): IgAN cohort only. Crossover NCT05834738 excluded
   (within-patient design, not comparable). Results re-fetched in the analysis run with
   `scripts/provenance/fetch.sh` (CT.gov full record incl. resultsSection); extraction committed BEFORE any scoring code
   runs on it.
   - **Effect per active arm vs its own control arm:** log ratio of proteinuria (drug / control) at the trial's
     primary proteinuria time point (if the primary is eGFR-only, the proteinuria secondary nearest 6-12 months; if none,
     the trial is dropped and counted). Extraction hierarchy: (a) posted ratio of geometric means (or of ratio-to-baseline)
     with CI -> log and se = (log U - log L)/3.92; (b) per-arm geometric-mean ratio-to-baseline or % change with CI/SE ->
     log(1+p) per arm, se by delta method, difference of arms; (c) per-arm arithmetic mean % change with SD/SE -> same
     approximation, se = SE_p/(1+p); (d) per-arm mean change in g/g or g/day with baseline mean -> ratio
     (baseline+change)/baseline, se by delta method from the change SE. Medians without dispersion -> drop the arm and
     count it. Multiple dose arms: one row per active arm (as in RT-1). Placebo-crossover/open-label-extension arms excluded.
   - **Ordering:** CT.gov results first-posted date (as RT-1, round 127; the item said completion date - results date is
     used so the "known before" set is what a forecaster could actually have read). Burn-in: 5 earlier trials.

5. **Models.** Re-use `prior()` and `ivmse()` logic of experiments/lumen-bench/timeforward/run_rt1.py unchanged
   (code copied; source md5 2880d4cd9ea28101bcc0d42a7f9ef59b).
   - **M1 (method under test):** IV pooled mean log ratio of all strictly earlier trials' arms (shipped pooled prior).
   - **M0 null:** 0.
   - **C0 carry-forward:** IV mean of the same molecule's earlier trial arms (exists only where the molecule has an
     earlier trial in the set, e.g. iptacopan phase 2 -> APPLAUSE).
   - **Strongest available trivial baseline B\*** per arm (rule 2b): C0 where it exists, else M0.

6. **Metric / scheme.** Primary: time-forward IV-weighted MSE on the log ratio (weights 1/se_obs^2), all scored arms.
   Uncertainty: paired bootstrap over scored trials (2,000 resamples, seed 20261203) of the IV-MSE difference.

7. **Minimum n.** < 8 scored trials with an extractable effect -> **UNDERPOWERED** (no pass, no fail). Expected:
   10 scored trials if all 15 extract.

8. **PASS:** IV-MSE(M1) <= 0.90 x IV-MSE(M0) AND <= 0.90 x IV-MSE(B\*), each with the bootstrap 95% CI of
   (M1 - baseline) excluding 0 (POW1 lesson: a 10% point margin alone crosses by chance at small n).

9. **FAIL (rule 2b):** IV-MSE(M1) >= 1.10 x IV-MSE of M0, of B\*, or of C0 on its own subset when that subset has >= 3
   trials. Anything else = **INCONCLUSIVE**.

10. **Secondaries (cannot turn a FAIL into a pass):** S1 leave-one-trial-out instead of time-forward; S2 proteinuria-
    primary trials only; S3 one row per trial (IV mean of its arms) so multi-dose trials do not dominate; S4 pooled 95%
    interval coverage (v = tau^2 + se_mu^2 + se_obs^2); S5 modern era only (results posted >= 2019) as training and test.

11. **Labels (rule 12).** n = scored trials. Supported needs >= 10 scored trials; fewer -> Emerging at most.

12. Result JSON written write-once through `scripts/provenance/stamp.py`.
