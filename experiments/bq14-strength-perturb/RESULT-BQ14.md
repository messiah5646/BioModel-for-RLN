# RESULT-BQ14 (round 311): ROBUST. The top regimen survives per-class strength mis-scaling in 5 of 6 cells

**Run:** started 18:27:00 UTC, 1 h 2 min 16 s after the PREREG commit 1d3772e. 20 draws, seed 20261209. BQ2 controls valid in every draw.

**Result (simulation, Hypothetical; counts are draws x 64 parameter sets):**

| cell | unperturbed rank-1 | same rank-1 in draws |
|---|---|---|
| S1 linear | plasma_targeting+antibody_clearance | 20/20 |
| S1 threshold1x | antibody_clearance@80 | 20/20 |
| S4 linear | plasma_targeting+antibody_clearance | 20/20 |
| S4 threshold1x | antibody_clearance@80 | **12/20** (else plasma_targeting+antibody_clearance, 8/20) |
| S5 linear | plasma_targeting+antibody_clearance | 20/20 |
| S5 threshold1x | antibody_clearance@80 | 20/20 |

**Verdict: ROBUST** (>= 0.8 in 5/6 cells).
- The one unstable cell swaps between two antibody-clearance-based regimens. So "an antibody-clearance-containing regimen is top" holds in 120/120 cell-draws.

**Decision:**
- The cross-class regimen ranking stays LUMEN's reported output (Hypothetical).
- The S4 threshold-form cell is reported as a tie between antibody_clearance@80 and plasma_targeting+antibody_clearance.

**Limits:**
- Strengths were only shrunk (x[1/3, 1]), never inflated.
- The model's absolute effects are still unvalidated (r308). "Robust" means robust to the strength scales, not validated against patients.
