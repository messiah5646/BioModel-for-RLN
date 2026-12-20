# Round 415 (2026-12-20) — STRUCTURAL: only 17 of the 39 frozen trials have a US site

**Item:** R-20261220-5, pre-registered at round 413 (commit 25e7f7f, 20:54:11 UTC), run 21:54–21:55 UTC.
**Convention note:** audit rounds end in 0 or 5; this number went to the run because it was gated and ready, so the
**audit of rounds 411–415 moves to round 416**. Same precedent as rounds 405/406.
**New value:** tells us which side of the only reporting-predictive feature the existing record sits on.

## Verdict: STRUCTURAL (pre-registered cut: below 60%)

**17 of 39** frozen trials have at least one US trial site — **0.436**, Wilson 95% CI 0.293–0.590, whose upper bound
is below the threshold, so the verdict does not rest on the point estimate. Of the 7 overdue trials, 3 of 7 have one.
Both findability controls returned full chunks (20/20, 19/19), and `AREA[LocationCountry]` combined with
`AREA[NCTId]` without trouble, so the pre-registered card fallback was not needed.

**Batches 1–2 are structurally unlikely to report in full, not pending.** Round 412's 0.861 posting rate does not
apply to this record as it stands.

## The round-412 guess was right

Four of the seven overdue trials have no US site: zanubrutinib (BeiGene), the Chinese efgartigimod study, CM313 and
MIL62. Round 412 named three of those four as a hypothesis; it is now a measurement, which is the only reason it is
being asserted.

## Post hoc, not pre-registered — and the most important finding here

The two chunks follow the committed file's id order, and NCT ids are assigned in broadly increasing order as trials
register, so id order is a close but imperfect proxy for registration order (corrected in round 416) and the split is
accidentally a time split:

| chunk | ids | US site | fraction | 95% CI |
|---|---|---|---|---|
| older registrations | 20 | 14 | 0.700 | 0.481–0.855 |
| newer registrations | 19 | 3 | **0.158** | 0.055–0.376 |

**Descriptive only, no test claimed, not planned.** But if it holds, the implication is specific and unwelcome: the
project's own method of growing the prospective record has been **selecting against its own scorability, faster over
time**. A confirmatory version needs its own pre-registration with registration date as the split variable rather than
id order. Queued.

## Limits

A US site is the proxy round 412 measured, not FDAAA applicability, and a listed site is not an enrolling one.
Location lists are mutable. 17/39 is a count of the record, not an estimate; the interval is given only to show the
threshold comparison is not knife-edge. The 3/7 secondary count carries no weight alone (CI 0.158–0.750).

## Consequences

The preprint gains "structurally" with 17 of 39 beside it; the round-414 screen amendment is reframed as a change of
population, exactly as its pre-registered branch required on a STRUCTURAL result; and the time trend gets its own
pre-registered test, because if growth selects against scorability then the growth procedure needs changing, not just
the screen.
