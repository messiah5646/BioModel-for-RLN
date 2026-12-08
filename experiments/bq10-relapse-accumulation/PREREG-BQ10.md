# PREREG-BQ10: does resistance build up with each LN flare? New-onset vs relapsing LN within trials (round 272)

**New value:**
- BQ7 could not test damage because 0 of 13 full texts reported baseline chronicity. BQ9 then found that all 3 CAR-T non-responders were damage-only, and the IM19 authors linked age to poorer response.
- LUMEN's S2 (damage-only) type implies that damage accumulates: patients with relapsing LN should carry a larger S2 share than new-onset patients, so they should respond less within the same trial arm.
- New-onset vs relapsing status is reported far more often than chronicity, so it is an available proxy for the data gap that stopped BQ7. It is also a within-trial comparison (same drug, same endpoint), which avoids BQ7's ecological confounding.
- Not a repeat: no earlier PREREG uses relapse status (grep "relaps" over PREREGs finds Q30 flare forecasting, P6 plasma-cell plateau, BQ1 and r88 inclusion criteria; none compares response by relapse status).

**Question:** within LN induction-trial arms, is the complete (or primary-endpoint) renal response lower in relapsing LN than in new-onset LN?

**Prediction (LUMEN S2 accumulation):**
- If relapsing patients carry at least the refractory band's lower S2 share (0.14) more than new-onset patients, the risk ratio (relapsing / new-onset) should be **<= 0.86**.
- Competing reading: relapse status is unrelated to damage-driven non-response, in which case the risk ratio is about 1.

**Data (open, PubMed connector only):**
- Include RCTs or prospective trial arms in LN induction (any agent, including placebo plus standard of care) that report responders separately for new-onset and relapsing patients in the same arm (counts, or percentages with group n).
- Use the primary renal endpoint as the authors define it, at the primary timepoint.
- Post hoc subgroup papers of the same trial count once (keep the largest report).
- Searches (fixed):
  - q1 `"lupus nephritis" AND (relapsing OR "new-onset" OR "newly diagnosed") AND (subgroup OR "post hoc") AND (trial) AND (renal response)`
  - q2 `"lupus nephritis" AND randomized AND (relapsing OR flare) AND ("complete renal response" OR "primary efficacy renal response")`

**Analysis:** fit_bq10.py, committed with this PREREG before any harvest.
- For each arm, compute the log risk ratio (relapsing / new-onset), adding 0.5 to cells only when a cell is zero.
- Pool across arms with DerSimonian-Laird random effects.

**Verdict rule:**
- UNDERPOWERED: fewer than 3 arms or fewer than 300 patients.
- **ACCUMULATION SUPPORTED:** pooled RR upper 95% bound < 1.
- **ACCUMULATION NOT SUPPORTED:** pooled RR lower 95% bound > 0.86, which excludes the predicted deficit.
- UNRESOLVED: anything else.

**Descriptive (pre-declared, no verdict):** whether the add-on vs control difference is smaller in relapsing patients (S2 accumulation predicts a smaller absolute gain).

**Biases, declared in advance:**
- Relapsing patients differ in more than damage: prior drug exposure and steroid dose. That would bias towards SUPPORTED without damage being the cause.
- Publication of subgroups may be selective.
- So SUPPORTED would mean "consistent with S2 accumulation", not "proves it".

**Timing:** harvest and analysis no earlier than 1 h + 2 min after this commit (rule 12b).

**Power check (bq10_power.json, committed before harvest):**
- Simulated arms have 60-230 patients each, 30-50% relapsing, and a new-onset response of 0.40.
- If the true RR is 0.75: SUPPORTED 42% (3 arms), 65% (5), 86% (8).
- If the true RR is 0.86: SUPPORTED only 14-36%, so a SUPPORTED verdict at that effect size is not likely.
- If the true RR is 1.0: NOT SUPPORTED 17-50%, with false SUPPORTED 1-2%.
