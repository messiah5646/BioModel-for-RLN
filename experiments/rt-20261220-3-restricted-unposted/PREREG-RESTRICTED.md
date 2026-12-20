# PREREG-RESTRICTED: the unposted fraction for the population the frozen set actually sits in

**Item.** Queue item R-20261220-3 (PRIORITY), round 407, 2026-12-20 UTC, branch rounds-70-72.
**This run commits and pushes this file and ENDS (rule 12b).** The counts are read in a LATER run, no earlier than
one hour after this push.

**New value:** round 405 measured an unposted-at-24-months fraction of 0.455 over *all* lupus phase-2/3 randomised
trials. That denominator spans several reporting regimes and includes small single-centre investigator-initiated
studies with weak reporting obligations — the first unposted id it returned is a 10-patient study whose status has
read UNKNOWN since 2022. The 39 frozen forecasts are mostly industry-sponsored phase-2 trials, which post more
reliably, so 0.455 almost certainly overstates the risk to them. This measures the fraction over a population closer
to the frozen set. Counts only; no forecast is read or touched.

## 1. Decision this can change (rule 7)

The number the preprint prints beside any first-look date, and therefore what R-20261220-4 writes.

- **MATERIAL-RISK:** the restricted fraction is **≥ 0.20** → the preprint states plainly that a material share of the
  39 frozen forecasts may never be scorable from the registry, gives this fraction as the estimate, and drops any
  bare "first look in 2028" line.
- **LOW-RISK:** the restricted fraction is **< 0.20** → the prospective line stays as a dated expectation, with this
  fraction printed beside it as the share that may never arrive. Round 405's DESIGN-UNSOUND verdict is **not**
  withdrawn — it was taken on the wider population and stands for that population — but the preprint says the
  restricted figure is the one that applies to the frozen set.
- No threshold, freeze, forecast or model changes either way. This decides wording and one number.

The 0.20 cut is set now, before any count, at roughly half of round 405's 0.455 and near the point where one trial in
five never reporting would, on its own, make a 20-trial gate unreachable.

## 2. Procedure (Clinical Trials connector only, counts only)

**Primary cut — two `count_total` calls**, these query strings verbatim, differing only in the final clause:

```
AREA[ConditionSearch]lupus AND AREA[Phase](PHASE2 OR PHASE3) AND AREA[DesignAllocation]RANDOMIZED AND AREA[LeadSponsorClass]INDUSTRY AND AREA[PrimaryCompletionDate]RANGE[MIN,2024-12-20] AND AREA[HasResults]true
AREA[ConditionSearch]lupus AND AREA[Phase](PHASE2 OR PHASE3) AND AREA[DesignAllocation]RANDOMIZED AND AREA[LeadSponsorClass]INDUSTRY AND AREA[PrimaryCompletionDate]RANGE[MIN,2024-12-20] AND AREA[HasResults]false
```

Restricted fraction = `false / (true + false)`. Every clause except `AREA[LeadSponsorClass]INDUSTRY` is identical to
round 405's, so the two results are directly comparable and the difference is attributable to that one clause.

**Secondary cut, declared now and reported beside the primary, never instead of it:** the same two calls with
`AREA[EnrollmentCount]RANGE[50,MAX]` added, approximating the size of the frozen trials. Reported descriptively.

One `stamp_connector.py` row per call. **UNDERPOWERED** and no branch taken if the primary denominator is below 40.

**If `AREA[LeadSponsorClass]` is not a valid search field** — plausible, since two fields the project needed turned out
not to exist (rounds 387 and 405) — the run reports that, takes no branch, and does **not** substitute another filter
mid-run. A replacement filter needs its own amendment and its own clock.

## 3. Stated in advance

- **The filter is a proxy, and a loose one.** "Industry lead sponsor" is not "the population the W3 screen admits":
  the screen also requires a dichotomous primary endpoint at a registered visit, which no registry field expresses.
  The restricted fraction is therefore an approximation whose slack is in a known direction — it still includes
  industry trials the screen would reject — and it is reported as such, not as the frozen set's own rate.
- **No tuning after the fact.** The filter, both thresholds and the 0.20 cut are fixed by this commit. If the primary
  cut gives an awkward number, that number is reported; the secondary cut is descriptive and cannot replace it.
- Round 405's wider figure (0.455, 105/231) is printed beside the restricted one in every report, so the narrowing is
  visible rather than silent.
- The true quantity — whether *these 39 trials* post — is unobservable until they do or do not. Every figure here is a
  base rate from a related population.
- Provenance: **12b-timed (connector provenance)**.

**Run no earlier than one hour after this file's commit.**
