# C5 scorer: implementation choices fixed before any outcome exists (round 204, 2026-12-04)

`lumen/score.py` (`lumen score rec1|g1 --arms CSV`) implements PREREG-REC1 s6-s9 and PREREG-G1 s7-s8 unchanged.
No PREREG was edited. Where the PREREG text leaves a choice open, the code fixes it now, before any of the 38 frozen
trials has posted results. Thomas can overrule any of these by a PREREG amendment (restarts the 1-h clock and must
precede the first scoring), not by editing the scorer at scoring time.

| # | Open point in the PREREG text | Choice fixed in code |
|---|---|---|
| 1 | Bootstrap draw order (REC1 s8, G1 s8) | one index matrix `default_rng(seed).integers(0, n, size=(resamples, n))` over trials sorted by NCT id, shared by all competitors (paired); CI = `numpy.percentile(x, [2.5, 97.5])` |
| 2 | G1 CI type (s8 says "95% CI", not which) | percentile, as REC1 |
| 3 | Continuity correction | 0.5 added to every cell (as `lumen_forecast.load`); e = 1 only if log OR > 0 strictly, so a tie scores 0 |
| 4 | A trial with some arms reported | scored on the reported arms; missing frozen arms listed as unscorable |
| 5 | REC1 "interim lead" (s7) | a SWITCH-eligible competitor at 5-9 scored trials; decision KEEP-OPEN |
| 6 | REC1 "flips only at >= 10 more scored trials" (s7) | needs history; the function reports this look's decision, the scoring run applies the flip rule against the last committed result |
| 7 | G1 best baseline (s8) | lower observed Brier of P1 and B (tie -> B), held fixed inside the bootstrap |
| 8 | G1 ADD by both L and LP | label "reasoning alone" (L); only LP -> "reasoning on top of LUMEN's prior" |
| 9 | G1 final look | any look with >= 50 scored trials; no ADD there -> FAIL (s3) |
| 10 | G1 P1 and B (s7 "from the source freeze") | REC1 record, else the W3 batch record's `REC1_style` block |
| 11 | Press-release counts | scored in the primary, dropped in a sensitivity (as PREREG-W3 s6) |

Arm table: `nct, arm_index, active_label, control_label, r_active, n_active, r_control, n_control, source`
(source = ctgov | paper | press). One row per active arm vs its own control at the source freeze's registered
endpoint and visit; `arm_index` = the G1 arm index. Commit the CSV (and the fetch.sh manifest of its sources)
before running the scorer, as the PREREGs require.

Not built yet (possible later C items): IV-MSE scorers for W1-LN, W1-SLE and the W3/O1-O3 settlements, and a
CT.gov results extractor that fills this CSV.

Procedural only. Research and simulation only; not clinical guidance.
