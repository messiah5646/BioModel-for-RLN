# Audit round 185 (rule 10): rounds 181-184

Live session 2026-12-02. Clean scratch worktree at 65aeca9 (branch rounds-70-72), removed after use.

Decision this can change: whether any r181-184 count or label is corrected, whether W2's GEO query is fixed, and whether rounds-70-72 stays ready to merge.

## Checks
| Check | Result |
|---|---|
| `pytest tests` (clean worktree) | 62 passed |
| `python3 -m lumen.cli verify` | all md5 true |
| docs/V4-CODE-MD5.tsv (44 files, F4 freeze a49a5c4) | 44/44 match; no diff in lumen/, lumen-bench, lumen-v3, cure since a49a5c4 |
| FROZEN-MD5.tsv (8 freezes) | 8/8 match; 1 commit each |
| r183 W2 re-run (`scan_w2.py`, query now incl. SLE) | 246 hits / 125 human (r183: 228 / 113 with the old query); 7 new human vs catalogue, 3 lupus-text, none longitudinal lupus treatment; CxG 409 collections, 2 lupus, A-319 revision unchanged. r183 verdict stands. |
| r184 VC-INV | **FAILED as written (count error, fixed):** missed GSE304878 (5 SLE pts, PBMC, pre/post BCMA/CD19 CAR-T) - a dataset the project itself analysed in round 119 (Q22). Cause: GEO query "lupus" without "SLE", and no cross-check against the repo's own catalogue. Corrected: 36 patients any design, **23 harmonisable** (A-319 11 + GSE263931 7 + GSE304878 5). Decision unchanged (< 30). Cross-check of data/real/catalogues/geo_lupus_series.csv (597 series) finds no further miss. |
| r181 / r182 | L3 map and v4 freeze: code md5 unchanged since, nothing to re-run beyond tests/verify. |

## Fixes applied
1. scan_w2.py and inventory_geo.py queries now include `SLE OR "systemic lupus"` (blind spot affected only *new* series; the base catalogue already had GSE304878).
2. Inventory and round-184 doc corrected to 23 / 36.

## Tests counted, rounds 181-184
0 decision comparisons on real data (r181-182 procedural/audit, r183-184 catalogue counts). This audit: 0 new comparisons.

## Verdict
Code PASS; one count error in r184 (decision unchanged), corrected. No label changes. Branch rounds-70-72 ready to merge.
