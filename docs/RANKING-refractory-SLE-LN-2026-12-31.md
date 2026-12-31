# Ranking of approved and late-stage drugs for refractory SLE / lupus nephritis

2026-12-31. Requested by T. Open published data only. **Relative rankings only — no absolute effect
sizes, no response rates, no trial sizes** (ledger R-20261209-1). Built from the frozen corpus in
`experiments/lumen-bench/` plus the round-426 test beds (BQ31, BQ32, BQ33).

*Research and simulation only. Not clinical guidance. Nothing here is a treatment recommendation.*

---

## 0. Read this before the table

**LUMEN's shipped forecaster cannot rank drugs, and I verified that rather than assuming it.**
`lumen forecast` returns the identical pooled prior (log OR 0.34, OR 1.41) for anifrolumab,
obinutuzumab and voclosporin alike. That is by design — round 116 settled that molecule/target
anchoring is 31% worse than the pooled mean. Any ranking must therefore come from the observed
corpus, not from the model.

**The corpus barely supports a ranking either.** BQ31 (pre-registered, `experiments/bq31-refractory-ranking/`):
across LN renal response, SRI-4 and BICLA, **2 of 846 molecule pairs** have non-overlapping 95%
bootstrap rank intervals. A 1..N league table over this evidence would be noise. So this document
gives **tiers**, and the tier boundaries are the only thing the data supports.

**What the corpus does support is a sign test per molecule.** 11 of 45 molecules separate from the
pooled corpus mean at |z| > 1.96. BQ33 (pre-registered before outcome ascertainment) asked whether
that separation tracked what subsequently happened to each programme: concordance **9/10**
(binomial p 0.0215) against **7/30** for non-separated molecules; positive separation gave a 0.60
precision for "approved or positive phase 3" against a 0.111 corpus base rate (Fisher p 0.0065).
Verdict by the pre-registered rule: **SUPPORTED, Emerging.** Caveat I declared *before* running it and
will not now soften: development outcome is **not** independent of the corpus, because a sponsor
reads its own phase 2 and decides whether to continue. So this shows the statistic recovers the
field's own judgement, not that it predicts clinical truth. The blind-only subset was 5/6, p 0.22.

**The assumption under the whole document, which open data cannot test:** every arm in the corpus is
a *trial-eligible* SLE/LN population. Ranking for *refractory* patients requires the ordering to
carry across. The only open split is BLISS-LN (BQ10, r274, n 446), where relapsed patients respond
less well (RR 0.71) but the belimumab *gain* is undiminished. That is one trial, one drug. **Every
row below inherits this assumption.**

---

## 1. Tiers

### Tier 1 — positively separated from the corpus mean *and* approved

| Drug | Target | Where it separates | Trials it rests on | Evidence tier |
|---|---|---|---|---|
| **Obinutuzumab** | CD20 | largest relative effect in **all three** endpoint families; separated in SRI-4 and BICLA | NOBILITY (ph2 LN), REGENCY (ph3 LN), ALLEGORY (ph3 SLE, n 303, NEJM 2026) | **Supported** — approved LN 2025-10, SLE 2026-12 |
| **Voclosporin** | calcineurin | top of the LN table, separated | AURA-LV, AURORA-1, AURORA-2 | **Supported** — approved LN 2021 |
| **Belimumab** | BAFF | separated in SRI-4; **most replicated molecule in the corpus** (5 trials, 7 arms) | BLISS-52/76, BLISS-LN, BLISS-SC | **Supported** — approved SLE 2011, LN 2020 |

### Tier 2 — positive and replicated, but not separated, or pivotal data incomplete

| Drug | Target | Status | Trials | Evidence tier |
|---|---|---|---|---|
| **Anifrolumab** | IFNAR | approved in SLE; LN pivotal (IRIS) still active | TULIP-1/2, IRIS (NCT05138133), LAVENDER (ph3 cutaneous, positive 2026-12) | Supported in SLE, **untested in LN** |
| **Deucravacitinib** | TYK2 | positively separated in both SLE tables; met primary in **1 of 2** phase 3 SLE trials (Nov 2026) | PAISLEY ph2, two ph3 | **Emerging** — coded PENDING in BQ33 as genuinely ambiguous |
| **Dapirolizumab** | CD40L | positive phase 3, second ongoing | PHOENYCS GO, PHOENYCS FLY | Emerging |
| **Litifilimab / enpatoran / cenerimod** | BDCA2 / TLR7-8 / S1P1 | active phase 3, no pivotal read-out | TOPAZ, WILLOW, OPUS | **Hypothetical for ranking** — phase 2 only |

### Tier 3 — the refractory-specific evidence, which the corpus cannot rank

CD19 and BCMA/CD19 CAR-T, and plasma-cell-directed agents (daratumumab), are **not in the corpus at
all**. Their evidence is single-arm, in genuinely refractory patients: 16 of 19 refractory LN
recipients responded, with 3 non-responders attributed to chronic damage (BQ9, r271/r275, Emerging
(weak)); CD19-class relapse 3 of 35 (BQ12, r283). This is the **only** tier whose evidence was
actually generated in refractory patients — and it has **no controlled comparison**, so it cannot be
ranked against Tiers 1–2 on open data. Treating it as "best" or "worst" would both be unsupported.

### Not ranked / negatively separated

Secukinumab (IL-17A), ALXN2050 (factor D), acazicolcept, lulizumab, efavaleukin and vobarilizumab
separated **negatively** and all six programmes have stopped. PF-04236921 (IL-6) separated
*positively* in BICLA and stopped anyway — the single discordant case in BQ33, and the honest
reminder that this statistic is not a prediction.

---

## 2. What would have to be true for each to be the best option in refractory disease

- **Obinutuzumab** — if refractory non-response is driven by **CD20-positive B-cell replenishment**
  of a short-lived autoantibody-producing pool. This is now the better-supported mechanism: the
  external Cell 2026 study (PMID 43072371, BQ12) found lupus autoantibody plasma cells are
  short-lived and B-cell-replenished, and LUMEN's own S1R check (r286) showed its long-lived
  reservoir type *vanishes* at a 3× shorter plasma-cell lifespan. Deeper, repeated CD20 depletion
  follows from that.
- **Voclosporin** — if a large share of residual proteinuria in refractory patients is
  **podocyte/haemodynamic rather than immunological**. Round 112 found voclosporin is the reason the
  early-read-out carry-forward works at all, which is consistent with a fast non-immunological
  component. H-11 (proteinuria lags immunological remission) is the same idea and is unresolved.
- **Belimumab** — if the driver is **continuing B-cell survival signalling in relapsing disease**.
  BQ10 supports this narrowly: in BLISS-LN the belimumab gain was not smaller in relapsed patients.
- **CAR-T / plasma-cell-directed** — if refractoriness is a **reservoir requiring a full reset**
  (H-01). Note this is the assumption most undermined this year, by Cell 2026 and S1R above. If the
  reservoir is short-lived, CAR-T's advantage over repeated deep depletion shrinks.
- **A kidney-directed agent paired with systemic therapy** — if H-10's **both-or-neither switch** is
  real (a self-sustaining kidney-local myeloid/TGF-β loop, H-04). In simulation the pairing responds
  64/64 while either alone responds 0/64. **0 of 8 registered trials of complement, macrophage or
  TGF-β agents pair them with deep B-lineage therapy** (r239), so this is untested by construction.

---

## 3. Rankings that depend on assumptions open data cannot test — flagged, as asked

1. **Trial-eligible → refractory transfer.** Affects *every* row. Untestable: one open split exists.
2. **The S4 share** (kidney-local refractoriness). BQ6 underpowered (3 studies, n 36). The entire
   marker-enrichment case needs a share ≥ 0.25–0.3, which has never been measured. Affects any claim
   that a systemic-only drug is sufficient.
3. **The long-lived plasma-cell reservoir (H-01).** Not identifiable on open data (0 cohorts with ≥ 8
   per-patient titre curves). Decides Tier 3's standing, and the mechanism argument for obinutuzumab
   versus CAR-T rests on which way it goes.
4. **Damage form — threshold versus linear (H-03).** G11 UNINFORMATIVE (2 classifiable sources,
   n 259); a direct test needs ~2,000–4,000 patients (C11). Decides whether activity-gated or
   dose-sparing delivery is worth anything.
5. **Cure fraction after immune reset.** Unidentifiable from current-status data (n 23, CURE1–4);
   needs per-patient relapse times over ≥ 10 years.
6. **H-12, genetic support, now tested and not usable.** BQ32 found Spearman ρ −0.074 (SRI-4),
   +0.198 (BICLA), +0.116 (LN); the pre-registered prediction (ρ > +0.3) failed, and the only
   positive signal came from the two targets I had declared as a pre-registration leak. **Target
   genetic support is not a ranking input.** Descriptively, none of the 8 targets scoring ≥ 0.5 is
   the target of an approved SLE/LN drug; BAFF, CD20 and calcineurin all score ≈ 0.

---

## 4. One-line answer

On open data, **obinutuzumab is the best-supported single agent across both SLE and LN endpoints**,
and it is the one molecule whose corpus-level separation was subsequently confirmed by a new phase 3
and an approval. But the corpus cannot order it against voclosporin or belimumab, it says nothing
about refractory patients directly, and the only evidence generated *in* refractory patients
(CAR-T) sits outside the corpus with no control arm.

---

*Sources for development status: FDA/Roche release 2025-10-20 (LN) and 2026-12-04 (SLE); Healio
2026-12-04; AJMC 2026-11-25 (deucravacitinib); AstraZeneca 2026-12-22 (LAVENDER); ClinicalTrials.gov
active-trial sweep 2026-12-31, coded in `experiments/bq33-separation-validity/outcomes.tsv`.*
