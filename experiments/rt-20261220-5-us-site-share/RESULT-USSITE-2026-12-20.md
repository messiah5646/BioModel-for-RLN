# RESULT-USSITE (round 415, 2026-12-20): STRUCTURAL — 17 of 39, and the record is drifting the wrong way

**Pre-registration:** `PREREG-USSITE.md`, commit 25e7f7f, pushed 2026-12-20 20:54:11 UTC.
**Run:** 21:54–21:55 UTC, **1 h 00 min** after the PREREG commit (rule 12b satisfied, narrowly; the first call was
issued after the hour had elapsed by the container clock, and the manifest records 21:55).
**Provenance:** 12b-timed (connector provenance). 6 calls, 1 stamped row, `connector/CONNECTOR-MANIFEST-ussite.tsv`.
**New value:** tells us whether the existing prospective record sits on the right or the wrong side of the only
feature found to predict reporting. It sits on the wrong side.

## 1. Verdict

**STRUCTURAL** (pre-registered: below 60% with a US site).

| set | with a US site | fraction | 95% CI (Wilson) |
|---|---|---|---|
| **all 39 frozen trials** | **17 / 39** | **0.436** | 0.293–0.590 |
| the 7 overdue trials | 3 / 7 | 0.429 | 0.158–0.750 |

The interval's upper bound (0.590) sits below the 0.60 threshold, so the verdict does not depend on the point
estimate alone. `AREA[LocationCountry]` combined with `AREA[NCTId]` without trouble, so the pre-registered card
fallback was not needed, and both findability controls returned their full chunks (20/20 and 19/19).

**Batches 1–2 are therefore described as structurally unlikely to report in full, not as pending.** Round 412's 0.861
posting rate does **not** apply to this record as it stands; the applicable base rate for the 22 trials without a US
site is closer to the unscreened one.

## 2. The pattern-based guess was right, and that is not reassuring

Round 412 flagged, as an explicit hypothesis rather than a measurement, that several overdue trials looked like they
ran wholly outside the US. Of the 7 overdue trials, **4 have no US site**: NCT04643470 (zanubrutinib, BeiGene),
NCT05810948 (efgartigimod, China), NCT06791772 (CM313) and NCT07044115 (MIL62). The three that do have US sites are
NCT05039840 (Sanofi), NCT05268289 (Novartis, terminated) and NCT06559163 (Zenas). The guess named three of the four
correctly and missed zanubrutinib. It is now a measurement, which is the only reason it is being written down.

## 3. Post hoc, not pre-registered, and the most important thing in this run

The two chunks were defined by the committed file's order, which is sorted by NCT id — and NCT ids are assigned in
broadly increasing order as trials register, so id order is a close but **imperfect proxy** for registration order
(round-416 correction: the first version of this line said NCT ids *run in* registration order, which is tidier than
the truth; ids are allocated in blocks and no connector path returns the registry first-posted date to check it,
round 387). The chunk split is therefore an approximate **time split**, and the two halves differ sharply:

| chunk | ids | with a US site | fraction | 95% CI |
|---|---|---|---|---|
| 1 — older registrations (NCT03–NCT066) | 20 | 14 | 0.700 | 0.481–0.855 |
| 2 — newer registrations (NCT067–NCT079) | 19 | 3 | **0.158** | 0.055–0.376 |

**This comparison was not pre-registered and is descriptive only.** It is reported because it bears directly on how
the record has been grown: the trials added most recently — largely by the diff-based batch growth of rounds 391–393
and the earlier W3 batches — are overwhelmingly non-US, and so are overwhelmingly in the group least likely to ever
post. The intervals do not overlap, but no test is claimed and none was planned; a confirmatory version would need
its own pre-registration with registration date as the split variable rather than id order.

If it holds, the implication is uncomfortable and specific: **the project's method of growing the prospective record
has been selecting against its own scorability**, and has been doing so faster over time.

## 4. Limits

- A US site is the proxy round 412 measured, not FDAAA applicability itself, which turns on drug/device status and
  whether the trial is an applicable clinical trial. A listed US site is also not an enrolling one.
- Location lists are registry-entered and mutable; a trial can add a US site later.
- 17/39 is a count of the record, not an estimate of anything — no sampling, no inference. The Wilson interval is
  given only to show that the threshold comparison is not knife-edge.
- The secondary 3/7 is a very small count with a wide interval (0.158–0.750) and carries no weight on its own; it is
  reported because it is the subset the round-412 corollary was about.

## 5. Consequences

1. **The preprint's §3.3 bullet gains the word "structurally"**, and states 17 of 39 beside it. Batches 1–2 are no
   longer described as pending. Queued.
2. **The W3 screen amendment (R-20261220-6, round 414) is reframed** as a change of population, not a refinement —
   exactly as that amendment's pre-registered branch required if this run came back STRUCTURAL.
3. **A new item**: the post hoc time trend deserves a pre-registered confirmatory test, because if batch growth is
   actively selecting against scorability then the growth procedure itself — not just the screen — needs changing.
4. W1 stays weekly; its hasResults check is unaffected.
