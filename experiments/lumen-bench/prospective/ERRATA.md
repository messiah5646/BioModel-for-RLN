# Errata for frozen prospective forecasts (append-only)

Policy (2026-12-12): frozen forecast files are never edited, renamed or regenerated in place, even to fix a real error,
because an edited freeze can no longer show that the forecast came first. If an error is found in a frozen file, add a
dated entry below that names the file, the field, what is wrong, what the correct value would have been, and whether the
error was found before or after any outcome for that trial was public. Scoring then reports the frozen value as frozen,
with the erratum beside it.

Check on 2026-12-12: all 10 files in `FROZEN-MD5.tsv` match the md5 they had at their first commit, and each has exactly
one commit (first commits 2026-11-21 to 2026-12-11). No errors recorded.

## Entries

(none)
