# Round 257: BQ6 power check - the rule can decide only if the S4 share is far from 0.25

**New value:** before the BQ6 harvest (blocked until PREREG + 1 h), checks on synthetic data whether the pre-registered rule can reach a verdict at all, and commits the pooling code before any data (rule 9b(e) positive control; no literature touched).

**Result (Count: 2,000 synthetic meta-analyses per cell; studies of 8-30 non-responders; half serology-quiescent; experiments/bq6-s4-share/bq6_power.json):**
- True share <= 0.10 with >= 5 studies -> "all-comers" 58-100%.
- True share 0.50 -> "stratify stands" 62-100%.
- True share 0.20-0.30 -> UNRESOLVED 65-95% at any k tested (3-8).
- Wrong-direction verdicts <= 5.7% (all-comers when true 0.20; stratify when true 0.20 <= 2.4%).

**Decision changed:** none; the PREREG stands unamended. Expectation set: BQ6 decides only if the true share is <= 0.1 or >= 0.5; anything near the 0.25 threshold will end UNRESOLVED.
