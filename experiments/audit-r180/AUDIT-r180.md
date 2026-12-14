# Audit round 180 (rule 10): rounds 176-179

Scheduled run 2026-11-29 ~01:25-02:00 UTC. Clean scratch worktree at 32d887b (branch rounds-70-72), removed after use.

Decision this can change: whether preprint v0.3.0 and the reviewer pack go to an outside reader as written, whether any
r176-179 label is downgraded, and whether rounds-70-72 is ready to merge. If a number fails to reproduce or a shipped
text misstates a committed result -> correct before Thomas sends the pack; if all check -> send as is.

## Reproduction / checks
| Check | Result |
|---|---|
| `pytest tests` (clean worktree) | 38 passed |
| `python3 -m lumen.cli verify` | 5/5 md5 true |
| FROZEN-MD5.tsv (8 freezes) | 8/8 match; 1 commit each |
| r176 pow1 write-once | `pow1_sim.py` re-run (38 s) wrote `.reruns/pow1_result.rerun.json`; committed file md5 56d7ee67 unchanged; identical minus run_utc/git_head; git status clean |
| r177 AMENDMENT-W3-assurance | one commit (69b0a8a 22:27:15Z); no scoring file exists (0 of 38 reported) |
| r178 order | tests 540f77f 23:25:42Z before implementation 59b378f 23:26:45Z |
| r178 numbers | null power 0.02545; power 0.474/0.921 vs normal approx 0.472/0.916; 0.218/0.381/0.663/0.921 by n; assurance 0.3449 vs formula 0.3417; sd 0: 0.6112 vs 0.6099 - all as in the round doc |
| r178 CLI example (CD20, LN, 135/arm) | assurance 0.2942, frozen formula 0.3212, OR 2.5-97.5% 0.60-3.1, power 0.503 @ OR 1.65, 0.856 @ 2.12, H2 0.172 (29 arms / 20 trials) - as stated |
| r179 make_figures.py | PNGs byte-identical on re-run (md5 adf7f106 / 3e5302bd); values read from the named result files |
| r179 mbma_check.py | 293/1070 = 0.274, 15 trials, identical; comparator citation J Rheumatol 52 Suppl 1:154 exists (jrheum.org) |

## Findings
1. **No verdict or label changes; every load-bearing number reproduces.**
2. **Unpropagated audit-175 addendum (fixed here, wording).** Preprint v0.3.0 §3.7 CURE4 row said R2 keeps Lomax FP <= 0.10
   at "pi 0.5: n 50 x 15 y, n 200 x 10 y". cure4_result.json: n 50 x 15 y FP 0.105 at pi 0.5 (<= 0.10 only at pi 0.7);
   pi 0.5 R2 Lomax-robust designs are n 100 x 15 y, n 200 x 10-15 y, n 400 x 10-15 y. The reviewer pack's "about 50-200
   patients followed 10-15 years" inherited the error. Both corrected (preprint v0.3.1; pack "about 100 x 15 y or
   200-400 x 10 y; 50 x 15 y only if >= 70% cured; post hoc").
3. **Fig. 1 footnote (fixed):** "time-forward anchor = pooled within 3-5%" -> LN 1.3% better, SLE 4.6% worse ("1-5%").
4. **Reviewer-pack wording (fixed):** "pooled 27%, matching the published ~27%" -> "consistent with ... which likely shares
   trials" (mbma_check.py's own caveat); "carry-forward beat the shrunk update by 77%" -> "the update's error was 1.77x
   carry-forward's; in LN (4 trials) null did best"; "14 audits, all reproduce" -> "15 audits through round 180; code
   reproduced in every one" (audit 111 failed on labels).
5. where-this-stands.md is current through round 175 and still says `lumen simulate` is "not built yet"; refresh is
   part of F4 (not done here, no decision depends on it before F4).

## Tests counted, rounds 176-179
0 decision comparisons on real data (r176/r177 procedural; r178 10 synthetic acceptance tests; r179 descriptive MBMA
consistency check, post hoc). This audit: 0 new comparisons.

## Labels
No Supported/Established claim added in the window. Simulator correctness Procedural; assurance validity stays CAL1(b)
INCONCLUSIVE (n 50 trials); CURE rows Hypothetical. No claim rests on n < 10 patients. No downgrades.

## Verdict
**PASS on code and labels**, four wording fixes applied to the preprint (v0.3.1), Fig. 1 and the reviewer pack before
they go to an outside reader. Branch rounds-70-72 is ready to merge.
