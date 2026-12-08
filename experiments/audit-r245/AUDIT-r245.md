# Audit round 245 (rule 10) of rounds 241-244

Run 2026-12-08 10:56-11:05 UTC on rounds-70-72 at 1f19f0b.

| Check | Result |
|---|---|
| `pytest` | 200 passed (149 s); no change to lumen/ or tests/ since d43027a |
| `lumen verify` / registry md5 | all true / 677517562be63eb1f4d67bc4b9870d73 = v4.24 (no slot text change in 241-244) |
| Reproducibility | BQ2 rerun: bq2_result.json and bq2_analysis.json bit-identical |
| 12b timing | G13 PREREG a5f5540 07:54 -> queries 8f924c3 09:00; BQ2 PREREG f7b1084 08:45:52 -> script ddc7ce4 09:54:55 -> run after; BQ1 B queries 7fe2f05 10:24:01 (>= 1 h after f7b1084); BQ4 PREREG 1f19f0b 10:54:12, nothing run |
| r241 numbers vs sources | 41266084 UPCR 2779 / 3274 mg/g at 6/12 mo, anti-dsDNA < 50 IU/ml by wk 8; 39935484 P1 2.6 g/day, anti-dsDNA 3.6 (positive > 10); 41612420 P6 wording quoted: match |
| r242 numbers vs json | SOC 0.359/0.375, arm 0.667, n 38/43; S4 0/64 systemic, 64/64 with hit; robust set empty: match |
| Consistency | **Noted (not an error, already disclosed in r243):** 41266084 counts as discordant under G13's absolute rule (r241) and as a concordant responder under BQ1's relative rule (r243). r241's "3 discordant" stands under its own pre-registered rule; r244 synthesis wording "S4 pattern does occur" is correct under G13 only - clarified in BIG-QUESTIONS status |
| Wording | r242 PREREG deviation (absolute UPCR arm undefinable in core units) recorded in script before running: OK |
| Rule 9c / Part 0 | 241-244 each have a New value line; BQ4 does not duplicate the parallel urine-marker review thread's work (BQ4 A is a fixed pre-registered count; C is simulation) |
| Labels | G13 / BQ1 Emerging ceiling, BQ2 Hypothetical, BQ3 count: nothing to downgrade |

Verdict: PASS. One clarification (rule-dependence of the G13 count) added to docs/BIG-QUESTIONS.md.
