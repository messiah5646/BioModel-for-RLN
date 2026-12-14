# Round 311: BQ14 ROBUST. LUMEN's regimen ranking survives drug strengths being off by up to 3x

**New value:** this checks the one output LUMEN still reports (after r308) against arbitrary drug-strength settings.

**Result (simulation, Hypothetical; 20 random re-scalings x 64 parameter sets):**
- The top regimen stayed the same in every draw in 5 of 6 type x damage-form cells.
- In the 6th (kidney-locked S4, threshold damage) it flipped 8 of 20 times between two regimens that both contain antibody clearance.
- **Verdict: ROBUST.**

**Decision:**
- The cross-class ranking stays LUMEN's output. The S4-threshold cell is reported as a tie.
- Limit: this is robustness to strength settings, not validation against patients.

**Next:** the queue is empty again, so a new big question is needed. r315 is the audit.
