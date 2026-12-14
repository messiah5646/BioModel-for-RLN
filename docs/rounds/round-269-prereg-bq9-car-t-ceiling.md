# Round 269: PREREG-BQ9, does CAR-T break the damage-only ceiling?

**New value:** an out-of-sample, falsifiable test of r268's post-hoc damage-only share (0.14-0.23). If that share is right, no therapy should exceed about 86% renal response in refractory LN. CAR-T is the strongest available challenge.

- PREREG: experiments/bq9-car-t-ceiling/PREREG-BQ9.md. Fit code fit_bq9.py and the power check bq9_power.json were committed before any harvest.
- Power: the primary random-effects rule is nearly blind (2% at a true response of 0.97). The secondary pooled exact bound ("CEILING STRAINED") has 3-4% false-positive rate and 0.77-1.0 power when the true response is 0.97-1.0.
- What it would change: if the ceiling breaks, either the damage-only share is under 0.14 or "damage-only" patients do respond to a deep reset. Either way, LUMEN's S2 = no response declaration would need revising.

**Next:** harvest at or after 22:57 UTC (PREREG commit 501f726 at 21:54:43 + 1 h 2 min; the round 271 slot starts at 22:53, so wait until 22:57 or use round 272); r270 audit runs in between.
