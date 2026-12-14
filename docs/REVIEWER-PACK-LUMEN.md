# LUMEN: one-page pack for an outside reader (v0.5.2, 2026-12-14)

*For one nephrologist and one trial statistician or pharmacometrician. Thomas Raju sends it; the autonomous loop never contacts anyone. Research only; not clinical or drug-development guidance.*

**How it was made.** An autonomous AI coding agent ran the analyses and wrote the drafts under rules Thomas wrote; every step is in the public git history (`docs/PREPRINT-draft-LN-forecasting.md` §2.0). [AUTHOR ROLE: one sentence by T. Raju.] We say this first because it is the first thing you should weigh.

**The one claim.** On 60 randomised lupus trials rebuilt by script from ClinicalTrials.gov (20 lupus nephritis, 40 SLE), the pooled relative effect of earlier trials is the forecaster to beat. Nothing we tried was shown to beat it, though our tests could catch only large gains. Full draft: `docs/PREPRINT-draft-LN-forecasting.md` (branch `rounds-70-72` and descendants); patient-level and reset-therapy results are in the supplement beside it.

**Four results we would like checked**

1. **Pooled beats null, time-forward, in direction.** Each trial forecast only from trials posted before it, scored by IV-weighted MSE on the log OR. Error ratio pooled/null 0.72 overall (95% CI 0.52 to 1.01, resampling whole trials; 50 trials), 0.77 in LN (0.49 to 1.40; 15 trials), 0.70 in SLE (0.47 to 1.07; 35 trials). Borderline overall and not shown in LN alone. No single trial reverses it; in LN most of the gain comes from the two voclosporin trials (0.95 without them), and confirming the overall ratio would take about 100 trials. Adding 7 journal-only trials under a pre-registration (RT5) gave 0.65 (0.50 to 0.86; 57 trials), driven by SLE; LN still 0.75 (0.47 to 1.34). Those added trials all lean towards the drug, so this supports the direction, not the size. *Fig. 1.*
2. **No refinement was shown to help.** Same-molecule or same-target anchoring (SLE 31% worse, 23 trials), mechanism class, a random-effects/t interval, a phase covariate and two control-rate models all missed pre-set margins (50–60 trials each). These are underpowered nulls: for the random-effects interval, the CI still includes a gain as large as the margin.
3. **No calibrated probability.** Predicted P(drug arm beats control) averaged 0.80 against 0.69 observed time-forward (gap +0.11, CI 0.002 to 0.229; 50 trials); the historical base rate erred the same way. LUMEN prints no "probability the drug works".
4. **A blind prospective registry.** 38 unreported trials frozen write-once (md5s in `experiments/lumen-bench/prospective/FROZEN-MD5.tsv`; [DOI once deposited]), including blind reasoning-model forecasts for 36. It can catch only gross errors for years (a perfectly right version of those forecasts would beat the base rate by only about 7%), so outside scoring of these forecasts on trials we do not have is welcome.

**What we ask you** (15–30 minutes; any subset helps)

- *Statistician:* Is IV-weighted MSE on the log OR, scored time-forward with trial-level resampling, a fair rule? Is the calibration test (§3.1, CAL1) sound? Is the reasoning-model freeze (§2.4, plus the scoring-time blinding amendment) designed so that a positive result would be believable?
- *Nephrologist:* Are the LN trials and complete-renal-response definitions pooled sensibly (§2.1, `resp_table.csv`)? Is the refractory-LN bar (about 91% CR for a 35-patient single-arm trial, §3.5) clinically meaningful?
- *Both:* Which claim would you not believe, and what one dataset or analysis would change your mind? Do you know of trials (company or registry data) we could score our frozen forecasts against sooner?

**How to check us.** `bash scripts/reproduce_paper.sh` checks the frozen files and rebuilds the intervals, the robustness checks and the ledger in one go. `lumen verify` checks every frozen file; `lumen repro` rebuilds the offline decision results from git; `experiments/review-2026-12-12/tf_check.py` rebuilds the confidence intervals above. Audits every fifth round re-ran the numbers in a clean copy. `docs/TEST-LEDGER.md` lists all 96 pre-registered analyses; only six are confirmatory for the paper.

**Known weak points.** Arm-level data only; mostly trials that posted results on ClinicalTrials.gov, ordered by posting date (RT5 adds 7 journal-reported trials, which lean positive); small n for LN; many exploratory questions asked of the same trials; the analyst knew some trial headlines, so no scored test is verifiably pre-registered; the headline comparison is a secondary analysis with a post hoc interval; no outside review yet; the frozen files are not yet DOI-stamped; five frozen trials are past their primary completion date, so a topline may already be public outside the registry. `docs/LIMITS-OF-OPEN-DATA.md` says what more data would change.

*Replies go to Thomas, in any form. We record each point and whether it changed a result.*
