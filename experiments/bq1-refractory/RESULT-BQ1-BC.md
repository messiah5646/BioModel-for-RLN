# RESULT-BQ1 parts B-C: per-patient classification of refractory LN after B-lineage therapy (round 243)

Run 2026-12-08 10:24-10:45 UTC. PREREG-BQ1 f7b1084 (08:45:52; >= 1 h). Sources: G13 queries 1-5 (hits/screen in
experiments/g13-discordance/) + q6/q7 (hits-partB.txt, 7c-commit before screening). Label ceiling Emerging.

## Screening of q6/q7 (44 new PMIDs, abstracts)
Mostly reviews, guidelines, RCTs with group means (32755035 CALIBRATE, 39762087 real-world belimumab vs telitacicept), non-B-lineage
series (tacrolimus 30805542, 24052913; abatacept 37650922; bortezomib 31865857 - not in the PREREG therapy list). Per-patient
rituximab series exist but are not open (27084027 n 7; 26762196 n 17; 27242250) -> not extractable here (blocked: no open full text).

## Eligible patients (>= 2 post-therapy points of BOTH serology and proteinuria, printed in open text)
| Source | Patient | Therapy | s (serology ratio, last >= 3 mo) | q (proteinuria ratio) | Rule class |
|---|---|---|---|---|---|
| 41266084 | 1 | CD19 CAR-T | anti-dsDNA ~2000 -> < 50 IU/ml (s < 0.03) | UPCR ~8000 -> 2779 (6 mo), 3274 mg/g (12 mo): q 0.35-0.41 | concordant responder (relative rule) |
| 42711699 | 1 | CD19 CAR-NK | anti-dsDNA -53% (s 0.47, 7 mo) | 8944 -> 948 mg/24h (q 0.11), normal at 20 mo | concordant responder |
| 39935484 | P1 | RTX + daratumumab | anti-dsDNA 3.6 IU/ml (negative) | 4.9 -> 2.6 g/day, 2 points to 2 y (q 0.53) | discordant -> S2 (chronicity index 4; no activity biopsy after) |
| 39935484 | P2 | RTX + daratumumab | anti-dsDNA negative at 1 mo (later points in figure only) | -> 0.28 g/day | concordant responder (q baseline not printed: provisional) |
| 41541778 | P2, P3 | CD19/22 CAR-T | anti-dsDNA + -> - | resolved by 6 mo | concordant responders (2) |
n_assess (strict) = **6**.

Not eligible on printed data: 41612420 (BCMA-CD19 cCAR, 10 LN; per-patient series in figures/supplement only; P6 described as
serology cleared with persistent proteinuria from chronic damage), 37563241 (daratumumab, group means), abstract-only CAR series.

## Part C
M-track vs M-floor BIC needs >= 3 printed points per patient for both series: no eligible patient has them -> not run.
Rule-class note: patient 41266084 is discordant by the G13 absolute rule (UPCR >= 0.5) but a concordant responder by the BQ1
relative rule (q <= 0.5 of a nephrotic baseline). The two pre-registered rules disagree on the same patient; both are reported.

## Verdict (pre-registered): n_assess 6 < 10 -> **UNDERPOWERED**
Descriptive only: 5/6 concordant responders, 1/6 discordant (S2, chronic damage). No S1, S4 or S5 case identified.
Data needed: open per-patient serial serology + proteinuria (+ post-therapy biopsy activity) after deep B-lineage therapy;
the largest such source (41612420 supplement, 10 LN, 33 months) is the first thing to read at the PC (TODO).
