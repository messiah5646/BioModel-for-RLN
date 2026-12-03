# G1 freeze-run exclusion screen (2026-12-03 ~12:30-12:45 UTC, round 193)

- CT.gov v2 records for all 38 trials re-fetched via fetch.sh (`sources/NCT*.json`, `sources/MANIFEST.tsv`): hasResults false 38/38.
- PubMed esearch on each NCT number (`pubmed_screen.txt`): 6 trials have hits, all are design/background papers, none reports this trial's outcome
  (37678236 obinutuzumab paediatric nephrotic syndrome; 39899371 platform-trial review; 42175562 anifrolumab IRIS dose-selection PK;
  37528520 LN management review; 39586304 cenerimod CARE phase 2, the predecessor of OPUS-1/2).
- Sponsor / press-release web search (anifrolumab IRIS, ianalumab SIRIUS-LN/SLE, cenerimod OPUS, upadacitinib SELECT-SLE, frexalimab,
  zanubrutinib, efgartigimod, iptacopan, MIL62, obexelimab):
  - **NCT06559163 obexelimab SunStone: topline press release ~2026-11-30 (Zenas BioPharma): primary BICLA endpoint missed. EXCLUDED from G1.**
    (It becomes scorable for W1-SLE / REC1 when counts appear; flagged for the next W1 run.)
  - iptacopan NCT05268289: terminated for business reasons (press, 2025); no efficacy readout found. Kept.
  - No topline found for the other 36.
- **NCT07038382 HLX79 + HLX01: EXCLUDED** (no control arm in armGroups; source freeze already marks it unscorable unless results name a comparator).
- Frozen: 36 trials, 60 active-arm comparisons.
