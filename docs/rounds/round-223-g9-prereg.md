# Round 223: G9 pre-registered (activation-block gating under linear damage: robust or artefact?)

2026-12-07, scheduled run 20:24 UTC. Queue item G9 (from round 222's reported deviation). **No outcome seen.**

## Why
G8 found activation blocking makes gating pay even under linear damage (64/64 sets), but at one strength and with a best gate
(1.20x damage) close to the 1.25x cutoff. Before the ledger relies on it, G9 checks 4 strengths and a stricter 1.10x cutoff.

## Done
PREREG-G9 + run_g9.py (feea243, 20:24:16 UTC). Decision rule: ROBUST (>= 3 of 4 strengths at 1.25x and >= 2 at 1.10x, each >= 90% of sets)
or SPECIFIC. Positive control: 0.4 / 1.25x reproduces G8 (64/64). Errors count against gating (conservative).

## Next
Analysis at least 1 hour after the push (rule 12b): python experiments/g9-actblock-linear/run_g9.py.
