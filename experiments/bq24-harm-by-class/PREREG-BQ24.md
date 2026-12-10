# PREREG-BQ24 (round 353, 2026-12-10 ~15:00 UTC): do drug classes differ in serious-adverse-event and serious-infection cost in lupus RCTs?

New value: lumen/layers/harm.py (C10) uses one declared harm coefficient for every class, with no data behind it. This is the first empirical class-level harm test, and it uses real data (rule 9g). It is the only route to weighing benefit against harm.
Decision: SEPARABLE -> harm.py gets empirical per-class relative weights (pooled RR, classes with k >= 4), labelled Supported with k and n. NOT-SEPARABLE -> harm stays equal across classes, now backed by data ("no detectable class difference, k stated").

**Part A (count pre-check; arm sizes only, no event counts read):**
- Data: adverseEventsModule of data/real/ctgov/lupus_with_results.json.gz (232 trials).
- Class map: classmap.py (keyword lists, fixed now). A trial qualifies if its interventions map to exactly one class and its event groups include a control (placebo / SOC / control) group and a drug group.
- Result: 63 trials; 60 in the 7 classes with k >= 4 (BAFF/APRIL 15, CD40/co-stimulation 11, interferon 10, other cytokine 7, JAK/TYK2/BTK 7, B-cell depletion 6, calcineurin 4), total n 26,865. Complement (2) and plasma-cell (1) are descriptive only.
- Power (simulated on the real arm sizes, tau 0.1, 1,500-2,000 draws):
  - Primary any-SAE outcome (base rate 0.12): 0.86 if two classes have RR 1.5; 0.36 if only one class does.
  - Serious infection (base rate 0.04): 0.88 if two classes have RR 2.0; 0.25 if two classes have RR 1.5.
  - Type I error: 0.02-0.03.
  - Rule 9(iv) is met for the primary outcome at the declared scenario (two classes at RR 1.5). Smaller differences will not be detected; that is stated.

**Part B (extract_bq24.py, written now):**
- Per trial, pool all drug groups and all control groups.
- Any SAE = seriousNumAffected / seriousNumAtRisk.
- Serious infection = sum of numAffected over serious-event terms in organSystem "Infections and infestations". This is a term sum and may count a patient twice, so it is an upper bound; the same bias applies to both arms.
- log RR with 0.5 added to every cell (all trials, so the zero handling is uniform).

**Part C (test):**
- DerSimonian-Laird random effects across all 60 trials, then Q_between across the 7 classes, compared with chi2 on 6 df.
- Primary: any SAE. SEPARABLE if p < 0.05. NOT-SEPARABLE otherwise.
- Secondary (descriptive, decides nothing): serious infection; per-class pooled RR with 95% CI; leave-one-class-out.
- Confounder note, stated now: any SAE includes lupus flares, which drug benefit lowers. So any-SAE RR can fall below 1 for effective drugs. Serious infection is the cleaner harm measure but has lower power.

**Part D:** RESULT-BQ24.md; if SEPARABLE, a harm.py change in a separate round, with tests. Harvest from 16:05 UTC.
