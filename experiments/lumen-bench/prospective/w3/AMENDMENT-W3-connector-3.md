# AMENDMENT-W3-connector-3 (round 391, 2026-12-18 UTC) to PREREG-W3 (ec6a487) and AMENDMENT-W3-batchK (round 172)

**Restarts the 1-h clock (rule 12b).** This amendment changes the code path by which batch-K candidates are
identified, so no candidate field is read and no screen is run before 1 h after this push. Models, frozen fields,
metrics, re-open n, pass rules, screening rules 1-7 and every existing freeze are unchanged.

**New value:** round 389 established that per-trial `get_trial_details` can carry the 14 registry fields
`catalogue_w3.py` needs (USABLE, n 17). It did not establish that a whole batch-K screen is affordable on that path.
This amendment settles how a batch is screened when the raw bulk JSON cannot be fetched, and it is the only way the
W3 re-open gate (s8: 20/50/100 scored trials) can grow at all while the proxy blocks `fetch.sh`.

## 0. Status: POST HOC with respect to the connector path, blind with respect to every candidate
Written after round 389's USABLE verdict and after a counting pre-check (section 1), which read only result counts and
the committed 2026-11-28 pull. No registry field of any trial outside the frozen batch-1 set has been read.

## 1. The problem this fixes (counting pre-check, 2026-12-18 ~18:55 UTC)
The two committed queries (MANIFEST.tsv, 2026-11-28) return, through the Clinical Trials connector today:
- open statuses (RECRUITING|NOT_YET_RECRUITING|ENROLLING_BY_INVITATION), phase 2/3, randomised: **total 60**
- closed statuses (ACTIVE_NOT_RECRUITING|COMPLETED), same filters: **total 200**

The committed 2026-11-28 raw pull holds **259** studies (59 open + 200 closed). `catalogue_w3.py` reads every study in
those files, so reproducing it on the connector path would need `get_trial_details` for about 260 trials at roughly 5k
tokens each (~1.3M tokens). That is not affordable in a slot, and most of those trials were already screened in round
169 and failed on stable registry fields.

## 2. Procedure for a connector-path batch K (replaces, for connector-sourced batches only, the
   AMENDMENT-W3-batchK sentence "re-pull the two CT.gov queries via fetch.sh, re-run catalogue_w3.py unchanged")
1. **Enumerate.** Re-issue each committed query through `search_trials` with the same condition, status set and
   `AREA[Phase](PHASE2 OR PHASE3) AND AREA[DesignAllocation]RANDOMIZED`, paging to exhaustion. Record only the NCT ids
   and the per-query totals. Stamp each call with `scripts/provenance/stamp_connector.py` into
   `connector/CONNECTOR-MANIFEST-batchK.tsv`. Write the id list verbatim to
   `connector/enumeration_batchK_<date>.json`.
2. **Diff.** NEW = ids enumerated in step 1 that are absent from the committed 2026-11-28 raw pull
   (`raw/ctgov_lupus_open.json` + `raw/ctgov_lupus_closed.json`, 259 ids, committed before this amendment).
   Trials already in that set are NOT re-screened: their round-169 screen stands.
3. **Fetch.** `get_trial_details` once per NEW id, field-subset payload to
   `connector/payload_details_batchK_<date>.json`, one stamp row per call. If a slot ends mid-list, commit progress and
   continue next slot; the amendment's clock is not restarted by continuing.
4. **Screen.** Build `w3-batchK/raw/ctgov_lupus_open.json` and `..._closed.json` holding ONLY the NEW records in
   CT.gov `{"studies": [...]}` shape, split by their current status group, and run `catalogue_w3.py` there **unchanged**
   (committed md5 `2ad1a322cb8f5b46aa44681300185a99`, verified by md5sum before the run). The run directory sits at
   `experiments/lumen-bench/prospective/w3-batchK/` so that the script's relative inputs (w1, rec1, w1-sle, resp
   tables) resolve exactly as they do for `w3/`. Outputs: `w3-batchK/w3_screen.csv`, `w3-batchK/w3_candidates.csv`.
5. **Manual screen and topline.** Apply the round-169 manual-screen reasons to the new candidates only, into
   `manual_screen_batchK.csv` and `w3_targets_batchK.csv`; write `topline_screen_batchK_<date>.md`. Commit these.
6. **Freeze.** In a later commit, `freeze_w3.py --batch K ...` at md5 `9b015625864f624365e4a4d98047c0a0`, unchanged.
   Freeze only if >= 1 eligible new trial. `first_posted` is written as `NA (connector)` (round 389).

## 3. Guards (any failure stops the batch; nothing is frozen)
- The copied `catalogue_w3.py` md5 must equal the committed md5 above; if it differs, stop.
- The NEW id set must be disjoint from the 259 committed ids, and every NEW id must appear in the enumeration file.
- Every NEW id must have exactly one stamp row naming its own payload; a trial with no value-level payload is dropped
  from the batch and listed, not screened on a probe (round-390 finding).
- If the enumeration is incomplete (a page call fails and cannot be re-issued), the batch is abandoned for that run;
  a partial enumeration is never screened, because a missing page would silently look like "no new trial".
- `hasResults` must be present for every NEW record (screening rule 1 reads it). If absent for any, that trial is
  dropped and listed.

## 4. Labels (binding, unchanged from round 389)
Any batch frozen this way is labelled **"12b-timed (connector provenance)"**, never "verifiably pre-registered via
fetch.sh", and carries a note that its provenance standard rests on a post hoc amendment. This amendment adds a third
statement: **the candidate universe for a connector-path batch is the diff against the 2026-11-28 pull, not a fresh
screen of all ~260 trials**, so a trial that was mis-screened in round 169 will not be caught by batch K.

## 5. What would make this fail
If the enumeration shows no new ids, the result is "no batch K this cycle" and nothing is frozen - that is a real
possible outcome of this amendment and is reported as such, not retried with a looser query.

Research and simulation only. Not clinical or drug-development guidance.

## 6. Implementation note (round 392, 2026-12-18 19:25 UTC) - CLOCK RESTARTED
`experiments/lumen-bench/prospective/w3-batchK/` is created with `catalogue_w3.py` copied at the committed md5
`2ad1a322cb8f5b46aa44681300185a99` (verified equal), `committed_ids_2026-11-28.txt` (259 ids, md5
303227bd9f0e5b4d14fad68551fb0505, derived from the committed raw pull) and `build_batchk_raw.py` (md5
669ee344b64500a1717ed80b7ebdcd9f, `--selftest` PASS), which implements s2.4 and the s3 guards: it refuses a payload id
already in the committed set or absent from the enumeration, drops a record without `has_results`, lists NEW ids with
no payload, and writes `studyFirstPostDateStruct.date` as `NA (connector)`. No screening rule, inclusion rule, field or
threshold changes. Conservatively (rule 12b, as AMENDMENT-W3-batchK did for a code-path change), this push restarts the
1-h clock: the enumeration and every later step run no earlier than 1 h after it.
