# RESULT RT5: the pooled-vs-null result with journal-reported trials added (2026-12-14)

**Verdict.** By the code locked before the search (`run_rt5.py`, commit b43c616): **PASS** (combined error ratio 0.65, 95% CI 0.50 to 0.86, 57 trials). Under a strict reading of "journal-only" (no registry results at all), only 4 trials qualify and the same code gives **UNDERPOWERED** (ratio 0.68, CI 0.54 to 0.90, 54 trials). Because the two readings disagree, and because the added trials lean towards positive results (see caveat 1), **the headline label is not upgraded**: it stays "Supported in direction; borderline overall; not shown in LN alone", with this result added beside it. This is a declared, conservative departure from the PREREG's PASS rule.

PREREG: `PREREG-RT5.md` (0fda5ec, first on GitHub 2026-12-14T03:23:51Z). Search run 04:25Z (61 min later). Analysis 04:34Z (rt5_result.json written). Analyst not blind.

## What was added
Seven trials whose arm results come from a journal article, not from the registry tables (screening of all 137 records: `screening_log.csv`; numbers and their verbatim quotes: `pubaug_table.csv`; every number checked by `check_quotes.py`: 14 rows, 0 failures).

| Trial | Stratum | Result used (last visit) | Registry results posted? | Source (PubMed) |
|---|---|---|---|---|
| Hydroxychloroquine in children with proliferative LN | LN | complete remission wk 52: 18/30 vs 12/30 | no | doi:10.1007/s00431-023-04837-0 |
| Ustekinumab phase 2 | SLE | SRI-4 wk 24: 37/60 vs 14/42 (placebo crossed over after wk 24) | yes, no plain SRI-4 picked up | doi:10.1016/S0140-6736(18)32167-6 |
| Low-dose IL-2 (2020) | SLE | SRI-4 wk 24: 19/29 vs 11/30 | no | doi:10.1136/annrheumdis-2019-215396 |
| Telitacicept phase 2b | SLE | SRI-4 wk 48: 47/62, 43/63, 44/62 vs 21/62 | no | doi:10.1136/ard-2023-224854 |
| Telitacicept phase 3 | SLE | modified SRI-4 wk 52: 67.1% of 167 vs 32.7% of 168 (112 vs 55) | no | doi:10.1056/NEJMoa2414719 |
| MUSE (anifrolumab phase 2) | SLE | SRI(4) without the steroid-taper condition, wk 52: 62/99, 56/104 vs 41/102 | yes, no plain SRI-4 picked up | doi:10.1002/art.39962 |
| EMBRACE (belimumab, Black patients) | SLE | SRI–SLEDAI-2K wk 52: 48.7% of 299 vs 41.6% of 149 (146 vs 62) | yes, no plain SRI-4 picked up | doi:10.1002/art.41900 |

MUSE is used only as training data: it has only 3 earlier SLE trials, so the 5-trial burn-in skips its own forecast.

## Results (error ratio = pooled-prior error / null error; below 1 means the pooled prior forecast better)

| Analysis | Ratio (95% CI, whole-trial bootstrap) | Trials, arms |
|---|---|---|
| RT-1 S3 before RT5 (registry only) | 0.72 (0.52 to 1.01) | 50, 93 |
| **Primary: combined, augmented** | **0.65 (0.50 to 0.86)** | 57, 102 |
| LN | 0.75 (0.47 to 1.34) | 16, 23 |
| SLE | 0.63 (0.47 to 0.87) | 41, 79 |
| LN without voclosporin (refitted) | 0.92 (0.60 to 1.37) | 14, 20 |
| The journal trials alone | 0.57 (0.31 to 0.61) | 6, 8 |
| S1 (order by earliest public date, journal or registry) | 0.63 (0.50 to 0.82) | 57, 101 |
| *Not pre-registered:* S1 adding 4 result papers the `[si]` search missed (AURA-LV, BELONG, Lupuzor IIb, RSLV-132; 15 of 60 moved earlier) | 0.61 (0.48 to 0.78) | 57, 102 |
| *Not pre-registered:* strict journal-only (4 trials with no registry results) | 0.68 (0.54 to 0.90); code verdict UNDERPOWERED | 54, 99 |
| *Not pre-registered:* also adding low-dose IL-2 phase IIb with per-protocol counts | 0.65 (0.51 to 0.84) | 58, 105 |

Files: `rt5_result.json`, `rt5_predictions.csv`, `rt5_sensitivity.json` (from `run_rt5_sensitivity.py`).

## What it means
- The direction of the headline survives seven more trials, and the interval now sits below 1. The gain comes from SLE.
- Ordering trials by when their results first became public anywhere (S1) gives the same answer, 0.63: the headline does not depend on using registry dates.
- **Where the gain comes from (post hoc, descriptive).** Splitting the scored trials by whether a result paper exists: registry trials with a paper, 0.54 (0.36 to 0.83; 34 trials); registry trials with no paper found, 1.32 (0.75 to 2.72; 17 trials), where the average drug effect is close to zero (log OR 0.08). So the pooled prior's advantage comes from trials that reached a journal. Publication happens after the result, so this split cannot be used when forecasting; it shows that adding journal trials tilts the sample towards trials the pooled prior suits, and that the registry sample, which keeps unpublished trials, is the fairer test. Twelve of the 17 posted results in 2024 or later, so some may simply not be published yet. (`experiments/review-2026-12-14/pubdir_check.py`.)
- LN is still not shown: one more LN trial (16 in all), the interval still crosses 1, and without voclosporin the pooled prior is barely better than null (0.92).

## Caveats
1. **Publication direction.** All seven added trials point towards the drug (EMBRACE not significantly). Trials that reach a journal without posting registry results are likely to lean positive, and any positive pooled forecast beats "no effect" on positive trials. So RT5 tests whether the direction holds on more trials; it cannot test whether the pooled prior is unbiased.
2. **"Journal-only" count.** Three included trials (ustekinumab, MUSE, EMBRACE) have registry postings, but the registry builder found no plain SRI-4 in them, so their numbers come from the journal. The locked code counts them as journal trials (7, PASS); a strict reading counts 4 (UNDERPOWERED). Both are reported; the label does not change.
3. **Timing level.** The outcome data were harvested 61 min after the PREREG reached GitHub, which is new for this project, but through a PubMed connector rather than `fetch.sh`, and the search time is self-recorded in `search_log.md`. The analyst already knew the headline results of several of these trials. Level: 12b-timed with a post-push harvest; not "verifiably pre-registered".

## Deviations and fixes (all listed, none changes a count)
1. `check_quotes.py`: a rule was added after extraction began so a visit printed in months ("12 m") matches round(m × 52 / 12) weeks. Needed for the hydroxychloroquine trial.
2. Low-dose IL-2 (2020), week 24 row: the first quote ended "week 24." and the checker's number pattern does not read a number followed by a full stop. Fixed by re-reading the source and splitting the same text into two verbatim pieces.
3. Hydroxychloroquine trial: the abstract gives placebo complete remission at 12 months as 36.7% (11 of 30); the results text and Table 4 both print 12 (40%). The printed count (12) is used.
4. Low-dose IL-2 phase IIb (doi:10.1038/s41467-026-72245-7) is **excluded** from the primary: its efficacy table is per-protocol (136 of 152 randomised), and the PREREG asks for ITT or modified-ITT counts, which are only in a supplement that could not be reached. The same population check was made for every trial. Its text also gives a placebo week-12 figure ("15/35") that conflicts with its table (8 of 34). Shown as a non-registered sensitivity above.
5. Telitacicept phase 3: abstract only; the analysed N is taken as the randomised N (167, 168). The printed percentages round exactly from these Ns (112/167 = 67.1%, 55/168 = 32.7%), which supports it. "Modified SRI-4" as defined there has no steroid condition.
6. EMBRACE uses SRI with SLEDAI-2K (the trial's own SRI-4 definition, no steroid condition), included under PREREG rule 2.
7. Molecule, target and class labels for the four new drugs were assigned after their outcomes had been read during screening (the PREREG asked for labels first). These labels do not enter M0 or M1, the two forecasts compared here.
8. Only the visits openly printed were entered: ustekinumab and telitacicept phase 3 from abstracts (one visit each); telitacicept phase 2b reports earlier visits only in a figure. RT-1 scores the last visit, so this does not change the scored rows.
10. **S1 dating.** The dating rule (`S1-DATING-RULE.md`, commit b928eef) was written after the primary result was known but before any S1 search. PubMed `[si]` searches for all 60 registry trials found result papers for 39; for 12 of them the journal date came before the registry date, and those trials moved earlier. Two hits were skipped as not reporting a result of their trial (a hepatitis B drug paper tagged to NCT01345253; a phase 1 PK/PD model tagged to NCT02847598); both are named in `public_dates.csv`, which also carries a note column the rule did not list. A later drug-name search (not part of the rule) found result papers without an NCT tag for AURA-LV, BELONG, the Lupuzor phase IIb and RSLV-132, and showed that the `[si]` hit for AURA-LV was the guselkumab LN paper; adding them gives 0.61 (row above, `experiments/review-2026-12-14/s1_extended.py`). One arm fewer is scored because the new order shifts which arms pass burn-in. The primary numbers are unchanged by the S1 run.
9. The PREREG's PASS rule would move the headline label to "Supported (journal-augmented)". It is not moved, for caveats 1 and 2.

Research only. Not clinical guidance.
