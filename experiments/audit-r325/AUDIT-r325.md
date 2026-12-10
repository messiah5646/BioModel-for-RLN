# Audit r325 (rounds 321-324): PASS with one interpretation correction

**New value:** checks BQ17 before its rule 8 update names LUMEN's delivered-strength leader.

| check | result |
|---|---|
| r321 PREREG | 72d6c9b at 23:24:16; import check only before commit. PASS |
| r322/r323 | no-ops (run not yet allowed). PASS |
| r324 timing | foreground start 00:53:27, 1 h 29 min after the PREREG. PASS |
| r324 verdict | recomputed: pt6m_50 <= fcrn60 in 0/6, pt6m_25 in 1/6 -> FCRN-LEADS per PREREG. PASS |
| anchor check | reference set: course antibody at day 180 = 0.500 of SOC (S1, S5), bisection correct. PASS |
| depth vs duration | **Correction.** fcrn60 lowers antibody to 0.38-0.39 of SOC at day 180 (and 0.39 at day 728). So pt6m_25 (0.25 at day 180) is DEEPER at 6 months than fcrn60, yet still loses in 5/6 cells. The lead is driven by duration (2-year sustained lowering), not by FcRn as a class. r324's "names sustained FcRn-type lowering" is narrowed to: LUMEN names **sustained (2-year) antibody lowering, by any mechanism**, as the delivered-strength leader; FcRn blockade is one way to deliver it. A sustained plasma-cell schedule at delivered strength was not tested. |

**Verdict:** PASS after the correction. Decisions: the rule 8 update stands with the narrowed wording. BQ18 (efgartigimod LN RCT check, PREREG first) is still the next item; a sustained low-strength plasma-cell schedule is a possible follow-up, not queued (it would not change what BQ18 tests).
