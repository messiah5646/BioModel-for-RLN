# AUDIT-r285 (rounds 281-284)

**New value:** checks BQ12's counts and the wording of the external Cell evidence before S1R (r284) acts on it.

## Finding 1 (minor wording): what 43072371 shows in which species
- r283 described 43072371 as "mouse models plus patient clone tracing".
- The abstract states that the molecular tagging was done in mouse models of monogenic lupus, and that perivascular plasma-cell enrichment was "observed in patients with lupus". It does not say in which species the recurrence-origin finding was made.
- **Corrected wording:** "mouse models (molecular tagging); recurrence-origin finding as stated in the abstract, species not specified there; perivascular enrichment seen in patients".
- The Emerging (1 study) label stands. S1R's premise (shorter plasma-cell lifespan) is unaffected.

## Checks that pass
- **BQ12 counts:**
  - 40906188: 1 flare in 11.
  - 41935952: responder denominator 16 = 12 SRI-4 + 1 LLDAS + 3 DORIS with baseline SLEDAI < 4.
  - 40866583: 1 of 5.
  - 41541778: 0 of 3.
  - 41612420: 0 of 11 (P11 lost to follow-up). P13's serological reactivation was not counted as a relapse, which follows the PREREG definition.
- **12b timing:** BQ12 PREREG eb30b77 at 03:54:16 UTC, harvest at 04:56:39 UTC. PASS. q1's 60-of-120 cap was disclosed.
- **r282 no-op:** stated, nothing committed. PASS.
- **r284 S1R:**
  - The PREREG and script were committed together (0067d21, 05:24:38 UTC) and have not been run.
  - The script mirrors run_bq2's S1 typing and threshold calibration.
  - m = 1 is a stated control against bq2_result.json.
  - BQ8's +0.12 is declared as already-seen data (consistency check, not a test). PASS.
- **Labels:** BQ12 UNDERPOWERED, S1 challenge Emerging, S1R Hypothetical. No Supported or Established claims.

**Verdict:** PASS, with 1 wording fix (Finding 1), applied to RESULT-BQ12 and the r283 round doc.
