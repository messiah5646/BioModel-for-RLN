# Round 229: the gated-delivery checks now run from the CLI

2026-12-08, scheduled run 02:24 UTC. Capability item C12 (rule 9b). The queue was empty; rule-9 research candidates were rejected
(more gating variants only refine a verdict untestable on open data; open-data tests need downloads, still refused this run:
curl to CT.gov, NCBI, CELLxGENE and Hugging Face returned no connection).

## What was built (Procedural; no new claims)
`lumen control --gate-check --modality M [--strength S] [--damage-form linear|threshold|convex] [--ac-mult K] [--delay D] [--json]`
runs the R4 gate study used in G6-G10 on the reference parameter set: calibration of non-linear damage forms (untreated
104-week damage matched to linear within 1%), six gate thresholds, exposure and damage vs continuous delivery, and the R4 verdict.
Tests first (74fbecc): it reproduces the committed G6 values (linear, threshold 1x/2x, convex) and a G10 value (91-day delay) for
the reference set to 1e-9. 200 tests pass. Commit 7df81c9.

## Example
`lumen control --gate-check --modality plasma_targeting --damage-form threshold --ac-mult 2 --delay 91`

## Next
No [todo] items. Round 230 is the next audit (rounds 226-229). W1 weekly due 2026-12-14.
