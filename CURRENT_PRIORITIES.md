# CURRENT_PRIORITIES (Part 0, s0.4) - re-ranked 2026-12-08 08:45 UTC (big questions, docs/BIG-QUESTIONS.md)

**From round 244: BQ4 (S4 vs S2 type marker; PREREG-BQ4, parts from ~12:00 UTC) > BQ3 re-check with W1 (2026-12-14) > round 245 audit.**
BQ7 PREREG pushed r259 (damage vs rescue failure; harvest >= 17:56 UTC). BQ6 UNDERPOWERED r258 (n 36; 64% of non-responders active, descriptive). BQ1 UNDERPOWERED (r243, data listed in TODO), BQ2 'stratify first' (r242; conditional on S4 share, audit r255), BQ3 0/38 posted (r240).
(Earlier: From round 240: BQ1 (refractoriness) > BQ3 (prospective scoring) > BQ2 (regimen + trial design).) Each is one umbrella PREREG
with parts across slots. G13 is BQ1 part A. The list below is the earlier ranking, kept for history.


Ranked by s0.4 criteria (RLN relevance, expected model improvement, testability on open data). Each needs a rule-9c "New value:" line.

1. ~~G11~~ done round 233: UNINFORMATIVE (2 sources).
2. **Open-model tests (VC-R, VC-RES, RV-T6, RV-T3, RV-T4, RV-T5; T approved 2026-12-08):** all need the PC/Colab or Thomas
   (downloads refused in the cloud; RV-T5 is an outside submission). The VC-1 half of VC-R was already answered in r142 (fails on
   direction and VCC-style recovery too). Listed in AUTONOMOUS-QUEUE.md and TODO-for-Thomas.
3. **Audit round 235 (rule 10).**
4. ~~G12~~ done r236: combinations additive, never synergistic in the core. Then:
   **T-cell help (lumped pre-check SKIPPED r234: same as activation_block) / calcineurin-inhibitor axis in the core (Status 4; ledger C, gap flagged since round 50).** New value (proposed):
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

Flagship (Thomas, 2026-12-08; not a loop item): preprint v0.4.0 is ready for outside reading. Time-critical Thomas steps: Zenodo/OSF DOI for the frozen files, CT Open entry, send REVIEWER-PACK-LUMEN.md. The next audit should check v0.4.0 numbers against the committed files.

Blocked (not ranked): W2 single-cell scans, W3 batch-K, G1 batches - need fetch.sh hosts allowed by the network policy.
Skipped as no new value (s0.3 / rule 9c): further gating variants (damage form, class, strength, lag, power, CLI are all done).
