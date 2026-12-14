# DATA-NEEDS: one patient-level dataset that would unpark LUMEN's refractory-LN questions (C-DATA1, round 262)

**Equips:** the re-open conditions of BQ1, BQ4, BQ5, BQ6, BQ7, H-11 and gated delivery. All of these are parked on missing fields, not on missing methods. **Done when:** this file lists every field, the n each question needs (from its PREREG or a power check) and the dated sources on the watch list.
**Labels:** Procedural and Count only. No new empirical claim.

## The minimal per-patient record
Fields, each with its date:
1. Baseline biopsy: ISN/RPS class, NIH activity index (AI), NIH chronicity index (CI).
2. Therapy: line (first-line or rescue), agent, start date.
3. UPCR at 0, 3, 6, 12, 24 months.
4. eGFR at 0, 12, 24 months and later.
5. Serology at each visit: anti-dsDNA, C3, C4; CD19 count where B-cell therapy is given.
6. Repeat biopsy after therapy, if done: AI, CI, date.
7. Urine marker, if measured: usCD163 or uTWEAK, with date.

## What each question needs (all patient counts refer to the record above)
| Question | Fields used | n needed (source) | Have now (open) |
|---|---|---|---|
| BQ1 type mix (r243) | 3, 5, 6 after CD19/CD20 therapy | >= 10 assessable (PREREG-BQ1) | 6 |
| BQ6 S4 share (r258) | 3, 5, 6 in non-responders | >= 40 non-responders; the decisive subset is serology-quiescent (PREREG-BQ6). Decides only if the true share is <= 0.1 or >= 0.5 (r257) | 36, with 0 quiescent-subset counts |
| BQ7 damage vs rescue (r261) | 1, 2, 3 in rescue | PREREG minimum 30, but power at OR 0.75 per CI point is only 0.47 at n 30. Needs **n ~70 for 80% power** (0.75 at 60, 0.94 at 100; power_bq7b.json, this round). At OR 0.6, n 30 gives 0.81 | 0 |
| BQ4 marker (r248-249) | 1 and 7 (+6) after B-lineage therapy | >= 2 studies of >= 20 patients (PREREG-BQ4) | 0 after therapy |
| BQ5 / H-11 lag (r253, r250) | 3 at >= 3 visits per arm | >= 4 arms (PREREG-BQ5) | 2 arms |
| Gated delivery (r219, r228) | 1, 3, 4 with long follow-up | 2,000-4,000 patients (C11) | 0 |

**Reading:** one cohort of about 70 to 100 refractory-LN patients holding the full record would cover BQ1, BQ6 and BQ7 together, and BQ4 too if urine was banked. Gated delivery needs a registry an order of magnitude larger and is out of reach.

## Dated sources (watch list experiments/bq4-type-marker/WATCH-W-BQ4.md)
- NCT07729826: CAR-T in 50 refractory LN with urinary biomarkers, results due 2028-12.
- NCT07930403: usCD163, 2027-12.
- Closed-access tables that would lift BQ6 now: PMID 21931127 and 24401872 (TODO-for-Thomas).
- Supplement of PMID 41612420 (BQ1).
