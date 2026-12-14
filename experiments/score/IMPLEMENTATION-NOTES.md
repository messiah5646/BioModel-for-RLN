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

Not built yet at round 204 (W1-LN and W1-SLE scorers added in C6, round 206, below): IV-MSE scorers for W1-LN, W1-SLE and the W3/O1-O3 settlements, and a
CT.gov results extractor that fills this CSV.

Procedural only. Research and simulation only; not clinical guidance.

## C6 (round 206, 2026-12-04): `lumen score w1ln|w1sle` (lumen/score_w1.py)

Implements the 'Scoring rule' of `prospective/w1/PREREG-W1-2026-11-21.md` and s5-s10 of `prospective/w1-sle/PREREG-W1-SLE.md`
unchanged, before any of the 21 frozen trials (13 LN + 8 SLE) has posted results. No PREREG edited; any choice below can be
changed only by an amendment made before the first scoring.

| # | Open point | Choice fixed in code |
|---|---|---|
| 12 | Observed effect and se | log OR with 0.5 added to every cell, se = sqrt(sum 1/cell) (as `lumen_forecast.load`) |
| 13 | 95% interval | frozen m +/- 1.96 sd, unrounded (the frozen OR_95 is rounded); inside if abs(y - m) <= 1.96 sd |
| 14 | W1-LN "trial-weighted equally" (multi-dose) | each arm's IV weight divided by its trial's number of scored arms; plain arm weights as a sensitivity |
| 15 | W1-LN endpoint / visit | endpoint must be `CRR` (primary or CRR secondary); week recorded, not checked (the freeze stores no visit); no early rows |
| 16 | W1-LN anchored set | frozen anchor `molecule` or `target` = IRIS, QLG1074, obinutuzumab paediatric, MIL62 (4 trials) |
| 17 | W1-LN later looks | the PREREG names none: the first look with >= 3 anchored trials decides; later looks are reported as updates |
| 18 | W1-LN exposure-possible set | {NCT04643470} (the one trial the PREREG names), as a drop-sensitivity |
| 19 | W1-SLE trial unit | NCT id (SELECT-SLE's two studies = 1 trial; each study's arms vs its own placebo are separate rows) |
| 20 | W1-SLE endpoint / visit check | rows must carry the frozen endpoint and primary week; `early` rows only for the ianalumab wk36 C0 slots |
| 21 | W1-SLE flip after the decision look | needs history: this function reports the look; the scoring run applies ">= 10 scored trials" against the last committed result |
| 22 | W1-SLE S2 tie-break | earlier `results_first_posted` kept (tie -> lower NCT id); missing date for a scored pair member -> "not computable" |
| 23 | W1-SLE S5 flag timing | set only at >= 5 scored trials, else null |
| 24 | Press rows (both sets) | in the primary, dropped in a sensitivity |
| 25 | Label cap | Supported only at >= 10 scored trials, else Emerging (PREREG-W1-SLE s11, rule 12) |

Arm table for W1: the C5 columns plus `endpoint, week` and optional `visit_role` (primary | early) and
`results_first_posted` (YYYY-MM-DD, needed for W1-SLE S2). Commit it with its fetch.sh manifest before running
`python -m lumen.cli score w1ln|w1sle --arms CSV --save OUT_JSON`.

Still not built: IV-MSE scorers for the W3/O1-O3 settlements, and a CT.gov results extractor.

## C7 (round 207, 2026-12-04): `lumen extract w1ln|w1sle|rec1|w3|g1 --raw CTGOV_JSON` (lumen/extract.py)

Turns a local CT.gov API v2 results JSON (downloaded with fetch.sh, committed first) into the arm CSV the scorers read,
before any of the 38 frozen trials has posted results. Measure rules are the committed ones, ported unchanged
(SRI-4/BICLA: build_sle_table.py, P3; CRR: build_resp_table.py, Q17); tests rebuild the committed sri4_table.csv (119
rows), bicla_table.csv (83) and resp_table.csv (43) exactly. New choices for the prospective path (no PREREG edited;
Thomas can change any of them by an amendment made before the first scoring):

| # | Open point | Choice fixed in code |
|---|---|---|
| 26 | Measure choice per arm and visit | committed rules; per (group, week) largest denominator, then PRIMARY, then first measure |
| 27 | Percent results | count = half-up of pct x N / 100 (both committed scripts); row flag `from_percent` = 1 |
| 28 | CRR measure not titled complete response/remission/CRR/CR | no prospective ALIAS: NO_MATCH, extracted by hand (as Q17 did for AURORA); known case NCT07678203 (KDIGO renal remission) |
| 29 | Control arm | results group equal (NFKC, case/whitespace-normalised) to the frozen control label; else the single P3 placebo-rule group, flagged; >= 2 candidates -> unscorable 'ambiguous control' |
| 30 | Active arm and arm_index | normalised equality with the frozen active label (G1 comparison labels; W3 active_arms), arm_index = the G1 index; one unmatched frozen arm + one unmatched group -> paired, flagged 'label differs'; else unscorable; no frozen arm list -> results order, flagged |
| 31 | Visit when the freeze stores none (W1-LN, REC1 LN: 'registered primary visit') | the single week of a registered primary outcome matching the endpoint; else the single PRIMARY-type week; else the only week; several -> latest, flagged |
| 32 | Incomplete follow-up | a visit where an arm's denominator < 50% of its largest is dropped (both committed scripts' rule), listed unscorable |
| 33 | W1-SLE C0 early rows | week-36 'early' rows for NCT05639114 / NCT05624749 |
| 34 | Paper / press counts | not extracted; added by hand with source = paper / press |

Every flagged row (`review` column non-empty) is checked by hand against the registry page before the CSV is committed.
Positive control of the prospective path (experiments/extract/posctrl_prospective_path.py, write-once
posctrl_result.json): with the committed P3 arm titles as frozen labels and the control label withheld, extract_trial
gives the committed counts for 119/119 SRI-4 and 83/83 BICLA rows (all flagged 'control picked by placebo rule', as
designed). Procedural only.

Still not built: IV-MSE scorers for the W3/O1-O3 settlements (C4: those gates need n 50, median not by 2030).
