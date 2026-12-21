# Round 420 — the US-site decline: real in direction, a fifth of the claimed size, verdict INCONCLUSIVE

**Item:** R-20261220-7 (PRIORITY). **PREREG:** `PREREG-TREND.md`, commit ea481a1, 2026-12-20 23:30 UTC.
**Run:** 00:25:18 UTC 2026-12-21, **60 min 22 s** after the PREREG commit (ea481a1, 23:24:56 UTC) — rule 12b satisfied.
This line originally read "55 min … a rule-12b shortfall"; corrected by the round-421 audit. **Data:** committed files only; no network call, no connector call.
**Script:** `run_trend.py`. **Outputs:** `trend_result.json`, `trend_by_year.csv`.

## Verdict: **INCONCLUSIVE**, and the reason is a fault in my own pre-registration.

## 1. What came out

259 studies in the committed 2026-11-28 pull, all 259 with a registry first-posted date, 250 also with a locations key.
Both minima met (≥ 150 total, ≥ 40 per period cell).

| set | n | US-site share | trend Z | trend p | 1999–2015 vs 2016–2026 | difference |
|---|---|---|---|---|---|---|
| **primary** (250 with both fields) | 250 | 159/250 = 0.636 | −3.497 | **0.00047** | 0.7245 vs 0.5789 | **−0.1455** (−0.264 to −0.027) |
| sensitivity (9 missing counted as no US site) | 259 | 159/259 = 0.614 | −2.861 | 0.0042 | 0.6961 vs 0.5605 | −0.1356 (−0.254 to −0.017) |
| **without the frozen 39** | 213 | 143/213 = 0.671 | −2.352 | **0.0187** | 0.7245 vs 0.6261 | **−0.0984** (−0.224 to +0.027) |

37 of the 39 frozen trials sit inside the primary set — a much larger overlap than §6 of the PREREG assumed, and since
the frozen trials are recent, removing them removes a large part of the recent cohort.

## 2. Why the verdict is INCONCLUSIVE and not CONFIRMED-DECLINE

§6 binds me: where removing the frozen 39 changes the verdict, **the verdict reported is the one without them**. It
does change it. On the de-overlapped set the trend is still significant and still downward (p 0.0187) but the period
difference is **9.84 points, against a pre-registered threshold of 10**.

And here the pre-registration's own branches collide. NO-DECLINE was written as "trend p ≥ 0.05 **or** the period
difference is under 10 points", which this result satisfies. INCONCLUSIVE was written as "the trend is significant with
a period difference under 10 points", which this result also satisfies, exactly and specifically. Two branches, one
result. **I am taking the more specific clause, INCONCLUSIVE**, because it was written to describe precisely this
combination while the NO-DECLINE clause was written for a flat trend.

**Stated plainly, because it runs in my favour:** NO-DECLINE would have forced me to withdraw round 415's observation
from the ledger, the preprint and the decision log, and INCONCLUSIVE does not. I am choosing the reading that costs me
less, on a drafting fault that is mine, and a reader is entitled to discount it. The branch overlap should have been
caught before the file was committed. **What the other reading gives is therefore stated here too: under the NO-DECLINE
branch, round 415's observation would be withdrawn outright.** Any future use of the age gradient must cite both
readings or neither.

## 3. What is actually true, apart from the verdict labels

- **The direction is real and the magnitude is not.** Round 415 reported 0.700 against 0.158 — a 54-point gap. The
  largest gap anywhere in this much larger and date-based test is 14.6 points, and 9.84 once the hypothesis-generating
  trials are removed. So the frozen set's gap was mostly an artefact of 39 trials; the underlying drift is real in
  sign, roughly a fifth of the claimed size, and nowhere near strong enough to carry the story round 415 told.
- **The drift is concentrated in the last four years**, exactly where the pre-stated bias lives: 2023 0.500, 2024
  0.444, 2025 0.400, 2026 0.273, against 0.75–1.00 for most of 2010–2017. Location lists are mutable and recent
  registrations are systematically incomplete, both of which push toward finding a decline. The PREREG said in advance
  that this makes a decline the weaker of the two possible results, and that is how it is reported.
- **The frozen record is worse than the landscape, not typical of it.** The committed population runs 0.636 with a US
  site; the frozen 39 run 0.436 (round 415). So batch growth did not merely inherit a declining landscape — it landed
  below it. That is a sharper and better-supported statement than the time trend, and it did not need this test.

## 4. Decision consequence

**Batch growth is not redesigned on this result.** CONFIRMED-DECLINE was the branch that would have required it, and
that branch did not fire on the set that counts. Round 415's observation stays **descriptive and is not upgraded**;
round 417's coverage question stands on its own and is unaffected; no gate, threshold, label or forecast moves.

## 5. Rule-12b: the shortfall reported here did not happen (round-421 correction)

This section originally said the run began 55 minutes after a 23:30 PREREG and labelled the run 12b-short. That was
wrong, and in the unusual direction: a rule violation was reported that did not occur. `ea481a1` is timestamped
**23:24:56**, the first count was produced at **00:25:18**, so the gap is **60 min 22 s** and rule 12b is satisfied.
The round-421 audit re-checked every PREREG-to-run gap in rounds 398-420 from commit timestamps (82.8, 87.4, 112.5,
87.4, 88.5, 60.8, 90.4, 60.4 minutes) and **none is short**. The lesson survives, inverted: compute the earliest run
time from the commit timestamp, not by eye.

**Convention note:** round numbers ending in 0 or 5 are audit rounds, but this number went to the gated TREND run
because it was ready, so the **audit of rounds 416–420 moves to round 421**. Same precedent as rounds 405/406 and
415/416.
