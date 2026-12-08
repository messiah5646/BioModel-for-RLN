"""Round 273 post-hoc synthesis (Hypothetical): joint grid posterior over u = S2+S4 (non-responsive share) and
f = S1 fraction among active types, from three rescue classes already harvested (BQ8, BQ9, anti-CD20 comparator).
Model rates from bq2_result.json (cd19_depletion@80: S1 0.4375, S5 0.8906; plasma_targeting@80 = 1.0 in S1/S5).
Flat priors. No new outcome data."""
import json, pathlib, numpy as np
from scipy.stats import binom, norm
HERE = pathlib.Path(__file__).resolve().parent
u = np.linspace(0, 0.8, 401)[:, None]; f = np.linspace(0, 1, 201)[None, :]
cd20 = (1-u)*(f*0.4375 + (1-f)*0.8906); full = (1-u)*np.ones_like(f)
lg = lambda p: np.log(np.clip(p, 1e-9, 1-1e-9)/(1-np.clip(p, 1e-9, 1-1e-9)))
se_cd20 = (lg(0.86)-lg(0.51))/(2*1.96)                       # comparator CI on logit scale (PMID 42806593)
def post(use_cart=True, use_pc=True):
    L = norm.logpdf(lg(cd20), lg(0.70), se_cd20)
    if use_pc: L = L + binom.logpmf(20, 23, full)
    if use_cart: L = L + binom.logpmf(16, 19, full)
    P = np.exp(L - L.max()); return P/P.sum()
def summ(P):
    pu = P.sum(1); pf = P.sum(0); cu = np.cumsum(pu); cf = np.cumsum(pf); uu, ff = u[:, 0], f[0]
    q = lambda c, x, a: float(x[np.searchsorted(c, a)])
    return dict(u_med=q(cu, uu, .5), u_lo=q(cu, uu, .025), u_hi=q(cu, uu, .975), P_u_lt_023=float(pu[uu < 0.23].sum()),
                P_u_gt_036=float(pu[uu > 0.36].sum()), f_med=q(cf, ff, .5), f_lo=q(cf, ff, .025), f_hi=q(cf, ff, .975),
                P_f_gt_05=float(pf[ff > 0.5].sum()))
res = {"all_three": summ(post()), "no_cart (r268 inputs)": summ(post(use_cart=False)), "no_pc": summ(post(use_pc=False))}
for k, v in res.items(): print(k, {a: round(b, 3) for a, b in v.items()})
(HERE / "joint_u_f.json").write_text(json.dumps(res, indent=1))
