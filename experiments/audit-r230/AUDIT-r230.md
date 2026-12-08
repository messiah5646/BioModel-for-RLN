# Audit round 230 (rule 10) of rounds 226-229

Run 2026-12-08 03:24-03:45 UTC in a clean `git worktree` of 3a5d109 (A230 [doing] commit).

| Check | Result |
|---|---|
| `pytest` clean worktree | 200 passed; worktree stays clean |
| `lumen verify` / FROZEN-MD5 | 5/5 true / 9/9 OK |
| V4-CODE-MD5 | registry.py = v4.21 (961b8951); power_c11.py = v4.22 (4281c4b3), result 256c2070; intervention.py (bb61f3c9) and cli.py (e162f48b) = v4.23; g10_result.json fb26c3dc: all match |
| Rule 9 / 9b | queue empty at rounds 226, 228, 229; G10 decision line + grep before PREREG (02e82bb < 9ff3c94); C11/C12 cite rejected research candidates and greps |
| PREREG before run | G10: PREREG 23:24:24, run started 00:26:01 (1 h 01 m 37 s); script one commit |
| Tests before code | C11 tests f400d50 01:24:07 < code 026ad3f 01:24:34; C12 tests 74fbecc 02:24:31 < code 7df81c9 02:28:02 (code commits touch no test) |
| Re-runs from committed code | g10_result.json and power_c11_result.json identical minus stamps |
| r227 numbers vs JSON | R4 holds 22/58/62, 34/64/64 (1x); 6/11/14, 7/35/41 (2x); medians 0.30/1.05 (n 50), 0.15/1.00 (n 23): match |
| r228 numbers vs JSON | power 0.08/0.15/0.30 at n 300; 0.15/0.42/0.76 at 1,000; 0.23/0.69/0.97 at 2,000; 0.41/0.94/1.00 at 4,000; size 0.04-0.05: match |
| C12 parity | gate_check reproduces G6 (4 forms) and G10 (91 d) reference-set values at 1e-9 (tests) |
| Wording | r227: the pre-registered verdict line ("quarterly-visit readout suffices") takes the best case over two threshold forms; the round doc, registry and ledger already state the 2x-only condition - stands. Ledger C11 note omitted that a 2 ml/min/yr gap is not reached by 4,000 -> added |
| Labels | G10 Hypothetical, Count: sets; C11 and C12 Procedural; nothing to downgrade |
| Comparisons | 1 pre-registered simulation test (G10) + 1 power calculation; 0 on outcome data |

Verdict: PASS. One ledger phrase completed. No verdict, label or slot change. Branch rounds-70-72 is ready to merge.
