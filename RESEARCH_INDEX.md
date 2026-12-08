# RESEARCH_INDEX (Part 0, s0.8) - where things are

| What | Where |
|---|---|
| Status of every objective (the ledger) | docs/RESEARCH-LEDGER.md |
| Slot map, evidence labels, re-open conditions | `lumen status`; lumen/registry.py |
| Rules + queue | AUTONOMOUS-QUEUE.md (rules 1-14, 9b capability, 9c new value, 12b prereg timing) |
| Operating directive (audit, skip, no duplicates) | docs/OPERATING-PART0.md |
| Discovery directive (frontier research, challenge assumptions) | docs/OPERATING-PART0-13.md |
| Hypotheses and potential discoveries (classes A-E) | docs/DISCOVERY-REGISTRY.md |
| One doc per round | docs/rounds/round-NN-*.md (mirrored in the project's knowledge/claude/) |
| Narrative overview | project file knowledge/claude/where-this-stands.md |
| Trial forecaster | lumen/layers/drug_effect.py; `lumen score`, `lumen extract`, `lumen gates`, `lumen repro` |
| Six-state RLN core | lumen/layers/core_rln.py (damage-form switch, v4.17); experiments/rln-identifiability/ |
| Controllability / gating | lumen/layers/intervention.py, harm.py; `lumen control [--harm] [--gate-check]`; experiments/control, g5-g11, c11 |
| Trial assurance simulator | lumen/layers/simulate.py; `lumen simulate` |
| Cure / immune reset | lumen/layers/reset_therapy.py; experiments/cure |
| Frozen prospective forecasts (write-once) | FROZEN-MD5.tsv; experiments/g1-reasoning, W1 files |
| Provenance / code freezes | lumen/provenance.py; docs/V4-CODE-MD5.tsv; scripts/provenance/ |
| Audits (every round ending 0/5) | experiments/audit-rNNN/ |
| Datasets | experiments/*/ (committed open data with manifests); no separate database or knowledge graph exists |
