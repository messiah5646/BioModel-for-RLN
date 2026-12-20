# RESULT-RESTRICTED (round 408, 2026-12-20): MATERIAL-RISK — about 29% of comparable industry trials never post

**Pre-registration:** `PREREG-RESTRICTED.md`, commit 4804d05, pushed 2026-12-20 15:26 UTC.
**Run:** 16:53–16:54 UTC, **1 h 28 min** after the PREREG commit (rule 12b satisfied).
**Provenance:** 12b-timed (connector provenance). 4 calls, 1 stamped row, `connector/CONNECTOR-MANIFEST-restricted.tsv`.
**New value:** gives the preprint a number that applies to the frozen set, instead of round 405's figure over a
population the frozen set does not belong to.

## 1. Verdict

**MATERIAL-RISK** (pre-registered cut: ≥ 0.20).

| cut | posted | unposted | denominator | unposted fraction |
|---|---|---|---|---|
| **primary** — industry lead sponsor | 104 | 42 | 146 | **0.288** |
| secondary — industry, enrolment ≥ 50 | 87 | 27 | 114 | 0.237 |
| round 405, for comparison — all sponsors | 126 | 105 | 231 | 0.455 |

Every clause but `AREA[LeadSponsorClass]INDUSTRY` is identical to round 405's, so the drop from 0.455 to 0.288 is
attributable to that one clause: of the 231 trials in round 405's set, 146 are industry-led and 85 are not, and the
non-industry 85 carry 63 of the 105 non-postings. **Non-industry trials are where most of the non-reporting lives**,
which is what round 405 suspected and refused to assert without measuring.

Denominator 146 ≥ 40, so the check is powered. The pre-stated failure mode did not occur:
`AREA[LeadSponsorClass]` is a valid search field.

## 2. What the preprint should now say

Round 405 justified a correction and this run supplies it. The restricted figure — **not 0.455** — is the one to
print: among lupus phase-2/3 randomised trials with an industry lead sponsor whose primary completion was at least
24 months ago, **about 29% have never posted results** (23.7% among those enrolling 50 or more).

That is lower than 0.455 and still above the 0.20 cut, so the branch is unchanged in substance: a material share of
the 39 frozen forecasts may never be scorable from the registry, and the preprint should say so rather than print a
bare "first look in 2028". Applied naively to the frozen set, roughly 1 in 3.5 — on the order of 11 of 39 — may never
arrive through the registry. Round 404 showed the literature does not currently cover the ones that are already late.

**This does not withdraw round 405's DESIGN-UNSOUND verdict.** That verdict was taken on the wider population and
stands for it. What changes is which number the frozen set is described with.

## 3. Still not the frozen set's own rate

- "Industry lead sponsor" is a proxy and a loose one, as pre-registered. The W3 screen also requires a dichotomous
  primary endpoint at a registered visit, which no registry field expresses, so this population still contains
  industry trials the screen would reject. The slack runs in a known direction.
- The set is historical and spans reporting regimes; the secondary cut's first unposted id dates from 2010.
- Both cuts are base rates from a related population. Whether *these 39* post is unobservable until they do or do not.
- The secondary cut is descriptive, as declared. It is reported beside the primary and does not replace it, even
  though it is the more flattering of the two.

## 4. What follows

R-20261220-4 now has its number and can run: rewrite the preprint's prospective section to state the unposted
fraction (0.288, industry-restricted, with round 405's 0.455 beside it as the wider figure) next to any first-look
date, and replace the bare "first look 2028" line.
