# Preprint changelog (moved out of the draft header in v0.4.0)

*v0.4.0 (2026-12-08, flagship thread): narrowed to the trial-forecasting claim. New title, key points, shorter abstract and introduction. Added §2.4 and §3.3 rows for the reasoning-model freeze (G1, rounds 193, 201) and the reporting-lag projection (C4, round 203, audit-205 wording), moved the IgAN/DKD transfer tests from §5 to §3.4, and moved patient-level IFN, cell-model, mechanistic-harness, reset-therapy and kidney-tissue results to `PREPRINT-supplement-patient-level-and-reset.md` unchanged. No new analysis; no label changes.*


*Draft v0.3.0, 2026-11-29 (queue items P4 / F2, round 179). Every claim carries its audited label (Established / Supported / Emerging / Hypothetical) and n, as left by audits round 111, 115, 120, 125, 130, 135, 140, 145, 150, 155, 160, 165, 170 and 175. Counts and procedural checks are stated plainly ("Count:", "Procedural:"), not labelled. Code and data: github.com/messiah5646/BioModel-for-RLN, branch `rounds-70-72` (merge pending). Not clinical guidance. Repo copy of this draft: `docs/PREPRINT-draft-LN-forecasting.md`; canonical copy: claude.ai project `claude/PREPRINT-draft-LN-forecasting.md`.*

*v0.1.1 (round 124): §2.2 and §5 corrected on pre-registration timing (reviewer R-20261123-2); §3.4 framing added (reviewer R-20261123-1).*
*v0.1.2 (round 125): audit-r120 number corrections applied (abstract (3), §3.1 SLE row, §3.2 IFN row, §3.4 set-point row; reviewer R-20261123-3). Rounds 121 and 122 added to §3.4 at audit-r125 labels (R-20261123-4).*
*v0.1.3 (round 126): §5 adds the round-100 P7 exclusion timing (reviewer R-20261123-6). No label change.*
*v0.1.4 (round 127): time-forward backtest (RT-20261123-1, the first test meeting the 1-hour timing rule) FAILED for the shrunk early update. Per its pre-registered decision, the abstract now claims the pooled prior only; §2.2, §3.1, §3.2, §4 and §7 updated.*
*v0.1.5 (round 130, audit): control-arm model (RT-20261123-2, round 129) added to §3.1 and abstract (1): forecasts are relative effects only, no absolute response rates. §2.2, §5 and §6 updated for RT-2 timing (11-s first-execution slip, disclosed) and audit 130 (RT-1 and RT-2 reproduce exactly). No label change.*
*v0.1.6 (round 132, reviewer R-20261124-1): the pooled prior is NOT validated when an early read-out exists. On the RT-1 early subset the pooled prior (0.311) was worse than the update it replaced (0.259) and than carry-forward (0.146); in LN without voclosporin it was 2.2× worse than null (0.626 vs 0.279). Abstract (2), Conclusions, §3.2 and §4 reworded; no new analysis, no label change.*
*v0.1.7 (round 133, reviewer R-20261124-2): RT-1 and RT-2 are relabelled "12b-timed (committed data; earlier looks not excludable)" instead of "verifiably pre-registered". Both ran on data committed before their PREREGs and already partly analysed (rounds 86, 112, 116), so the 1-hour gap shows only that the committed run came later. §2.2, §3.1, §3.2 and §5 reworded; no result or evidence label changes.*
*v0.1.8 (round 144, reviewer R-20261126-3): §3.2 adds the RT-4 row (round 141, regulatory documents, UNDERPOWERED) and states that the CLI, given an early read-out, now prints null / pooled / carry-forward side by side with no headline (rule 2b display). No new analysis, no label change.*
*v0.1.9 (round 145, audit): §3.2 adds the RT-3 row (round 136, new trials, UNDERPOWERED); §3.5 and abstract (4) add VC-1 (round 142, learned virtual-cell predictor FAIL, n 11) and the round-143 descriptive follow-up (Hypothetical). Audit 145 reproduced RT-4, the VC-1 means, one re-trained VC-1 fold and the round-143 descriptive numbers exactly. No label change.*
*v0.2.0 (round 155, audit): §3.1 adds three time-forward tests on the LUMEN v3 package (rounds 151, 152, 154): a REML/random-effects/t predictive interval (O1, INCONCLUSIVE), a phase-2-vs-3 covariate (O3, INCONCLUSIVE) and a robust MAP control-rate prior (O2, FAIL). Abstract (1) and §2.3 updated. Audit 155 reproduced all three result files exactly and corrected two wordings (O1 "direction" and O2 "worse than pooled" -> "does not beat pooled"); no verdict changes.*
*v0.2.1 (round 157, reviewer R-20261127-1): the inconclusive O3 result is no longer turned into a direction claim. Abstract (1), §3.1 and §4 now say "no evidence of phase-2 optimism (SLE n 40; LN uninformative)"; the 0.75 phase-3 coverage is marked "post hoc, arm-level, n 14 trials". Wording only; no verdict or label changes.*
*v0.2.2 (round 168, reviewer R-20261128-1): §3.1 adds the CAL1 calibration rows (round 161). The printed P_benefit was over-confident; the historical base rate that replaced it is in-sample, and its time-forward analogue over-predicted by the same amount (+0.11, 0.80 vs 0.69, n 50 trials). LUMEN now labels it "calibration not shown". Display/wording only; no re-test (rule 8).*
*v0.3.1 (audit round 180): wording only, no result changes. §3.7 CURE4 row: R2's frailty-robust designs at π 0.5 are n 100 × 15 y and n 200–400 × 10–15 y (n 50 × 15 y has false-positive 0.105; audit-175 addendum had not reached v0.3.0). Fig. 1 footnote: time-forward anchor vs pooled differ by 1–5% (LN 1.3% better, SLE 4.6% worse), not 3–5%.*
*v0.3.2 (round 194, G2): §5 adds the scope line: transfer of the pooled prior to IgA nephropathy untested, too few open trials (Count: 6 scored < 8). No label change.*
*v0.3.3 (round 198, G4; version note added in audit 200): §5 scope line adds the DKD transfer test: INCONCLUSIVE, transfer to DKD not shown (Emerging, n 14 trials, 12b-timed). No label change elsewhere.*
*v0.3.0 (round 179, F2): no new test. Abstract (1) gains the CAL1 sentence; abstract (6), §2.6 and §3.7 add the reset-therapy cure track (rounds 163, 173, 174, 175; simulation, Hypothetical); §2.7 and §3.8 add the trial simulator `lumen simulate` (round 178; arithmetic checked, assurance not validated); §3.3 brings the prospective record to 38 write-once frozen trials (rounds 166, 171) and the POW1 detectability limit (round 167); §3.5 fills the round-82 numbers; §4 adds the MBMA comparison (descriptive, post hoc); Figures 1 and 2 drawn by script from committed result files; audits 160–175 listed. No verdict or label changes.*

---

## Closed to-do items carried from v0.3.3
- [x] R-20261123-3: audit-r120 number corrections applied (v0.1.2, round 125).
- [x] R-20261123-6: round-100 P7 exclusion timing added to §5 (v0.1.3, round 126).
- [x] Time-forward backtest (RT-20261123-1): FAIL for the shrunk early update; abstract now claims the pooled prior only (v0.1.4, round 127).
- [x] Control-arm model (RT-20261123-2): no absolute-rate claims; §3.1 rows added (v0.1.5, audit round 130).
- [x] R-20261124-1: pooled prior not validated on early-read-out arms; abstract (2), Conclusions, §3.2, §4, §5 (v0.1.6, round 132).
- [x] R-20261124-2: RT-1/RT-2 relabelled 12b-timed; §2.2, §3.1, §3.2, §5 (v0.1.7, round 133).
- [x] R-20261126-3: RT-4 row and the CLI side-by-side display added to §3.2 (v0.1.8, round 144).
- [x] RT-3 (round 136) and VC-1 (round 142, + round 143 descriptive) rows added; wording checked in audit 145 (v0.1.9).
- [x] O1, O3, O2 (rounds 151, 152, 154) rows added to §3.1 at audit-155 labels (v0.2.0).
- [x] R-20261127-1: O3 direction wording and phase-3 coverage label corrected (v0.2.1, round 157).
- [x] RT-20261127-1: calibration of the printed P_benefit: CAL1 FAIL, P_benefit dropped (round 161); base-rate row with its time-forward gap added (v0.2.2, round 168, R-20261128-1).
- [x] Abstract (1): CAL1 sentence (v0.3.0, round 179).
- [x] CURE rows (§2.6, §3.7, abstract (6)) and trial-simulator rows (§2.7, §3.8) (v0.3.0, round 179).
- [x] Round-82 numbers (§3.5); Figures 1 and 2 drawn by script from committed files (v0.3.0, round 179).
- [x] MBMA comparison (§4; descriptive, post hoc; no comparable held-out errors published) (v0.3.0, round 179).
- [ ] Audit 180 checks v0.3.0 numbers against the committed files (figures, MBMA check, CURE and F1 rows).
- (Audit 180 item: done in round 180, see `docs/rounds` / project round-180 doc.)

## 2026-12-20 (round 419) — scorability stated as structural

- §3.3 gains a bullet, and abstract point 4 is rewritten, to carry the measurement rather than the expectation: only
  **17 of the 39 frozen trials have a listed US site** (0.436, Wilson 0.293–0.590), against a posting rate of 0.861
  (n 108) for trials that have one. Batches 1–2 are therefore described as **structurally unlikely to report in full**
  rather than pending or slow.
- The round-417 figure is added beside it: a reportability screen cuts the candidate universe from 22 trials to 5 and
  removes all four lupus-nephritis candidates, so the paper now states the trade-off — a prospective lupus record can be
  scorable or about LN, not both — instead of presenting the screen as a neutral improvement.
- Round 415's post hoc age gradient is **named as not claimed here**, pending its own pre-registration (round 418).
- Sources line extended with BQ26, the US-site run and the reportability amendment with its test and code commits.
- No number was changed, no label upgraded, and no new analysis was run for this edit.

