# RESULT-BQ10: relapsing vs new-onset LN response within trial arms (round 274)

**Timing:** 12b-timed. PREREG 0c046dd was committed at 23:24:25 UTC; the first search ran at 00:26:35 UTC on 2026-12-09.

**Screen:** 14 unique PMIDs (q1 4, q2 11). Only one trial reports response by relapse status per arm with counts: BLISS-LN (37463054, open full text). Per-paper decisions are in screen.tsv.

| BLISS-LN arm | Relapsed PERR | New-onset PERR | RR |
|---|---|---|---|
| belimumab + SOC | 27/75 (36.0%) | 69/148 (46.6%) | 0.77 |
| placebo + SOC | 17/75 (22.7%) | 55/148 (37.2%) | 0.61 |

**Pool (PERR, primary endpoint):** RR 0.71 (95% CI 0.54-0.94), 2 arms, n 446, tau2 0.
- **Verdict (pre-registered rule): UNDERPOWERED** (2 arms < 3).
- The interval sits below 1 and contains the predicted 0.86 or lower. Descriptively, it matches the "accumulation" direction and size.
- Complete renal response gives RR 0.59 (0.40-0.87).

**Pre-declared descriptive check, which goes against pure damage accumulation:**
- If relapsing patients respond less only because more of them are damage-only (S2), the belimumab add-on gain should shrink by the same factor: about 9.5 x 0.71 = 6.7 points.
- Observed gains:
  - PERR: relapsed +13.3 points, new-onset +9.4 (audit r275: was 9.5).
  - CRR: relapsed +12.0 points, new-onset +9.5.
- So the add-on gain is, if anything, larger in relapsed patients (one trial; the interaction is not tested).
- Reading (Hypothetical): at least part of the relapse deficit is treatable activity, such as a larger B-cell or plasma-cell reservoir (S1), not damage alone. The BLISS-LN authors' own conclusion ("consistent benefits ... newly diagnosed and relapsed") points the same way.

**Decision changed:**
- None formal (UNDERPOWERED).
- Working model: relapse lowers response by about 30% in one large trial (n 446). LUMEN should not attribute all of that to S2.
- For trial design, stratify randomisation by relapse status. That is cheap and supported by n 446.
- Watch for another open trial with relapse-status counts: AURORA (voclosporin) and NOBILITY/REGENCY (obinutuzumab) post hoc papers were not found by the fixed searches.
