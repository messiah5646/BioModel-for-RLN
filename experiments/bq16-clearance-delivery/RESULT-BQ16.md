# RESULT-BQ16 (round 319, 2026-12-09 22:23 UTC): IMPLAUSIBLE-STRENGTH

New value: tests whether LUMEN's top-ranked component (antibody clearance) survives delivery schedules that real therapies give.
Hypothetical (simulation; Count: 64 parameter sets x 6 cells). Run started 22:23:45 (PREREG ce6d740 at 20:55:17; 1 h 28 min).
The background start scheduled in r318 did not run (the process did not survive); run in the foreground instead, disclosed.

Median damage ratio vs SOC at 104 weeks (lower is better) / week-52 responder share:

| cell | plex_once | plex_q3m | fcrn60 | fcrn75 | clear@80 (BQ2) | plasma@40 | cd19@80 |
|---|---|---|---|---|---|---|---|
| S1 linear | 0.94/0.34 | 0.68/0.47 | 0.43/1.00 | 0.28/1.00 | 0.10/1.00 | 0.11/1.00 | 0.90/0.44 |
| S1 threshold | 0.85/0.34 | 0.40/0.45 | 0.08/1.00 | 0.05/1.00 | 0.02/1.00 | 0.09/1.00 | 0.79/0.44 |
| S4 linear | 0.98/0 | 0.94/0 | 0.89/0 | 0.86/0 | 0.83/0 | 0.84/0 | 0.96/0 |
| S4 threshold | 0.83/0 | 0.48/0 | 0.25/0 | 0.15/0 | 0.08/0 | 0.21/0 | 0.67/0 |
| S5 linear | 0.92/0.73 | 0.68/0.84 | 0.44/1.00 | 0.29/1.00 | 0.11/1.00 | 0.14/1.00 | 0.81/0.89 |
| S5 threshold | 0.81/0.75 | 0.40/0.83 | 0.16/1.00 | 0.08/1.00 | 0.04/1.00 | 0.15/1.00 | 0.60/0.89 |

- R1: plex_once worse than plasma_targeting@40 in 6/6 cells. R2: fcrn60 worse in 5/6. Verdict **IMPLAUSIBLE-STRENGTH**.
- Descriptive: fcrn75 worse in 3/6 (a tie); quarterly apheresis worse in 6/6. A single apheresis course leaves the week-52
  responder share at the SOC level in every cell (S1 0.34, S5 0.73-0.75), the same direction as the null 1992 Lewis RCT.
- Meaning (Hypothetical): in LUMEN, antibody clearance leads only at about 92% sustained lowering, beyond any known agent.
  At FcRn-like lowering it ties or trails plasma-cell targeting; as apheresis it barely moves damage.
- Action (per PREREG): rule 8 entry. BQ2's ranking headline flags antibody clearance as "requires sustained lowering beyond
  known agents"; the top component at delivered strengths is plasma-cell targeting, with FcRn-type lowering at >= 75% close.
- Open caveat (not tested): plasma_targeting@40 is also a constant 2-year effect; its own real-world plausibility is unchecked.
  This is the next candidate question (BQ17). The efgartigimod LN RCT watch (NCT05810948) stays: FcRn 75% is still near the top.

**Audit r320 note:** @80 gives 86-96% sustained lowering across the 64 sets (92% at the reference set). On week-52 response, fcrn60 equals plasma@40 in non-S4 cells; the verdict rests on damage.
