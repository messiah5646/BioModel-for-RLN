# Round 405 (2026-12-20) — LAG: nearly half of comparable lupus trials never post results

**Item:** RT-20261220-2, pre-registered at round 403 (commit 511755e, 12:56:31 UTC), run 14:49–14:54 UTC (1 h 52 min later).
**New value:** the project built a 39-trial prospective record on registry postings and never measured how often those
postings happen. This measures it.

**Convention note:** rounds ending in 0 or 5 are audit rounds. This number is used for the LAG run because the work was
runnable and the audit was not time-critical; **the audit of rounds 401–405 moves to round 406.**

## Verdict: DESIGN-UNSOUND, on the unposted-fraction limb alone

Of lupus phase-2/3 randomised trials with primary completion on or before 2024-12-20 (≥ 24 months ago):
**126 posted, 105 did not — 105/231 = 0.455 unposted.** The pre-registered threshold for DESIGN-UNSOUND was 0.33.

## The median lag could not be measured (disclosed)

**No connector surface returns the results-first-posted date.** It is absent from the `search_trials` payload and, by
a one-trial probe, absent from `get_trial_details` as well — which also voids the PREREG's pre-declared fallback, since
that fallback assumed the per-trial payload carried it. So 0 trials have both dates, the lag statistics are
UNDERPOWERED as pre-registered (minimum 20), and no median or 75th percentile is reported. Paging the 135-trial posted
set was abandoned after one call rather than spending ~30 calls on a field that is not there.

**Standing constraint:** no PREREG may pre-register a measurement needing the results-first-posted date. It joins the
registry first-posted date (round 387) as a field no connector path returns. Second such constraint in two rounds,
after round 404's bioRxiv keyword-search finding.

## The uncomfortable part

By the pre-registered rule, publication-sourced scoring becomes the **primary** path. Round 404, two hours earlier,
found that path empty for this set: 0 of 7 overdue frozen trials has a published arm-level primary-endpoint report.
Taken together the two routes say the registry path is unsound as built *and* its designated replacement delivers
nothing for the frozen set today. The honest line for the preprint is not "the first look is 2028" but "a material
share of the 39 frozen forecasts may never be scorable from either source, and the share is not yet estimated."

## Not claimed

0.455 is not the probability that a given frozen trial never posts. The denominator is historical, spans several
reporting regimes, and includes small investigator-initiated trials with weak obligations; the frozen set is mostly
sponsor-run phase-2 trials, which post more reliably. The restricted figure is the one the preprint should carry, and
it is cheap to get — two more `count_total` calls with a sponsor-class filter. Queued, not guessed at here.

## Artefacts

`experiments/rt-20261220-2-reporting-lag/`: `RESULT-LAG-2026-12-20.md`,
`connector/CONNECTOR-MANIFEST-lag.tsv` (3 rows, 4 calls), three condensed payload transcriptions.
