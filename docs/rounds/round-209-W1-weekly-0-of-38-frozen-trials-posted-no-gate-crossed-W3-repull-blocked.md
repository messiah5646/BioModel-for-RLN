# Round 209: W1 weekly check - 0 of 38 frozen trials have posted results, no gate crossed, W3 re-pull blocked by network

Scheduled run 2026-12-07 05:23 UTC. Item: W1 weekly (last done 2026-11-28, round 162; 9 days, due). Not an audit round.

**Decision this can change:** the pooled-prior CLI headline (PREREG-W1-SLE decision look, >= 5 scored), the REC1
recalibration decision look (>= 5), the W1-LN prior-only freeze (>= 1 anchored trial) and the G1 reasoning-model
decision look (>= 20). If any gate is crossed -> extract counts and run the pre-committed scorer (`lumen extract`,
`lumen score`); if none -> interim count only, no decision.

## What was done
- `lumen gates --save` failed: this session's shell could not reach clinicaltrials.gov (agent proxy 403; NCBI,
  CELLxGENE and Hugging Face also refused). `fetch.sh` could not run either. No result JSON or raw file was written.
- Status check instead through the ClinicalTrials.gov connector (same CT.gov API v2): all 38 frozen NCTs returned;
  the same query with `AREA[HasResults]true` returned 0 (positive control: lupus nephritis + HasResults = 45, so the
  filter works).
- Frozen files: 9/9 match FROZEN-MD5.tsv; `lumen verify` 5/5 true.
- Topline web search: obexelimab SunStone (NCT06559163) press release ~2026-11-30, BICLA missed - already known (r193)
  and the only frozen trial with a public topline. Litifilimab TOPAZ SLE (2026-12-03) is not in any frozen set.

## Result
- Count: 0 of 38 frozen trials results-posted (W1-LN 0/13, W1-SLE 0/8, REC1 0/21, G1 0/36, pooled P 0/38).
  Count: 1 of 38 has a public press-release topline (SunStone), below every decision look.
- Verdict: UNDERPOWERED / interim for every frozen gate. **Decision changed: none.**
- Procedural: the design gates (G2b IgAN, G4 DKD) were not re-counted, because their mechanical rule compares a
  fetch.sh raw file with the committed baseline and the shell could not fetch.

## Blocked
- W3 re-pull of the two CT.gov queries, `catalogue_w3.py` re-run, any batch-K freeze and the matching G1 batch need
  `fetch.sh` provenance (PREREG-W3, AMENDMENT-W3-batchK, rule 12b). Not replaceable by the connector. Added to
  TODO-for-Thomas; next W1 or W2 run retries.

## Sources
- ClinicalTrials.gov API v2 via connector, queried 2026-12-07 ~05:40 UTC.
- Zenas SunStone topline coverage: https://www.fiercebiotech.com/biotech/zenas-bms-partnered-autoimmune-antibody-fails-phase-2-lupus-trial
- Litifilimab TOPAZ: https://www.hcplive.com/view/litifilimab-meets-primary-end-point-in-cle-misses-in-sle-phase-3-trials
- Check file: experiments/lumen-bench/prospective/w1/check_2026-12-07.md

Next queue item: W2 weekly (last done 2026-11-29, due; needs GEO/CELLxGENE access), then C9 refractoriness state.
