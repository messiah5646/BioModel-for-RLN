# Audit round 190 (rule 10): rounds 186-189

Scheduled run 2026-12-03. Clean scratch worktree at 72e7f8d (branch rounds-70-72), removed after use.

Decision this can change: whether the VC-T FAIL (Emerging, n 23 lupus patients, 12b-timed) and its narrowed rule-8 settlement stand or are downgraded, whether any r186-189 wording needs correcting, and whether rounds-70-72 stays ready to merge.

## Checks
| Check | Result |
|---|---|
| `pytest tests` (clean worktree) | 62 passed |
| `python3 -m lumen.cli verify` | 5/5 md5 true |
| FROZEN-MD5.tsv (8 freezes) | 8/8 match; 1 commit each |
| docs/V4-CODE-MD5.tsv (44 files) | **43/44 match. lumen/registry.py changed in round 187 (ecc35ad: cell_state slot text gained the VC-T line; display text only, status still `failed`) and the change was not recorded below the table as v4.x.** Round 188 said registry.py "is md5-frozen as v4 code"; that was wrong. Fixed: v4.1 row added (md5 321e124b). |
| VC-T result vs per-unit file | Recomputed from committed `vct_per_unit.csv` (1,296 rows, 23 patients x 8 models, 5-9 cell types each): means match `vct_result.json` to 7e-17; strongest trivial B3; T2/B3 1.3086; bootstrap (seed 186, 2,000) CI 1.1834-1.4479 identical; wins 5/23; S2 1.0052; epochs 50 for all units (A3). Per source B3 best in all three (T2/B3: A-319 1.22, GSE263931 1.24, GSE304878 1.67). |
| VC-T full re-run from raw data | **Not re-run** (stated subset): needs ~13 GB of downloads and the CellTypist re-prep; the FAIL margin (CI lower 1.18 vs 1.10) would not plausibly move. The one open item from round 189 (post-fetch MS readers feed the HVG choice) would not be resolved by a re-run of the same code either. |
| Script timing | `run_vct.py` unchanged since 460d2a9 (11:23:39Z, before any fetch): identical at 1054492, 9dd1372 and HEAD. Synthetic S6 runs: run_utc 13:07Z, runtime ~6,230 s -> started ~11:23:43Z, i.e. on the final run_vct.py. Real run git_head 9dd1372, run_utc 13:53:21Z. `prep_vct.py` unchanged 9dd1372..HEAD. |
| 12b timing | PREREG af4d7d6 10:55:39Z; model/inclusion amendments A1 11:15:17Z, A2 11:18:30Z, A3 11:22:30Z (each restarts the clock) -> earliest fetch 12:22:30Z; first fetch 12:24:11Z; manifest (14 rows) committed ffec709 before the real run. PREREG and each amendment: one commit each. 12b-timed label holds. Observation: rounds 186 and 187 were one live day; the 1-h rule is met, whether the PREREG "run ended" cannot be shown from git, which does not matter for a 12b-timed label. |
| Propagation of r188/r189 fixes (rule 10) | `project_search "transfer side verifiably pre-registered"` hits only correction text (r187 box, r188, REVIEW-2026-12-03). "CD19/CD20-type therapy is now settled" hits only the review and r188. **Round-186 doc** still states the pre-registered plan "FAIL -> cross-disease transfer is settled under rule 8": a plan line, not a result, but it now carries a pointer note to the round-188 narrowing. |
| where-this-stands | Stopped at round 182 (round 188 asked this audit to bring it through VC-T). Refreshed through round 190. |

## Comparisons counted, rounds 186-189
1 decision comparison on real data (VC-T primary: T2 vs strongest trivial B3, FAIL), plus descriptive sensitivities S1, S2, S3 (3 sources), per-cell-type, and 2 synthetic controls (S6 pos PASS, neg no-PASS). Rounds 186, 188, 189: 0 outcome comparisons. This audit: 0 new comparisons (1 recomputation).

## Labels
VC-T FAIL: Emerging, n 23 lupus patients (18 MS transfer patients), 12b-timed - stands. No claim rests on n < 10. No Supported/Established label introduced in 186-189.

## Minor, not fixed (no decision at stake)
`run_vct.py` guards only the real-mode result as write-once; a re-run with `--synthetic` overwrites the committed synthetic JSON/CSV (the tests' bare-write guard does not cover experiments/vc-transfer). Left as is: editing the script after its result would change the md5 of the code that produced it; re-runs belong in a scratch worktree.

## Verdict
Code PASS; numbers reproduce from committed per-unit output. One record error (registry.py v4 md5 change unrecorded; r188 "md5-frozen" wrong), fixed. No verdict, label or rule-8 change. Branch rounds-70-72 ready to merge.
