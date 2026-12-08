# Round 237: C13 - a kidney-local loop (registry H-04) predicts a serology-proteinuria split and a "both or neither" treatment switch

2026-12-08, run 07:23 UTC. Capability item (rule 9b) under Part 0.13 s12 ("build mathematical representation, simulate
predicted consequences, identify discriminating experiments"). **Procedural / Hypothetical: declared parameters, nothing
fitted, no patient data.** Standalone sketch in experiments/c13-local-loop; the core in lumen/ is unchanged (round-79 stop rule).

**New value:** H-04 (non-responders keep a kidney myeloid / TGF-beta programme; Emerging, n 31 biopsies) had no mathematical
form, so nothing said what data would tell it apart from the plasma-cell reservoir (S1) or the severity tail (S5).

**Model:** the six-state core plus one local state L with self-amplification (bistable: unstable point 0.38, high state 2.62),
fed by systemic activity; L adds to proteinuria and damage but not to serology.

**Signatures at 52 weeks (serology ratio, proteinuria ratio vs baseline):**
| Type | CD19 depletion (max) | plasma-directed (max) | Tells it apart |
|---|---|---|---|
| S1 reservoir | 0.48, 0.48 | 0.00, 0.00 | CD19 depletion barely moves serology; plasma-directed does; proteinuria tracks serology |
| S5 severity tail | 0.32, 0.32 | 0.00, 0.00 | both work; proteinuria tracks serology |
| S4 local loop | 0.32, 0.80 | 0.00, 0.67 | **serology clears but proteinuria stays high (discordance)** |

**Virtual perturbation (s9, alternative stable states):** in S4, a 90-day kidney-local hit (extra local clearance) alone never
switches the loop off (L 2.7-2.9 at up to 3x), and plasma-directed therapy alone never does (L 2.6). Together, a local hit of
>= 2x switches it off for good (L 0, proteinuria 0). Prediction: **neither alone, both together above a dose threshold**,
the opposite of G12's "no synergy" result, which had no local state. Registry H-10 (class C).

**Caveats:** bistability is assumed, not shown; the threshold value depends on declared parameters. The value is in the shape of
the predictions (discordance; both-or-neither), which name the data a replication needs: per-patient serology AND proteinuria
after deep B-lineage therapy, ideally with a repeat biopsy. That sharpens H04-R (blocked on the PC).

Next: round 238 (07:53 UTC).
