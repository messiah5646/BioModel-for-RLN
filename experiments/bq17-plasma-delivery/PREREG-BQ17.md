# PREREG-BQ17 (round 321, 2026-12-09): does plasma-cell targeting lead at delivered strengths?

**New value:** BQ16 (r319) found that antibody clearance leads only at impossible strength, and named plasma-cell targeting as the
leader "at delivered strengths". But plasma_targeting@40 is itself a constant extra kill of 0.2/day on B cells and plasma cells
for 728 days, about 100x the natural long-lived plasma-cell death rate. That is also not a delivered schedule. This test re-runs
plasma-cell targeting as a 6-month course whose strength is set by an observable (antibody fall), and compares it with the
deliverable sustained option from BQ16 (FcRn-type 60% lowering). Not done before: BQ2/BQ14/BQ16 used constant 2-year delivery.

**Decision line (rule 7):** decides what LUMEN's ranking names as the leading component at delivered strengths: plasma-cell
targeting, plasma-cell targeting only with deep depletion, or FcRn-type sustained antibody lowering.

**Design (simulation, Hypothetical; Count: parameter sets).** BQ2 machinery unchanged (64 G5 sets, S1/S4/S5, linear/threshold1x).
- pt6m_50 / pt6m_25: plasma_targeting on days 0-182, then off. Strength set per set and type by bisection so that the model's
  antibody level at day 180 is 50% / 25% of the SOC level at day 180 (anchors chosen now as a moderate and a deep plasma-cell
  agent; they are assumptions, not fitted to any trial). Sets where no strength <= 5/day reaches the anchor are dropped and counted.
- Comparators (from BQ16 definitions): fcrn60 (main), fcrn75, plasma_targeting@40, cd19_depletion@80, SOC.
- Metric per cell (6): median damage_104w ratio to SOC; week-52 responder share (UPCR ratio <= 0.5), descriptive.

**Rules (fixed now):** count cells where the pt6m median damage ratio <= fcrn60's.
- pt6m_50 in >= 4/6 cells -> PLASMA-HOLDS (ranking names plasma-cell targeting as the delivered-strength leader).
- else pt6m_25 in >= 4/6 -> PLASMA-NEEDS-DEEP (leads only with >= 75% antibody fall by 6 months).
- else -> FCRN-LEADS (ranking names FcRn-type sustained lowering as the delivered-strength leader; r319 wording corrected).
- Run: `python3 experiments/bq17-plasma-delivery/run_bq17.py`, in the FOREGROUND, no earlier than 1 h 2 min after this commit.
  Only an import check was run before the commit.

**Power (rule 9(iv)):** not applicable (deterministic simulation, fixed ensemble).
**Declared prior knowledge:** BQ16 table (fcrn60 damage ratios 0.08-0.89; plasma@40 0.09-0.84). No pt6m regimen has been simulated.
