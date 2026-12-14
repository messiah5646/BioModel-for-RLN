# Round 306: reviewer fixes applied, and PREREG-RT1 (calibrate, then validate)

**New value:**
- This acts on the reviewer's 12:20 flags, which rounds 299-304 missed.
- It sets up the first test that decides whether LUMEN may print absolute trial sizes at all.

**Fixes done:**
- **R-1:** all four status files now carry "absolute drug effects and trial sizes are PROVISIONAL". r273 is reworded from "pins"/"robust" to "post hoc, conditional". r277's BQ4 demotion is made conditional.
- **R-2:** the CAC addendum timing is noted.
- **R-3:** rule 9(iv) is amended: no harvest if power is < 0.5, and post hoc pooling cannot change sizing decisions.
- **R-4:** the stale headers are refreshed.

**PREREG-RT1:**
- Fit the model's SOC strength to the 3 placebo arms only.
- Without refitting, predict the rituximab-rescue response (observed 70%, n 445).
- Pass only if the prediction is inside 51-86% and closer to 70% than the trivial "51%" guess.
- On pass, trial sizes lose the PROVISIONAL tag. On fail, LUMEN reports rankings only.

**Next:** run from about 16:58 UTC.
