# PREREG-BQ3: can the shipped forecaster be scored prospectively now? (umbrella; rule 9f)

2026-12-08 ~08:50 UTC. The scoring rules are already frozen (PREREG-W1-2026-11-21, PREREG-W1-SLE s5-s10, G1 freeze 2026-12-04);
this file fixes only the procedure. No outcome value is read before this push; extraction and scoring >= 1 h later.

## New value (9c)
drug_effect is the only shipped slot and Thomas's flagship (preprint v0.4.0); it has never been scored prospectively (0/38
posted at r203). Results checks so far used the shell, which is now blocked; the ClinicalTrials connector is not.

## Parts (fixed)
A. Status: every NCT in the W1 (13 LN + 8 SLE) and G1 (36) frozen files, via the connector with `AREA[HasResults]true`. Count only.
B. Extraction: for each trial with posted results, get_trial_details; map the primary-endpoint arm counts into the scorers' CSV
   (`lumen extract` column format); every mapping decision written to a log; anything ambiguous flagged `review` and not scored.
C. Scoring: `lumen score w1ln|w1sle` and the G1 scorer UNCHANGED, only if >= 5 trials are scorable in a set (POW1: below that
   nothing is detectable); otherwise report the count and the next ETA (`lumen gates` / C4 rule).
D. Synthesis: verdict per the frozen PREREGs (PASS / gross-error FAIL) with n trials, or "not yet scorable: k of n posted".
Provenance note: results arrive through the connector, not fetch.sh, so they are "12b-timed (connector fetch after PREREG)", not
"verifiably pre-registered" under rule 12b's fetch.sh definition; the connector response is saved to the repo with its UTC time.
