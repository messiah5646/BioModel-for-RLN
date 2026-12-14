# Audit r360 (rounds 356-359): PASS

**New value:** pre-harvest name check of BQ26's fixed arms, plus sanity checks on BQ24 and BQ25.

| check | result |
|---|---|
| r356 BQ25 | Run 16:53:37, 1 h 29 min after the frozen scores. Verdict reproduced (r -0.07, CI upper 0.35). The Open Targets "clinical" datatype was not used. PASS |
| r357 r279 correction | Table 1 header "LN stage (1 year after cCAR treatment)" checked here via PubMed full text (PMC12857108). Supplement details are relayed and marked as such. PASS |
| r358 BQ24 | Run 17:23:49, 1 h 29 min after addendum 1. 56 rows (51 core + 5 descriptive). No impossible counts (affected <= at risk). Spot checks plausible: BLISS-52 SAE 88/578 vs 36/287; NOBILITY 17/64 vs 18/61. Verdict reported as borderline, not upgraded. PASS |
| r359 PREREG-BQ26 | All 68 fixed arm names exist in their tables, and low/high arms share the same timepoints. The power statement "about 0.8" is conservative: the normal approximation gives about 0.94 at log OR 0.2. Noted; the rule is unchanged. PASS |
| order | No R- items pending. PASS |

**Open small task:** the harm.py LABEL string still says "declared, not fitted". Per r358 it should add "class differences not detected in 51 lupus RCTs (BQ24)". Queued as a code item with a test run.
**Verdict:** PASS. Next: BQ26 run from 19:05 UTC.
