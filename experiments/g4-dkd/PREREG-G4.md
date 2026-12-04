# PREREG-G4: does the shipped pooled relative-effect prior transfer to diabetic kidney disease?

1. **Item / round / date.** G4 (Generated 2026-12-04, rule 9), round 197, 2026-12-04 UTC. This run commits the step-1
   catalogue and this file and ENDS (rule 12b). Outcome extraction and scoring happen in a LATER run, >= 1 h after this
   push. Template: PREREG-G2 (experiments/g2-igan/PREREG-G2.md); every section is G2's unless stated here.

2. **Decision this can change (rule 7):** the claim scope of the shipped `drug_effect` slot (lumen/registry.py label)
   and the preprint. PASS -> registry label and preprint add "method transfers to a second kidney disease (DKD;
   Supported or Emerging per rule 12, n trials, G4)". FAIL -> "did not transfer to DKD (n trials, G4)".
   INCONCLUSIVE -> "transfer to DKD not shown (n trials, G4)". UNDERPOWERED -> "untested in DKD: too few extractable
   trials (Count)". Every branch edits the label, so the decision is live. The IgAN line (G2, UNDERPOWERED) is unchanged.

3. **What has already been seen.** Step 1 read only registry DESIGN metadata (NCT id, arm types and labels,
   intervention names, primary-outcome titles, dates, enrollment, hasResults flag) via CT.gov API v2 with a field list
   that excludes the results module (raw/DKD_p1.json md5 a3cdbdca2aa2c8d61f47c11de051bcd2, fetched
   2026-12-04T07:26:04Z, MANIFEST-design.tsv). No outcome value was opened. **Disclosure:** the analyst (a model with
   training data to June 2026) knows headline results of some of these trials (e.g. ARTS-DN finerenone, VITAL
   paricalcitol, baricitinib DKD phase 2, the BI 690517 and avenciguat phase 2 trials). Status: **12b-timed (earlier
   knowledge not excludable)**, as for G2 and every retrospective LUMEN test.

4. **Data / units.** The 27 trials in CATALOGUE-G4.md: randomized parallel-group drug trials in DKD, CT.gov results
   posted, placebo or background-only control, albuminuria or proteinuria among the primary outcomes. Results are
   re-fetched in the analysis run with `scripts/provenance/fetch.sh` (CT.gov full record incl. resultsSection);
   the extraction CSV is committed BEFORE any scoring code runs on it.
   - **Effect per active arm vs its own control arm:** log ratio of albuminuria (UACR, or 24-h albumin/protein if that
     is the primary) drug / control at the trial's primary albuminuria time point. Extraction hierarchy:
     (a) posted between-arm ratio of geometric means (or of ratio-to-baseline), or posted between-arm difference in
     change of log UACR, with CI -> log ratio, se = (log U - log L) / (2 z) with z from the STATED CI level
     (1.96 for 95%, 1.645 for 90%, 1.282 for 80%; audit r195 lesson); (b) per-arm geometric-mean ratio-to-baseline,
     % change, or change in log UACR with CI/SE -> log(1+p) (or the log change) per arm, se by delta method,
     difference of arms; (c) per-arm arithmetic mean % change with SD/SE -> same approximation, se = SE_p/(1+p);
     (d) per-arm mean change in mg/g (or mg/day, g/day) with baseline mean -> ratio (baseline+change)/baseline, se by
     delta method from the change SE. Medians without dispersion, or responder counts only -> drop the arm and count it.
     Multiple dose arms: one row per active arm. Factorial NCT01265563: each active cell vs the placebo-placebo cell.
     NCT05182840: treatment-period arms vs the placebo arm of the same background (empagliflozin or placebo-to-
     empagliflozin). NCT04515849: cotadutide arms vs placebo only. Active-comparator arms are never used.
   - **Ordering:** CT.gov results first-posted date (as G2 / RT-1). Burn-in: 5 earlier trials.

5. **Models.** Identical to PREREG-G2 s5: `prior()` / `ivmse()` logic of
   experiments/lumen-bench/timeforward/run_rt1.py (via experiments/g2-igan/run_g2.py, copied unchanged except paths).
   - **M1 (method under test):** IV pooled mean log ratio of all strictly earlier trials' arms.
   - **M0 null:** 0.
   - **C0 carry-forward:** IV mean of the same molecule's earlier trial arms (expected to exist for cholecalciferol
     NCT01214356 and avenciguat NCT04736628).
   - **Strongest available trivial baseline B\*** per arm (rule 2b): C0 where it exists, else M0.

6. **Metric / scheme.** Primary: time-forward IV-weighted MSE on the log ratio (weights 1/se_obs^2), all scored arms.
   Paired bootstrap over scored trials (2,000 resamples, seed 20261204) of the IV-MSE difference.

7. **Minimum n.** < 8 scored trials with an extractable effect -> **UNDERPOWERED** (no pass, no fail).
   Expected: about 18-22 scored trials if most of the 27 extract.

8. **PASS:** IV-MSE(M1) <= 0.90 x IV-MSE(M0) AND <= 0.90 x IV-MSE(B\*), each with the bootstrap 95% CI of
   (M1 - baseline) excluding 0.

9. **FAIL (rule 2b):** IV-MSE(M1) >= 1.10 x IV-MSE of M0, of B\*, or of C0 on its own subset when that subset has >= 3
   trials. Anything else = **INCONCLUSIVE**.

10. **Secondaries (cannot turn a FAIL into a pass):** S1 leave-one-trial-out instead of time-forward; S2 trials whose
    FIRST primary is albuminuria only; S3 one row per trial (IV mean of its arms) so multi-dose trials do not dominate;
    S4 pooled 95% interval coverage (v = tau^2 + se_mu^2 + se_obs^2); S5 modern era only (results posted >= 2019) as
    training and test; S6 without add-on-to-SGLT2i trials (NCT04492722, NCT04170543, NCT05182840, NCT04595370),
    whose background differs.

11. **Labels (rule 12).** n = scored trials. Supported needs >= 10 scored trials; fewer -> Emerging at most.

12. Result JSON written write-once through `scripts/provenance/stamp.py`.

13. **Expected outcome stated in advance.** Most DKD drugs in this set lower albuminuria somewhat, so M1 is expected to
    beat M0; whether it beats M0 by >= 10% with a CI excluding 0 is open, and a FAIL is reachable if the pooled mean
    is dragged by a few large-effect trials (e.g. finerenone, aldosterone-synthase inhibitors) and mispredicts the
    many near-null phase-2 trials. Both branches are reachable.
