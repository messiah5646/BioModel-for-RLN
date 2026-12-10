# Round 308: calibrate-then-validate failed, so LUMEN now reports regimen rankings only

**New value:** this is the first test of whether LUMEN's absolute numbers (drug gaps, trial sizes) can be trusted. They cannot yet.

**Result (pre-registered RT-1, Hypothetical model vs open data):**
- **Fit:** fitting the model's standard-care strength to 3 real placebo arms worked. s_inf = 0.5 gives 50% response, matching the 51% observed (n 219).
- **Validation:** without refitting, the model predicts a 43% response to rituximab rescue. Published data show 70% (51-86%, n 445).
- The plain "51%" guess is closer. **Verdict: NOT VALIDATED.**

**Why:**
- The model's treated-arm response barely depends on standard-care strength (S1 responders 28/64 either way).
- So calibrating the control arm cannot fix the treated arm. The miss comes from the patient-type mix (too many "damage-only" patients assumed), as r264 suspected.

**Decision:**
- LUMEN stops printing absolute drug effects and trial sizes. The BQ track reports regimen rankings only, and those were shown robust in r304.
- T's recalibrate-or-wait question is answered: recalibration alone would not help at the pre-registered S2 0.36. (Narrowed r351: NOT VALIDATED at the pre-registered S2 0.36; the secondary grid passes at S2 <= 0.23 with no S4. The absolute layer hinges on the damage-only share, which open data cannot pin; re-open if a pre-registered S2 estimate <= 0.23 comes from new data.)

Source: PMID 42806593 (rescue ORR); CAC arms doi:10.1002/art.34359, 10.2215/CJN.0000000000000297, 10.1002/art.38037.
