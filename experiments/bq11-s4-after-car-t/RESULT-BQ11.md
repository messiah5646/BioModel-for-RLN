# RESULT-BQ11: kidney activity after CAR-T (round 278)

**Timing:** 12b-timed for new sources. PREREG 34c2d75 was committed at 01:24:34 UTC; the first search ran at 02:26:40 UTC. The only usable source (41612420) had been read before the PREREG, and that was declared in it.

**Screen:** 48 unique PMIDs (q2's single hit was inside q1). No unseen source reports per-patient repeat kidney biopsies after CAR-T. Per-paper decisions are in screen.tsv.

**Data:** 41612420, BCMA-CD19 CAR-T, 9 repeat biopsies about 1 year after infusion.
- Table 1 ("LN stage (1 year after cCAR treatment)") lists an active-and-chronic ISN/RPS class, IV-G(A/C) or III(A/C), for 8 of 9 biopsied patients. All of them had a complete renal response.
- The text says: "disappearance of cellular crescents, reduced mesangial and endothelial cell proliferation", "clearance of immune-complex deposits". That is reduced activity, not necessarily none.

**Verdict (pre-registered rule): UNDERPOWERED** (n 9 < 15; 0 unseen sources).
- Primary coding (Table 1): 8/9 events, 0.89 (0.52-1.00).
- Text-based coding: 0/9, upper bound 0.34.
- Neither coding reaches the rule. The two codings disagree completely, so the source cannot be coded reliably.

**What it shows (Hypothetical):**
- If the Table 1 column is truly post-treatment, 8 of 9 complete renal responders still carried active-class lesions 1 year after CAR-T while B-cell-depleted and serologically quiet.
- Then histological "activity" persists in clinical responders. A biopsy activity label cannot identify LUMEN's S4 type, which is defined by clinical non-response.
- BQ11's event definition therefore does not map cleanly onto S4. This is a design flaw that the audit should note. It only becomes visible with real biopsies.
- It also weakens activity-marker enrichment (BQ4/D3) as a way to select responders, because active-class lesions would not predict non-response.

**Decision changed:**
- None formal.
- BQ11 is parked. Its re-open condition is a post-CAR-T series of 15 or more biopsies with per-patient activity index AND clinical response, so that S4 = active AND non-responding.
- r277's prediction (S4 SMALL) remains untested.
