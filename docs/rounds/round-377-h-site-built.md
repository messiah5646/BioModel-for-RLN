# Round 377 (2026-12-11, 08:23 trigger): H-SITE built, an optional US-site adjustment for SRI-4 forecasts
New value: carries out the pre-registered BQ30F decision. Users can now see how a forecast shifts with a trial's US site mix.
- `drug_effect.forecast(..., table_name="sri4", us_site_share=0.5)` adds a `site_adjusted_EMERGING` block (OR and CI at that share). Off by default. The headline pooled forecast is unchanged. Other tables say "not available".
- The label carries the thin margin (0.889 vs 0.90), the bootstrap 0.81-1.02, and the BICLA non-replication.
- 5 new tests (written alongside the code, not before), 205 total pass. The CT.gov snapshot md5 is now checked on load. Next audit r380.
