# Audit r355 (rounds 351-354): PASS on 351, 352 and 354; FAIL (fixed before harvest) on the BQ24 group rule

**New value:** caught a BQ24 inclusion error before any event count was read, which a post hoc fix could not have done.

| check | result |
|---|---|
| r351 reviewer items | Verified: rt1_result.json pred_all gives 0.571 (S2 0.14) and 0.511 (0.23). All "recommend/advice" hits are negated. AUTONOMOUS-PROMPT.md now has the R- first line. PASS |
| r352 BQ23 | Run 14:25:26, 1 h 31 min after the PREREG; the script is unchanged. Diff +0.027 reproduced. The LUNAR CRR-only row is noted in the result. PASS |
| r353 PREREG-BQ24 | **FAIL on the group rule.** "Pool all non-control groups" took in open-label, extension, crossover, "Total" and follow-up groups and other-disease cohorts, and 3 class errors were made (cenerimod, branebrutinib, VAY736). Fixed by addendum 1 before harvest: k 60 -> 51, power 0.86 -> 0.74, harvest from 17:05 UTC. |
| r354 PREREG-BQ25 | Scores were fetched from Open Targets and frozen before linking. 12/32 targets have a score > 0 (the round doc's "13" was corrected in e67868d). Note: the Open Targets "clinical" datatype encodes trial information and is correctly NOT used. PASS |

**Lesson:** for any CT.gov results extraction, list the group titles first (title-only, no values) and filter out period, cohort and pooled groups before writing the PREREG. This is the third extraction-rule miss today (BQ22 multi-category, BQ22 level vs change, BQ24 groups).
**Verdict:** PASS except the BQ24 group rule, which was fixed pre-harvest. Next: BQ25 linking from 16:35; BQ24 from 17:05.
