# AUDIT-r280 (rounds 276-279)

**New value:** checks the r277 design-stakes claim and the r278 -> r279 reversal before they reach the design shortlist.

## Finding 1 (minor wording): r277 understated the savings at the top of the range
- r277 said marker enrichment saves "at most about a third". That holds at u = 0.15 (20-21 -> 13-14 per arm, -35%).
- At u = 0.26, u015_split.json gives 30-33 -> 15-18 per arm (about -50%).
- **Corrected:** enrichment saves about a third at u = 0.15 and up to about half at u = 0.26. The conclusion that it is a refinement, not a feasibility issue, still holds: no scenario needs more than 33 per arm. The fix is applied to the r277 round doc.

## Finding 2: the r278 -> r279 reversal is sound, with one caveat added
- r279's base rate pools two activity thresholds: AI > 3 at UPCR < 1 (32353879) and AI >= 2 after clinical remission (36325009). Both come from abstract-level notes in BQ6's screen.
- A pooled 0.21 (0.14-0.31) is a reasonable responder base rate. Even at 0.5, 8/9 has P = 0.02. So the reading that the 8/9 is a labelling artefact stands.
- **Caveat added:** CAR-T could in principle leave more residual activity than standard therapy. Nothing supports that, but the source's supplement is the only way to settle it, and this shell cannot reach it.
- Withdrawing r278's "biopsy activity cannot mark S4" is correct.

## Other checks
- r276 12b timing: PREREG 34c2d75 at 01:24:34 UTC, first search at 02:26:40 UTC. PASS. Prior exposure to 2 sources was declared.
- r277's pre-harvest note was appended to PREREG-BQ11 before the harvest (38e0457 at about 01:58, before 02:26). PASS. The rule was not changed.
- BQ11 design flaw: the S4 event definition required activity only, not activity plus non-response. This was recorded in RESULT-BQ11 and in the re-open condition. PASS.
- Label check: r277 Hypothetical, r278/r279 descriptive. No Supported or Established claims in the window.

**Verdict:** PASS, with 1 minor wording fix (Finding 1) and 1 caveat (Finding 2).
