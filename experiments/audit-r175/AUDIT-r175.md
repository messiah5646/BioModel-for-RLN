# Audit round 175 (rule 10): rounds 171-174

Scheduled run 2026-11-28 19:24-20:40 UTC. Clean scratch worktree at 1af8302 (branch rounds-70-72), removed after use.

Decision this can change: whether batch-K W3 freezes and `lumen reset-check` stay as shipped, whether any r171-174 label
is downgraded, and whether rounds-70-72 is ready to merge. If a freeze md5 changed, a script post-dates its result, a
re-run differs, or any of the 38 pooled trials has posted results -> withhold, branch not ready; if all check -> proceed.

## Reproduction / checks
| Check | Result |
|---|---|
| `pytest tests` (clean worktree) | 26 passed |
| `python3 -m lumen.cli verify` | 5/5 md5 true |
| FROZEN-MD5.tsv (8 freezes) | 8/8 match; 1 commit each |
| r171 timing | PREREG-W3 ec6a487 13:28:35Z -> 17 sources fetched 15:25:55-56Z (sources/MANIFEST.tsv) -> script 181448c 15:27:58Z -> freeze da433de 15:28:37Z (2 h 00 m) |
| r171 `freeze_w3.py --selftest` / batch-1 re-run | PASS / write-once wrote .reruns/, no ProvenanceError (identical minus stamps); md5 037d1bbf unchanged; git status clean |
| r171 numbers | median assurance 0.1446 (17 trials); SRI-4 0.064-0.485 (11), BICLA 0.122-0.340 (3), LN 0.061-0.160 (3); W1-21 0.056-0.420 - all as in the round doc |
| r172 batch-K guard | `--batch 2` with the batch-1 list refused (AssertionError: 17 already frozen); nothing written |
| r172 freeze_w3.py md5 | 9b015625 = AMENDMENT-W3-batchK |
| 38 pooled trials | CT.gov v2 re-queried ~19:30Z: 38/38 hasResults false (19 recruiting, 12 active-not-recruiting, 4 not yet, 2 completed, 1 terminated) |
| r173 `cure_ident_sim.py` re-run | 28 m 45 s; .reruns/cure_ident_result.rerun.json identical to committed result minus stamps. Script 12078c3 17:25:53Z before result d37a6f5 17:55:40Z |
| r173 positive control | not re-run (descriptive, posctrl_output.txt committed 7f78185 after primary) |
| r174 `cure4_design_sim.py` re-run | 40 m 08 s; identical minus stamps. Script a7d767b 18:27:16Z before result 9df2df4 19:00:40Z; md5 5ac2be67 / dc90e7fb |
| r174 numbers (from cure4_result.json) | R1 max power 0.305 (doc "<= 0.30": rounding, read <= 0.31); R2/R3 smallest design pi 0.5 = n 25 x 10 y; R3 min F at n 25/50/100 = 10/5/3, R2 10/10/5; R3 Lomax FP at separating designs 0.385-1.00 (all 0.17-1.00) = r174 correction; R2 Lomax-robust designs match the doc list; k 0.3 n 400 R3 FP 0.155-0.18; current-status R3 power 0.205-0.445, FP 0.08-0.185 |
| r174 CLI | `lumen reset-check 25 10` and `50 4 --data current-status` print what r174 says |

## Findings
1. **No verdict or label changes.** All four rounds' load-bearing outputs reproduce exactly.
2. **Display over-statement in `lumen reset-check` (fixed here, display only).** The verdict said a separating design tells
   cure from "a Weibull-type long remission (power >= 0.80, false-positive <= 0.10)". The pre-stated separation rule uses
   only the *matched* Weibull (shape 0.5, matched on 24-month remission). Against the least-favourable (closest-fitting)
   Weibull, R3's false-positive rate exceeds 0.10 at **13 of its 48 separating designs** (0.105-0.295; mostly 15 y or
   n >= 200; e.g. n 400 x 15 y: 0.27-0.30). R2 has 0 such designs. Fix: verdict now says "matched Weibull", adds
   `fp_weib_lf_max` and a closest-fitting-Weibull sentence when it exceeds 0.10; registry text updated; 1 new test
   (27 pass). Which designs "separate" is unchanged. CURE5 should require FP <= 0.10 against the least-favourable
   Weibull as well as Lomax.
3. **Minor wording:** r174 "power <= 0.30" for R1 is 0.305 (<= 0.31). No consequence.
4. Open reviewer minors R-20261128-3/-4/-5/-6 remain open (own queue items).

## Tests counted, rounds 171-174
r171 0 decision comparisons (freeze; 2 exact cross-checks); r172 0; r173 1 decision comparison (primary power/FP, pre-stated in
script) + 36 sensitivity rows + 1 descriptive positive control; r174 1 decision comparison (separation on the grid) + 300
scenarios descriptive, R2-vs-Lomax post hoc. This audit: 0 new comparisons (1 descriptive re-read of fp_weib_lf).

## Labels
No Supported/Established claim in the window. r173/r174 claims are Hypothetical (simulation); r171 counts stated plainly.
No claim rests on n < 10 patients. No downgrades.

## Verdict
**PASS on code and labels**, one display fix applied. W3 batch-K freezes proceed under AMENDMENT-W3-batchK unchanged;
`lumen reset-check` stays shipped (supporting, Hypothetical) with the corrected wording. Branch rounds-70-72 is ready to merge.

## Addendum (second, overlapping run, 2026-11-28T20:24-21:25Z; independent re-check, no new comparisons)
A second scheduled run took A175 believing the 19:24Z run had stalled (no commit for an hour); its own audit commits were
discarded in favour of this one. Its independent clean-worktree checks agree (tests, W3 batch-1 rerun identical, 8/8
freezes, cure_ident full rerun identical, cure4 seeded 10-scenario subset 10/10 identical, same 13/48 finding). Two small
wording points this audit missed:
- r174 "R2 keeps Lomax FP <= 0.10 ... (pi 50%: n 50 x 15 y, ...)": n 50 x 15 y is 0.105 (> 0.10; subset re-run
  identical). At pi 0.5 the R2 Lomax-robust designs are n 100 x 15 y, n 200 x 10-15 y, n 400 x 10-15 y. Post hoc,
  descriptive; no decision depends on it.
- r174 "R3's FP rises to 0.12-0.18 at n 400 when k 0.3": it already exceeds 0.10 at n 50 x 10 y (0.105) and
  n 100 x 10 y (0.115); 0.155-0.18 at n 400. Descriptive; CURE5 checks R3's optimiser.
Verdict unchanged: PASS.
