# Round 355 audit (rounds 351-354): BQ24 group rule fixed before harvest
New value: caught an inclusion error before any data was read.
- BQ24's "pool all non-control groups" would have mixed open-label, extension, crossover and other-disease groups, and three drugs were in the wrong class. Fixed by addendum: 51 trials, power 0.74. BQ24 runs from 17:05 UTC.
- r351 (reviewer items), r352 (BQ23) and r354 (BQ25 scores frozen): PASS.
- Lesson: list CT.gov group titles before pre-registering any extraction.
Notion synced ("after round 355").
