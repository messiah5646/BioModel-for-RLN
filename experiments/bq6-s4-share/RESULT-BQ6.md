# RESULT-BQ6: how common is ongoing kidney activity in LN non-responders? (round 258)

**Timing:** 12b-timed (wording corrected by audit r260; 'verifiably' is reserved for fetch.sh data). PREREG bda1121 at 15:24:24 UTC; first search at 16:24:39 UTC. Pooling code and power check were committed before any harvest (12c3483). Data were read through the PubMed connector (abstracts plus open PMC full text), not through fetch.sh, because NCBI is blocked by the proxy. So this is "12b-timed", not "verifiably pre-registered".

**Screen:** 262 unique PMIDs (q1 156 + q2 137, overlap 31); per-paper decisions are in screen.tsv. Most repeat-biopsy papers study flares or responders, or report class change without counts of active non-responders.
- 3 studies met inclusion (included.tsv): 36 non-responders in total.
- 2 more give fractions without group n (21931127: no remission 86% active, partial remission 67%; 24401872: ongoing proteinuria 40% active). Neither has an open full text.

| Study | Non-responders | Active | Activity definition |
|---|---|---|---|
| 42044932 (adults, multicentre) | 6 | 2 | AI > 0 |
| 40131447 (children) | 12 | 11 | persistent proliferative class |
| 35568438 (multicentre) | 18 | 11 | AI >= 2 (reported 61.8%) |

**Audit r260 notes:**
- Q2 batches and late q1 batches were screened with a keyword filter: an abstract was read in full only if it mentioned repeat/serial biopsy AND non-response, refractory or partial response. Papers that report activity counts without those words could have been missed, so the count of 3 studies is a floor.
- 42044932 uses AI > 0, a looser definition than the PREREG's AI >= 2; it qualifies only as the authors' own label. Without it the pool is 0.74 (0.38-0.93) on n 30.

**Verdict (pre-registered rule): UNDERPOWERED** (3 studies but only 36 patients, below the 40 needed).

**Descriptive only** (random-effects pool): p_act = 0.64 (95% CI 0.33 to 0.86; tau2 0.74). Leave-one-out estimates range from 0.53 to 0.74. No study reports activity within a serology-quiescent subset, so p_act_q cannot be estimated.

**What it means (Hypothetical, not a verdict):**
- Even with 4 more patients the rule would read UNRESOLVED, not "all-comers". The upper bound on the S4 share is about 0.86, far above 0.25, so the open literature cannot rule out a large S4 share.
- About two thirds of non-responders still show histological activity. That fits S4, S1 or S5 (incomplete systemic control) and argues against damage-only (S2) as the majority type.
- This contrasts with G13 and BQ1, whose few post-B-cell-therapy discordant cases looked like damage (n 3 and n 6, abstracts). Those were after deep B-cell depletion, while BQ6 covers standard therapy. The gap between the two settings is the S4 question itself.
- BQ2 "stratify first" and BQ4-C stay conditional.

**What would decide it:** repeat-biopsy activity within serologically quiescent or B-cell-depleted non-responders. The same open-data gap remains (watch list: NCT07729826 2028-12).
