# Audit round 200 (rule 10): rounds 196-199

Scheduled run 2026-12-04. Clean scratch worktree at 903bad6 (branch rounds-70-72), removed after use. Claim commit 903bad6.

Decision this can change: whether the G4 verdict (INCONCLUSIVE, n 14 trials) and its drug_effect scope line, and the G3 result (patient_state gated -> failed, power 0.74 < 0.80), stand or are corrected, and whether rounds-70-72 stays ready to merge. If a load-bearing number fails to reproduce or 12b timing breaks -> correct or re-label; if all reproduce -> labels stand and the branch stays ready.

## Checks
| Check | Result |
|---|---|
| `pytest tests` (clean worktree) | 71 passed |
| `python3 -m lumen.cli verify` | 5/5 md5 true |
| FROZEN-MD5.tsv | 9/9 freezes match |
| docs/V4-CODE-MD5.tsv | Only 3 files differ from the a49a5c4 table, each equal to its recorded v4.x row: `lumen/registry.py` 539846fb (v4.5), `lumen/cli.py` b2d3c1a9 (v4.6), `tests/test_frozen_write_once.py` 31187ea8 (v4.3); new `lumen/gates.py` 639909f8 and `tests/test_gates.py` d10f58c4 = v4.6 row. registry.py changed in r196 (v4.4) and r198 (v4.5), both recorded. |
| **G4 inputs tracked?** | **No.** `extraction_g4.csv` (named in commit b2ef2df's message and in the round-198 Files line) and `g4_predictions.csv` were git-ignored (`*.csv`) and never committed. The result could not be reproduced from git alone without regenerating them. |
| G4 extraction re-run | `extract_g4.py` re-run in the worktree from the committed 27 CT.gov records (results/MANIFEST.tsv). Output md5 6eaf7690. |
| G4 result re-run | `run_g4.py` re-run (committed g4_result.json moved aside): **identical except run_utc / git_head**. Primary 14 trials / 42 arms, IV-MSE M1 0.0332, M0 0.0630, B* 0.0586; M1/M0 0.527 (boot CI -0.051 to -0.0005), M1/B* 0.567 (CI -0.0478 to +0.0049); coverage 0.857; INCONCLUSIVE. D1-S 13 trials, 0.571 / 0.571, CIs include 0, INCONCLUSIVE. All match round 198. So the regenerated extraction is the one that produced the committed result. |
| G4 timing (12b) | PREREG-G4 034aa77 07:27:26Z (1 commit, unedited); run_g4.py 4388d85 08:24:11Z (before fetch); fetch ea4c953, fetch.sh 08:40:52Z (= PREREG + 1 h 13 m); extraction + DEVIATIONS b2ef2df 08:43:31Z; result ca4047b 08:48:11Z. b2ef2df added 2 lines to run_g4.py after the fetch (the D1-S sensitivity, `decide=True`); disclosed in DEVIATIONS-G4 D1 and written before any scoring ran; the primary is unchanged. Label "12b-timed (earlier knowledge not excludable)" holds. |
| **G3 input tracked?** | **No.** `strata_g3.csv` (round-196 Files line; commit 899820b's message "stratum-size table") was git-ignored and never committed. `power_g3.py` takes it as argv[1]. |
| G3 power re-run | strata_g3.csv rebuilt from the round-196 Count table (6 rows, same order; ROSE grade "approx"). `power_g3.py` re-run: **identical except run_utc / git_head** (seeded RNG, so the rebuilt table matches the one used row for row). Primary k 5: 0.7352 (tau 0.2), 0.7798 (tau 0), 0.9768 (ratio 3); + ROSE 0.7932; all post hoc rows match. |
| G3 spec vs run | POWERCHECK-G3 (c45973d, before sizes) counts every record that meets inclusion; it does not say to exclude approximate records. Round 196 excluded ROSE ("approx, abstract only") from the primary after the sizes were known and called that row "pre-specified". With ROSE included the power is 0.7932 from 5000 sims (Monte Carlo se 0.006, 1.2 se below 0.80). Precision check (this audit, 50 000 sims, new seed; `g3_precision.py`, `g3_precision_output.json`): k 5 0.735 (se 0.002), + ROSE 0.787 (se 0.002). **Both below 0.80, so the decision stands either way.** Wording fix: the round-196 primary row reads "pre-specified model; ROSE exclusion decided after sizes were seen". |
| C1 order (rule-9b "tests before code") | tests/test_gates.py bcdb10e 10:25:54Z (1 commit) before lumen/gates.py + cli.py ad48cf6 10:27:07Z. Order is shown by commit order only (73 s apart; the code may have existed locally). `experiments/gates/gates_2026-12-04.json` written through write_once, 1 commit. 9 gates tests pass offline, including the mechanical G2 11 / G4 41 reproduction from committed raw. No slot status change in r199. |
| Rule 8 record | Round 198 called the DKD question "settled under rule 8 ... re-open only with >= 10 new results-posted DKD trials", but rule 8's list did not carry it. **Added** (record only, no new decision). |
| Preprint version note | The round-198 DKD scope line had no version note; added "v0.3.3" line (record only). |
| Slot-map sync (asked by r196/r197/r198) | `lumen status`: 1 shipped, 2 gated, 5 failed. docs/SYSTEM-DESIGN-v4.md + project copy said patient_state GATED and 1/3/4: **synced** (display only, plus IgAN/DKD scope lines, `gates` command, 9th freeze, 71 tests). where-this-stands (project) refreshed through round 200. |
| Wording (rule 10) | project_search "method transfers to DKD / second kidney disease": hits only decision-line templates and the INCONCLUSIVE result. No round 196-199 doc carries a new Supported/Established label. |

## Comparisons counted, rounds 196-199
G4: 1 primary decision comparison on outcome data (INCONCLUSIVE) + D1-S (decide-capable sensitivity, same verdict) + 6 descriptive secondaries (S1-S6). G3: 0 outcome comparisons (power simulation from sizes only; 3 pre-specified + 4 post hoc power rows). Rounds 197, 199: 0. This audit: 0 new outcome comparisons (re-runs and one power precision check).

## Labels
G4 "Emerging, n 14 trials" holds. G3 "Hypothetical (simulation, upper bound)" holds; the Count holds. No claim rests on n < 10 patients/trials with a Supported/Established label. No downgrades.

## Fixed in this audit
1. `.gitignore`: `!experiments/g[0-9]*/*.csv`, so G-series inputs and extractions are tracked (third time a load-bearing CSV was lost to `*.csv`: resp_table r94, questions.csv A195, now two more).
2. Tracked: experiments/g4-dkd/extraction_g4.csv (md5 6eaf7690) and g4_predictions.csv (06385fd6), regenerated in the clean worktree and shown to reproduce g4_result.json; experiments/g3-ifn/strata_g3.csv (ab7a3eb7), rebuilt from the round-196 table and shown to reproduce power_g3_result.json.
3. Rule 8 gains the G4 DKD settlement.
4. SYSTEM-DESIGN-v4 slot map and where-this-stands synced to `lumen status`.
5. Round-196 doc: primary-row wording correction (ROSE exclusion post-size; with ROSE 0.787 at 50k sims, still < 0.80).

## Verdict
Audit round 200 passed. Both scored/simulated results (G4, G3) reproduce exactly; two load-bearing input files were never committed (now tracked and verified); one post-size analysis choice in G3 is disclosed and shown not to move the decision. No number, verdict or label changes. Branch rounds-70-72 ready to merge.
