# PROJECT_STATE (Part 0, s0.8) - as of round 231, 2026-12-08

Short view. The status of every objective is in docs/RESEARCH-LEDGER.md (single ledger; do not fork it). Slot truth is `lumen status`.

**What LUMEN is now.** An open, self-auditing trial forecaster for lupus nephritis (relative effects only) plus an atlas of what
open data can and cannot answer, plus a structural six-state RLN core used for identifiability and controllability questions only.
It is not a validated simulator of patient biology (slot `mechanistic` FAILED).

**Slots (`lumen status`):** 1 shipped (drug_effect), 3 gated (simulate, reset_therapy, intervention), 5 failed (control_rate,
patient_state, cell_state, flare, mechanistic).

**Branch / review point:** all work on `rounds-70-72`; main is Thomas's review point (never pushed). Last audit: round 230 PASS.
Next audit: round 235. Tests: 200 pass (round 229).

**Live constraints:** open data only; pre-registration before analysis (rule 12b); new-value check before every major task (rule 9c);
this Part 0 directive (docs/OPERATING-PART0.md). Shell downloads from CT.gov / NCBI / CELLxGENE / HF are refused by the network
proxy, so fetch.sh-based items (W2, W3, G1 batches) are blocked; PubMed / ClinicalTrials connectors work.

**In flight:** G11 (literature: is long-term kidney risk graded or flat at low proteinuria?) - PREREG b798c76, analysis >= 05:28 UTC.

Startup (s0.9): read this file, CURRENT_PRIORITIES.md, docs/RESEARCH-LEDGER.md, `git log --oneline -15`, then AUTONOMOUS-QUEUE.md.
