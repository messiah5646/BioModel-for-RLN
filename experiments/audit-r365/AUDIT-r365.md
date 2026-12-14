# Audit r365 (rounds 361-364): PASS

**New value:** independent recomputes of the two near-threshold verdicts (BQ26 FLAT, BQ27 CONCORDANT).

| check | result |
|---|---|
| r361 harm.py label | Text only. Full suite 200 pass, test_harm 10 pass. PASS |
| r362 BQ26 timing | 19:23:54, 1 h 29 min after the PREREG. PASS |
| r362 BQ26 recompute | Random effects reproduced. A fixed-effect cross-check (not pre-registered) gives +0.065 (SE 0.049, CI upper 0.161), also FLAT, so the verdict does not hinge on tau. PASS |
| r363 PREREG-BQ27 | 19:54:14. Pairing counted from arm names and n only. PASS |
| r364 BQ27 timing | 21:23:34, 1 h 29 min after the PREREG. PASS |
| r364 BQ27 recompute | Spearman 0.610 reproduced. It clears its 0.6 threshold by 0.01, which the result states. PASS |
| order | No R- items pending. PASS |

**Pattern note:** today's real-data verdicts have repeatedly landed near their thresholds: BQ22 (fragile), BQ24 (p 0.052), BQ26 (CI upper 0.187 vs 0.2) and BQ27 (r 0.61 vs 0.6). Each is reported as pre-registered, with the margin stated. No label has been upgraded post hoc. Thresholds were set before the data, so near-misses are expected at these k. Lesson: when power is modest, say "decided by a narrow margin" next to the verdict, as done.
**Verdict:** PASS. Next: BQ27-F PREREG (time-forward pooled SRI-4+BICLA prior).
