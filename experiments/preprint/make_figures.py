"""Preprint figures (round 179, F2). Reads committed result files only; computes nothing new.

Fig 1: forecast error (IV-weighted MSE on log OR) by model, LN vs SLE, leave-one-trial-out and time-forward.
  sources: experiments/lumen-bench/result86.txt (r86 LN, anchored arms),
           experiments/lumen-bench/sle/p3_result.json (r116 SLE, anchored arms, primary),
           experiments/lumen-bench/timeforward/rt1_result.json (r127 RT-1 secondary S3, all arms).
Fig 2: ILLUMINATE placebo whole-blood IFN6, baseline vs week 52 (r117).
  source: experiments/ifn-setpoint/illuminate/out/per_patient.csv (placebo arms only).
Usage: python3 -I experiments/preprint/make_figures.py   (writes experiments/preprint/fig1_*.png, fig2_*.png)
"""
import json, re, csv, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.stats import spearmanr

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "experiments", "preprint")
P = lambda *a: os.path.join(ROOT, *a)
INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"
C_NULL, C_POOL, C_ANCH, C_CLASS = "#9c9c9c", "#257de0", "#f47230", "#00b894"

# ---- Fig 1 data ----
txt = open(P("experiments/lumen-bench/result86.txt")).read()
prim = txt.split("PRIMARY")[1].split("secondary")[0]
r86 = {k: float(v) for k, v in re.findall(r"(D\d): IV-MSE=([0-9.]+)", prim)}
n86 = int(re.search(r"anchor n= (\d+)", prim).group(1))
p3 = json.load(open(P("experiments/lumen-bench/sle/p3_result.json")))["SRI4_LOTO_primary_anchored"]
s3 = json.load(open(P("experiments/lumen-bench/timeforward/rt1_result.json")))["S3_all_arm"]

groups = [
    (f"LN, leave-one-trial-out\n(r86, {n86} anchored arms)", {"Null": r86["D0"], "Pooled": r86["D1"], "Mechanism class": r86["D2"], "Anchor": r86["D3"]}),
    (f"SLE, leave-one-trial-out\n(r116, {p3['n_trials']} trials)", {"Null": p3["D0"][0], "Pooled": p3["D1"][0], "Anchor": p3["D3"][0]}),
    (f"LN, time-forward\n(r127, {s3['LN']['n_trials']} trials)", {"Null": s3["LN"]["ivmse_M0"], "Pooled": s3["LN"]["ivmse_M1"], "Anchor": s3["LN"]["ivmse_M3"]}),
    (f"SLE, time-forward\n(r127, {s3['SLE']['n_trials']} trials)", {"Null": s3["SLE"]["ivmse_M0"], "Pooled": s3["SLE"]["ivmse_M1"], "Anchor": s3["SLE"]["ivmse_M3"]}),
]
colors = {"Null": C_NULL, "Pooled": C_POOL, "Mechanism class": C_CLASS, "Anchor": C_ANCH}
order = ["Null", "Pooled", "Mechanism class", "Anchor"]

fig, ax = plt.subplots(figsize=(9, 4.6), dpi=200)
w, x0, xt, seen = 0.2, 0.0, [], set()
for label, vals in groups:
    ks = [k for k in order if k in vals]
    xs = [x0 + i * (w + 0.03) for i in range(len(ks))]
    for x, k in zip(xs, ks):
        ax.bar(x, vals[k], w, color=colors[k], label=k if k not in seen else None, edgecolor="white", linewidth=1)
        ax.text(x, vals[k] + 0.006, f"{vals[k]:.3f}", ha="center", va="bottom", fontsize=7.5, color=INK)
        seen.add(k)
    xt.append((sum(xs) / len(xs), label))
    x0 = xs[-1] + 0.55
ax.set_xticks([a for a, _ in xt]); ax.set_xticklabels([b for _, b in xt], fontsize=8.5, color=INK)
ax.set_ylabel("IV-weighted MSE, log odds ratio (lower is better)", fontsize=9, color=INK)
ax.set_title("Fig. 1. Trial-level forecast error by model", fontsize=11, color=INK, loc="left")
for s in ("top", "right"): ax.spines[s].set_visible(False)
for s in ("left", "bottom"): ax.spines[s].set_color(INK2)
ax.tick_params(colors=INK2); ax.yaxis.grid(True, color=GRID); ax.set_axisbelow(True)
ax.set_ylim(0, 0.5); ax.legend(frameon=False, fontsize=8.5, ncol=4, loc="upper right")
fig.text(0.01, 0.005, "LN r86: anchor beat pooled but missed its pre-registered 10% margin over class. SLE r116: anchor 31% worse than pooled (FAIL).\n"
         "Time-forward (r127): anchor vs pooled within 1-5% (LN 1.3% better, SLE 4.6% worse); secondary analysis of a 12b-timed test. Pooled beats null in every panel.", fontsize=7, color=INK2)
fig.tight_layout(rect=(0, 0.06, 1, 1))
fig.savefig(os.path.join(OUT, "fig1_forecast_error_by_model.png")); plt.close(fig)

# ---- Fig 2 data ----
rows = [r for r in csv.DictReader(open(P("experiments/ifn-setpoint/illuminate/out/per_patient.csv")))
        if r["arm"].strip().lower().startswith("placebo") and r["baseline"] not in ("", "nan") and r["week52"] not in ("", "nan")]
names = {"GSE88885": "ILLUMINATE-1", "GSE88886": "ILLUMINATE-2"}
fig, ax = plt.subplots(figsize=(5.6, 5.2), dpi=200)
stats = []
for trial, col in (("GSE88885", C_POOL), ("GSE88886", C_ANCH)):
    xs = [float(r["baseline"]) for r in rows if r["trial"] == trial]
    ys = [float(r["week52"]) for r in rows if r["trial"] == trial]
    rho = spearmanr(xs, ys).correlation
    stats.append((trial, len(xs), rho))
    ax.scatter(xs, ys, s=22, color=col, edgecolor="white", linewidth=0.8, label=f"{names[trial]} placebo (n {len(xs)}, Spearman {rho:.2f})")
lo = min(min(float(r["baseline"]) for r in rows), min(float(r["week52"]) for r in rows)) - 0.2
hi = max(max(float(r["baseline"]) for r in rows), max(float(r["week52"]) for r in rows)) + 0.2
ax.plot([lo, hi], [lo, hi], color=INK2, lw=1, ls="--"); ax.text(hi, hi, " y = x", color=INK2, fontsize=7.5, va="bottom", ha="right")
ax.set_xlim(lo, hi); ax.set_ylim(lo, hi)
ax.set_xlabel("Whole-blood IFN6 score, baseline", fontsize=9, color=INK)
ax.set_ylabel("Whole-blood IFN6 score, week 52", fontsize=9, color=INK)
ax.set_title("Fig. 2. Blood interferon is a patient set point", fontsize=11, color=INK, loc="left")
for s in ("top", "right"): ax.spines[s].set_visible(False)
for s in ("left", "bottom"): ax.spines[s].set_color(INK2)
ax.tick_params(colors=INK2); ax.grid(True, color=GRID); ax.set_axisbelow(True)
ax.legend(frameon=False, fontsize=7.5, loc="upper left")
fig.tight_layout(); fig.savefig(os.path.join(OUT, "fig2_ifn_setpoint_placebo.png")); plt.close(fig)

print(json.dumps({"fig1": {g[0].replace("\n", " "): g[1] for g in groups},
                  "fig2": [{"trial": t, "n": n, "spearman": round(r, 3)} for t, n, r in stats]}, indent=1))
