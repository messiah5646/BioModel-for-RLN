# Round 397 — a per-record model id for the G1 frozen forecasts (reviewer item R-20261219-1)

**Date:** 2026-12-19 UTC · **Branch:** rounds-70-72 · **Commits:** eca8c1d (claim), 1e12568 (failing test),
ca936f6 (code + addendum) · **Evidence label:** not a finding — a provenance/bookkeeping fix.

**New value:** the G1 frozen set already mixes two model versions (120 records from 2026-12-04, 4 from batch K) and
no record said which. This makes the mixture visible per record, so the eventual Brier result can be split by model
instead of pooling two versions under one unstated label. No new data, no new claim.

## What the reviewer flagged

Round 396 disclosed that `_meta.model_configured` in the batch-K freeze reads `claude-opus-5-5` — a string hard-coded
at the 2026-12-04 run — while the batch-K forecasts ran on `claude-opus-5`. The reviewer checked the record fields
(arm_index, comparison, default, forecaster, knows_result_yes, logOR_*, n_valid_replicates, nct, p_positive,
replicates_p_positive, sd_from_95) and found no model field at all, so 120 records from one version and 4 from
another are pooled with nothing to separate them.

## What was done

1. **Test first (rule 9b, commit 1e12568).** `experiments/g1-reasoning/test_model_field.py` runs the real
   `freeze_g1.py` over a throw-away fixture tree — no repo file touched, no write-once freeze read. Branch A: every
   record carries its trial's model and `_meta` carries the map and its md5. Branches B and C: the freeze refuses,
   writing nothing, when a trial is absent from the map or a row is malformed. Run before the code change: **FAIL**
   on all three (model `None`; B and C both succeeded and wrote output).
2. **Sidecar (commit ca936f6).** `experiments/g1-reasoning/MODEL-MAP.tsv` (columns `nct`, `model`, `freeze`),
   md5 `7e98193e2240c4d3110351e4ae404f53`: the 36 trials of the 2026-12-04 freeze = `claude-opus-5-5`; NCT07968116
   (batch K, round 396) = `claude-opus-5`.
3. **Code.** `freeze_g1.py` reads the map, writes `model` on every forecast record and `model_map` /
   `model_map_md5` into `_meta`, and exits nonzero without writing if a trial is missing or a row malformed. The
   test now **PASSES** on all three branches.
4. **Addendum.** `ADDENDUM-G1-model-field.md`, with a pointer appended to PREREG-G1 and to
   RESULT-batchK-2026-12-18.md. `lumen/score.py` IMPL_NOTES now says a G1 look reports per-model Brier scores
   beside the pooled ones, labelled "reasoning model of the Claude 5 family as configured at each freeze".

## Check that the change is inert on the existing records

Re-running the patched script over the batch-K inputs (to a scratch path, not a freeze) produced 37 trials /
124 records with **all 124 forecast bodies byte-identical** to `frozen_G1_batchK_2026-12-18.json` apart from the
added `model` field; the 4 NCT07968116 records read `claude-opus-5`.

## Decision this changes

G1's eventual verdict changes **scope**, not thresholds: from "a reasoning model" to "the configured reasoning
models across freezes". If the per-model Brier scores disagree at a look with ≥ 20 scored trials, the split is
reported beside the pooled number and the ADD/FAIL label must name the models it rests on. PREREG-G1 s8 thresholds
are unchanged. No gate moved: G1 still needs 20 scored trials and its newest trial cannot report before 2028.

## Limitations, stated plainly

- The two existing freezes are write-once and were **not** edited. `frozen_G1_batchK_2026-12-18.json` still reads
  `claude-opus-5-5` in `_meta.model_configured`, which is wrong for its 4 new records; the map carries the
  correction, and anyone scoring must read the map, not that field.
- `model` is the **configured** id, as PREREG-G1 s6 says. The serving model behind a configured id can differ and
  is not observable from here, so two records sharing a string are not guaranteed to share weights.
- The batch-K attribution rests on this session's own record of which model ran round 396, not on a field returned
  by the Agent tool.
- Rule 12b: this addendum changes code an analysis uses, so the clock restarted at commit ca936f6
  (2026-12-19 12:28 UTC). The next G1 batch runs no earlier than 13:28 UTC.

**Next:** reviewer route RT-20261219-1 — a counts-only, connector-only check that dates the first G1/W3 scoring
event (how many frozen trials complete before mid-2027, and how many results-due lupus trials are screenable),
which decides whether batches should target finishing trials rather than new ones.
