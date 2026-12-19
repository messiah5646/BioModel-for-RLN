# ADDENDUM to PREREG-G1: per-record model id in the G1 freezes

**Item.** Reviewer item R-20261219-1 (claude/REVIEW-2026-12-19.md), round 397, 2026-12-19 UTC, branch rounds-70-72.

**New value:** the G1 frozen set already spans two model versions (120 records from the 2026-12-04 freeze, 4 from
batch K), and until now no record said which. This makes the mixture visible per record, so a per-model split of the
eventual Brier result is possible instead of a single pooled number whose model is unstated. It adds no new data and
no new claim; it only makes an existing limitation checkable.

**What was wrong.** PREREG-G1 s6 asks the run to "record the configured model id". `freeze_g1.py` carried it as one
hard-coded string in `_meta.model_configured` (`claude-opus-5-5`), set at the 2026-12-04 run. The batch-K forecasts
(round 396) ran on `claude-opus-5`, so that string is wrong for the 4 records added then, and the forecast records
themselves carried no model field at all. Disclosed in RESULT-batchK-2026-12-18.md; the reviewer asked for a fix.

**Change (pre-registered here, before any further G1 batch).**
1. `experiments/g1-reasoning/MODEL-MAP.tsv` (committed sidecar, columns `nct`, `model`, `freeze`) records the model
   that produced each trial's replies: the 36 trials of the 2026-12-04 freeze = `claude-opus-5-5`; NCT07968116
   (batch K, round 396) = `claude-opus-5`. The map is the authority; no write-once freeze is edited.
2. `freeze_g1.py` reads the map and writes `model` on every forecast record, plus `model_map` and `model_map_md5`
   in `_meta`. It REFUSES (nonzero exit, nothing written) if a trial is absent from the map or a row is malformed,
   so a batch cannot be frozen without declaring its model. `_meta.model_configured` now points at those fields.
3. Nothing else changes: the median-over-replicates rule, the validity rule, the s6 failure default and the raw-md5
   block are untouched. Verified in this round: re-running the patched script over the batch-K inputs reproduces all
   124 forecast records byte-identically apart from the added `model` field.
4. `lumen/score.py` records in IMPL_NOTES that a G1 look reports per-model Brier scores beside the pooled one, and
   that the pooled result is labelled "reasoning model of the Claude 5 family as configured at each freeze".

**Scope change this forces (rule 7).** G1's eventual verdict is no longer about "a reasoning model" but about "the
configured reasoning models across freezes". If the per-model Brier scores disagree at a look with >= 20 scored
trials, the split must be reported beside the pooled number and the ADD/FAIL label must name the models it rests on.
The ADD and FAIL thresholds of PREREG-G1 s8 are NOT changed.

**Limitations, stated plainly.**
- The two existing freezes are write-once and still read `claude-opus-5-5` in `_meta.model_configured`
  (`frozen_G1_2026-12-04.json` correctly, `frozen_G1_batchK_2026-12-18.json` wrongly). They are not edited; the map
  and this addendum carry the correction.
- `model` is the CONFIGURED model id, as PREREG-G1 s6 says. The serving model behind a configured id can differ and
  is not observable from here, so two records with the same string are not guaranteed to be the same weights.
- The batch-K attribution rests on this session's own record of which model ran round 396, not on a field returned
  by the Agent tool.

**Rule 12b.** This addendum changes code used by an analysis, so it restarts the clock: the next G1 batch runs no
earlier than one hour after the commit of this file. No forecast or outcome data was read in writing it.
