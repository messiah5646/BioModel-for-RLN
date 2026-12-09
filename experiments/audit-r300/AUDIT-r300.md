# Audit r300 (rounds 296-299): PASS with one factual correction and one process note

**New value:** catches an over-statement before CAC-2 is interpreted.

| check | result |
|---|---|
| r296 PREREG before harvest | 13cf559 at 10:54:06; harvest at 11:56:35 (1 h 2 min). PASS |
| r298 arm numbers | 33/72 = 0.458, 37/72 = 0.514, 41/75 = 0.547. DL pool 0.51 (0.44-0.57). Matches the abstracts. PASS |
| r298 BELONG n inference | 41/75 and 44/75 reproduce 54.7% and 58.7%. Disclosed. PASS |
| r297 map | sens_sinf.json reproduces the table. PASS. Note: the map fixes s_inf across all 64 sets, while the CAC model value (0.719) uses each set's drawn s_inf. That is why s_inf 0.3 gives 0.75 in the map, not 0.72. Small, disclosed here. |
| r297 addendum timing | It was committed 32 min before harvest and changed the verdict *labels'* meaning, not the thresholds. **Process note:** acceptable, because no outcome data had been seen, but future addenda should also respect the 1-hour rule. |

## Correction to r298 (and its message)
- r298 said that at s_inf of about 0.49 "the late (week-104) gap would be positive" and that the benefit "grows by year 2".
- **The second part is wrong.** sens_sinf.json at s_inf 0.45:
  - 'none' type: gap 27 points at week 52, 6 at week 104.
  - S1: 34 -> 28.
- The gap stays positive but **shrinks**. It grows only at s_inf >= 0.6 (S1) or >= 0.8 ('none').
- So recalibrating to about 0.49 would roughly double the week-52 drug effects, but it would **not** reverse r293's prediction that the benefit does not grow by week 104.

Verdict: PASS after the correction. The decisions stand: CAC UNDERPOWERED, CAC-2 pending, and absolute effect sizes provisional.
