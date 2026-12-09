# PREREG-CAC2: broader control-arm calibration (round 299)

**New value:**
- CAC (r298) was UNDERPOWERED at n 219, with a descriptive over-resolution signal (SOC 0.51 vs model 0.72).
- CAC-2 decides whether LUMEN's SOC strength s_inf is recalibrated (to about 0.49). That would change every absolute drug effect and trial size in the model (r297).
- Not a repeat: the search adds drug classes that CAC's query missed.

**Decision line:**
- OVER-RESOLVES: s_inf is re-set by interpolating the r297 map at the pooled ORR. BQ2 trial sizes and BQ13's prediction are then re-run.
- INSIDE: s_inf 0.3 stands, and the r297 provisional flag is lifted.
- PLAUSIBLE (model below the SOC range): s_inf is raised.

**Declared prior knowledge:**
- The 3 CAC arms (LUNAR 33/72, voclosporin subgroup 37/72, BELONG 41/75) have already been seen. They are pooled again here, and a sensitivity analysis on only the new arms is reported.
- From training I know rough placebo-arm rates for BLISS-LN, AURORA-1 and the abatacept LN trials. Numbers will come only from sources found by the fixed searches.

**Searches (fixed, max 40 each):**
- s1 `"lupus nephritis" AND belimumab AND randomized AND renal response`
- s2 `"lupus nephritis" AND voclosporin AND randomized AND "renal response"`
- s3 `"lupus nephritis" AND abatacept AND randomized AND "renal response"`
- s4 `"lupus nephritis" AND (obinutuzumab OR anifrolumab OR secukinumab OR "iptacopan") AND randomized AND placebo AND "renal response"`

**Eligibility:**
- The placebo + SOC arm of an RCT in active LN.
- Reports ORR (complete + partial) or PRR (>= 50% UPCR fall) at weeks 48-56, from the abstract or connector full text.
- One arm per trial: the primary report wins over subgroups. If a full-trial arm is found, it replaces the voclosporin subgroup arm.
- An endpoint labelled only "PERR" (belimumab's composite) counts as ORR-like and is flagged. A sensitivity analysis excludes PERR arms.

**Analysis:** fit_cac.py with arms_cac2.tsv, using the same DL pool and the same verdict rule (UNDERPOWERED if k < 3 or n < 300). Model value: 'none' type week 52 = 0.719.

**Timing:** harvest no earlier than 1 h + 2 min after this commit.
