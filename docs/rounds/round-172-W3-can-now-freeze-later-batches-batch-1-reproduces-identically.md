# Round 172: W3 can now freeze later batches; batch 1 re-runs identically (W3b amendment)

Scheduled run, 2026-11-28. Queue item W3b (PRIORITY, from round 171). Not an audit round. Commit a8993d3.

**Decision this can change:** whether W3 accrues beyond 38 trials at all. If the amended script re-runs batch 1
write-once identically -> W1 weekly runs freeze batch K under the amendment; if not -> fix before any batch K.
**Result: identical -> later batches can be frozen** (first one >= 1 h after a8993d3, 16:26 UTC).

## What was wrong (plain words)
The W3 protocol (PREREG-W3, round 169) says every new lupus trial found later is frozen with the same script,
unchanged. But that script had the 17 first-batch trial IDs written into it and refused any other list. So the rolling
prospective set could never grow, and none of the closed questions (O1/O2/O3/CAL1) could ever reach the trial count
needed to reopen them.

## What changed
- `freeze_w3.py` gets a `--batch K --list --screen --topline --round` mode. The per-trial code is the same function for
  every batch; models, frozen fields and scoring rules are untouched. New md5 9b015625.
- Guards: the list must match the screen's eligible set; no trial already frozen (38: 17 W3 + 21 W1) can be frozen
  again; a trial with posted results is excluded and listed.
- `AMENDMENT-W3-batchK.md` records it and treats it as restarting the 1-h clock (conservative, rule 12b).

## Checks (procedural, stated plainly)
- Selftest PASS (extended with batch-K guards on temporary files).
- Batch 1 re-run with the new script: write-once compare raised nothing; committed freeze md5 037d1bbf unchanged.
- Trying to freeze batch 1 again as "batch 2" is refused; nothing written.
- 21 tests pass; provenance md5 checks all true.
- Comparisons made this round: 0 (no outcome data touched; no model scored).

## Was the queue item right?
Yes: the round-171 observation was correct (hard-coded list + round 171 in `_meta`).

## Evidence labels
No empirical claim in this round. Settlements and their labels unchanged.

## Next
PRIORITY: RT-20261128-1 cure-identifiability pre-check (simulation). W1 weekly (next due) now also freezes any new
eligible W3 trials via the batch-K procedure.

Sources: PREREG-W3.md (ec6a487), AMENDMENT-W3-batchK.md (a8993d3), round-171 doc.
Research and simulation only. Not clinical advice.
