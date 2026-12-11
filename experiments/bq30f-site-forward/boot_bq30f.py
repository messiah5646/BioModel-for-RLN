"""R-20261211-2: committed, seeded reproduction of the post hoc BQ30F bootstrap (round 376). Write-once stamped JSON."""
import importlib.util, io, contextlib, json, os, datetime, subprocess
import numpy as np
spec = importlib.util.spec_from_file_location('f', 'experiments/bq30f-site-forward/run_bq30f.py'); f = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(f)
b = f.b; T = sorted(b.trials('sri4_table.csv'), key=lambda t: (b.start_year(t[0]), t[0])); k = len(T); rows = []
for i in range(k - k // 2, k):
    tr = [t for t in T[:i] if b.start_year(t[0]) < b.start_year(T[i][0])]
    y = np.array([t[2] for t in tr]); v = np.array([t[3] for t in tr]); x = np.array([t[1] for t in tr])
    be, _, _ = b.dl_metareg(y, v, x); rows.append((T[i][2], T[i][3], f.pooled(y, v), be[0] + be[1] * T[i][1]))
R = np.array(rows); rng = np.random.default_rng(1); rs = []
for _ in range(2000):
    s = R[rng.integers(0, len(R), len(R))]; w = 1 / s[:, 1]
    rs.append((w * (s[:, 0] - s[:, 3]) ** 2).sum() / (w * (s[:, 0] - s[:, 2]) ** 2).sum())
rs = np.array(rs)
out = {"median": round(float(np.median(rs)), 3), "ci95": [round(float(x), 3) for x in np.percentile(rs, [2.5, 97.5])],
       "P_ratio_le_0.90": round(float(np.mean(rs <= 0.9)), 2), "B": 2000, "seed": 1, "held_out": len(R),
       "run_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
       "git_head": subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], text=True).strip()}
p = 'experiments/bq30f-site-forward/boot_bq30f_result.json'
if os.path.exists(p): raise SystemExit("write-once: " + p + " exists")
json.dump(out, open(p, 'w'), indent=1); print(out)
