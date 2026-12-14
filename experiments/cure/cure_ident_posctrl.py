"""Round 173 positive control (descriptive, added after the primary run): does the cure_ident_sim machinery detect
a cure fraction when data are plentiful? Same functions, 11 -> 150 earlier and 12 -> 150 held-out patients,
follow-up U(6,30)/U(6,46) mo, pi 0.5, non-cured median 12 mo; Weibull k 0.5 matched on S(24). 100 sims each."""
import math, sys, pathlib, warnings
import numpy as np
warnings.filterwarnings("ignore")
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import cure_ident_sim as c

def run(truth, seed, n=150, nsim=100):
    rng = np.random.default_rng(seed); out = []
    for _ in range(nsim):
        t_tr = rng.uniform(6, 30, n); t_ho = rng.uniform(6, 46, n); t = np.r_[t_tr, t_ho]
        S = c.S_cure(t, truth[1], truth[2]) if truth[0] == "CURE" else c.S_weib(t, truth[1], truth[2])
        d = (rng.uniform(size=2 * n) > S).astype(int)
        out.append(c.cure_consistent(t_tr, d[:n], t_ho, d[n:]))
    return np.array(out).mean(0).round(3).tolist()

print("CURE pi0.5 m12 n150+150 [all, a, b]:", run(("CURE", 0.5, math.log(2) / 12), 1))
print("WEIB k0.5 matched     [all, a, b]:", run(("WEIB", 0.5, c.weib_matched(0.5, 12, 0.5)[0]), 2))
