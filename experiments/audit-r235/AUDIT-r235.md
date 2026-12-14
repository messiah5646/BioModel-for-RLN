# Audit round 235 (rule 10) of rounds 231-234

Run 2026-12-08 06:23-06:40 UTC on rounds-70-72 at 54a0c39.

| Check | Result |
|---|---|
| `pytest` | 200 passed (no code or test changed in 231-234: `git diff b798c76~1..54a0c39 -- lumen tests` empty) |
| `lumen verify` / FROZEN-MD5 | 5/5 true / 9/9 OK |
| V4-CODE-MD5 | no code change since v4.23; nothing to add |
| PREREG before analysis (12b) | G11: PREREG b798c76 04:27:07, first search ~05:31 (>= 1 h); New-value line cc03c37 marked descriptive-only. H-04 count: protocol fd62b0a before the searches (count only, rule 9 (iv)). G12: PREREG 54a0c39 05:54:40, nothing simulated yet |
| r233 numbers vs sources | 5 query counts 40/33/40/16/40 + 16 = 162 unique; 31583978 n 87, UPCR < 0.15 vs 0.15-0.5, CKD HR 0.189; 42047336 n 172; n 259: match |
| G11 classification robustness | 42047336 "lower levels had better outcomes" is judged graded; if it were "unclear", classifiable sources drop to 1 and the verdict is still UNINFORMATIVE. Verdict does not depend on that call |
| r232 statements vs abstracts | 39875315 (NR renal TLR/IFN/NF-kB up post-treatment, 16 patients), 40024206 (highest vs lowest glomerular CD68 tertile 7.92-fold response probability, 247 patients), 42055919 (DMac contraction with chronicity): match |
| Wording | **Corrected:** r233 doc, RESULT-G11, registry H-03 and the r233 thread message said four cohorts showed eGFR loss in complete responders; 26250434 reports chronic *histologic* damage despite clinical response, not eGFR loss -> "3 cohorts eGFR loss + 1 histologic chronicity". r232 registry correction (AMP access unconfirmed) stands |
| Rule 9c / Part 0 | each round has a New value line; H-07 lumped pre-check skipped with reason; VC-1 half of VC-R not re-run (already answered r142) |
| Labels | G11 Emerging at most, Count; H-04 count Procedural; G12 Hypothetical ceiling; nothing to downgrade |
| Out of scope, noted | 25976b6 (preprint v0.4.0, docs only, another thread) touches no code or result |

Verdict: PASS with one wording correction. No verdict, label or slot change.
