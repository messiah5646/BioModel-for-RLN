# Round 182 = F4 FINAL AUDIT v4 (full rule-10 audit; round number not 0/5, so no Notion sync)

Scheduled run 2026-11-29 ~03:24-04:00 UTC. Clean scratch worktree at 4a9824b, then a49a5c4 (after the wording fix),
removed after use; `.reruns/` deleted.

Decision this can change: whether rounds-70-72 is recommended for merge as LUMEN v4. If every shipped output
reproduces from committed code and no label is wrong -> recommend merge as v4; if any shipped output fails to
reproduce or a label misstates its evidence -> not ready, list the fixes.

## Reproduction (clean worktree)
| Check | Result |
|---|---|
| `pytest tests` | 62 passed (4a9824b and a49a5c4) |
| `lumen verify` | 5/5 frozen inputs md5 true (lumen_forecast.py 2c11b9a5, resp_table 3ce67bdb, sri4 b37dd7cd, bicla 99eb279e, resp_table_plus_pub) |
| `lumen status` | 8 slots: 1 shipped, 3 gated, 4 failed; final-form map check OK; exit 0 |
| Tables rebuilt from committed CT.gov snapshot | build_resp_table.py -> 3ce67bdb (identical); build_sle_table.py -> b37dd7cd / 99eb279e (identical) |
| Result JSON re-runs (write-once to .reruns, would raise on any difference) | run_o1, run_o3, run_o2 (+ o2_predictions.csv byte-identical), run_cal1, pow1_sim: all rc 0 = identical minus stamps |
| Freeze re-runs (write-once) | freeze_rec1, freeze_w3 (batch 1; md5 9b015625 = AMENDMENT-W3-batchK), w1/freeze.py (run from its dir; fails under -I because it imports a sibling module, as noted in audit 160), w1-sle/freeze_w1sle.py, run_o1/o2/o3 (frozen_O1/O2/O3): all identical minus stamps |
| FROZEN-MD5.tsv | 8/8 match (test_frozen_write_once) |
| git status after all re-runs | clean |
| `lumen forecast voclosporin calcineurin` | OR 1.38 (0.75-2.51), base rate 0.62 (29 arms / 20 trials) "calibration not shown"; = legacy script minus display fields (test) |
| `lumen simulate obinutuzumab CD20 --n-per-arm 135 --table ln` | assurance 0.2942, frozen formula 0.3212, observed OR 2.5-97.5% 0.60-3.1, null power 0.0255 = round 178 |
| `lumen reset-check 100 15`, `23 4 --data current-status` | R3 rows match cure4_result.json (test); open-data verdict printed; layer reset_therapy 'supporting' |
| `forecast --early ... --use-early-update` | headline NONE, layer drug_effect.early_update option-emerging = round 181 |
| make_figures.py / mbma_check.py | rc 0, git status clean (outputs byte-identical) |
| CURE sims (cure_ident_sim 28 min, cure4_design_sim 40 min) | not re-run: re-run identical minus stamps in audit 175, scripts unchanged since (md5 in V4-CODE-MD5.tsv); reset-check test reads the committed result |

## Window audit (round 181)
- Tests 10deef3 (02:25:42Z) committed before implementation ef6f80e (02:27:03Z). Order holds.
- SLOTS text checked against where-this-stands (r175) and the round docs: labels and n agree.
- 0 decision comparisons in r181; 0 in this round. No claim rests on n < 10 patients as Supported/Established.

## Findings
1. Nothing wrong with any number or label.
2. Wording (fixed, a49a5c4): the early-update headline, note and registry text said "lost to carry-forward by 77%";
   audit 180 had already replaced that phrase in the reviewer pack with the precise form. Now "IV-MSE 1.77x
   carry-forward's" (0.259 vs 0.146, RT-1, n 7 trials). Same number; display only.
3. where-this-stands was current through round 175 and said `lumen simulate` was not built: refreshed through
   round 182 (project doc).
4. Rule 14 consequence: with F4 done, final form is reached and runs stop doing main-queue work. CURE5 is the only
   remaining run-gated item that could change a slot (reset_therapy caveat); marked [parked: final form reached,
   rule 14] and flagged to Thomas.

## v4 code freeze
docs/V4-CODE-MD5.tsv: md5 of 45 files at a49a5c4 (lumen/, tests/, experiments/lumen-v3, prospective freeze scripts,
table builders, cure sims, preprint scripts, provenance scripts). Record only, not test-enforced (W1 scoring edits
simulate.SCORED_K); later changes are v4.x and are listed under the table.

## Verdict
PASS on code and labels. LUMEN v4 final form reached (rule 14). Branch rounds-70-72 is ready to merge as v4.
