# Round 416 — audit of rounds 411–415

**Date:** 2026-12-20, 22:25 UTC. **Branch:** rounds-70-72.
**Scope:** commits 58003c6 (r411 PREREG-BQ26), e50456b (r412 BQ26 SCREENABLE), 25e7f7f (r413 PREREG-USSITE),
a36447e (r414 AMENDMENT-W3-reportability), 23fe64b (r415 USSITE STRUCTURAL).
**New value:** the audit is the only step that re-derives a round's numbers from its committed payload rather than from
the prose written about it, and rounds 411–415 are the block in which the project started making claims about *itself* —
about whether its own frozen record can ever be scored — so an error here would propagate into the preprint.

**Convention note:** audit rounds end in 0 or 5, but round 415 went to the gated USSITE run, so this audit sits at 416.
Same precedent as rounds 405/406.

## Verdict: **PASS with one correction.**

| # | Check | Result |
|---|---|---|
| A1 | Rule 12b gap between each PREREG commit and its run | PASS. r411→r412: PREREG 18:55:30, calls 20:24 → **1 h 29 min**. r413→r415: PREREG 20:54:11, calls 21:54–21:55 → **1 h 00 min**, narrow, and already disclosed as narrow in the result file. r414 is an amendment with no run attached; its clock cleared 22:24:36. |
| A2 | Connector manifest rows against the payloads on disk | PASS. bq26 row: 1750 bytes, md5 1ffcd02d… — matches. ussite row: 1554 bytes, md5 f2313ba9… — matches. Both have `call_utc` strictly earlier than `stamp_utc`. |
| A3 | Round 412's five feature counts and both baselines | PASS. 104/146 = 0.7123, 37/51 = 0.7255, 53/67 = 0.7910, 93/108 = 0.8611, 50/58 = 0.8621, and 126/231 = 0.5455. Every posted + unposted sums to its stated n. |
| A4 | Round 415's chunking against the committed universe | PASS. `universe_39.txt` md5 eb73443c… is 39 ids and is sorted ascending; chunk 1 is exactly its first 20 and chunk 2 exactly its last 19, with no overlap and no id outside the file. 14 + 3 = 17, 17/39 = 0.4359. Both findability controls returned their full chunk. |
| A5 | Wilson intervals as printed | PASS. 17/39 → 0.293–0.590 (upper bound below the 0.60 threshold, as claimed); 14/20 → 0.481–0.855; 3/19 → 0.055–0.376; 3/7 → 0.158–0.750. |
| A6 | The secondary overdue set against its own earlier source | PASS. The seven ids in the r415 payload are the same seven as `publook_7.tsv` from round 404 — no substitution. |
| A7 | Nothing in the block changed model behaviour | PASS. `git diff 58003c6~1..HEAD` touches 17 files: the queue, four status files, the ledger, three round docs and the two experiment directories plus the W3 amendment. Nothing under `lumen/`. |
| A8 | Label discipline | PASS. Round 412 labels the 0.861 rate Supported (n 108) and its FDAAA mechanism Emerging, and states against interest that the interval does not stay above 0.85. Round 415's time trend is called post hoc and descriptive in the result, the round doc, the ledger, the decision log and the queue item, and no test is claimed anywhere. Round 414's rule 8 applies to new batches only, and round 415's STRUCTURAL result triggered exactly the reframing its pre-registered branch required. |

## The one correction

Rounds 411–415 wrote, in three places, that **"NCT ids run in registration order."** They do not, quite. Registry ids are
assigned in broadly increasing order as trials register, but they are allocated in blocks, so id order is a close
**proxy** for registration order and not an identity — and because no connector path returns the registry first-posted
date (round 387), the proxy cannot be checked from here at all. The flat version makes the accidental time split sound
like a measured one. Corrected in `RESULT-USSITE-2026-12-20.md`, `docs/rounds/round-415-us-site-share.md` and
`docs/RESEARCH-LEDGER.md`, each with a visible note. The queue item R-20261220-7 already said "only a proxy", so the
pending confirmatory test was never going to rest on the wrong thing; the published prose was looser than the plan.

**The direction to watch, again:** as in round 406, the slip ran toward the tidier story. Three audits in this session
have now found at least one claim written slightly firmer than the evidence, and every one of them was in prose rather
than in a number. The numbers have re-derived cleanly every time.

## What did not get checked

The time trend itself. Confirming or refuting it needs registration dates, which this session cannot obtain for the 39
trials, so A4 could only verify that the chunks are what the file says they are. That is the whole content of
R-20261220-7, and it is why that item carries the instruction to test outside the frozen 39 or else be labelled a
re-description.

*Research and simulation only. Not clinical or drug-development guidance.*
