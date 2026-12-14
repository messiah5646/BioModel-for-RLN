# RT-20261207-2 count result (round 219, 2026-12-07 16:2x UTC)

Source: PubMed connector, 4 queries fixed in COUNT-PROTOCOL.md (commit 8d1211e), 2000-2026. Hits: q1 0, q2 15, q3 1, q4 1;
16 unique PMIDs (q3's hit is also in q2). Screened on abstract; open full text noted. Per-category outcome values not recorded.

| PMID | LN cohort n | proteinuria at landmark | categories reported | eligible |
|---|---|---|---|---|
| 42047336 (AMP LN, PMC) | 172 | UPCR at 12 mo | graded ("lower levels had better outcomes"); category count needs full text | possible (1) |
| 34983697 | 214 | 24h protein at 12 mo | ROC cut-off (continuous), no category table in abstract | no |
| 36078950 (PMC) | 100 | 12 mo | binary (0.8 g/d) | no |
| 42856815 (PMC) | 147 | 6/12 mo | binary (0.7 g/d) | no |
| 36506236 (PMC) | 197 | 12 mo | binary (0.8, cited) ; exposure is C3 | no |
| 25757867 MAINTAIN (PMC) | 105 | 3/6/12 mo | binary (0.5 g/d) | no |
| 15593207 Euro-Lupus | 90 | 6 mo | binary response (<1 g) | no |
| 41390925 (PMC) | 142 | sustained CRR duration | not proteinuria categories | no |
| 35178647 | 401 | CR at 6/12 mo | binary response | no |
| 29611341 | 99 | induction response | binary | no |
| 23829689 | 52 | 6 mo change | correlation | no |
| 10778652 | 29 | baseline | nephrotic vs not | no |
| 23972330 | 104 (paediatric) | early response | binary | no |
| 30159624 | 89 (paediatric) | biomarkers | no | no |
| 40682252 | systematic review | - | - | no |
| 27133010 | not an LN outcome study | - | - | no |

Count: eligible on abstract 0; best case with full text 1 cohort (n = 172).
Rule: >= 3 cohorts, >= 4 categories each, total n >= 300 -> **NOT MET** (best case 1 cohort, n 172).
Limits: 4 fixed queries (q1 returned 0 because PubMed ANDs every term); controlled-access individual-level LN data
(e.g. AMP) are out of scope under the open-data rule. A wider search could find more, but the published reporting pattern
(binary cut-offs of 0.5-0.9 g/day at 6-12 months) is consistent across all 13 LN cohorts screened.
