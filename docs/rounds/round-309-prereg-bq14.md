# Round 309: PREREG-BQ14, is LUMEN's last remaining output (regimen ranking) trustworthy?

**New value:**
- After r308, LUMEN only reports which regimens rank best. But each drug class's strength in the model is an uncalibrated guess.
- The B-cell-depletion effect looks about 3x too large next to real trials (+0.37 in the model vs +0.11 to +0.12 in LUNAR and BELONG; descriptive).
- So the ranking across classes might just reflect arbitrary strength settings.

- **Test:** 20 random re-scalings, each class strength shrunk independently by up to 3x, with the full BQ2 search re-run each time. Does the top regimen stay on top?
- **Rule:** ROBUST if it stays top in at least 80% of draws in at least 5 of 6 cells. FRAGILE if under 50% in 3 or more cells. If FRAGILE, LUMEN stops reporting cross-class rankings too.

**Also noted:** the network proxy still blocks GEO, CT.gov, HF and CELLxGENE (403, 17:24 UTC), so data-driven discovery items stay blocked.

**Next:** run from about 18:27 UTC.
