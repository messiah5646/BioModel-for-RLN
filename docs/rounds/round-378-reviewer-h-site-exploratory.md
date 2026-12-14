# Round 378 (2026-12-11, 12:23 trigger): reviewer items. The US-site adjustment is downgraded to exploratory
New value: corrects an over-strong claim before anyone relies on it.
- R-20261211-1 (reviewer was right): the US-site result was 1 hit among 5 modifier tests on the same 40 trials (Bonferroni p 0.095). The "held-out" trials had also been used to choose the covariate, and the bootstrap includes no gain. The site block is now labelled EXPLORATORY and only appears with `exploratory=True`; it is not part of LUMEN's forecast. Rule 8 note: further modifier searches on this trial set need a family-wise rule.
- R-20261211-2: a seeded script now reproduces the bootstrap exactly (0.895, 0.81-1.02).
- R-20261211-3: round 358 no longer says equal harm weights are "backed by data". Classes were simply not separated.
- 205 tests pass. Next: the reviewer route RT-20261211-1 (prospective test of the site term). It starts with a count of SRI-4-type frozen trials and is parked if there are fewer than 10.
