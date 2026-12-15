# Round 385 (2026-12-15): audit of rounds 381-384. PASS, with one wording note
New value: checks that the RT-SITE freeze is intact and the two weekly checks are correct before scoring starts.
- RT-SITE freeze intact: the file md5 is 4930036155a4cf14cd62f3859fe5f2a9, which matches FROZEN-MD5.tsv (2 columns). The write-once/frozen tests pass (11/11).
- r383 W1 and r384 W-H04 are correct as stated. 0/38 frozen trials have posted results. NCT07760480 is recruiting with completion in 2028-04.
- No lumen/ code changed in rounds 381-384. No shipped forecast changed since r366.
- Wording note, not a result change: the frozen file's note says the test is "mostly of the slope", while r382 says it "says little about the slope". Both are partly right. M0 and M1 differ only through the site term, so the comparison does test that term. But the shares only span 0-0.30, so the test covers only the low-US end. A PASS means "mostly non-US trials beat the pooled forecast as the term predicts". It does not show the full all-US vs no-US effect (OR 0.52). The frozen file stays unedited (write-once); this doc is the correction of record.
- Merge to main (2026-12-14, T approved on a decision card; PR #1, d0764f0): the loop still commits only to rounds-70-72.
- Next: W1 + BQ18 re-run on 2026-12-21, W-H04 on 2026-12-22, next audit r390. The queue has no [todo]; idle slots stay silent unless a new real-data question passes the gates.
