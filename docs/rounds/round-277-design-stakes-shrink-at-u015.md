# Round 277: at a 15% "no drug helps" share, the choice of enrichment marker matters by about 7 patients per arm

**New value:** turns r273's share estimate into concrete trial-design stakes, and records a pre-harvest prediction for BQ11. No outcome data are used.

- Using the r263 design machinery along u = S2 + S4 = 0.15 (experiments/bq2-regimen/u015_split.json):
  - an all-comers refractory-LN trial needs 20-21 patients per arm;
  - the S4-marker and activity-marker designs need 13-21, depending on how the 15% splits between damage-only and kidney-locked patients.
  - At the upper end (u = 0.26), all-comers needs 30-33 per arm and the best enriched design 15-18.
- **Decision changed (Hypothetical):** marker enrichment saves at most about a third (about 7 patients per arm at u = 0.15). It is a refinement, not a feasibility issue. BQ4 marker work stays lower priority than getting a trial-ready all-comers design.
- **Prediction recorded before BQ11's harvest:** S4 cannot exceed u, so r273 predicts BQ11 = S4 SMALL.

**Next:** BQ11 harvest from 02:26 UTC.

**Audit r280:** "at most about a third" holds at u = 0.15. At u = 0.26, enrichment saves up to about half (30-33 -> 15-18 per arm). Still a refinement: no scenario needs more than 33 per arm.


**R-20261209-1 (r306):** the BQ4 demotion above is CONDITIONAL. It holds only if the calibrated model keeps u near 0.15, and it is undone until calibration (RT-20261209-1 / CAC).
