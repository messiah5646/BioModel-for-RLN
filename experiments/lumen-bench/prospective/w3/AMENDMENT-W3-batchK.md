# AMENDMENT-W3-batchK (round 172, 2026-11-28 UTC) to PREREG-W3 (ec6a487)

**Restarts the 1-h clock (rule 12b, conservative):** this amendment changes how later batches are included (code path),
so the first batch-K freeze runs >= 1 h after this push. Models, frozen fields, metrics, re-open n, pass rules and the
batch-1 freeze are unchanged.

## Why
PREREG-W3 s4 says later batches are frozen "with `freeze_w3.py` unchanged", but `freeze_w3.py` (as committed 181448c,
used for batch 1) asserts the eligible set equals the 17 batch-1 NCTs and writes `"batch": 1, "round": 171` into
`_meta`. A later batch could therefore never be frozen without editing the script, which s4 forbids. Without this
amendment W3 stops at 38 trials and no rule-8 settlement can reach its re-open n (s8: 20/50/100).

## What changes (code only; `freeze_w3.py` new md5 9b015625864f624365e4a4d98047c0a0)
1. The per-trial body of the batch-1 loop is moved, unedited, into `trial_record(...)`; batch 1 and batch K both call it.
   Output writing moved into `_write(...)` (same stamp handling, same `lumen.provenance.write_frozen`).
2. New mode `--batch K --list <targets CSV> --screen <manual-screen CSV> --topline <topline screen md> --round N --date D`
   (K >= 2). The targets CSV has exactly the `w3_targets.csv` columns; its NCT set must equal the screen's `eligible` set;
   every NCT must be absent from all earlier `frozen_W3_batch*` files and from the 21 W1/REC1 trials (no re-freezing);
   a record with `hasResults` not false is excluded and listed in `_meta.excluded` (PREREG s4 rule, which batch 1 met by
   assertion). Output `frozen_W3_batch{K}_{date}.json`, write-once, md5 to FROZEN-MD5.tsv as for batch 1.
3. Batch K does NOT add the `assurance_W1_21` block (the s4 exception was for the first-batch freeze only).
4. Batch 1 is reachable only with no `--list/--screen/--topline/--round` (unchanged path, hard-coded `BATCH1`).
5. Selftest extended with the batch-K guards on temporary files (list/screen mismatch is caught; all 38 frozen NCTs seen).

## Check done before this push (round 172)
- `--selftest` PASS.
- Real batch-1 re-run with the amended script: `write_once` wrote `.reruns/frozen_W3_batch1_2026-11-28.rerun.json` and
  raised nothing, i.e. content identical to the committed freeze minus stamps; committed file md5 037d1bbf unchanged.
- `--batch 2` given the batch-1 list is refused (17 NCTs already frozen); nothing written.
- tests/ 21 pass; `pv.verify_all()` true.

## Standing procedure for batch K (replaces the s4 sentence "with freeze_w3.py unchanged")
W1 weekly run: re-pull the two CT.gov queries via `fetch.sh`, re-run `catalogue_w3.py` unchanged, apply the same manual-
screen reasons to NEW candidates only into `manual_screen_batchK.csv` and `w3_targets_batchK.csv` (registry text only),
fetch each eligible record into `w3/sources/` via `fetch.sh`, topline screen into `topline_screen_batchK_<date>.md`;
commit those; then, in a later commit, run `freeze_w3.py --batch K ...` at md5 9b015625 (any further script change
needs another amendment). Freeze only if >= 1 eligible new trial.

Research and simulation only. Not clinical or drug-development guidance.
