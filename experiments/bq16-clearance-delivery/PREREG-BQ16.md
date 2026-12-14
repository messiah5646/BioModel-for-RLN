# PREREG-BQ16 (round 316, 2026-12-09): does the antibody-clearance top rank survive real-world delivery?

**New value:** LUMEN now reports regimen rankings only (r308), and antibody clearance is the top-ranked component (BQ2, held up by
BQ14/SINF). But BQ2 models clearance as a constant extra antibody decay for 728 days. At @80 (0.4/day vs natural d_Ab 0.033/day)
that is about 92% sustained antibody lowering, which no therapy gives. Real delivery is either episodic apheresis (plasma
exchange or immunoadsorption: ~2-week courses, then rebound) or FcRn blockade (sustained IgG lowering of about 60-75%). This
test asks whether the top rank is a real, testable lead or an artefact of an impossible schedule. Not done before: BQ2, BQ14
and SINF only rescaled strength under continuous delivery; BQ15 was patient data (UNDERPOWERED).

**Decision line (rule 7):** decides how LUMEN's ranking names its top component: as apheresis, as sustained (FcRn-type)
lowering, or flagged as needing implausible strength.

**Design (simulation, Hypothetical; Count: parameter sets).** BQ2 machinery unchanged: the same 64 G5 sets, types S1/S4/S5,
damage forms linear/threshold1x, threshold calibration. Regimens (day 0 start, 728-day horizon):
- plex_once: extra antibody clearance 0.15/day for days 0-14 (about 88% extra removal over the course), then off.
- plex_q3m: the same 14-day course every 91 days (8 courses).
- fcrn60 / fcrn75: sustained extra clearance d_Ab x (1/(1-f) - 1), f = 0.60 / 0.75 (steady-state lowering f, all else equal).
- Comparators: antibody_clearance@80 (BQ2 reference), plasma_targeting@40, cd19_depletion@80, SOC (no effector).
Metric per cell (6 = 3 types x 2 forms): median over sets of damage_104w ratio to SOC; also week-52 responder share
(UPCR ratio <= 0.5), descriptive.

**Rules (fixed now):**
- R1: plex_once has a higher median damage ratio than plasma_targeting@40 in >= 4/6 cells -> apheresis does not carry the rank.
- R2: fcrn60 also higher in >= 4/6 cells -> the rank needs implausible strength.
- Verdict: R1 and R2 -> IMPLAUSIBLE-STRENGTH (BQ2 ranking headline must flag antibody clearance as "requires sustained
  lowering beyond known agents"; rule 8 entry). R1 only -> SUSTAINED-ONLY (the ranking names FcRn-type sustained lowering, not
  apheresis). Neither -> APHERESIS-HOLDS. fcrn75 and plex_q3m are reported against the same comparator, descriptive.
- Run: `python3 experiments/bq16-clearance-delivery/run_bq16.py` (writes bq16_result.json), no earlier than 1 h 2 min after
  this commit. Only an import check was run before the commit (no outcome computed).

**Power (rule 9(iv)):** not applicable; deterministic simulation over a fixed 64-set ensemble (Count, not a sample test).
**Declared prior knowledge:** BQ2 cell rankings (antibody_clearance@80 and plasma_targeting+antibody_clearance top); r316 single
class @80 shares (plasma and clearance 1.00 vs cd19 0.44 in S1), seen before this PREREG. No BQ16 regimen has been simulated.
