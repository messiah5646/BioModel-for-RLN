# RESULT — rule 8 (reportability) implemented, with a cost that is larger than the amendment expected

**Item:** R-20261220-6. **PREREG:** `AMENDMENT-W3-reportability.md`, commit a36447e, 21:24:36 UTC 2026-12-20.
**Code written:** from 22:55 UTC, i.e. after the amendment's one-hour clock cleared at 22:24:36 (rule 12b).
**Test commit (failing, rule 9b):** 5b0b8b7. **Code commit:** this round.
**New value:** the project's first screening rule with measured evidence behind it, and the first measurement of what
that rule costs in coverage.

## 1. What was built

`catalogue_w3.py` gains rule 8, applied after rule 7: a candidate needs an `INDUSTRY` lead sponsor **and** at least one
listed facility in the United States. A trial failing either is written to `w3_screen.csv` as
`8 reportability (no industry sponsor or no US site)`. A payload with no `leadSponsor.class` key **fails**, and the
count of such trials is printed. `--no-rule8` restores the rules 1–7 screen.

`test_rule8.py` was committed failing first (5b0b8b7) and now passes all nine checks: branch A passes a compliant
trial, branch B screens out a non-US trial with exactly the pre-registered string, branch C screens out a
missing-class payload and prints its tally, and the regression branch reproduces the committed 2026-11-28
`w3_screen.csv` (md5 a75691e203663d895053da3d5577ae0b) and `w3_candidates.csv` (md5 4c7e3b10ec0061ff8f06636995d4d810)
byte-identically under `--no-rule8`.

**Disclosed deviation.** The amendment did not anticipate that rule 8 can screen out *every* trial in a batch, which is
a legitimate outcome the batch-K amendment already allows — and the original `csv.DictWriter(fieldnames=list(cands[0].keys()))`
raised `IndexError` on an empty candidate list. A fixed `FIELDS` list is now used only when the list is empty, and is
asserted against the data whenever there is any, so a non-empty run cannot drift from the old behaviour. This changes
no screening decision; the byte-identical regression is what proves it.

**Also disclosed:** branches A and R passed before the patch as well — A because a trial satisfying rules 1–7 was a
candidate either way, R because the unpatched script ignored an unrecognised argument. Only B and C discriminated at
commit time. A and R guard against a patch that over-screens or that disturbs the frozen screen, which is the failure
mode worth guarding and could not be tested before the code existed.

## 2. The cost, measured rather than estimated

The amendment said the screen narrows what the record is about. Run against the committed 2026-11-28 universe, with
batches 1–2 untouched, it narrows it far more than that sentence suggests:

| | candidates | renal (LN) |
|---|---|---|
| rules 1–7, as batches 1–2 were screened | 22 | 4 |
| rules 1–8 | **5** | **0** |

**17 of the 22 candidates are screened out, and all four lupus-nephritis candidates are among them**
(NCT07678203, NCT07340463, NCT03673748, NCT07937501). Zero trials failed for a missing sponsor class, so the cut is
entirely substantive and not a payload artefact. The five survivors are NCT06617325, NCT05835310, NCT07438496,
NCT07409181 and NCT07332481, none renal.

This is round 415's STRUCTURAL finding showing up from the other direction, and it is worse than a coverage note. The
project is about **refractory lupus nephritis**. A screen chosen for scorability removes every LN trial from the
candidate pool, because the LN trials now registering are largely Chinese and investigator-initiated. So the choice is
not "slightly narrower record versus slightly better scorability" — on today's registrations it is **a scorable record
about SLE, or an unscorable one about LN**. That is a strategic question about what the prospective record is for, and
it is not mine to settle.

## 3. What this does and does not change

- Rule 8 is **ON by default for new batches** from this commit, exactly as pre-registered. Nothing frozen changes; no
  threshold, forecast or gate moves; batches 1–2 remain rules 1–7 and remain reproducible.
- The 22 → 5 figure above is a **retrospective illustration on a universe already screened**, not a new batch. It is
  reported because the amendment required the cost to be stated, and a measured cost is better than a described one.
- **Queued, and the reason this run does not simply proceed:** whether a reportability screen that excludes all LN
  trials is the right trade for an LN project is a decision for Thomas, not a screening parameter. Added to
  `docs/TODO-for-Thomas.md` with both options stated plainly, and the default until he says otherwise is the
  pre-registered one — rule 8 on, since that is what was pre-registered and reversing it post hoc on an unwelcome count
  would be exactly the kind of fitting the amendment forbade.

*Research and simulation only. Not clinical or drug-development guidance.*
