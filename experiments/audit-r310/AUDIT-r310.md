# Audit r310 (rounds 306-309): PASS with one numeric correction

**New value:** checks the RT-1 failure that now restricts LUMEN to rankings, before BQ14 builds on it.

| check | result |
|---|---|
| r306 reviewer fixes | All 4 status files carry the flag, now updated to "Update r308 ... NOT REPORTED". r273 and r277 wording changed. Rule 9(iv) amended. Headers refreshed. PASS |
| r308 timing | PREREG 88f7448 at 15:54:33; run at 16:57:03 (1 h 2 min 30 s). PASS |
| r308 fit | grid share 0.50 at s_inf 0.50, inside 0.441-0.572. PASS |
| r308 validation | pred 0.425 vs obs 0.70; model error 0.275 > baseline 0.193, so NOT VALIDATED. PASS |
| r308 mechanism | S1 cd19@80 responders 28/64 at both s_inf values (median ratio 0.519 vs 0.527), recomputed. PASS |
| r308 scenario sentence | **Correction:** r308 said only damage-only share <= 0.14 with no S4 reaches the observed CI. In fact S2 = 0.23, S4frac 0 gives 0.511, which is also >= 0.51 (just inside). Correct statement: damage-only share <= 0.23 with no S4. This matches r264's own wording. |
| r309 PREREG | committed 17:24:44. The gap figures (+0.37 model vs +0.11/+0.12) are labelled descriptive and previously seen. The strength factors only shrink ([1/3, 1]); stated. PASS |

**Verdict:** PASS after the correction. The decisions stand: rankings only (rule 8 entry), and BQ14 pending.
