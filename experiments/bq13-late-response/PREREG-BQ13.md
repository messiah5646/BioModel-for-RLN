# PREREG-BQ13: does the benefit of B-cell depletion in LN grow between week 52 and week 104? (round 292)

**New value:**
- r291 (S1W, simulation) predicts that LUMEN's S1 patients respond to CD19/CD20-directed depletion late, by week 104 rather than week 52, but not to standard care.
- So in randomised LN trials of B-cell-depleting agents, the treatment-minus-control difference in renal response should be larger at week 104 than at week 52.
- This is the first real-world check of r291's trial-design recommendation (read out at 104 weeks).
- Not a repeat: no earlier item compares 52- vs 104-week effects (grep "104" over PREREGs: only damage_104w model outputs).

**Declared prior knowledge:** I know from training that NOBILITY (obinutuzumab) reported larger differences at week 104 than at week 52. That is the motivating observation. The primary analysis includes it, and a sensitivity analysis excludes it. The numbers will be taken from the sources found by the fixed search, not from memory.

**Data (open, PubMed connector only):**
- RCTs in LN of B-cell-depleting agents (rituximab, obinutuzumab, ocrelizumab, CD19 antibodies) that report renal response (complete, or the trial's primary renal endpoint) per arm at about week 52 AND about week 104 (weeks 48-56 and 96-110 accepted).
- Same endpoint at both times. Primary reports and post hoc reports of the same trial are combined.

**Searches (fixed):**
- q1 `"lupus nephritis" AND (obinutuzumab OR rituximab OR ocrelizumab OR "anti-CD20") AND randomized AND (week 104 OR "104 weeks" OR "2 years" OR "two-year")`
- q2 `"lupus nephritis" AND (obinutuzumab OR rituximab) AND ("complete renal response") AND (week 52 OR "52 weeks")`

**Analysis:** fit_bq13.py, committed with this PREREG.
- Per trial: DD = (RD at week 104) - (RD at week 52), where RD = treatment - control response proportion.
- SE from binomial variances, treating weeks 52 and 104 as independent. Pooled with fixed-effect inverse variance (k will be small).

**Verdict rule:**
- UNDERPOWERED: fewer than 2 trials or fewer than 200 patients.
- **LATE BENEFIT SUPPORTED:** pooled DD lower 95% bound > 0. r291's 104-week read-out recommendation becomes Emerging (n).
- **NOT SUPPORTED:** pooled DD upper 95% bound < 0.05. The recommendation is withdrawn, and S1 slow response is not visible in trials.
- UNRESOLVED: anything else.

**Biases, declared in advance:**
- The independence assumption is conservative for the SE (the same patients appear at both weeks, so the true SE is smaller), which makes SUPPORTED harder to reach.
- Control-arm late response from SOC differs between trials.

**Timing:** harvest no earlier than 1 h + 2 min after this commit.
