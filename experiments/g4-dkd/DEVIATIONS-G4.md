# DEVIATIONS-G4 (round 198), written after the outcome fetch and extraction, BEFORE any scoring code ran

D1. **Catalogue inclusion error: NCT04736628 is not a DKD trial.** Its eligibility text requires CKD "whose primary
    cause is clinically not considered to be of diabetic origin" and excludes "Diagnosed with diabetic kidney disease"
    (conditions: Chronic Kidney Disease). Round 197 adjudicated it from design metadata only (title/arms) and it
    violates PREREG-G4 s4's own rule ("drug trials in DKD"). Handling, fixed now before scoring: the PRIMARY keeps the
    27-trial list exactly as pre-registered (no post-hoc change to the analysed set); a sensitivity **D1-S** drops
    NCT04736628 (it is also the only C0 carry-forward trial, so the C0 subset becomes empty). If D1-S and the primary
    disagree on the verdict, the round reports both and the label uses the more conservative one.
D2. NCT04595370 (AZD9977): paramType MEAN, but each per-arm 95% CI is symmetric on the log scale (e.g. -56.4%
    [-71.5, -33.2]: log midpoint = log 0.436), i.e. back-transformed geometric -> extracted under (b), not (c).
    Control = dapagliflozin alone (background-only control per PREREG s4); the AZD9977-alone arm is dropped because its
    placebo arm has CI 'NA'.
D3. NCT02010242 (GKT137831): only ANCOVA-adjusted end-of-treatment geometric means with 90% CI per arm are posted
    (analysis block has no estimate). The ratio of adjusted GMs is the between-arm ratio; se from the per-arm CIs.
    Treated as (b).
D4. NCT00552409 (cholecalciferol): posted between-arm % difference -17 (95% CI -56 to 251) is not log-symmetric
    (possible entry error); used as posted under (a), which gives it a large se (0.53) and little weight.
D5. NCT01683409 (baricitinib): LS means 0.66-1.12 labelled mg/g are ratio-to-baseline values; se_log = SE/ratio.
D6. Drops (8 trials, hierarchy (a)-(d) not computable from the record): NCT00324675, NCT00108485, NCT01265563,
    NCT01774981, NCT00130208, NCT01214356, NCT00672451, NCT02251431. Reasons per trial in extraction_g4.csv.
    Consequence: the cholecalciferol pair no longer gives a C0 (NCT01214356 dropped).
Count: 19 extractable trials (57 arm rows); 14 scorable after the 5-trial burn-in (>= 8: not UNDERPOWERED).
