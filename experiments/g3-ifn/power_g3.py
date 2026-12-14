"""G3 power pre-check per POWERCHECK-G3.md (commit c45973d). No outcomes used: stratum sizes only."""
import csv, json, sys, numpy as np
rng = np.random.default_rng(20261204)
rows = list(csv.DictReader(open(sys.argv[1])))
def lo(p): return np.log(p/(1-p))
def ex(x): return 1/(1+np.exp(-x))
P0 = 0.35
def power(rows, ratio=2.0, tau=0.2, nsim=5000):
    hi, lw = np.log(1.8), np.log(1.8) - np.log(ratio)
    hit = 0
    for _ in range(nsim):
        ys, vs = [], []
        for r in rows:
            d = rng.normal(0, tau)
            est = []; var = []
            for (n0, n1, lor) in ((int(r['pbo_high']), int(r['act_high']), hi + d/2), (int(r['pbo_low']), int(r['act_low']), lw - d/2)):
                a = rng.binomial(n1, ex(lo(P0)+lor)); c = rng.binomial(n0, P0)
                b, dd = n1-a, n0-c
                if min(a,b,c,dd) == 0: a,b,c,dd = a+.5,b+.5,c+.5,dd+.5
                est.append(np.log(a*dd/(b*c))); var.append(1/a+1/b+1/c+1/dd)
            ys.append(est[0]-est[1]); vs.append(var[0]+var[1])
        y, v = np.array(ys), np.array(vs); w = 1/v
        mu = (w*y).sum()/w.sum(); Q = (w*(y-mu)**2).sum(); k = len(y)
        t2 = max(0, (Q-(k-1))/(w.sum()-(w**2).sum()/w.sum())) if k > 1 else 0
        ws = 1/(v+t2); m = (ws*y).sum()/ws.sum(); se = ws.sum()**-0.5
        hit += abs(m/se) > 1.96
    return hit/nsim
sets = {"primary (5 printed/derived rows, ROSE excluded as approx)": [r for r in rows if not r['grade'].startswith('approx')],
        "plus ROSE (approx)": rows,
        "IFN-pathway drugs only (no belimumab, no ROSE)": [r for r in rows if r['drug']!='belimumab' and not r['grade'].startswith('approx')]}
out = {}
for name, rs in sets.items():
    out[name] = {"k": len(rs), "low_total": sum(int(r['pbo_low'])+int(r['act_low']) for r in rs),
                 "high_total": sum(int(r['pbo_high'])+int(r['act_high']) for r in rs),
                 "power_ratio2_tau0.2": power(rs, 2, .2), "power_ratio2_tau0": power(rs, 2, 0),
                 "power_ratio3_tau0.2": power(rs, 3, .2)}
R = lambda ph, pl, ah, al: {'pbo_high': ph, 'pbo_low': pl, 'act_high': ah, 'act_low': al}
# POST HOC sensitivities (added after the primary was seen, round 196; do not decide alone):
# one dose per trial (what a real PREREG must use): MUSE 300 mg, TULIP pooled 300 mg, sifalimumab 1200 mg, PAISLEY 3 mg, BLISS 10 mg/kg
one = [R(76, 26, 75, 24), R(302, 64, 298, 62), R(88, 20, 87, 20), R(65, 25, 76, 15), R(230, 43, 232, 49)]
rose = R(60, 19, 120, 39)
def ibero(fh, n_act): return R(round(83*fh), 83-round(83*fh), round(n_act*fh), n_act-round(n_act*fh))
post = {"single-dose 5 rows": one, "single-dose + ROSE + iberdomide 0.45 mg (IFN-high 50%, best case)": one + [rose, ibero(.5, 81)],
        "single-dose + ROSE + iberdomide 0.45 mg (IFN-high 70%)": one + [rose, ibero(.7, 81)],
        "all-arms + ROSE + iberdomide all arms (IFN-high 50%, best case upper bound)": rows + [ibero(.5, 205)]}
out["POST_HOC"] = {k: {"k": len(v), "power_ratio2_tau0.2": power(v, 2, .2)} for k, v in post.items()}
out["note"] = "iberdomide (NCT03161483) stratum sizes are in PMC9279852 supp004.pdf, unreachable (transfer cut at ~1.2 MB); bracketed at 50/70% IFN-high"
sys.path.insert(0, 'scripts/provenance'); sys.path.insert(0, '.')
from stamp import stamp
from lumen.provenance import write_once
write_once('experiments/g3-ifn/power_g3_result.json', stamp(out, prereg='experiments/g3-ifn/POWERCHECK-G3.md'))
json.dump(out, sys.stdout, indent=1)
