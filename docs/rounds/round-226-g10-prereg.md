# Round 226: G10 pre-registered (how fast must the activity readout be for gating to pay?)

2026-12-07, scheduled run 23:24 UTC. Queue was empty, so rule 9 generated G10 (decision line in the queue). **No outcome seen.**

## Why
G6/G8 found gating pays under threshold damage, but their gate read activity instantly. A clinic-visit or sensor readout lags.
Earlier delay checks (rounds 208, 212: 0/28 d) ran only under linear damage, where gating does not pay at all.

## Done
PREREG-G10 + run_g10.py (9ff3c94, 23:24:24 UTC): 64 G5 sets; threshold 1x/2x floor (G6 calibration); cd19 and plasma targeting at 0.2/day;
gate delay 0/28/91 days. Per-class verdict: quarterly-visit readout suffices / needs about monthly / needs real-time.
Positive control: delay 0 reproduces G8 (cd19 22/6, plasma 34/7 of 64).

## Next
Analysis at least 1 hour after the push (rule 12b): python experiments/g10-gate-delay/run_g10.py.
