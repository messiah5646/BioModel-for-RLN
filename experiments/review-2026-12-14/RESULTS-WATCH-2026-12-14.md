# Results watch, 2026-12-14 (descriptive; nothing scored)

Re-run of `experiments/review-2026-12-12/RESULTS-WATCH-2026-12-12.md` for the 38 trials in `experiments/g1-reasoning/trials.txt`. The ClinicalTrials.gov API is not reachable from this session's network, so the registry was queried through the ClinicalTrials.gov connector (same API, Essie query on the 38 NCT IDs).

- Count: **0 of 38** have results posted on ClinicalTrials.gov (query: the 38 IDs AND any ResultsFirstPostDate; 0 matches).
- Count: **8 of 38** have a primary completion date on or before 2026-12-14 (was 5 on 2026-12-12):

| NCT | Trial | Status | Primary completion | Note |
|---|---|---|---|---|
| NCT04643470 | zanubrutinib, LN, phase 2 | Completed | 2024-02-26 | as before |
| NCT07044115 | MIL62, LN, phase 1b/2 | Active, not recruiting | 2025-01-16 | as before |
| NCT05810948 | efgartigimod, LN (China), phase 2 | Completed | 2025-07-02 | as before |
| NCT05268289 | iptacopan, LN, phase 2 | Terminated | 2026-03-19 | as before |
| NCT05039840 | SAR441344 (frexalimab), SLE, phase 2 | Completed | 2026-09-04 | as before |
| NCT06559163 | obexelimab, SLE, phase 2 | Active, not recruiting | 2026-09-23 | **new on this list**; a topline may exist |
| NCT06791772 | CM313 SC, SLE, phase 2 | Not yet recruiting | 2026-10 (estimate) | record looks stale; no topline expected |
| NCT06859931 | TQB3702, SLE, phase 2 | Not yet recruiting | 2026-12 (estimate) | record looks stale; no topline expected |

- PubMed (2026-12-14), one search: `(zanubrutinib OR efgartigimod OR iptacopan OR MIL62 OR frexalimab OR SAR441344 OR obexelimab OR CM313 OR TQB3702) AND lupus`, 27 records, titles screened. No record reports results of any of the 38 frozen trials. Two trial reports name the same drugs but are other trials: obexelimab phase 2 (Arthritis Rheumatol 2023, doi:10.1002/art.42652; 104 patients, an earlier trial) and CM313 phase Ib/IIa (Signal Transduct Target Ther 2025, doi:10.1038/s41392-025-02487-2; NCT05465707). A 2026 review in *Lupus* (doi:10.1177/09612033261493822, epub 2026-10-07) says obexelimab's "phase 2 trial did not meet the primary endpoint"; it cites no NCT number, and the earlier 2023 trial fits that sentence, so it is not taken as a topline for NCT06559163. That sentence was read during screening; it is recorded here so a scorer can judge it.
- Conference abstracts and company reports were not searched (as on 2026-12-12).

What this means: before any W1, W3 or REC1 scoring look, the G1 blinding amendment's check should now cover six trials (the five above plus obexelimab NCT06559163), and should settle whether the *Lupus* review sentence refers to NCT06559163. Research only; not clinical guidance.
