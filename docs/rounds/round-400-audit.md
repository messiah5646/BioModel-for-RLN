# Round 400 — audit of rounds 396–399

**Date:** 2026-12-19 UTC · **Branch:** rounds-70-72 · **Verdict: PASS, with one rounding correction.**
Audit rounds re-derive the last block's claims from committed files only; nothing new is tested here.

## Checks

| # | Check | Result |
|---|---|---|
| A1 | `test_model_field.py` (round 397) re-run | **PASS** on all three branches |
| A2 | MODEL-MAP.tsv covers both freezes, with the right models | 37 rows; the 36 trials of the 2026-12-04 freeze → `claude-opus-5-5`, NCT07968116 → `claude-opus-5`; md5 `7e98193e2240c4d3110351e4ae404f53` |
| A3 | Nothing in `lumen/` changed behaviour in 397–399 | only `lumen/score.py` touched, and the diff is five added IMPL_NOTES lines of text — no code path |
| A4 | Round 399's counts re-derived from committed `dates_39.tsv` | 39 rows matching `universe_39.txt` exactly; **18** complete before 2027-07-01 (claimed 18); **7** already past completion (claimed 7, same ids) |
| A5 | Connector manifest | 4 rows, every `md5` and byte count matches its payload file, every `call_utc` earlier than its `stamp_utc` |
| A6 | Rule 12b timing | PREREG committed 2026-12-19 12:30:50 UTC, first stamped call 13:53:40 UTC — **1 h 23 min** later |
| A7 | The universe is the union it claims to be | `trials.txt` (38) ∪ the two W3 freezes (18) = exactly the 39 ids; the 16 RT-SITE trials are a **subset** — the reviewer's "39 + 16" would indeed have double-counted |

## Correction

Round 399 printed criterion (b) as "137 × p 0.069 = **9.5**". Recomputed exactly: 137 × 18/261 = **9.4**. Corrected in
`RESULT-SCOREDATE-2026-12-19.md` and the round-399 doc. The verdict is unaffected — both numbers fall below the
pre-registered threshold of 10, and the decision rested on criterion (a) alone.

## Limitations carried forward (not new)

- The two G1 freezes are write-once and still read `claude-opus-5-5` in `_meta.model_configured`; the correction for
  the 4 batch-K records lives in MODEL-MAP.tsv, so **anyone scoring must read the map, not that field**.
- `model` is the configured id; the serving model behind it is not observable from here.
- Everything read in round 399 is **12b-timed (connector provenance)**, and the payload files hold a transcribed field
  subset, not full search payloads.
- Every statement about *when* trials will report is a forecast (completion dates are mutable), labelled Hypothetical.
  The one Established fact is the registry contents on 2026-12-19: n 39 frozen trials, 4 stamped calls, 7 past
  completion with 0 results posted.

## Where this leaves the loop

Nothing is `[todo]`. The ranked work, per the round-399 decision: the **weekly** `hasResults` check on the 39 frozen
trials (the 7 overdue ones first) > BQ18 efgartigimod NCT05810948 fixed harvest at each weekly > W-H04 re-check
2026-12-22 (NCT07760480) > next audit r405. Registry diffs for newly registered trials are **no longer** a priority.

## Notion sync (audit round)

Daily Log entry added for rounds 396-400 (commits 1e12568, ca936f6, 311dbd3, bb210d2, 2bb5996, 85e7fd4); rounds 397-400 appended to the Round log; "Where this stands" updated and retitled "Where this stands (after round 400)". Only material already in the repo was copied; no new claims.
