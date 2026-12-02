"""VC-T (round 186) data preparation: downloads are done by download_vct.sh (fetch.sh, after the 1-h mark); this
script reads them, annotates every cell with one frozen CellTypist model, and writes work/vct_units.npz for run_vct.py.
It scores nothing. Usage: python3 -I prep_vct.py [--source NAME ...]

Per source a reader yields (patient, tp, dt, counts csr cells x genes, gene symbols). Pass 1 per source: CellTypist
(Immune_All_Low.pkl, majority voting off) on log1p CP10k of each chunk, coarse type via MAP below, full-gene
raw-count sums per unit + cell counts. Then genes = intersection over sources (minus EXCL), HVGs = 2,000 most variable
across eligible PRE pseudobulks of all sources. Pass 2 per source: 20 Poisson(1) cell-bootstrap replicate sums per unit
on the HVGs (implementation of PREREG's cell bootstrap; Poisson weights let chunks be summed independently).
"""
import os, sys, re, gzip, glob, json, argparse, tarfile
import numpy as np, pandas as pd, scipy.sparse as sp, scipy.io as sio
import anndata as ad, scanpy as sc, celltypist
from celltypist import models

ROOT = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(ROOT, 'data'); W = os.path.join(ROOT, 'work')
os.makedirs(W, exist_ok=True)
MIN_CELLS = 30; NHVG = 2000; NBOOT = 20; CHUNK = 15000
EXCL = re.compile(r'^(MT-|RPL|RPS|HB[ABDEGMQZ]\d?$|HBA|HBB|XIST$|TSIX$|RPS4Y|DDX3Y$|UTY$|KDM5D$|EIF1AY$|USP9Y$|ZFY$|NLGN4Y$|TXLNGY$)')
MAP = {  # frozen before any data download (PREREG-VCT section 4); unlisted labels are dropped
    'CD4 T': ['Tcm/Naive helper T cells', 'Tem/Effector helper T cells', 'Tem/Effector helper T cells PD1+',
              'Regulatory T cells', 'Treg(diff)', 'Type 1 helper T cells', 'Type 17 helper T cells',
              'Follicular helper T cells', 'Memory CD4+ cytotoxic T cells'],
    'CD8 T': ['Tcm/Naive cytotoxic T cells', 'Tem/Temra cytotoxic T cells', 'Tem/Trm cytotoxic T cells',
              'Trm cytotoxic T cells', 'CD8a/a', 'CD8a/b(entry)'],
    'other T': ['MAIT cells', 'gamma-delta T cells', 'CRTAM+ gamma-delta T cells', 'Cycling gamma-delta T cells',
                'NKT cells', 'Cycling T cells', 'Double-negative thymocytes', 'T(agonist)'],
    'NK': ['CD16+ NK cells', 'CD16- NK cells', 'NK cells', 'Cycling NK cells', 'Transitional NK'],
    'B': ['B cells', 'Naive B cells', 'Memory B cells', 'Age-associated B cells', 'Transitional B cells',
          'Follicular B cells', 'Germinal center B cells', 'Proliferative germinal center B cells', 'Cycling B cells'],
    'plasma': ['Plasma cells', 'Plasmablasts'],
    'cMono': ['Classical monocytes', 'Monocytes', 'Cycling monocytes'],
    'ncMono': ['Non-classical monocytes'],
    'DC': ['DC', 'DC1', 'DC2', 'DC3', 'pDC', 'Migratory DCs', 'Transitional DC', 'Cycling DCs'],
}
L2C = {l: c for c, ls in MAP.items() for l in ls}


# ------------------------------------------------------------------ readers
def read_mtx_triplet(prefix):
    M = sio.mmread(prefix + 'matrix.mtx.gz').tocsr().T.tocsr()          # cells x genes
    feat = pd.read_csv(prefix + 'features.tsv.gz', sep='\t', header=None)
    keep = (feat[2] == 'Gene Expression').to_numpy() if feat.shape[1] > 2 else np.ones(len(feat), bool)
    return M[:, keep], feat[1].to_numpy()[keep].astype(str)


def r_a319():
    files = sorted(glob.glob(os.path.join(D, 'a319', '*.h5ad')))
    for fn in files:
        a = ad.read_h5ad(fn, backed='r')
        sym = a.raw.var['feature_name'].astype(str).to_numpy() if a.raw is not None else a.var['feature_name'].astype(str).to_numpy()
        X = a.raw.X if a.raw is not None else a.X
        o = a.obs[['donor_id', 'timepoint']].astype(str).reset_index(drop=True)
        for (p, t), idx in o.groupby(['donor_id', 'timepoint']).indices.items():
            if t not in ('Base', 'M3'): continue
            for s in range(0, len(idx), CHUNK):
                yield 'A319', 'A319_' + p, 'pre' if t == 'Base' else 'post', 0.0 if t == 'Base' else 90.0, \
                    sp.csr_matrix(X[np.sort(idx[s:s + CHUNK])]), sym


def r_gse263931():
    for m in sorted(glob.glob(os.path.join(D, 'gse263931', '*_pat*_matrix.mtx.gz'))):
        pre = m[:-len('matrix.mtx.gz')]; k = re.search(r'pat(\d+)_(pre|post)', m)
        M, sym = read_mtx_triplet(pre)
        yield 'GSE263931', 'CART19_' + k.group(1), k.group(2), 0.0 if k.group(2) == 'pre' else 130.0, M, sym


def r_gse304878():
    for m in sorted(glob.glob(os.path.join(D, 'gse304878', '*_matrix.mtx.gz'))):
        pre = m[:-len('matrix.mtx.gz')]; k = re.search(r'(PRE|POST)(\d+)_', m)
        M, sym = read_mtx_triplet(pre)
        yield 'GSE304878', 'BCMA19_' + k.group(2), k.group(1).lower(), 0.0 if k.group(1) == 'PRE' else 90.0, M, sym


def r_zuma1():
    T = {'Leukapheresis': ('pre', 0.0), '4wk_post_CAR_T': ('post', 28.0), '6mo_post_CAR_T': ('post', 180.0)}
    for f in sorted(glob.glob(os.path.join(D, 'gse290722', '*_rna.csv.gz'))):
        k = re.search(r'_(P\d+)_(.+)_rna\.csv\.gz$', os.path.basename(f))
        if k.group(2) not in T: continue
        df = pd.read_csv(f, index_col=0)
        # orientation decided by gene-like index (format check after download; see RESULT)
        genes_on_rows = df.index.astype(str).str.match(r'^[A-Z0-9][A-Za-z0-9.\-]+$').mean() > 0.9 and df.shape[0] > df.shape[1]
        M = sp.csr_matrix(df.T.values if genes_on_rows else df.values)
        sym = (df.index if genes_on_rows else df.columns).astype(str).to_numpy()
        tp, dt = T[k.group(2)]
        yield 'ZUMA1', 'ZUMA1_' + k.group(1), tp, dt, M, sym


def r_ms():
    """Streams the single 184M-entry PBMC mtx (cell-major order, checked) in blocks of CHUNK cells; yields per-cell
    patient / tp / dt arrays (memory-safe on 7 GB)."""
    pre = os.path.join(D, 'gse324824', 'GSE324824_PBMC_RNA_')
    feat = pd.read_csv(pre + 'features.tsv.gz', sep='\t', header=None)
    keepg = (feat[2] == 'Gene Expression').to_numpy() if feat.shape[1] > 2 else np.ones(len(feat), bool)
    sym = feat[1 if feat.shape[1] > 1 else 0].to_numpy()[keepg].astype(str); G = len(feat)  # MS file: symbols only
    bc = pd.read_csv(pre + 'barcodes.tsv.gz', header=None)[0].astype(str)
    meta = pd.read_csv(os.path.join(D, 'gse324824', 'GSE324824_PBMC_metadata_per_cell.csv.gz'))
    meta = meta.set_index(meta.columns[0]).reindex(bc)
    T = {'baseline': ('pre', 0.0), 'day 14': ('post', 14.0), 'month 6': ('post', 180.0)}
    tl = meta['timepoint'].astype(str).str.lower()
    tp = tl.map(lambda x: T.get(x, (None, np.nan))[0]).to_numpy(); dt = tl.map(lambda x: T.get(x, (None, np.nan))[1]).to_numpy()
    pid = ('MS_' + meta['patient'].astype(str)).to_numpy()
    buf = []; lo = 0
    def flush(rows, c0, c1):
        r = np.concatenate([b[0] for b in rows]); c = np.concatenate([b[1] for b in rows]); v = np.concatenate([b[2] for b in rows])
        M = sp.csr_matrix((v, (c - c0, r)), shape=(c1 - c0, G))[:, keepg]
        ok = np.array([t is not None for t in tp[c0:c1]])
        idx = np.where(ok)[0]
        return M[idx], pid[c0:c1][idx], tp[c0:c1][idx], dt[c0:c1][idx]
    it = pd.read_csv(pre + 'matrix.mtx.gz', sep=' ', comment='%', header=None, skiprows=2, chunksize=5_000_000,
                     dtype={0: np.int32, 1: np.int32, 2: np.float32})
    for ch in it:
        g = ch[0].to_numpy() - 1; c = ch[1].to_numpy() - 1; v = ch[2].to_numpy()
        while len(c):
            hi = lo + CHUNK; m = c < hi
            buf.append((g[m], c[m], v[m]))
            if m.all(): break
            M, p, t, d = flush(buf, lo, hi); buf = []; lo = hi
            if M.shape[0]: yield 'MS', p, t, d, M, sym
            g, c, v = g[~m], c[~m], v[~m]
    if buf:
        M, p, t, d = flush(buf, lo, len(bc))
        if M.shape[0]: yield 'MS', p, t, d, M, sym


OCRZ_H5 = os.path.join(D, 'gse316688', 'GSE316688_annotated_discovery.h5mu')
OCRZ_T = {'Baseline': ('pre', 0.0), 'Early': ('post', 14.0), 'Late': ('post', 180.0)}


def _cat(g):
    cats = np.array([x.decode() if isinstance(x, bytes) else x for x in g['categories'][:]], object)
    return cats[g['codes'][:]]


def ocrz_meta():
    import h5py
    f = h5py.File(OCRZ_H5, 'r'); o = f['obs']; R = f['mod']['RNA']
    donor = _cat(o['donor']); cond = _cat(o['condition']); lib = o['nCount_RNA'][:].astype(np.float64)
    sym = _cat(R['var']['gene_symbol']).astype(str)
    return f, R['layers']['counts'], donor, cond, lib, sym


def ocrz_gene_blocks(L, cols, bs=400):
    """Yield (col_ids, csc block cells x len(col_ids)) for the requested gene columns of the CSC counts layer."""
    indptr = L['indptr'][:]; n = int(L.attrs['shape'][0]); cols = np.sort(np.asarray(cols))
    for i in range(0, len(cols), bs):
        cc = cols[i:i + bs]; parts_d, parts_i, ptr = [], [], [0]
        for c in cc:
            a, b = indptr[c], indptr[c + 1]
            parts_d.append(L['data'][a:b].astype(np.float32)); parts_i.append(L['indices'][a:b].astype(np.int32)); ptr.append(ptr[-1] + (b - a))
        yield cc, sp.csc_matrix((np.concatenate(parts_d), np.concatenate(parts_i), np.array(ptr)), shape=(n, len(cc)))


def ocrz_labels(model):
    """CellTypist on the model's feature genes only, normalised with the full library (nCount_RNA); a dummy column
    holds the remaining counts so each row sums to 1e4 as CellTypist requires (dummy is not a model feature)."""
    out = os.path.join(W, 'ocrz_labels.npy')
    if os.path.exists(out): return np.load(out, allow_pickle=True)
    f, L, donor, cond, lib, sym = ocrz_meta()
    feats = set(model.features); cols = [i for i, g in enumerate(sym) if g in feats]
    blocks = [b for _, b in ocrz_gene_blocks(L, cols)]
    M = sp.hstack(blocks, format='csc'); del blocks  # stay CSC (memory); rows sliced per chunk
    gsym = sym[np.sort(cols)]
    lab = np.empty(M.shape[0], object)
    for s0 in range(0, M.shape[0], 20000):
        S = M[s0:s0 + 20000].tocsr().astype(np.float64); l = lib[s0:s0 + 20000]
        rest = np.maximum(l - np.asarray(S.sum(1)).ravel(), 0)
        S = sp.hstack([S, sp.csr_matrix(rest[:, None])], format='csr')
        S = sp.diags(1e4 / np.maximum(l, 1)) @ S; S.data = np.log1p(S.data)
        a = ad.AnnData(S.astype(np.float32), var=pd.DataFrame(index=pd.Index(list(gsym) + ['__rest__'])))
        a.var_names_make_unique()
        lab[s0:s0 + 20000] = celltypist.annotate(a, model=model, majority_voting=False).predicted_labels['predicted_labels'].astype(str).map(L2C).to_numpy()
        print('OCRZ annotate', s0, flush=True)
    np.save(out, lab); return lab


def ocrz_groups(lab, donor, cond):
    keys = {}
    for i, (d, c, t) in enumerate(zip(donor, cond, lab)):
        if t is None or (isinstance(t, float) and np.isnan(t)) or c not in OCRZ_T: continue
        tp, dt = OCRZ_T[c]; keys.setdefault(('OCRZ_' + d, tp, dt, t), []).append(i)
    return {k: np.array(v) for k, v in keys.items()}


def ocrz_pass1(model):
    f, L, donor, cond, lib, sym = ocrz_meta(); lab = ocrz_labels(model)
    grp = ocrz_groups(lab, donor, cond); keys = sorted(grp)
    G = sp.csr_matrix((np.ones(sum(len(grp[k]) for k in keys), np.float32),
                       (np.concatenate([grp[k] for k in keys]), np.concatenate([[j] * len(grp[k]) for j, k in enumerate(keys)]))),
                      shape=(len(lib), len(keys)))
    S = np.zeros((len(keys), len(sym)), np.float32)
    for cc, B in ocrz_gene_blocks(L, np.arange(len(sym))):
        S[:, cc] = (B.T @ G).T.toarray()
    np.savez_compressed(os.path.join(W, 'p1_OCRZ.npz'), keys=np.array(keys, dtype=object), syms=sym, S=S,
                        n=np.array([len(grp[k]) for k in keys]))


def ocrz_pass2(model, genes, seed):
    f, L, donor, cond, lib, sym = ocrz_meta(); lab = ocrz_labels(model)
    grp = ocrz_groups(lab, donor, cond); keys = sorted(grp); rng = np.random.default_rng(seed)
    col = pd.Series(range(len(sym)), index=sym); col = col[~col.index.duplicated()]; gi = col.reindex(genes).to_numpy()
    rows = np.concatenate([grp[k] for k in keys]); colj = np.concatenate([[j] * len(grp[k]) for j, k in enumerate(keys)])
    Wb = [sp.csr_matrix((rng.poisson(1.0, len(rows)).astype(np.float32), (rows, colj)), shape=(len(lib), len(keys))) for _ in range(NBOOT)]
    order = np.argsort(gi); R = np.zeros((len(keys), NBOOT, len(genes)), np.float32)
    for cc, B in ocrz_gene_blocks(L, gi[order]):
        pos = order[np.searchsorted(gi[order], cc)]
        for b in range(NBOOT): R[:, b, pos] = (B.T @ Wb[b]).T.toarray()
    Lb = np.vstack([Wb[b].T @ lib for b in range(NBOOT)]).T          # keys x NBOOT
    return {k: (R[j], Lb[j]) for j, k in enumerate(keys)}


READERS = {'A319': r_a319, 'GSE263931': r_gse263931, 'GSE304878': r_gse304878, 'ZUMA1': r_zuma1, 'MS': r_ms, 'OCRZ': None}
GROUP = {'A319': 'lupus', 'GSE263931': 'lupus', 'GSE304878': 'lupus', 'ZUMA1': 'transfer', 'MS': 'transfer', 'OCRZ': 'transfer'}


def cell_groups(p, tp, dt, ct):
    n = len(ct)
    P = np.full(n, p, object) if np.isscalar(p) else np.asarray(p, object)
    T = np.full(n, tp, object) if np.isscalar(tp) else np.asarray(tp, object)
    Dd = np.full(n, dt, float) if np.isscalar(dt) else np.asarray(dt, float)
    ok = pd.notna(ct)
    key = pd.Series(list(zip(P, T, Dd, ct)))[ok]
    return {k: np.asarray(v) for k, v in key.groupby(key.values).groups.items()} if ok.any() else {}


# ------------------------------------------------------------------ pass 1
def annotate(M, sym, model):
    a = ad.AnnData(M.astype(np.float32), var=pd.DataFrame(index=pd.Index(sym).astype(str)))
    a.var_names_make_unique(); sc.pp.normalize_total(a, target_sum=1e4); sc.pp.log1p(a)
    lab = celltypist.annotate(a, model=model, majority_voting=False).predicted_labels['predicted_labels'].astype(str)
    return lab.map(L2C).to_numpy()


def pass1(src, model):
    sums, ncell, syms = {}, {}, None
    for s, p, tp, dt, M, sym in READERS[src]():
        ct = annotate(M, sym, model)
        if syms is None: syms = sym
        assert list(sym) == list(syms), f'gene order differs within {src}'
        for k, idx in cell_groups(p, tp, dt, ct).items():
            v = np.asarray(M[idx].sum(0)).ravel()
            sums[k] = sums.get(k, 0) + v; ncell[k] = ncell.get(k, 0) + len(idx)
        print(src, p if np.isscalar(p) else len(set(p)), tp if np.isscalar(tp) else 'mixed', M.shape, flush=True)
    keys = sorted(sums)
    np.savez_compressed(os.path.join(W, f'p1_{src}.npz'), keys=np.array(keys, dtype=object), syms=syms,
                        S=np.vstack([sums[k] for k in keys]).astype(np.float32), n=np.array([ncell[k] for k in keys]))


def pass2(src, model, genes, seed):
    """Poisson-bootstrap replicate sums on the HVGs (re-reads and re-annotates; deterministic model)."""
    rng = np.random.default_rng(seed); reps = {}
    for s, p, tp, dt, M, sym in READERS[src]():
        ct = annotate(M, sym, model)
        col = pd.Series(range(len(sym)), index=sym); col = col[~col.index.duplicated()]
        gi = col.reindex(genes).to_numpy()
        Mg = M[:, gi]
        for k, idx in cell_groups(p, tp, dt, ct).items():
            Wt = rng.poisson(1.0, (NBOOT, len(idx))).astype(np.float32)
            lib = np.asarray(M[idx].sum(1)).ravel()
            r = np.vstack([np.asarray(Mg[idx].T @ Wt[b]).ravel() for b in range(NBOOT)])
            L = Wt @ lib
            prev = reps.get(k, (0, 0)); reps[k] = (prev[0] + r, prev[1] + L)
    return reps


def main():
    # ZUMA1 excluded: rna csv files carry no gene identifiers (format rule, FORMAT-CHECK.md)
    ap = argparse.ArgumentParser(); ap.add_argument('--source', nargs='*', default=[k for k in READERS if k != 'ZUMA1'])
    ap.add_argument('--stage', default='all')
    a = ap.parse_args()
    model = models.Model.load('Immune_All_Low.pkl')
    if a.stage in ('all', 'p1'):
        for s in a.source: ocrz_pass1(model) if s == 'OCRZ' else pass1(s, model)
    if a.stage in ('all', 'combine'):
        P = {s: np.load(os.path.join(W, f'p1_{s}.npz'), allow_pickle=True) for s in a.source}
        common = set.intersection(*[set(P[s]['syms']) for s in P]); common = sorted(g for g in common if not EXCL.match(g))
        rows, full, nc = [], [], []
        for s in P:
            syms = pd.Series(range(len(P[s]['syms'])), index=P[s]['syms']); syms = syms[~syms.index.duplicated()]
            gi = syms.reindex(common).to_numpy(); S = P[s]['S']
            lib = S.sum(1, keepdims=True)                                   # all-gene library per unit
            for k, v, n, l in zip(P[s]['keys'], S, P[s]['n'], lib):
                rows.append((s,) + tuple(k) + (GROUP[s],)); full.append(np.log1p(v[gi] / l[0] * 1e4)); nc.append(n)
        U = pd.DataFrame(rows, columns=['source', 'patient', 'tp', 'dt', 'ctype', 'group']); U['n'] = nc
        F = np.vstack(full); el = U.n >= MIN_CELLS
        hv = np.argsort(-F[(U.tp == 'pre') & el].var(0))[:NHVG]; genes = [common[i] for i in hv]
        U.to_csv(os.path.join(W, 'p1_units.csv'), index=False); json.dump(genes, open(os.path.join(W, 'hvg.json'), 'w'))
        np.save(os.path.join(W, 'p1_X.npy'), F[:, hv].astype(np.float32))
    if a.stage in ('all', 'p2'):
        U = pd.read_csv(os.path.join(W, 'p1_units.csv')); genes = json.load(open(os.path.join(W, 'hvg.json')))
        X = np.load(os.path.join(W, 'p1_X.npy'))
        R = np.zeros((len(U), NBOOT, len(genes)), np.float32)
        for si, s in enumerate(a.source):
            reps = ocrz_pass2(model, genes, 186 + si) if s == 'OCRZ' else pass2(s, model, genes, 186 + si)
            for i, r in U[U.source == s].iterrows():
                k = (r['patient'], r['tp'], float(r['dt']), r['ctype'])
                if k in reps: R[i] = np.log1p(reps[k][0] / np.maximum(reps[k][1], 1)[:, None] * 1e4)
        el = (U.n >= MIN_CELLS).to_numpy(); U = U[el].reset_index(drop=True); X = X[el]; R = R[el]
        post = U.tp == 'post'; U['pair'] = -1
        U.loc[post, 'pair'] = U[post].groupby(['patient', 'ctype']).cumcount()
        cols = ['source', 'patient', 'tp', 'ctype', 'dt', 'group', 'pair']
        np.savez_compressed(os.path.join(W, 'vct_units.npz'), units=U[cols].to_numpy(dtype=object), cols=np.array(cols),
                            X=X, R=R, genes=np.array(genes), n=U.n.to_numpy())
        print(U.groupby(['source', 'tp']).patient.nunique())


if __name__ == '__main__':
    main()
