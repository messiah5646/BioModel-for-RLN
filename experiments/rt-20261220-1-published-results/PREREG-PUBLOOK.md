# PREREG-PUBLOOK: do the overdue frozen trials have PUBLISHED primary results?

**Item.** Reviewer route RT-20261220-1 (claude/REVIEW-2026-12-20.md), round 402, 2026-12-20 UTC, branch rounds-70-72.
**This run commits and pushes this file and ENDS (rule 12b).** The literature look happens in a LATER run, no earlier
than one hour after this push.

**New value:** every scoring plan in this project assumes results arrive through ClinicalTrials.gov. Round 399 showed
that assumption is the binding constraint: 7 frozen trials are past primary completion and none has posted, three of
them 17–23 months late. Nobody has yet asked whether those results exist **in the literature**. If they do, the first
G1 look moves from 2028 to early 2027; if they do not, "no look before 2028" is confirmed from a second, independent
source instead of resting on registry behaviour alone. Counts and citations only; no forecast is read, scored or
touched.

## 1. Decision this can change (rule 7)

- **PUBLICATION-PATH:** ≥ 3 of the overdue trials have an extractable published primary endpoint (definition in s3)
  → amend PREREG-G1 and PREREG-W3 with a **secondary, separately labelled, publication-sourced scoring path**, and
  take the first G1 look in January 2027 rather than 2028. Such a look is **reported on its own and never pooled**
  with a registry-sourced look.
- **CONFIRMED-NO-LOOK:** ≤ 2 → the "no gate can cross before 2028" statement of round 399 is confirmed from a second
  source, and the preprint says so plainly instead of leaving the prospective line open-ended.
- The ADD/FAIL thresholds of PREREG-G1 s8 and the W3 rules are **not** changed either way. This decides the *source
  and date* of the first look, not any verdict.

## 2. Trials (fixed before the search)

The overdue set from round 399, committed in `experiments/rt-20261219-1-scoring-date/dates_39.tsv`:
NCT04643470, NCT05039840, NCT05268289, NCT05810948, NCT06559163, NCT06791772, NCT07044115 — **7 trials**.
NCT06859931 is **excluded** here and joins at the first weekly on or after 2027-01-01 (round 401's convention).
No trial is added or dropped after the first search runs.

## 3. Procedure (PubMed and bioRxiv connectors only)

Per trial, in this fixed order, recording every query verbatim with one `stamp_connector.py` row per call:
1. PubMed `search_articles` on the bare NCT id.
2. PubMed `search_articles` on `<intervention> AND (lupus nephritis OR systemic lupus erythematosus)`, intervention
   taken from the committed freeze record (zanubrutinib, SAR441344, iptacopan, efgartigimod, obexelimab, CM313,
   MIL62), restricted to 2024-01-01 onwards.
3. bioRxiv/medRxiv `search_preprints` over the same window for any trial with no PubMed hit.

**"Extractable published primary endpoint" (fixed definition, all four required):**
(a) a peer-reviewed article or preprint reporting that trial, identified by NCT id or by drug + phase + population;
(b) the **pre-registered primary endpoint** of the frozen record, at the registered visit;
(c) **arm-level** numbers — responders and total, or a proportion with its denominator, per arm;
(d) an active arm and the control arm the frozen forecast was made against.
A congress abstract counts only if (b), (c) and (d) are all present in the abstract text itself.

Output: `publook_7.tsv` (nct, hits, best citation, extractable yes/no, which of (a)–(d) failed) and a count. The
arm-level numbers are **not** transcribed in that run and no Brier score is computed: the look reports only whether a
scorable report exists.

## 4. Stated in advance

- **Bias, and how it is handled.** Positive trials publish sooner, so the published subset is biased in the direction
  that flatters a forecaster. Any publication-sourced look must therefore be reported separately, with the **count of
  unpublished overdue trials printed beside it**, and must never be pooled with registry-sourced scoring.
- An absence of hits is weak evidence: a trial may be published under a name none of the three queries matches. The
  result reports "no hit for the committed queries", never "not published".
- NCT05810948 (efgartigimod) is one of these 7 and is also the subject of the standing BQ18 fixed harvest. This look
  supersedes nothing: BQ18 keeps its own pre-registered harvest rule, and this run reads **no result values**.
- Provenance label: anything found is **12b-timed (connector provenance)**.
- PREREG-G1 s2 notes the model has read published results up to its training cutoff. A trial already published is
  therefore **not clean** for G1's prospective claim; if PUBLICATION-PATH is taken, each publication-scored trial must
  carry its publication date beside the freeze date, and any trial published before the freeze is dropped from the
  G1 look rather than scored.

**Run no earlier than one hour after this file's commit.**
