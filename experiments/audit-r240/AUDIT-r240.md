# Audit round 240 (rule 10) of rounds 236-239

Run 2026-12-08 08:53-09:10 UTC on rounds-70-72 at f7b1084.

| Check | Result |
|---|---|
| `pytest` | 200 passed (137 s) |
| `lumen verify` / FROZEN-MD5 | 5/5 true / 9/9 OK; registry md5 = V4-CODE-MD5 v4.24 (677517562be63eb1f4d67bc4b9870d73) |
| Reproducibility | G12 rerun (run_g12.py) -> g12_result.json bit-identical (md5 8a767f75...); C13 local_loop.py -> c13_signatures.json bit-identical |
| PREREG before analysis (12b) | G12: PREREG 54a0c39 05:54:40, script e1e2581 06:54:05, run 06:54:51 (>= 1 h). C13 is a design sketch (Hypothetical, no data). G13: PREREG a5f5540 07:54, nothing searched. H-10 count: count only, rule 9 (iv). BQ1-3 umbrella PREREGs f7b1084 08:45:52, before any part |
| Wording | **Corrected:** RESULT-G12 "Reading" linked the result to a sequential regimen (rituximab + cyclophosphamide THEN belimumab). G12 gave both classes concurrently from day 0, so it does not test sequencing; erratum appended, sequencing deferred to BQ2 part B. The r236 thread message called the pair "rituximab-then-belimumab type": same correction. r236 round doc itself does not make the claim |
| Rule 9c / Part 0 | rounds 236-239 each have a New value line; nothing duplicated |
| Labels | G12 / C13 Hypothetical; H-10 count Procedural; nothing to downgrade |

Verdict: PASS with one wording correction. No verdict, label or slot change.
