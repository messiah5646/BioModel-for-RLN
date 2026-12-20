# Round 410 (2026-12-20) — audit of rounds 407–409: PASS, no corrections

Scope: rounds 407 (PREREG-RESTRICTED, 4804d05), 408 (the restricted counts, 8bd11cb) and 409 (the preprint rewrite,
9a8ab29). Round 406 covered 401–405. Every check re-derived from committed files.

| # | Check | Result |
|---|---|---|
| A1 | Rule 12b on round 408 | **PASS.** PREREG committed 15:26:36 UTC, counts read 16:53–16:54 → **1 h 28 min**, as stated. Round 409 needed no clock: it is reporting of already-committed, already-audited numbers, not a test, and introduced no new data. |
| A2 | Connector manifest | **PASS.** The single row matches its payload's md5 and byte count, with `call_utc` < `stamp_utc`. |
| A3 | Round 408's arithmetic | **PASS.** 104 + 42 = 146 and 42/146 = 0.2877, above the pre-registered 0.20; denominator 146 ≥ 40, so powered. Secondary 27/114 = 0.2368. The attribution claim re-derives: 231 − 146 = 85 non-industry trials carrying 105 − 42 = **63** of the 105 non-postings, as written. |
| A4 | The corrected frozen count | **PASS.** `universe_39.txt` holds 39 ids; `g1-reasoning/trials.txt` holds 38; the single difference is NCT07968116, the W3 batch-2 trial. So 39 is right and the preprint's old 38 was stale by exactly that trial, as round 409 stated. |
| A5 | No model code touched | **PASS.** `git diff 4804d05~1..HEAD` touches only the queue, the four status files, the preprint, two round docs and the round-408 experiment directory. Nothing under `lumen/`. |
| A6 | The preprint's new claims match their sources | **PASS.** Each figure in the new §3.3 bullet traces to a committed result: 7 past completion with 0 posted → round 399; 0 of 7 published → round 404; 0.288 / 0.237 / 0.455 → round 408's manifest-stamped counts; "median lag not measurable" → round 405. The evidence label **Supported, n 146** is attached to the only claim that is a measurement over a sample, and it is qualified in place as a base rate from a related population. |
| A7 | Labels are not upgraded anywhere | **PASS.** Round 408's result, round doc, ledger entry, DECISION_LOG row and the preprint all carry the same qualification — proxy filter, known slack direction, not the frozen set's own rate — and the secondary cut is described as descriptive in each, despite being the more favourable number. |

**No corrections.** This is the first audit in several cycles to find nothing, which is worth stating rather than
assuming: rounds 407–409 produced one measurement and one write-up, both narrow, and the write-up was constrained to
numbers that had already passed round 406.

## Standing state

Queue holds **0 `[todo]`**. Next scheduled: W1 weekly 2026-12-21 (connector `hasResults` over the 39 frozen trials,
the 7 overdue first, with the BQ18 efgartigimod NCT05810948 fixed harvest); W-H04 re-check 2026-12-22 (NCT07760480);
next audit round 415. A new big question is pre-registered this slot as round 411.

## Notion sync (done in this round)

Daily Log entry for rounds 407–411 created (page `43c48c61-45ac-81ad-a589-c99946355720`), the five rounds appended to
the Round log child page, and "Where this stands" updated and retitled **"Where this stands (after round 411)"**.
Only material already in the repo was copied across; no new claim was added there.
