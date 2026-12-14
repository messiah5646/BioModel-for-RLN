# G2 step 1 count gate (round 192, 2026-12-03). Design metadata only; no outcome values read.

Source: CT.gov API v2, query.cond + RANDOMIZED + INTERVENTIONAL, fields without resultsSection (see raw/, md5 in PREREG-G2 s3).
Script: catalogue_g2.py (mechanical pass), then manual adjudication of the 9 results-posted trials it rejected.

Count: IgAN randomized 145; results posted 20; mechanical qualify 11; manual adds 4 -> **15 (gate >= 15: PASS, at the threshold)**.
Count: ANCA vasculitis randomized 92; results posted 16; qualifying 0 (primaries are remission/BVAS, not kidney) - fallback not needed.

| # | NCT | results posted | drug | control | primary | note |
|---|---|---|---|---|---|---|
| 1 | NCT00793585 | 2011-07-01 | allopurinol | usual therapy | eGFR | manual add (OTHER arm = usual therapy); proteinuria secondary needed |
| 2 | NCT00318474 | 2014-10-01 | MMF | placebo + ACEi | UPCR | |
| 3 | NCT00498368 | 2016-11-18 | rituximab | ACEi/ARB + fish oil | proteinuria | manual add (SoC active-comparator arm) |
| 4 | NCT02112838 | 2019-06-27 | fostamatinib x2 | placebo | sPCR | |
| 5 | NCT03373461 | 2022-10-07 | iptacopan (doses) | placebo | UPCR ratio | |
| 6 | NCT03841448 | 2023-12-08 | cemdisiran | placebo | UPCR | |
| 7 | NCT03762850 | 2024-07-03 | sparsentan | irbesartan | UP/C | manual add (irbesartan = max RAS blockade SoC) |
| 8 | NCT04287985 | 2024-11-21 | VIS649 (doses) | placebo | safety + uPCR m12 | |
| 9 | NCT03643965 | 2024-12-03 | Nefecon | placebo | UPCR m9 | |
| 10 | NCT05097989 | 2025-10-15 | ALXN2050 | placebo | proteinuria | IgAN cohort only (LN/IgAN basket) |
| 11 | NCT03608033 | 2025-12-09 | narsoplimab | vehicle | 24-h UPE | manual add (regex missed "UPE") |
| 12 | NCT04564339 | 2026-01-22 | ravulizumab | placebo | proteinuria | IgAN cohort only |
| 13 | NCT05065970 | 2026-04-28 | felzartamab | placebo | UPCR | |
| 14 | NCT04716231 | 2026-10-01 | atacicept | placebo | UPCR | |
| 15 | NCT04578834 | 2026-11-04 | iptacopan | placebo | UPCR ratio m9 | C0 carry-forward from #5 |

Excluded with reason: NCT05834738 (placebo crossover); NCT02808429 atacicept JANUS, NCT03719443 (safety primary / healthy
volunteers); NCT01129557 (aldosterone breakthrough, no control); NCT02682407 (single-arm basket).
Carry-forward (same molecule earlier) exists for 1 trial (#15) -> C0-subset FAIL clause (>= 3 trials) cannot fire; B* = M0 elsewhere.
Paper-only candidates (no posted results, e.g. TESTING NCT01560052, NEFIGAN NCT01738035, telitacicept NCT04291781) were NOT
needed for the gate and are not units (results-posted only keeps extraction mechanical).
