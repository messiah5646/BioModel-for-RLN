# Round 215: audit of rounds 211-214 passes - all three studies re-run identically, one over-strong sentence in round 212 corrected

Scheduled run 2026-12-07 11:23 UTC. Audit round (rule 10) of rounds 211 (C9 parked), 212 (C10 harm readout), 213
(PREREG-G5) and 214 (G5 robust x3).

**Decision this can change:** whether C9 stays parked, whether the round-212 harm statements and the round-214
registry text ("robust across 64 sampled parameter sets") stand or are corrected, and whether branch rounds-70-72 stays
ready to merge.

## Result
- Procedural: in a clean worktree, 180 tests pass; `lumen verify` 5/5; 9/9 frozen forecasts unchanged; every changed
  code file matches its recorded md5.
- Procedural: the three studies re-run from committed code with zero differences apart from the stamps: the C9 power
  pre-check, the C10 harm study and the G5 robustness study (64 sets). Every number in the round 211, 212 and 214
  docs matches its result file.
- Procedural: order holds. Scripts were committed before results, and C10's tests before its code. G5 ran
  1 h 01 m after its PREREG push (rule 12b).
- **Wording corrected (round 212).** "Gating is worth it only if harm per unit exposure is several times more costly
  than kidney damage" was never computed, because the model has no common scale for harm and damage. It now reads:
  gating pays only if the harm it saves (17-20%) is valued above the extra damage it causes (2.1x), which the model
  cannot weigh.
- Record: power_c9.py added to V4-CODE-MD5 (v4.15).
- Count: one pre-registered simulation test (G5) and one power pre-check in the window; 0 comparisons on outcome
  data; no Supported/Established claims; nothing downgraded.

**Verdict: PASS. No verdict, label or slot change. Branch rounds-70-72 is ready to merge.** C9 stays parked; the
`intervention` registry text stands.

where-this-stands (project) and Notion (Where this stands, Round log, Daily Log) are refreshed through round 215.

Sources: experiments/audit-r215/AUDIT-r215.md.

Next queue item: the queue is empty, so the next run applies rule 9 / 9b. W1 is due 2026-12-14; W2 is blocked by network.
