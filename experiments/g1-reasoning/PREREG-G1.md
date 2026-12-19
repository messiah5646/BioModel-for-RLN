# PREREG-G1: prospective freeze of a reasoning-model trial forecaster (L, LP) on the 38 unreported trials

1. **Item / round / date.** G1 (Generated item, rule 9 as amended by Thomas live 2026-12-03), round 191,
   2026-12-03 UTC. This run commits and pushes this file and ENDS (rule 12b). The card builder
   (`experiments/g1-reasoning/build_cards.py`), the topline screen, the CT.gov re-fetch and the write-once freeze
   happen in a LATER run, >= 1 h after this push, and BEFORE any of the 38 trials posts results or a topline.
   Scoring happens only in W1 weekly runs.

2. **Why.** The project's founding premise is that a strong reasoning model can "fast-forward" trials. LUMEN has
   never tested it. A retrospective test is not possible: the model has read published results of the historical
   trials (training cutoff June 2026). The only clean test is prospective: forecasts frozen now for trials whose
   results do not yet exist anywhere.

3. **Decision this can change (rule 7).** What `lumen/layers/drug_effect.py` prints beside `base_rate_positive` (B).
   - **ADD:** L or LP meets the ADD rule (s8) at a look with >= 20 scored trials -> the layer prints
     `P_positive_reasoning` from that forecaster (Emerging, n trials, "prospective, G1"); B stays printed beside it.
     If only LP passes, the label says "reasoning on top of LUMEN's prior"; if L passes, "reasoning alone".
   - **FAIL:** both L and LP meet the FAIL rule (s8) at any look with >= 20 scored trials, or neither meets ADD at
     the final look (>= 50 scored trials, W1 + any later G1 batches) -> rule 8 gains "reasoning-model trial
     forecaster (G1): settled FAIL (n)"; nothing printed.
   - **KEEP-OPEN:** otherwise. Nothing printed; B stays.
   Rule 8: not a re-test of CAL1/REC1/O1-O3. No forecaster here is scored on any historical trial.

4. **Trials.** The 38 trials of the existing freezes, keyed by NCT id: 21 in
   `experiments/lumen-bench/prospective/rec1/frozen_REC1_2026-11-28.json` (13 LN CRR + 8 SLE SRI-4/BICLA) and 17 in
   `experiments/lumen-bench/prospective/w3/frozen_W3_batch1_2026-11-28.json`. Events, endpoints, visits, control and
   active arms are exactly those of the source freeze (PREREG-W1-2026-11-21, PREREG-W1-SLE, PREREG-W3). Freeze run:
   re-fetch each CT.gov v2 record with `scripts/provenance/fetch.sh` into `experiments/g1-reasoning/sources/`
   (+ MANIFEST.tsv); run the W3 topline screen procedure (CT.gov hasResults + PubMed NCT search + sponsor
   press-release web search); any trial with results or a topline is EXCLUDED (listed, not frozen).

5. **Trial card (the only input).** `build_cards.py` writes one plain-text card per trial from the re-fetched JSON:
   brief + official title, sponsor, conditions, phase, allocation/masking, start date, enrollment (count + type),
   arms (label, type, description, interventions with descriptions), primary outcomes (measure, time frame), first
   1500 characters of eligibility. Nothing else: no results section, no LUMEN number, no other trial. Cards are
   committed (and md5-listed) BEFORE any forecast is requested. Then the target question for each active arm is
   appended verbatim from the source freeze ("arm X vs control arm Y, endpoint E at week W").

6. **Forecasters.**
   - **L (reasoning alone):** card + question.
   - **LP (reasoning + LUMEN):** card + question + this block: "LUMEN's pooled prior for this endpoint's table:
     log OR mean M1, sd sqrt(v) (95% interval ...); share of past active arms with observed log OR > 0 in this
     table: B; nominal control-arm rate p0; anticipated per-arm n." Values copied from the source freeze.
   - **Mechanics:** each forecast is one fresh subagent call (Agent tool, general-purpose, no model override; the run
     records the configured model id). The subagent has no project context. Prompt (fixed text, committed as
     `experiments/g1-reasoning/PROMPT-L.txt` / `PROMPT-LP.txt` before any call) tells it: do not use any tool or the
     web; forecast only from the card and your own knowledge; answer in one JSON object. Output per active arm:
     `p_positive` = P(observed log OR of arm vs control > 0 at the registered endpoint and visit), `logOR_point`,
     `logOR_50` and `logOR_95` central intervals, `knows_result` (yes/no: "do you know this trial's result?"),
     a <= 80-word rationale.
   - **Replicates:** 3 independent calls per trial per forecaster (38 x 2 x 3 = 228 calls). Frozen forecast = median
     across the 3 of each number; all raw replies stored. Order: trials sorted by NCT id, L then LP.
   - **Failures:** a reply that does not parse gets one retry with the same prompt. A trial still missing for a
     forecaster is frozen as p_positive 0.5 / logOR_point 0 / sd 1 for that forecaster (counts against it).
   - **Write-once:** `experiments/g1-reasoning/frozen_G1_<date>.json` written through `scripts/provenance/stamp.py`,
     refusing to overwrite; md5 appended to `experiments/lumen-bench/prospective/FROZEN-MD5.tsv` in the freeze commit.

7. **Outcome and scoring (W1 runs only).** Outcome extraction exactly as the source freeze's PREREG (counts by arm,
   fetch.sh, extraction CSV committed before scoring). Per active arm, e = 1[observed log OR (0.5 cc) > 0].
   Unit = trial. **Primary: Brier** = mean over trials of within-trial mean (p - e)^2 for L, LP, P1 (shipped pooled
   predictive incl. anticipated se, from the source freeze), B (printed base rate), C05 = 0.5.
   Secondary (cannot change the decision): IV-MSE of `logOR_point` vs observed log OR with weights 1/se_obs^2,
   against M1 and 0 (null); 50%/95% interval coverage; Brier excluding trials any replicate flagged `knows_result`
   = yes; L-vs-LP difference.

8. **Rules.** best = the lower Brier of P1 and B at that look.
   - **ADD (per forecaster X in {L, LP}):** Brier_X <= 0.90 x Brier_best AND the paired trial-level bootstrap 95% CI
     of (Brier_X - Brier_best) has upper bound < 0 (10 000 resamples of trials, seed 20261203). (POW1: a point-estimate
     10% margin alone crosses by chance up to ~45% of the time at n 5-21.)
   - **FAIL (per X):** Brier_X >= 1.10 x min(Brier_B, Brier_C05) (rule 2b: loses to a trivial baseline by >= 10%),
     at a look with >= 20 scored trials.
   - Looks: every W1 run reports interim numbers; the first decision look is at >= 20 scored trials; final look at
     >= 50 (needs later G1 batches frozen for new W3 trials under this same PREREG, freeze-time topline screen each
     time). < 20 scored = UNDERPOWERED, no decision.

9. **Expected outcome stated in advance.** At 20-38 scored trials only large Brier differences are detectable
   (POW1: n 21 detects gaps >= 0.30). Most likely result at the first look: KEEP-OPEN. FAIL is reachable if the
   reasoning model is strongly over-confident; ADD only if it is much better than the base rate. Both branches are
   reachable, so the decision line holds.

10. **Known limits.** (a) Tool-less behaviour of subagents cannot be fully verified from the transcript returned;
    any reply that cites a URL or a post-June-2026 result is flagged and kept (primary) and excluded (secondary).
    (b) Model identity can change between calls; the configured id is recorded per call. (c) The analyst (this loop)
    knows LUMEN's numbers; that is why forecasts come from fresh subagents and LP gets LUMEN's numbers only through
    the fixed block.

---

**ADDENDUM 2026-12-19 (round 397, reviewer item R-20261219-1): per-record model id.** s6's "the run records the
configured model id" is implemented from this round as a `model` field on every forecast record, read from the
committed sidecar `experiments/g1-reasoning/MODEL-MAP.tsv` (2026-12-04 freeze = `claude-opus-5-5`; batch K,
round 396 = `claude-opus-5`); `freeze_g1.py` refuses a batch whose trials are not in the map. The eventual G1
verdict is therefore about "the configured reasoning models across freezes", and a look reports per-model Brier
scores beside the pooled ones. Thresholds in s8 are unchanged. Details and limitations:
`experiments/g1-reasoning/ADDENDUM-G1-model-field.md`.
