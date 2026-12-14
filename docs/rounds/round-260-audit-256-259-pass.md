# Round 260 (audit): rounds 256-259 PASS; BQ6 wording and screening disclosure fixed

**New value:** confirms that BQ6 (UNDERPOWERED, descriptive 64% active) and the BQ7 preregistration are sound before the BQ7 harvest.

**Result:** PASS. Re-runs reproduce the r257 power table and the r258 pool exactly. Two fixes, neither changing a verdict:
- "verifiably 12b-timed" corrected to "12b-timed";
- disclosed that the BQ6 screen was keyword-assisted (3 studies is a floor) and gave the sensitivity without the AI > 0 study (0.74, n 30).
The BQ6 12b margin was only about 15 s; future runs will leave a 2-minute margin. Details: experiments/audit-r260/AUDIT-r260.md.

**TODO for Thomas:** unchanged (41612420 supplement; posted results for 4 NCTs). New: 21931127 and 24401872 (closed access) give non-responder activity fractions without group sizes; their tables would lift BQ6 past n 40.
