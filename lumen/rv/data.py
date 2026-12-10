"""Corpus format for R2 pretraining: gene vocabulary, CSR shards, a streaming reader and the eval-donor lock.

Shard = one .npz holding a CSR matrix of log1p CP10k values with columns already in vocabulary order, plus per-cell
obs arrays (dataset, donor, ctype, tp, therapy). Shards are written once by `h5ad_to_shards` on a machine that can
reach the data hosts (Thomas's PC or Colab; the cloud shell's proxy blocks them, 2026-12-10) and then copied anywhere.

Eval lock: every donor who appears in any lupus evaluation set is listed in a lock file ("dataset:donor"). The reader
drops their cells from pretraining and counts the drop, so no evaluation patient's cells, pre or post, can shape the
encoder. This is the leakage rule for every RV test; a PREREG may add donors but never remove them.
"""
from __future__ import annotations
import hashlib, json, pathlib
import numpy as np
from scipy import sparse

OBS = ("dataset", "donor", "ctype", "tp", "therapy")


class GeneVocab:
    def __init__(self, genes):
        self.genes = list(dict.fromkeys(genes))
        self.index = {g: i for i, g in enumerate(self.genes)}

    def __len__(self):
        return len(self.genes)

    def align(self, genes):
        """Column map from a dataset's genes to vocab positions; -1 where the gene is not in the vocab."""
        return np.array([self.index.get(g, -1) for g in genes])

    def save(self, path):
        pathlib.Path(path).write_text(json.dumps(dict(genes=self.genes, md5=self.md5())))

    @classmethod
    def load(cls, path):
        return cls(json.loads(pathlib.Path(path).read_text())["genes"])

    def md5(self):
        return hashlib.md5("\n".join(self.genes).encode()).hexdigest()


def lognorm_rows(C, target=1e4):
    C = np.asarray(C, float)
    return np.log1p(C / np.maximum(C.sum(1, keepdims=True), 1) * target)


def write_shard(path, X, obs: dict):
    """X: (cells x vocab) log-normalised values, dense or scipy sparse. obs: per-cell arrays keyed by OBS."""
    X = sparse.csr_matrix(X, dtype=np.float32)
    n = X.shape[0]
    np.savez_compressed(path, data=X.data.astype(np.float16), indices=X.indices.astype(np.int32),
                        indptr=X.indptr.astype(np.int64), shape=np.array(X.shape),
                        **{f"obs_{k}": np.asarray(obs.get(k, [""] * n)).astype(str) for k in OBS})
    return path


def read_shard(path):
    """Returns (CSR matrix float32, obs dict). Densify per batch, never per shard (a shard x vocab is GBs)."""
    z = np.load(path, allow_pickle=False)
    X = sparse.csr_matrix((z["data"].astype(np.float32), z["indices"], z["indptr"]), shape=tuple(z["shape"]))
    return X, {k: z[f"obs_{k}"] for k in OBS}


def load_lock(path) -> set:
    """Lock entries are "dataset:donor" or "dataset:*" (every donor of that dataset)."""
    p = pathlib.Path(path)
    if not p.exists():
        raise FileNotFoundError(f"eval lock {path} not found")
    return set(json.loads(p.read_text())["donors"])


def locked(dataset, donor, lock) -> np.ndarray:
    """Boolean mask of cells whose donor is locked (exact entry or dataset wildcard)."""
    dataset, donor = np.asarray(dataset).astype(str), np.asarray(donor).astype(str)
    if not lock:
        return np.zeros(len(donor), bool)
    key = np.char.add(np.char.add(dataset, ":"), donor)
    wild = {e.split(":", 1)[0] for e in lock if e.endswith(":*")}
    return np.isin(key, list(lock)) | np.isin(dataset, list(wild))


def shard_reader(paths, batch_size=256, lock=frozenset(), seed=0, epochs=1, stats_out=None):
    """Yield (X, obs) batches across shards in a shuffled order. Locked donors are dropped; the drop is counted in
    stats_out['locked_cells'] when a dict is given."""
    r = np.random.default_rng(seed)
    paths = list(paths)
    for _ in range(epochs):
        for p in r.permutation(paths):
            X, obs = read_shard(p)
            keep = ~locked(obs["dataset"], obs["donor"], lock)
            if stats_out is not None:
                stats_out["locked_cells"] = stats_out.get("locked_cells", 0) + int((~keep).sum())
            idx = r.permutation(np.flatnonzero(keep))
            for s in range(0, len(idx), batch_size):
                j = idx[s:s + batch_size]
                yield X[j].toarray(), {k: v[j] for k, v in obs.items()}


def h5ad_to_shards(h5ad, out_dir, vocab: GeneVocab, dataset: str, obs_map: dict, cells_per_shard=20_000,
                   gene_col=None, counts_layer=None, lock=frozenset()):
    """Convert one .h5ad to vocab-aligned shards (needs `anndata`). obs_map maps OBS keys to the file's obs columns
    (e.g. {"donor": "donor_id", "ctype": "cell_type"}); missing keys become "". Raw counts are log-normalised; a
    matrix that is already non-integer is assumed log-normalised and recorded as such in the returned report.
    Locked donors are still written (they are needed for evaluation) but flagged in the report."""
    import anndata  # optional dependency
    ad = anndata.read_h5ad(h5ad, backed="r")
    genes = ad.var[gene_col].astype(str).tolist() if gene_col else list(map(str, ad.var_names))
    col = vocab.align(genes); ok = col >= 0
    out = pathlib.Path(out_dir); out.mkdir(parents=True, exist_ok=True)
    rep = dict(h5ad=str(h5ad), dataset=dataset, n_cells=int(ad.n_obs), genes_in_vocab=int(ok.sum()),
               genes_total=len(genes), shards=[], already_normalised=None, locked_cells=0)
    for s in range(0, ad.n_obs, cells_per_shard):
        sl = slice(s, min(s + cells_per_shard, ad.n_obs))
        M = ad.layers[counts_layer][sl] if counts_layer else ad.X[sl]
        M = sparse.csr_matrix(M, dtype=np.float64)
        integer = bool(np.allclose(M.data[:10000], np.round(M.data[:10000])))
        rep["already_normalised"] = not integer
        if integer:                                     # log1p CP10k, sparse
            lib = np.asarray(M.sum(1)).ravel(); lib[lib == 0] = 1
            M = sparse.diags(1e4 / lib) @ M; M.data = np.log1p(M.data)
        P = sparse.csr_matrix((np.ones(ok.sum()), (np.flatnonzero(ok), col[ok])), shape=(len(genes), len(vocab)))
        X = (M @ P).tocsr()
        obs = {k: (ad.obs[obs_map[k]].astype(str).values[sl] if k in obs_map else np.full(X.shape[0], ""))
               for k in OBS if k != "dataset"}
        obs["dataset"] = np.full(X.shape[0], dataset)
        rep["locked_cells"] += int(locked(obs["dataset"], obs["donor"], lock).sum())
        p = out / f"{dataset}_{s // cells_per_shard:05d}.npz"
        write_shard(p, X, obs)
        rep["shards"].append(dict(path=p.name, md5=hashlib.md5(p.read_bytes()).hexdigest(), n=int(X.shape[0])))
    return rep


def build_vocab(h5ads, gene_col=None, min_files=1, top_n=None):
    """Genes present in >= min_files of the given .h5ad files (needs anndata), ordered by how many files carry them.
    Use the same identifier type everywhere (Ensembl IDs recommended; CELLxGENE var_names are Ensembl)."""
    import anndata
    from collections import Counter
    cnt = Counter()
    for f in h5ads:
        ad = anndata.read_h5ad(f, backed="r")
        cnt.update(set(ad.var[gene_col].astype(str)) if gene_col else set(map(str, ad.var_names)))
    genes = [g for g, n in sorted(cnt.items(), key=lambda x: (-x[1], x[0])) if n >= min_files]
    return GeneVocab(genes[:top_n] if top_n else genes)


def main(argv=None):
    """python -m lumen.rv.data vocab   --h5ad a.h5ad b.h5ad --out corpus/vocab.json [--min-files 2]
       python -m lumen.rv.data convert --h5ad a.h5ad --dataset PEREZ2022 --vocab corpus/vocab.json --out corpus/
                                       --lock experiments/rv-pretrain/EVAL-LOCK.json --obs donor=donor_id,ctype=cell_type"""
    import argparse
    ap = argparse.ArgumentParser(description=main.__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["vocab", "convert"])
    ap.add_argument("--h5ad", nargs="+", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--gene-col", default=None)
    ap.add_argument("--min-files", type=int, default=1)
    ap.add_argument("--dataset"); ap.add_argument("--vocab"); ap.add_argument("--lock")
    ap.add_argument("--obs", default="", help="comma list key=column for keys " + ",".join(OBS[1:]))
    ap.add_argument("--counts-layer", default=None)
    a = ap.parse_args(argv)
    if a.cmd == "vocab":
        v = build_vocab(a.h5ad, a.gene_col, a.min_files); v.save(a.out)
        print(f"{len(v)} genes, md5 {v.md5()} -> {a.out}")
        return
    if not (a.dataset and a.vocab and a.lock):
        raise SystemExit("convert needs --dataset, --vocab and --lock")
    obs_map = dict(kv.split("=", 1) for kv in a.obs.split(",") if kv)
    rep = h5ad_to_shards(a.h5ad[0], a.out, GeneVocab.load(a.vocab), a.dataset, obs_map, gene_col=a.gene_col,
                         counts_layer=a.counts_layer, lock=load_lock(a.lock))
    pathlib.Path(a.out, f"{a.dataset}_report.json").write_text(json.dumps(rep, indent=1))
    print(json.dumps({k: rep[k] for k in ("n_cells", "genes_in_vocab", "genes_total", "already_normalised",
                                          "locked_cells")}))


if __name__ == "__main__":
    main()
