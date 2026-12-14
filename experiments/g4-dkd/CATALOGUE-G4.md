# G4 step 1 count gate (round 197, 2026-12-04). Design metadata only; no outcome values read.

Source: CT.gov API v2, query.cond='diabetic kidney disease OR diabetic nephropathy', RANDOMIZED + INTERVENTIONAL, fields without resultsSection
(raw/DKD_p1.json, md5 a3cdbdca2aa2c8d61f47c11de051bcd2, fetched 2026-12-04T07:26:04Z via fetch.sh, MANIFEST-design.tsv).
Script: catalogue_g4.py (= catalogue_g2.py logic unchanged), then manual adjudication of all 80 results-posted records.

Inclusion (stated before adjudication, item G4 text): randomized parallel-group drug trial in diabetic kidney disease, CT.gov results posted,
placebo or background-only (SoC) control arm, albuminuria or proteinuria among the PRIMARY outcomes. Stricter than G2 (no eGFR-only primaries),
so large kidney-outcome trials (ORIENT, CREDENCE, FIDELIO, FIGARO, SONAR) are excluded.

Count: DKD randomized 497; results posted 80; mechanical pass 41; after manual adjudication **27 (gate >= 15: PASS)**.

Excluded: 53 of 80 results-posted records. Reasons: no albuminuria/proteinuria primary (glycaemia, potassium, eGFR/iGFR, kidney or CV composites, hemodynamics, AKI, LVMI, BP);
active-comparator or dose-comparison only (NCT00907374, NCT00296374, NCT00573430, NCT00555217, NCT02682563, NCT02911792); crossover (NCT01302899);
non-drug (exercise NCT01036490, diet, education, transport); non-DKD population (NCT03190694 non-diabetic, NCT00296400, NCT05748925 LN, transplant, dialysis, contrast).

| # | results posted | NCT | drug | n enrolled | note |
|---|---|---|---|---|---|
| 1 | 2010-09-14 | NCT00421733 | paricalcitol | 281 |  |
| 2 | 2011-10-21 | NCT00324675 | rosiglitazone | 28 |  |
| 3 | 2013-09-27 | NCT00552409 | cholecalciferol | 22 |  |
| 4 | 2015-10-21 | NCT01712061 | PF-04634817 | 226 |  |
| 5 | 2016-05-12 | NCT00108485 | ER niacin | 9 | n 9 |
| 6 | 2017-03-31 | NCT01265563 | N-acetylcysteine / silymarin | 108 | factorial; each active arm vs placebo-placebo |
| 7 | 2017-07-02 | NCT01683409 | baricitinib | 130 |  |
| 8 | 2017-08-15 | NCT01774981 | LY3016859 | 60 | Part B only (proteinuria primary) |
| 9 | 2018-03-23 | NCT00130208 | sulodexide | 1056 | primary is responder counts; drops at extraction if no ratio |
| 10 | 2018-10-16 | NCT01214356 | cholecalciferol | 54 | same molecule as NCT00552409 (C0 exists) |
| 11 | 2018-11-15 | NCT00672451 | rhubarb extract | 8 | n 8 |
| 12 | 2019-03-12 | NCT01200394 | PF-00489791 | 256 |  |
| 13 | 2019-06-25 | NCT01752985 | BMS-813160 | 319 |  |
| 14 | 2021-05-04 | NCT01874431 | finerenone (ARTS-DN) | 823 |  |
| 15 | 2022-06-29 | NCT03804879 | nidufexor | 83 |  |
| 16 | 2022-08-01 | NCT03449199 | TMX-049 | 130 |  |
| 17 | 2022-09-15 | NCT03217591 | praliciguat (IW-1973) | 156 | UACR is 2nd primary |
| 18 | 2023-05-17 | NCT02251431 | exenatide ER | 57 | ACR one of a primary biomarker panel; manual add |
| 19 | 2023-12-06 | NCT04419467 | CSL346 (anti-VEGF-B) | 114 |  |
| 20 | 2023-12-26 | NCT04492722 | AZD5718 (+dapagliflozin) | 613 | placebo + dapagliflozin control |
| 21 | 2024-07-10 | NCT04170543 | MEDI3506 (+dapagliflozin) | 609 |  |
| 22 | 2024-07-23 | NCT04750577 | BI 685509 (avenciguat) | 243 |  |
| 23 | 2024-08-29 | NCT05182840 | BI 690517 (vicadrostat) +/- empagliflozin | 714 | treatment-period arms vs their own placebo |
| 24 | 2024-09-04 | NCT04736628 | avenciguat | 261 | same molecule as NCT04750577 (C0 exists). ERRATUM round 198: record excludes diabetic kidney disease (non-diabetic CKD); kept in the primary as pre-registered, removed in sensitivity D1-S (DEVIATIONS-G4.md) |
| 25 | 2024-11-19 | NCT04595370 | AZD9977 + dapagliflozin | 153 | manual add: dapagliflozin-only arm = background control |
| 26 | 2025-01-17 | NCT04515849 | cotadutide | 248 | semaglutide active arm not used |
| 27 | 2025-02-28 | NCT02010242 | setanaxib (GKT137831) | 136 |  |
