# Round 273: three rescue classes give a post hoc estimate of the "no drug helps" share, about 15%

**New value:** one joint fit across anti-CD20, plasma-cell and CAR-T rescue replaces the r268/r270 interval-matching. It uses only data already harvested.

- **Result (Hypothetical):** the share of refractory patients no drug helps (S2 + S4) is 0.15 (95% 0.07-0.26). P(> 0.36) < 0.001. The S1 fraction among active patients is about 0.26 but poorly pinned (0.01-0.75).
- **Why it is conditional (R-20261209-1):** a post hoc estimate, conditional on the model's uncalibrated per-type response probabilities. plasma-cell and CAR-T non-response (7/42) bounds this share directly. If deep therapies are less than perfect in active disease, the true share is even lower.
- **Decision changed:** r270's 0.14-0.38 narrows to 0.07-0.26. The r263 42-45-per-arm scenario is disfavoured. Sizing returns to the S2 = 0.14 grid rows (19-20 per arm with no S4, up to 27-45 with S4).
- **Caveats:** cohorts are small and selected, which biases the share down; response definitions vary.
- Files: experiments/synth-r273/.

**Next:** BQ10 harvest from 00:26 UTC (round 274).


**R-20261209-1 (r306):** wording changed from 'pins' and 'robust' to 'post hoc estimate, conditional on the model's uncalibrated per-type response probabilities'.
