# Round 270 (audit, rounds 266-269): r268's "1 in 5" band is widened to 0.14-0.38

**New value:** stops an overstated trial-size claim from spreading before BQ9 tests it.

- **Material correction.** r268's damage-only band (0.14-0.23) silently assumed equal numbers of reservoir (S1) and severity (S5) patients among active refractory cases, and no kidney-locked (S4) patients. Across mixes that fit the data, the non-responsive share (S2 + S4) is **0.14-0.38**. The "about 20 per arm" trial size is now the optimistic end; about 42-45 per arm remains plausible. Hypothetical.
- **Side result (Hypothetical):** the model fits the observed 70% anti-CD20 rescue rate only if reservoir-type patients are under about three quarters of active refractory cases.
- BQ8 (UNRESOLVED) and BQ9 (ceiling 0.86) are unaffected. r269's 12b timing and r268's grid numbers check out.
- Details: experiments/audit-r270/AUDIT-r270.md.

**TODO for Thomas:** none new. Still open: the DOI/Zenodo upload for the forecaster freeze, and the CT Open entry (deadline 28 Feb 2027).

**Next:** BQ9 harvest (from 22:57 UTC); W1 weekly on 2026-12-14.
