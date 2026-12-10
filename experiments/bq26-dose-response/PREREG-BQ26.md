# PREREG-BQ26 (round 359, 2026-12-10 ~17:58 UTC): do higher doses beat lower doses within lupus RCTs?

New value: LUMEN's shipped drug_effect prior treats every drug arm as exchangeable, ignoring dose. Within-trial dose-response has never been tested in the project (grep of the queue, ledger and BIG-QUESTIONS for "dose-response" finds 0 hits). It is also the first real-data check of the model's strength axis. BQ2 has cd19_depletion flat above @40, while BQ14 assumes the ranking holds across strength. Real data (rule 9g); curious and checkable (rule 9h).
Decision:
- DOSE-RESPONSE -> queue a time-forward test of a "dose rank" term in drug_effect, and the forecaster stops pooling low-dose arms with high-dose arms as exchangeable.
- FLAT -> exchangeable arms confirmed (Supported, k stated).
- INCONCLUSIVE -> no change.

**Disclosure:** the arm outcomes are in tables known to the project. The high-vs-low contrast has not been computed.

**Part A (count, arm names only):**
- 34 trials have >= 2 dose arms of one molecule (SRI-4 24, BICLA-only 2, LN 8). WILLOW is excluded (non-concurrent cohorts).
- The low and high arm of each trial are fixed in dose_order.json by total exposure, before any outcome is read.
- Power (normal approximation, per-trial SE about 0.35 from typical arm n, tau 0.1): about 0.8 for a true high-vs-low log OR of 0.2 (OR 1.22). Rule 9(iv) is met.

**Part B/C (run_bq26.py, written now):**
- Per trial, the direct log OR of the high-exposure arm vs the low-exposure arm (responders / n; 0.5 added to every cell if any cell is 0). Use the row nearest week 52; on a tie, the first row.
- DerSimonian-Laird random-effects pooled log OR, with a two-sided 95% CI.
- **DOSE-RESPONSE** if the pooled log OR > 0 and the one-sided p < 0.05.
- **FLAT** if the upper CI bound is < 0.2.
- **INCONCLUSIVE** otherwise.
- Secondary (descriptive): sign count (high > low); SLE-only vs LN-only; leave-one-trial-out; Egger-style small-study check.
- Run from 19:05 UTC.
