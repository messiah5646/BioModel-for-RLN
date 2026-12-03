# G1 freeze run: procedural deviations (round 193, resumed 2026-12-03 ~15:25 UTC)

Descriptive/procedural only: forecasters, prompt text, trials, metrics and decision rules unchanged (does not restart the 1-h clock).

1. **Resume.** The round-193 freeze run (started 12:25 UTC) committed cards + prompts (17dc7af, 12:27 UTC) and stalled before any
   forecast call. This run resumes it. No forecast was requested before this commit.
2. **Re-check before calls.** CT.gov hasResults re-checked for the 36 frozen trials at ~15:25 UTC: 36/36 false
   (`recheck_hasResults_2026-12-03T1525Z.txt`). Topline screen of 12:30-12:45 UTC not repeated in full.
3. **Prompt delivery.** Inlining 216 prompts (~0.9 MB) into tool calls is not feasible in one run (likely cause of the stall).
   Each fresh general-purpose subagent instead gets a fixed 3-sentence bootstrap: read exactly one prompt file (a byte copy of
   `prompts/<NCT>_<L|LP>.txt`, in a scratch folder holding only prompt copies), use no other file, command or web access, and
   write its single JSON reply to one named reply file, then answer "ok". The prompt text the model forecasts from is
   byte-identical to the committed prompts. Cost: the subagent necessarily uses two tools (Read of its prompt, Write of its
   reply); PREREG s10(a) already states tool-less behaviour cannot be fully verified.
4. **Raw replies** are the files the subagents wrote, copied unchanged into `raw/`; the freeze script parses them.
