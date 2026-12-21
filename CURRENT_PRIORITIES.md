# CURRENT_PRIORITIES (Part 0, s0.4) - re-ranked 2026-12-21 01:30 UTC (round 422, W1 weekly)

**Now (2026-12-20, after round 415 - STRUCTURAL):** only **17 of the 39 frozen trials have a US site** (0.436, Wilson 0.293-0.590), so batches 1-2 are structurally unlikely to report in full and round 412's 0.861 posting rate does not apply to the record as it stands. Four of the seven overdue trials have no US site. Post hoc and not pre-registered: older registrations 14/20 have one against 3/19 of the newer ones, so the batch-growth procedure itself may be selecting against scorability. Ranked: (1) R-20261220-7, pre-register a confirmatory test of that time trend, which must use trials outside the frozen 39 or be labelled a re-description; (2) R-20261220-8, put 'structurally' and '17 of 39' into the preprint and reframe the round-414 screen amendment as a change of population; (3) write test_rule8.py and patch catalogue_w3.py under round 414's amendment (clock cleared 22:24 UTC); (4) W1 weekly 2026-12-21 with the BQ18 efgartigimod harvest; (5) W-H04 re-check 2026-12-22; (6) audit of 411-415, moved to round 416.

**Previously (2026-12-20, after round 412 - SCREENABLE):** the prospective design is repairable by selection, and the lever is a legal obligation rather than trial size: an industry lead sponsor plus at least one US trial site gives **93/108 = 0.861** posted (Wilson 0.783-0.914), against 0.712 industry-only and 0.545 unscreened; phase 3 adds +0.013 and the US+enrollment pair adds 0.001 over the US filter alone, so the simplest rule is the strongest. Ranked: (1) R-20261220-5, count the US-site share of the 39 frozen trials and of the 7 overdue - it decides whether batches 1-2 are merely slow or STRUCTURALLY unlikely to report, which are different claims for the preprint; (2) R-20261220-6, amend the W3 screen for new batches with the representativeness cost written in; (3) W1 weekly 2026-12-21 with the BQ18 efgartigimod harvest; (4) W-H04 re-check 2026-12-22; (5) next audit round 415. Standing: never report 0.861 as 'at least 85% will post' - the interval does not stay above the cut.

**Previously (2026-12-20, after round 408 - MATERIAL-RISK):** the number for the frozen set is **0.288** - among lupus ph2/3 randomised trials with an industry lead sponsor and primary completion >= 24 months ago, 42 of 146 have never posted results (0.237 at enrollment >= 50), against round 405's all-sponsor 0.455; the 85 non-industry trials carry 63 of the 105 non-postings. Ranked: (1) R-20261220-4, rewrite the preprint's prospective section with 0.288 beside any first-look date and drop the bare 'first look 2028' line - it now has its number; (2) W1 weekly 2026-12-21 with the BQ18 efgartigimod harvest; (3) W-H04 re-check 2026-12-22; (4) next audit round 410. Two standing connector constraints: no preprint keyword search through bioRxiv (r404), and no measurement needing the registry's results-first-posted date (r405).

**Previously (2026-12-20, after round 405 - DESIGN-UNSOUND):** 105 of 231 comparable lupus trials that finished at least 24 months ago have never posted results (0.455, threshold 0.33), and round 404 found the publication path empty for the frozen set, so a material share of the 39 frozen forecasts may never be scorable from either source. Ranked: (1) re-run the unposted fraction restricted to sponsor-run phase-2 trials of the kind the W3 screen admits - two count_total calls, and that number, not 0.455, is what the preprint should carry; (2) rewrite the preprint's prospective section to state the unposted fraction beside any first-look date; (3) audit of 401-405, moved to round 406; (4) W1 weekly 2026-12-21 with the BQ18 efgartigimod harvest; (5) W-H04 re-check 2026-12-22. Two standing connector constraints: no preprint keyword search through bioRxiv (r404), and no measurement needing the registry's results-first-posted date (r405).

**Previously (2026-12-20, after round 404 - CONFIRMED-NO-LOOK):** round 404 checked the literature for the 7 overdue frozen trials and found 0 published arm-level primary-endpoint reports, so the registry remains the only scoring channel and no look is possible before 2028 on either source. Next: run PREREG-LAG (round 403; clock cleared 13:56:31 UTC 2026-12-20), which can move publication-sourced scoring from secondary to primary, then audit r405 with the Notion sync. Standing constraint from round 404: the bioRxiv/medRxiv connector has no keyword search, so no PREREG may pre-register a preprint text search through it.

**Previously (2026-12-19, after round 399 - TARGET-FINISHING):** the prospective slot moves from NEW trials to FINISHING ones. Ranked: (1) the W1 weekly hasResults check on the 39 frozen trials, kept WEEKLY, because it is what dates the first scoring look - 7 of them are already past primary completion with 0 results posted (NCT04643470 22 months, NCT07044115 23, NCT05810948 17, NCT05268289, NCT05039840, NCT06559163, NCT06791772) - and NCT06859931 joins them at the first weekly on or after 2027-01-01, making 8, because a month-only completion date counts as past only after that month ends (r401); (2) the BQ18 efgartigimod NCT05810948 fixed harvest at each weekly; (3) W-H04 re-check 2026-12-22 (NCT07760480); (4) audit r400 with the Notion sync. NOT a priority any more: diffing the registry for newly posted trials - a trial found that way started in 2026 and cannot report before 2028, so it cannot move any gate. Honest status of the gates: a first scorable handful is late 2027 at best and 2028 on this set's observed reporting lag; G1 (20 scored trials) and the 50-trial gates (CAL1, O1/O3) cannot cross before 2029. G1 freezes now carry a per-record model id (MODEL-MAP.tsv, round 397), so its verdict is scoped to "the configured reasoning models across freezes".

**Now (2026-12-18, after round 396):** nothing is [todo]. Next scheduled: W1 weekly on 2026-12-21 (results check through the connector, plus the BQ18 efgartigimod NCT05810948 fixed harvest, plus a connector-path batch-K/G1 cycle if any new trial appears) > W-H04 re-check 2026-12-22 (NCT07760480) > next audit r400. The re-open gates (CAL1 50, O1/O3 50, W1-SLE and REC1 5, G1 20, RT-SITE 10) all need trials with POSTED results; W3 now holds 39 frozen trials, none of which can report before 2027-06 at the earliest.

**Now (2026-12-10, rule 9g, Thomas):** real-data questions first: BQ22 (does antibody lowering predict benefit across real trials) > BQ23 (LUMEN class ranking vs LN RCT effects) > BQ24 (serious-infection cost by class) > BQ25 (genetic support vs trial effect) > W1 weekly 2026-12-14 (incl. BQ18 re-harvest). Simulation-only work only as a follow-up of a real-data result, at most one round per 6 h. Idle slots are silent.

**Now (r306):** RT-20261209-1, calibrate s_inf on the CAC arms and validate on the r264 rescue > T's recalibrate-or-wait decision (CAC-2 parked, n 287) > W1 weekly 2026-12-14. Recent: BQ13 UNDERPOWERED (r294); S1W withdrawn (r293); SINF ROBUST (r304). Audit checklist: header dates must fall inside the audit window.

(Previous header, 2026-12-08 08:45:)

**Absolute drug effects and trial sizes are PROVISIONAL:** the control arm over-responds (0.72 vs 0.51, k 3, n 219, r298; 0.47, k 4, n 287, r301) and rescue under-responds (0.43 vs 0.70, n 445, r264). **Update r308: calibrate-then-validate FAILED (RT-1); absolute drug effects and trial sizes are NOT REPORTED. Rankings only** (R-20261209-1; rankings checked robust to SOC strength in r304).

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

Blocked (not ranked): W2 single-cell scans - need NCBI/GEO and CELLxGENE allowed by the network policy.
UNBLOCKED 2026-12-18 (rounds 389-396): W3 batch-K and G1 batches run on the Clinical Trials connector path.
W3 batch 2 (round 393) and G1 batch K (round 396) are frozen; `fetch.sh` is still refused by the proxy, so
everything frozen that way is labelled "12b-timed (connector provenance)", "provenance standard rests on a post
hoc amendment" and "candidate universe is a diff, not a fresh screen". Procedure: experiments/lumen-bench/
prospective/w3/AMENDMENT-W3-connector-3.md and experiments/g1-reasoning/AMENDMENT-G1-batchK.md.
Skipped as no new value (s0.3 / rule 9c): further gating variants (damage form, class, strength, lag, power, CLI are all done).
