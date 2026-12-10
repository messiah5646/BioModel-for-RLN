# RESULT-BQ17 (round 324, 2026-12-10 00:53 UTC): FCRN-LEADS

New value: tests whether plasma-cell targeting, named the delivered-strength leader in r319, leads when given as a realistic course.
Hypothetical (simulation; Count: 64 parameter sets x 6 cells; 0 sets dropped). Run 00:53:27, foreground (PREREG 72d6c9b at
23:24:16; 1 h 29 min).

Median damage ratio vs SOC at 104 weeks / week-52 responder share:

| cell | pt6m_50 | pt6m_25 | fcrn60 | fcrn75 | plasma@40 (const) | cd19@80 |
|---|---|---|---|---|---|---|
| S1 linear | 0.59/1.00 | 0.39/1.00 | 0.43/1.00 | 0.28/1.00 | 0.11/1.00 | 0.90/0.44 |
| S1 threshold | 0.35/1.00 | 0.25/1.00 | 0.08/1.00 | 0.05/1.00 | 0.09/1.00 | 0.79/0.44 |
| S4 linear | 0.93/0 | 0.89/0 | 0.89/0 | 0.86/0 | 0.84/0 | 0.96/0 |
| S4 threshold | 0.54/0 | 0.42/0 | 0.25/0 | 0.15/0 | 0.21/0 | 0.67/0 |
| S5 linear | 0.63/1.00 | 0.45/1.00 | 0.44/1.00 | 0.29/1.00 | 0.14/1.00 | 0.81/0.89 |
| S5 threshold | 0.46/1.00 | 0.35/1.00 | 0.16/1.00 | 0.08/1.00 | 0.15/1.00 | 0.60/0.89 |

- pt6m_50 <= fcrn60 in 0/6 cells; pt6m_25 in 1/6 (S1 linear). Verdict **FCRN-LEADS**.
- Course strengths that give a 50% / 75% antibody fall at 6 months: median 0.005 / 0.010-0.012 per day, i.e. 20-40x below the
  constant plasma@40 (0.2/day) that BQ2 ranked.
- On week-52 response the 6-month courses equal FcRn and plasma@40 (1.00 in S1 and S5, 0 in S4); the gap is in 2-year damage.
- Caveat (stated now, not tested): the courses stop at 6 months while FcRn runs 2 years, so "FCRN-LEADS" mixes drug class with
  duration. The model-level reading is: sustained antibody lowering beats a time-limited plasma-cell course on 2-year damage.
- Action (per PREREG): r319's wording "at delivered strengths plasma-cell targeting leads" is CORRECTED. LUMEN's ranking now
  names sustained FcRn-type antibody lowering (>= 60%) as the delivered-strength leader (Hypothetical, damage-based).
  This raises the value of the efgartigimod LN RCT watch (NCT05810948; PREREG before reading results).

**Audit r325 correction:** fcrn60 gives 0.38-0.39 of SOC antibody at day 180, so pt6m_25 is deeper at 6 months yet still loses 5/6. The lead reflects 2-year sustained lowering, not FcRn as a class. Wording narrowed: "sustained (2-year) antibody lowering, by any mechanism".
