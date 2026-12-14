# UPDATE 2026-12-10: live site read (ct-open.net, cloud browser)
- The live schedule differs from the paper. Rounds so far: Winter 2025, Summer 2025, Summer 2026 (answers released),
  Fall 2026 (closed 31 Aug 2026), **Winter 2027 (closed 1 Dec 2026, leaderboard 7 Mar 2027)**. No later round is listed yet.
  The next round's question set and deadline will appear on the Benchmarks page; expect the next deadline around late Feb 2027.
- **Live submission format:** UTF-8 JSON dict `{question_id: ["a"]}` (letters a/b/c, one per prediction run, all lists equal
  length), file <= 5 MB, uploaded while the round is open, by a logged-in account with a verified email. Latest upload counts.
- **You must answer EVERY question in the set**, not only ours. `to_ctopen.py` now also writes `<prefix>_ctopen_submission.json`:
  LUMEN argmax letters for our trials, and a labelled base-rate filler ("no significant win / not met / no difference") for
  all other questions. That filler is not a LUMEN forecast and our scored claim is only about our 38 trials.
- Leaderboard: per category (Endpoint, Superiority, Comparative Effect) Macro-F1 and balanced accuracy, on argmax letters only,
  so our probabilities are not scored there; the frozen probabilities stay our own record.
- Question files for closed rounds stay downloadable (Winter 2027: ct-open.net/api/benchmarks/5/download). Not downloaded here.

# CT Open: rules, format, and what our frozen forecasts can enter (checked 2026-12-08)

Sources: paper arXiv 2604.16742 (COLM 2026); official repo github.com/ClinicalTrial-OpenChallenge/CT_Open (README and
`evaluations/evaluation.py`, last commit 2026-09-05); released Winter 2025 question set (`datasets/Winter_2025.pickle`,
read with a data-only unpickler). The live site ct-open.net is a JavaScript app that this cloud shell cannot open (proxy 403),
so the **submission page itself has not been seen**: T must check it in a browser.

## How the challenge works
- **You do not pick trials.** Each round CT Open releases a downloadable *question set* for randomised, drug-intervention,
  ClinicalTrials.gov-registered trials it expects to report in that window. You answer those questions. Trials with any public
  result before the cutoff are removed by their decontamination pipeline.
- **Rounds** (paper Table 2): Winter Open (window Dec-Mar, entries due **30 Nov**), Spring Open (Mar-Jun, due **last day of Feb**),
  Summer Open (Jun-Sep, due 31 May), Fall Open (Sep-Dec, due 31 Aug). Question sets are released about 2-3 months before the
  deadline. Leaderboards come out in the first week of Mar / Jun / Sep / Dec.
- **Winter Open 2026 closed on 30 Nov 2026.** The next round we can enter is **Spring Open 2027, entries due 28 Feb 2027**
  (question set expected around Dec 2026 to Jan 2027).
- **Question types** (one question per trial x outcome measure x arm pair, primary AND secondary outcomes):
  - Superiority (2-way): "Study arm X has achieved / has not achieved statistically significant improvements over study arm Y".
  - Comparative effect (3-way): "X significantly worse than Y" / "Y significantly worse than X" / "no statistically significant difference".
  - Endpoint (2-way, no distinguishable arm): "This endpoint is met / not met", "At least one arm / no arm met this endpoint".
- **Answer format** (README "Prediction Format"): a dict keyed `(nctid, outcome_measure_string, question_index)` whose value is
  a string `DECISION: (s1, s2[, s3])` (one score per option, in the option order; normalised by the scorer) followed by an optional
  `REASON:`. A significant result means p < 0.05 (95% confidence).
- **Scoring** (`evaluation.py`): per question type, macro-F1 and balanced accuracy on argmax, plus cross-entropy of the probability
  given to the true option. The paper does not say which metric ranks the leaderboard. Partial answer sets are accepted by the
  scorer code (it scores only the keys you give); whether the leaderboard requires answering every question is **not stated**.
- **Methods**: "All methods are permitted." Licence of their data: CC BY 4.0.

## How our frozen numbers map (no new forecasting)
- Our frozen **assurance** = P(statistically significant win of the active arm over control on the registered primary endpoint at
  the registered visit) = exactly CT Open's Superiority event for the primary outcome. It is frozen for all 38 trials
  (`frozen_W3_batch1_2026-11-28.json`: 17 trials in the body, 21 in `_meta.assurance_W1_21`). The build script re-derives every
  value from the frozen M1/sd/se_ant and asserts it matches.
- For 3-way questions we also need P(significant loss); that is **derived on 2026-12-08** from the same frozen parameters
  (mirror formula) and labelled so.
- "Endpoint met" questions on a placebo-controlled primary are mapped to P(significant win).
- Secondary outcomes, active-comparator or dose-vs-dose questions, and any option we cannot parse are **skipped, never guessed**.
- G1 reasoning-model `p_positive` is P(observed log OR > 0), a different event; it is listed in the table for reference only and
  is **not** used for the entry.

## Eligibility of our 38 trials
All 38 are randomised and test a drug or biologic (registry snapshots at freeze time), and none appears in any released CT Open
set (Train, Winter 2025, Summer 2025: byte search of the released files). So all 38 are *type-eligible*. Whether a trial actually
enters a round is CT Open's choice and depends on when its results become public.
Most likely early candidates (primary completion already past or before Mar 2027; heuristic, see `lumen_ctopen_forecasts.csv`):
zanubrutinib ph2 (NCT04643470), MIL62 ph1/2 (NCT07044115), efgartigimod ph2 (NCT05810948), iptacopan ph2 terminated
(NCT05268289), frexalimab APATURA (NCT05039840), obexelimab SunStone (NCT06559163), cenerimod OPUS-1 (NCT05672576),
IRIS anifrolumab LN ph3 (NCT05138133). Before entering, check whether any of these has already posted results or a topline
press release: CT Open will drop those, and our own W1 weekly check should score them anyway.

## Honest expectation
All 38 frozen assurances are below 0.5 (median about 0.15, max 0.48 nipocalimab), so argmax predicts "no significant win" for every
trial. Our entry will look like a calibrated base-rate forecaster: good cross-entropy if lupus trials mostly fail, poor macro-F1 on
any trial that wins. That is the honest frozen record; do not adjust it for the leaderboard.

## Files
- `lumen_ctopen_forecasts.csv` - one row per trial: registry status at freeze, primary completion, eligibility, earliest plausible
  window (heuristic), frozen P(win), derived P(loss)/P(no difference), ready `DECISION` string for the Superiority question.
- `build_ctopen_table.py` - regenerates the CSV from the frozen files (asserts every assurance reproduces).
- `to_ctopen.py QUESTION_SET OUT_PREFIX` - when CT Open releases the Spring 2027 set, turns it into a ready answer file
  (`.pickle` in their dict format, `.json`, and a report of answered and skipped questions). Tested on the released Winter 2025
  set: option wording is recognised for all 2-way win/not-win, endpoint met/not met, and placebo-controlled 3-way questions;
  active-comparator questions are skipped as intended.
