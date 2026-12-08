# Round 236: G12 - in the RLN core, combining two treatment classes always helps but never more than expected

2026-12-08, run 06:53 UTC (extra half-hour slot). PREREG-G12 54a0c39 (05:54:40); simulation started 06:54:51 (>= 1 h).
Hypothetical (simulation on the six-state core; 64 parameter sets; no patient data).

**New value:** first combination study in LUMEN (Part 0.13 s9); refractory LN is treated with combinations.

**Result (primary, 104-week damage, linear damage form):** all 6 pairs are **additive or mixed** (no pair synergistic or
antagonistic in >= 48/64 sets). Every pair beats its better single class in **64/64** sets. Closest to synergy:
activation block + antibody clearance (20/64 sets, median +0.014 over Bliss).

**Sensitivity (threshold damage at 1x the floor):** CD19 depletion + activation block turns **sub-additive in 62/64 sets**
(median 0.08 below Bliss). So when damage needs above-floor activity, adding a production block on top of B-cell depletion buys
less than independent action predicts; still better than either alone.

**Decision changed:** the `intervention` slot text now carries the combination statement (lumen/registry.py, v4.24); status
stays gated, headline none. Registry H-09 added (class C). The core gives no structural reason to expect synergy from any pair.

**Limits:** kill rates add on overlapping compartments, so sub-additivity is partly by construction; one damage form is untested
in humans (G11). Next: round 237 (07:23 UTC).
