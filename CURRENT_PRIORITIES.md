# CURRENT_PRIORITIES (Part 0, s0.4) - re-ranked round 231, 2026-12-08

Ranked by s0.4 criteria (RLN relevance, expected model improvement, testability on open data). Each needs a rule-9c "New value:" line.

1. **G11 analysis (in flight, Status 3).** Literature direction of low-range proteinuria vs long-term kidney outcome. New value: first
   evidence on which damage form holds, which decides whether gated delivery is worth anything (G6-G10). Due >= 05:28 UTC 2026-12-08.
2. **VC-R then VC-RES (T approved 2026-12-08):** re-score frozen VC-1/VC-T predictions with direction/pattern metrics (MSE verdict stays primary), then a residual-target model on the 23 patients. Registry H-08. Each PREREG'd, analysis >= 1 h later.
3. **Audit round 235 (rule 10).**
4. **T-cell help / calcineurin-inhibitor axis in the core (Status 4; ledger C, gap flagged since round 50).** New value (proposed):
   the core cannot represent T-cell-directed LN standard of care (voclosporin/tacrolimus, abatacept), so the `intervention` slot
   covers only B-lineage and antibody classes. First step must be a cheap pre-check (rule 9 (iv)): does a lumped T-help term change
   any controllability statement R1-R4 on the 64 G5 sets? If not, park it. Needs a rule-7 decision line before any build.
5. **H-04 replication: kidney-local myeloid / TGF-beta programme in non-responders (registry rank 1, Status 3).** New value: the
   r91 signal is one cohort, exploratory and not multiplicity-controlled; it is the only lead the project has for refractoriness
   that is not B-lineage, and it is the Part 0.13 s8 priority. Next step is a counting pre-check: does any open kidney-tissue LN
   dataset with treatment response exist besides GSE200306 (the AMP LN set is blocked by the network policy)? If none, park with
   the count; do not re-analyse GSE200306 for the same claim.
6. **W1 weekly (due 2026-12-14):** score frozen trials if results posted (via the ClinicalTrials connector).

Discovery registry: docs/DISCOVERY-REGISTRY.md (Part 0.13 s10/s11). Items 4 and 5 above are registry H-07 and H-04.

Blocked (not ranked): W2 single-cell scans, W3 batch-K, G1 batches - need fetch.sh hosts allowed by the network policy.
Skipped as no new value (s0.3 / rule 9c): further gating variants (damage form, class, strength, lag, power, CLI are all done).
