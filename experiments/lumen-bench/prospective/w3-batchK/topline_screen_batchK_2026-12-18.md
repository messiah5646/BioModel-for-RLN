# W3 batch-K freeze-run exclusion screen (2026-12-18 ~20:56Z, round 393)

- Source: per-trial `get_trial_details` through the Clinical Trials connector (AMENDMENT-W3-connector-3), not `fetch.sh`
  (shell egress to clinicaltrials.gov still refused by the proxy, 403). `hasResults` false for the single candidate.
- Status: NCT07968116 RECRUITING, start 2026-08-24, registry primary completion 2028-10-30, so no outcome can exist.
- PubMed E-utilities esearch on the NCT number (all fields): 0 hits.
- Topline found: none. Excluded from the W3 batch K: 0 trials.
- Candidate universe limitation (AMENDMENT-W3-connector-3 s4): the batch is the diff against the committed 2026-11-28
  pull (260 enumerated now, 259 then, 2 NEW, 1 trial left the queries), not a fresh screen of all ~260 trials.
