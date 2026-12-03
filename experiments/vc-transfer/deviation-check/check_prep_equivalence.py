"""R-20261203-2 (round 189): does any post-fetch edit to prep_vct.py change what the LUPUS (outcome) side produces?

Pre-fetch version = 460d2a9 (last prep_vct.py commit before the first VC-T fetch, 2026-12-02T12:24:11Z);
post-fetch edits: 80f7daf, 0d6dcfb, 13a5973, 8ca996f, 1054492, 3fec097. Compared with HEAD:
 1. AST equality of every lupus-path definition (3 lupus readers, mtx reader, annotate, MAP/L2C/EXCL/GROUP, constants).
 2. Shared pass1/pass2 run on one synthetic lupus-style source (scalar patient/tp/dt per chunk, as the lupus readers
    yield; 3 patients x 2 visits x 2 chunks, 6 labels incl. unmapped NaN, seed 186): pass-1 sums, cell counts, unit keys
    and the full pass-2 Poisson-bootstrap replicates (RNG stream) must be byte-identical.
No real data are read. celltypist/anndata/scanpy are stubbed (annotate is replaced by a fixed label vector in both).
Usage: python3 -I check_prep_equivalence.py   (from anywhere inside the repo)
"""
import ast, hashlib, importlib.util, json, os, subprocess, sys, tempfile, pathlib
import numpy as np, scipy.sparse as sp

PRE, POST = '460d2a9', 'HEAD'
F = 'experiments/vc-transfer/prep_vct.py'
top = subprocess.check_output(['git', 'rev-parse', '--show-toplevel'], text=True).strip()
here = pathlib.Path(top) / 'experiments/vc-transfer/deviation-check'
sys.path.insert(0, str(pathlib.Path(top) / 'scripts/provenance')); sys.path.insert(0, top)
from stamp import stamp
from lumen.provenance import write_once

tmp = pathlib.Path(tempfile.mkdtemp())
for d in ['old', 'new', 'stubs/celltypist', 'stubs/anndata', 'stubs/scanpy']: (tmp / d).mkdir(parents=True)
(tmp / 'old/prep_vct.py').write_text(subprocess.check_output(['git', '-C', top, 'show', f'{PRE}:{F}'], text=True))
(tmp / 'new/prep_vct.py').write_text(subprocess.check_output(['git', '-C', top, 'show', f'{POST}:{F}'], text=True))
(tmp / 'stubs/celltypist/__init__.py').write_text(''); (tmp / 'stubs/celltypist/models.py').write_text('class Model: pass\n')
(tmp / 'stubs/anndata/__init__.py').write_text('class AnnData: pass\n'); (tmp / 'stubs/scanpy/__init__.py').write_text('')
sys.path.insert(0, str(tmp / 'stubs'))

# 1. AST equality
def defs(p):
    d = {}
    for n in ast.parse(open(p).read()).body:
        if isinstance(n, ast.FunctionDef): d[n.name] = ast.dump(n)
        elif isinstance(n, ast.Assign): d['=' + ','.join(ast.unparse(x) for x in n.targets)] = ast.dump(n.value)
    return d
o, n = defs(tmp / 'old/prep_vct.py'), defs(tmp / 'new/prep_vct.py')
LUPUS = ['r_a319', 'r_gse263931', 'r_gse304878', 'read_mtx_triplet', 'annotate', '=MAP', '=L2C', '=EXCL', '=GROUP',
         '=MIN_CELLS', '=NHVG', '=NBOOT', '=CHUNK']
ast_eq = {k: (k in o and o.get(k) == n.get(k)) for k in LUPUS}
changed = sorted(k for k in set(o) | set(n) if o.get(k) != n.get(k))

# 2. shared pass1/pass2 on a synthetic lupus-style source
rng0 = np.random.default_rng(7); G = 300; sym = np.array([f'G{i}' for i in range(G)])
CT = np.array(['CD4 T', 'B', 'cMono', 'NK', 'plasma', np.nan], object); chunks = []
for p in ['P1', 'P2', 'P3']:
    for tp, dt in [('pre', 0.0), ('post', 90.0)]:
        for _ in range(2):
            k = int(rng0.integers(200, 600)); M = sp.random(k, G, density=0.1, random_state=rng0, format='csr') * 10
            M.data = np.round(M.data); chunks.append((p, tp, dt, M.tocsr(), CT[rng0.integers(0, len(CT), k)]))
genes = list(sym[rng0.choice(G, 50, replace=False)])
out = {}
for tag in ['old', 'new']:
    spec = importlib.util.spec_from_file_location('prep_' + tag, tmp / tag / 'prep_vct.py')
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); lab = {}
    def reader():
        for (p, tp, dt, M, ct) in chunks: lab[id(M)] = ct; yield 'A319', p, tp, dt, M, sym
    m.READERS = {'A319': reader}; m.annotate = lambda M, s, model: lab[id(M)]; m.W = str(tmp / tag); m.print = lambda *a, **k: None
    m.pass1('A319', None); z = np.load(tmp / tag / 'p1_A319.npz', allow_pickle=True)
    reps = m.pass2('A319', None, genes, 186); ks = sorted(reps, key=str)
    out[tag] = dict(keys=[list(map(str, k)) for k in z['keys']], S_md5=hashlib.md5(z['S'].tobytes()).hexdigest(),
                    n=z['n'].tolist(), rep_keys=[list(map(str, k)) for k in ks],
                    rep_md5=hashlib.md5(b''.join(np.asarray(reps[k][0], np.float64).tobytes()
                                                 + np.asarray(reps[k][1], np.float64).tobytes() for k in ks)).hexdigest())
run_eq = {f: out['old'][f] == out['new'][f] for f in out['old']}
res = dict(check='R-20261203-2 prep_vct.py pre-fetch vs HEAD, lupus path', pre_fetch_commit=PRE,
           post_commit=subprocess.check_output(['git', '-C', top, 'rev-parse', '--short', 'HEAD'], text=True).strip(),
           ast_identical_lupus_defs=ast_eq, defs_changed=changed, n_synthetic_units=len(out['old']['keys']),
           pass1_S_md5={t: out[t]['S_md5'] for t in out}, pass2_rep_md5={t: out[t]['rep_md5'] for t in out},
           run_identical=run_eq, verdict='IDENTICAL' if all(ast_eq.values()) and all(run_eq.values()) else 'DIFFERS')
write_once(here / 'prep_equivalence_result.json', stamp(res, prereg='experiments/vc-transfer/PREREG-VCT.md'))
print(json.dumps({k: res[k] for k in ['verdict', 'run_identical', 'ast_identical_lupus_defs', 'defs_changed']}, indent=1))
