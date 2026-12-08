# PREREG-BQ5: how long does proteinuria lag immunological control in LN? (umbrella; rule 9f)
2026-12-08 ~12:55 UTC, pushed BEFORE any extraction or fit; parts run >= 1 h later (rule 12b). Label ceiling Supported (if fit
on >= 4 independent trial arms) / Emerging otherwise.

## New value (9c / 9e)
H-11 (r246, r250): a proteinuria repair lag tau changes BQ2's modelled trial size from 38-43 (tau 0) to 15 (tau 90 d) per arm, and
BQ1/BQ4 are parked on data until 2027-2028. tau can be estimated NOW from open, published group-level data: renal response rates
reported at >= 2 time points (e.g. 24/52/76/104 weeks) in LN RCT arms. No round has estimated a time constant of response in LN.

## Part A - extraction (fixed)
Sources: phase 2/3 LN RCTs with complete renal response (CRR) or proteinuria-based response reported at >= 2 time points per arm,
found via PubMed connector queries `lupus nephritis randomized complete renal response week 104`, `lupus nephritis trial renal
response week 52 week 104`, and the Clinical Trials connector (posted results) for NCT IDs named in those papers. Record per arm:
trial, arm, n, time points (weeks), CRR (and PRR if given), CRR proteinuria threshold. Arms counted once (latest report).
## Part B - fit (fixed)
Per arm, response-vs-time curve model: R(t) = R_inf * (1 - exp(-(t - t0)/tau)) for t > t0, with t0 fixed at 12 weeks (induction
lag before any response is assessable); free R_inf, tau. Baseline (trivial) model: R(t) = constant (mean of reported points).
Pooled fit: common tau across arms, arm-specific R_inf (needs >= 4 arms with >= 3 points, or >= 6 arms with 2 points).
Report tau (weeks) with 95% profile-likelihood CI (binomial likelihood with n per arm), and BIC vs the constant model.
## Part C - consequence (fixed)
Map pooled tau to the H-11 lag (days) and re-run run_h11-style responder fractions at that tau (BQ2 sets, best regimens; a new
script committed before running); report BQ2 trial n at the estimated tau and CI ends.
## Decision (Part D)
- tau CI lower bound > 30 days and BIC favours the curve -> **LAG ESTABLISHED IN LN (group level)**: trial-design guidance uses
  n at estimated tau; trial-design layer gets a lag parameter (own PREREG for the code change).
- tau CI includes < 14 days -> **NO MEANINGFUL LAG**: BQ2 n at tau 0 stands; H-11 parked.
- Too few arms (< 4) -> **UNDERPOWERED**, list arms found.
Caveat fixed now: group-level response curves mix lag with slow induction pharmacology and dropout; tau here is an upper bound
on the repair lag, not a pure podocyte constant.
