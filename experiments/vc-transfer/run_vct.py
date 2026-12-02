"""VC-T (round 186): cross-disease transfer for a lupus post-therapy cell-state predictor, scored under PREREG-VCT.md.

Input: work/vct_units.npz written by prep_vct.py (real) or built here (synthetic).
  python3 -I run_vct.py --synthetic pos|neg   S6 positive / negative control (no real data read)
  python3 -I run_vct.py                       real run (>= 1 h after PREREG af4d7d6, rule 12b)

Unit table columns: source, patient, tp ('pre'|'post'), ctype, dt (days, post only), group ('lupus'|'transfer'),
pair (int; a post unit's pair id, so one patient can have several post visits). X: (units x 2000) log1p CP10k.
R: (units x NBOOT x 2000) cell-bootstrap replicates (training only).
"""
import os, sys, json, argparse, time
import numpy as np, pandas as pd
import torch, torch.nn as nn
from sklearn.decomposition import PCA

ROOT = os.path.dirname(os.path.abspath(__file__)); W = os.path.join(ROOT, 'work')
NPC = 50; SEEDS = 5; EPOCH_GRID = (50, 100, 200); FT_EPOCHS = 50; FIXED_EPOCHS = 50;  # A3: VC-1 inner LOPO chose 50 in 11/11 folds; no inner tuning
 NBOOT_USE = 20; BOOT_B = 2000
CTYPES = ['CD4 T', 'CD8 T', 'other T', 'NK', 'B', 'plasma', 'cMono', 'ncMono', 'DC']
torch.set_num_threads(2)


# ------------------------------------------------------------------ synthetic data (S6)
def synthetic(kind, seed=186):
    """Lupus sources A(11) B(7) C(5); transfer T(35). Genes 300 (small for speed), 9 types.
    Pre = type mean + patient effect. Post = pre + type delta + response along program v scaled by the patient's
    baseline score on program w (a baseline-dependent response that a population mean cannot copy).
    pos: transfer patients share the lupus response (delta and v,w) -> T2 should beat B2 by >= 10%.
    neg: transfer response uses independent random delta/v/w -> T2 should stay within 10% of B2."""
    r = np.random.default_rng(seed); G = 300
    mu = {c: r.normal(2, 1, G) for c in CTYPES}
    def resp():
        d = {c: r.normal(0, 0.15, G) for c in CTYPES}
        v = r.normal(0, 1, G); v /= np.linalg.norm(v); w = r.normal(0, 1, G); w /= np.linalg.norm(w)
        return d, v, w
    lup = resp(); tr = lup if kind == 'pos' else resp()
    rows, X, R = [], [], []
    def add(src, pid, group, rp, dts):
        pe = r.normal(0, 0.25, G); s = r.normal(0, 1)
        for c in CTYPES:
            pre = mu[c] + pe + s * rp[2] * 1.0 + r.normal(0, 0.05, G)
            rows.append((src, pid, 'pre', c, 0.0, group, -1)); X.append(pre)
            for k, dt in enumerate(dts):
                post = pre + rp[0][c] + 0.8 * s * rp[1] + r.normal(0, 0.05, G)
                rows.append((src, pid, 'post', c, dt, group, k)); X.append(post)
    for src, n, dt in (('A', 11, 90.0), ('B', 7, 130.0), ('C', 5, 90.0)):
        for i in range(n): add(src, f'{src}{i}', 'lupus', lup, [dt])
    for i in range(35): add('T', f'T{i}', 'transfer', tr, [28.0, 180.0])
    U = pd.DataFrame(rows, columns=['source', 'patient', 'tp', 'ctype', 'dt', 'group', 'pair'])
    X = np.vstack(X).astype(np.float32)
    R = X[:, None, :] + r.normal(0, 0.03, (len(X), 4, G)).astype(np.float32)
    return U, X, R


def load_real():
    z = np.load(os.path.join(W, 'vct_units.npz'), allow_pickle=True)
    U = pd.DataFrame(z['units'].tolist(), columns=list(z['cols']))
    U['dt'] = U.dt.astype(float); U['pair'] = U.pair.astype(int)
    return U, z['X'].astype(np.float32), z['R'].astype(np.float32)


# ------------------------------------------------------------------ helpers
def pairs_of(U, pats):
    """List of (pre_idx, post_idx) for scored (patient, ctype) pairs of the given patients."""
    S = U[U.patient.isin(pats)]
    pre = {(p, c): i for i, p, c in zip(S.index[S.tp == 'pre'], S.patient[S.tp == 'pre'], S.ctype[S.tp == 'pre'])}
    out = []
    for i, p, c in zip(S.index[S.tp == 'post'], S.patient[S.tp == 'post'], S.ctype[S.tp == 'post']):
        if (p, c) in pre: out.append((pre[(p, c)], i))
    return out


def baselines(U, X, train, test_pairs, src):
    """B0..B3 + B2all for the held-out patient's pairs. Training patients = lupus only."""
    Tr = [(a, b) for a, b in pairs_of(U, train)]
    by_ct_src, by_ct = {}, {}
    for a, b in Tr:
        c = U.ctype[a]; s = U.source[a]
        by_ct_src.setdefault((c, s), []).append((a, b)); by_ct.setdefault(c, []).append((a, b))
    out = {k: [] for k in ('B0', 'B1', 'B2', 'B2all', 'B3')}
    for a, b in test_pairs:
        c = U.ctype[a]; pre = X[a]
        P = by_ct_src.get((c, src)) or by_ct.get(c, [])
        Pa = by_ct.get(c, [])
        shift = np.mean([X[q] - X[p] for p, q in P], 0) if P else 0 * pre
        b2 = np.mean([X[q] for _, q in P], 0) if P else pre
        b2all = np.mean([X[q] for _, q in Pa], 0) if Pa else pre
        a_c = fit_a(U, X, train, c, src)
        out['B0'].append(pre); out['B1'].append(pre + shift); out['B2'].append(b2); out['B2all'].append(b2all)
        out['B3'].append(a_c * (pre + shift) + (1 - a_c) * b2)
    return out


_a_cache = {}
def fit_a(U, X, train, c, src):
    key = (tuple(sorted(train)), c, src)
    if key in _a_cache: return _a_cache[key]
    tp = [p for p in train if U.source[U.patient == p].iloc[0] == src]
    grid = np.round(np.arange(0, 1.0001, 0.05), 2); err = np.zeros(len(grid))
    if len(tp) < 3: _a_cache[key] = 0.0; return 0.0
    for h in tp:
        inner = [p for p in tp if p != h]
        P = [(a, b) for a, b in pairs_of(U, inner) if U.ctype[a] == c]
        T = [(a, b) for a, b in pairs_of(U, [h]) if U.ctype[a] == c]
        if not P or not T: continue
        sh = np.mean([X[q] - X[p] for p, q in P], 0); b2 = np.mean([X[q] for _, q in P], 0)
        for a, b in T:
            for k, g in enumerate(grid): err[k] += np.mean((g * (X[a] + sh) + (1 - g) * b2 - X[b]) ** 2)
    v = float(grid[int(np.argmin(err))]); _a_cache[key] = v; return v


class MLP(nn.Module):
    def __init__(s, d):
        super().__init__()
        s.f = nn.Sequential(nn.Linear(d, 128), nn.ReLU(), nn.Dropout(0.2), nn.Linear(128, 128), nn.ReLU(),
                            nn.Dropout(0.2), nn.Linear(128, NPC))
    def forward(s, x): return s.f(x)


def feats(U, a, b, srcs):
    oh_c = np.eye(len(CTYPES))[CTYPES.index(U.ctype[a])]
    oh_s = np.array([U.source[a] == s for s in srcs], float)
    return np.concatenate([oh_c, [U.dt[b] / 180.0], oh_s])


def build_xy(U, X, R, pairs, enc, srcs, rng):
    """Amendment A1: inputs = pre encoded by the PRE-PCA; target = (post - pre) projected on the DELTA-PCA basis."""
    pin, dpc = enc
    zs, dt, ff = [], [], []
    for a, b in pairs:
        f = feats(U, a, b, srcs); nb = R.shape[1]
        for k in range(min(NBOOT_USE, nb)):
            ra, rb = R[a, rng.integers(nb)], R[b, rng.integers(nb)]
            zs.append(ra); dt.append(rb - ra); ff.append(f)
    zs = pin.transform(np.vstack(zs)); dz = np.vstack(dt) @ dpc.T
    return zs.astype(np.float32), dz.astype(np.float32), np.vstack(ff).astype(np.float32)


def train(net, zs, dz, f, comps, epochs, lr=1e-3, seed=0):
    torch.manual_seed(seed)
    opt = torch.optim.Adam(net.parameters(), lr=lr, weight_decay=1e-3)
    Zs, Dz, F = map(torch.from_numpy, (zs, dz, f)); Cm = torch.from_numpy(comps.astype(np.float32))
    inp = torch.cat([Zs, F], 1); n = len(inp)
    for ep in range(epochs):
        net.train()
        for idx in torch.randperm(n).split(256):
            d = net(inp[idx]); tgt = Dz[idx]
            loss = ((d - tgt) ** 2).mean() + 0.1 * (((d - tgt) @ Cm) ** 2).mean()
            opt.zero_grad(); loss.backward(); opt.step()
    return net


def predict(nets, U, X, enc, pairs, srcs):
    pin, dpc = enc
    zs = pin.transform(np.vstack([X[a] for a, _ in pairs])).astype(np.float32)
    f = np.vstack([feats(U, a, b, srcs) for a, b in pairs]).astype(np.float32)
    inp = torch.from_numpy(np.hstack([zs, f]))
    with torch.no_grad():
        d = np.mean([n.eval()(inp).numpy() for n in nets], 0)
    return [X[a] + d[i] @ dpc for i, (a, _) in enumerate(pairs)]


def make_enc(X, pairs):
    """A1: input encoder = PCA on the pre units of the training pairs; output basis = orthonormal PCA axes of the
    training deltas (post - pre), uncentred, so a zero latent means 'no change'."""
    pre = sorted({a for a, _ in pairs})
    pin = PCA(NPC, random_state=186).fit(X[pre])
    D = np.vstack([X[b] - X[a] for a, b in pairs])
    _, _, Vt = np.linalg.svd(D, full_matrices=False)
    return pin, Vt[:NPC]


def fit_T2(U, X, R, train_lupus, transfer_pats, srcs, use_transfer, tune, seeds=SEEDS):
    rng = np.random.default_rng(186)
    Pl = pairs_of(U, train_lupus); Pt = pairs_of(U, transfer_pats) if use_transfer else []
    pca = make_enc(X, Pl + Pt)
    epochs = FIXED_EPOCHS
    if tune:
        errs = {}
        for e in EPOCH_GRID:
            tot = 0.0
            for h in train_lupus:
                inner = [p for p in train_lupus if p != h]
                Ph = pairs_of(U, [h])
                if not Ph: continue
                nets = _stages(U, X, R, pairs_of(U, inner), Pt, make_enc(X, pairs_of(U, inner) + Pt), srcs, e, rng, seeds=1)
                pr = predict(nets, U, X, pca, Ph, srcs)
                tot += np.mean([np.mean((pr[i] - X[b]) ** 2) for i, (_, b) in enumerate(Ph)])
            errs[e] = tot
        epochs = min(errs, key=errs.get)
    return _stages(U, X, R, Pl, Pt, pca, srcs, epochs, rng, seeds), pca, epochs


def _stages(U, X, R, Pl, Pt, pca, srcs, epochs, rng, seeds):
    zs, zt, f = build_xy(U, X, R, Pl + Pt, pca, srcs, rng)
    zl, ztl, fl = build_xy(U, X, R, Pl, pca, srcs, rng)
    nets = []
    for s in range(seeds):
        net = train(MLP(NPC + f.shape[1]), zs, zt, f, pca[1], epochs, seed=s)
        if Pt: net = train(net, zl, ztl, fl, pca[1], FT_EPOCHS, lr=1e-4, seed=100 + s)
        nets.append(net)
    return nets


def T1(U, X, transfer_pats, test_pairs):
    Pt = pairs_of(U, transfer_pats); d = {}
    for c in CTYPES:
        per = {}
        for a, b in Pt:
            if U.ctype[a] == c: per.setdefault(U.patient[a], []).append(X[b] - X[a])
        if per: d[c] = np.mean([np.mean(v, 0) for v in per.values()], 0)
    return [X[a] + d.get(U.ctype[a], 0) for a, _ in test_pairs]


# ------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--synthetic', choices=['pos', 'neg']); ap.add_argument('--quick', action='store_true')
    a = ap.parse_args(); t0 = time.time()
    U, X, R = synthetic(a.synthetic) if a.synthetic else load_real()
    lup = sorted(U.patient[U.group == 'lupus'].unique()); trp = sorted(U.patient[U.group == 'transfer'].unique())
    srcs = sorted(U.source.unique())
    scored = [p for p in lup if len({U.ctype[x] for x, _ in pairs_of(U, [p])}) >= 3]
    n_tr = len([p for p in trp if pairs_of(U, [p])])
    under = len(scored) < 18 or n_tr < 15
    tune = False; seeds = 2 if a.quick else SEEDS  # A3
    rows = []
    for h in lup:
        Ph = pairs_of(U, [h])
        if not Ph: continue
        train_l = [p for p in lup if p != h]; src = U.source[U.patient == h].iloc[0]
        preds = baselines(U, X, train_l, Ph, src)
        preds['T1'] = T1(U, X, trp, Ph)
        nets, pca, ep = fit_T2(U, X, R, train_l, trp, srcs, True, tune, seeds); preds['T2'] = predict(nets, U, X, pca, Ph, srcs)
        nets0, pca0, ep0 = fit_T2(U, X, R, train_l, trp, srcs, False, tune, seeds); preds['T2noT'] = predict(nets0, U, X, pca0, Ph, srcs)
        for m, P in preds.items():
            for i, (pa, pb) in enumerate(Ph):
                rows.append(dict(patient=h, source=src, ctype=U.ctype[pa], dt=U.dt[pb], model=m,
                                 mse=float(np.mean((P[i] - X[pb]) ** 2)), epochs=ep, epochs_noT=ep0))
        print(h, f'{time.time() - t0:.0f}s', flush=True)
    D = pd.DataFrame(rows)
    per_pat = D.groupby(['model', 'patient']).mse.mean().unstack(0)   # equal weight over scored types
    means = per_pat.mean()
    triv = ['B0', 'B1', 'B2', 'B2all', 'B3']; best = means[triv].idxmin()
    rng = np.random.default_rng(186); n = len(per_pat); bs = []
    for _ in range(BOOT_B):
        i = rng.integers(n, size=n); bs.append(per_pat['T2'].values[i].mean() / per_pat[best].values[i].mean())
    lo, hi = np.percentile(bs, [2.5, 97.5])
    ratio = means['T2'] / means[best]; wins = int((per_pat['T2'] < per_pat[best]).sum())
    worst_loss = max(means['T2'] / means[t] for t in triv)
    if under: verdict = 'UNDERPOWERED'
    elif worst_loss >= 1.10: verdict = 'FAIL'
    elif ratio <= 0.90 and hi < 1.0 and wins > n / 2: verdict = 'PASS'
    else: verdict = 'INCONCLUSIVE'
    res = dict(mode=a.synthetic or 'real', quick=a.quick, n_lupus_scored=int(n), n_lupus_ge3types=len(scored),
               n_transfer_with_pair=n_tr, means={k: float(v) for k, v in means.items()}, strongest_trivial=best,
               T2_over_strongest=float(ratio), boot95=[float(lo), float(hi)], T2_wins=wins,
               T2_worst_ratio_vs_any_trivial=float(worst_loss), verdict=verdict,
               S1_T1_over_strongest=float(means['T1'] / means[best]), S2_T2_over_T2noT=float(means['T2'] / means['T2noT']),
               S3_by_source={s: {m: float(v) for m, v in D[D.source == s].groupby(['model', 'patient']).mse.mean().unstack(0).mean().items()} for s in D.source.unique()},
               runtime_s=round(time.time() - t0))
    tag = f"_synthetic{a.synthetic}{'_quick' if a.quick else ''}" if a.synthetic else ''
    out = os.path.join(ROOT, f'vct_result{tag}.json')
    if not a.synthetic and os.path.exists(out): sys.exit('write-once: ' + out + ' exists')
    D.to_csv(os.path.join(ROOT, f'vct_per_unit{tag}.csv'), index=False)
    sys.path.insert(0, os.path.join(ROOT, '..', '..', 'scripts', 'provenance'))
    try:
        import stamp; res = stamp.stamp(res, prereg='experiments/vc-transfer/PREREG-VCT.md')
    except Exception as e: res['stamp_error'] = repr(e)
    json.dump(res, open(out, 'w'), indent=1); print(json.dumps({k: res[k] for k in ('verdict', 'means', 'T2_over_strongest', 'boot95', 'T2_wins')}, indent=1))


if __name__ == '__main__':
    main()
