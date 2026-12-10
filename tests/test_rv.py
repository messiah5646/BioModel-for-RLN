"""LUMEN-RV candidate code (lumen/rv): numpy-only checks. Synthetic data only; no lupus data is read."""
import json
import numpy as np
import pytest

from lumen.rv import synthetic, prior, residual, evaluate, actions, tokenize, data, pipeline


def _units(kind="pos", n_donors=10, seed=3):
    c = synthetic.make_cells(n_donors=n_donors, n_genes=120, n_types=3, cells_per_unit=25, kind=kind, seed=seed)
    X = synthetic.lognorm(c.counts)
    return c, X, synthetic.units(X, c.donor, c.ctype, c.tp)


def test_r0_with_switches_off_is_exactly_b3():
    _, _, U = _units()
    P, sc = evaluate.lodo_predictions(U, None, r0_opts=dict(similarity=False, gene_shrink=False, cap=0.25), rv=False)
    assert np.array_equal(P["R0"], P["B3"])


def test_similarity_weights_respect_cap():
    r = np.random.default_rng(0)
    w = prior._weights(r.normal(size=(12, 5)), r.normal(size=5), True, 0.2)
    assert abs(w.sum() - 1) < 1e-9 and w.max() <= 0.2 + 1e-9


def test_residual_head_falls_back_to_prior_on_noise():
    r = np.random.default_rng(1)
    F = r.normal(size=(40, 6)); R = r.normal(size=(40, 30)); d = np.repeat(np.arange(10), 4)
    h = residual.ResidualHead().fit(F, R, d)
    assert np.isinf(h.lam) and np.all(h.predict(F) == 0)


def test_positive_control_passes_and_negative_does_not():
    pos = pipeline.run("pos", "pca", n_donors=12)
    neg = pipeline.run("neg", "pca", n_donors=12)
    assert pos["verdict"] == "PASS"
    assert neg["verdict"] != "PASS"


def test_heldout_donor_never_in_its_own_fit():
    # perturb one donor's post state wildly: no OTHER donor's prediction may be affected through R0/B3 inner fits
    _, _, U = _units(n_donors=8)
    P1, _ = evaluate.lodo_predictions(U, None, rv=False)
    U2 = {k: v.copy() for k, v in U.items()}
    h = U["donor"][0]; U2["post"][U["donor"] == h] += 50
    P2, _ = evaluate.lodo_predictions(U2, None, rv=False)
    m = U["donor"] == h
    for k in ("B0", "B1", "B2", "B3", "R0"):
        assert np.allclose(P1[k][m], P2[k][m]), k


def test_actions_encode():
    v = actions.encode("cd19_cart"); assert v.shape == (actions.DIM,) and v[-1] == 1.0
    combo = actions.encode("rituximab+belimumab"); assert combo[actions.TARGETS.index("BAFF")] == 1
    with pytest.raises(KeyError):
        actions.encode("not_a_drug")


def test_gene_stats_batched_matches_numpy():
    X = np.random.default_rng(2).gamma(1, 1, (500, 7))
    g = tokenize.GeneStats(7)
    for s in range(0, 500, 64):
        g.update(X[s:s + 64])
    assert np.allclose(g.mean, X.mean(0)) and np.allclose(g.m2 / (g.n - 1), X.var(0, ddof=1))


def test_tokenizer_layout():
    X = np.array([[0, 3.0, 1.0, 0, 2.0], [0, 0, 0, 0, 0.5]])
    t = tokenize.CellTokenizer(5, max_len=2, n_bins=4).encode(X)
    assert (t["genes"][:, 0] == tokenize.CLS).all()
    assert list(t["genes"][0, 1:]) == [1 + 2, 4 + 2]          # top-2 by value: gene 1 then gene 4
    assert t["mask"][1].tolist() == [True, True, False]
    with pytest.raises(ValueError):
        tokenize.CellTokenizer(5).encode(X, "surprisal")


def test_shard_roundtrip_and_lock(tmp_path):
    X = np.abs(np.random.default_rng(0).normal(size=(30, 9))).astype(np.float32); X[X < 0.8] = 0
    obs = dict(dataset=["A"] * 15 + ["B"] * 15, donor=[f"d{i % 3}" for i in range(30)])
    data.write_shard(tmp_path / "s.npz", X, obs)
    Y, o = data.read_shard(tmp_path / "s.npz")
    assert np.allclose(Y.toarray(), X, atol=1e-2) and list(o["dataset"][:2]) == ["A", "A"]
    lock = tmp_path / "lock.json"; lock.write_text(json.dumps(dict(donors=["B:*", "A:d0"])))
    st = {}
    got = sum(len(b) for b, _ in data.shard_reader([tmp_path / "s.npz"], 7, data.load_lock(lock), stats_out=st))
    assert got == 10 and st["locked_cells"] == 20


def test_repo_eval_lock_covers_vc_sets():
    lock = data.load_lock(data.pathlib.Path(__file__).parents[1] / "experiments/rv-pretrain/EVAL-LOCK.json")
    for ds in ("A319", "GSE263931", "GSE304878"):
        assert f"{ds}:*" in lock


def test_rv_is_not_wired_into_shipped_layers():
    import pathlib
    root = pathlib.Path(__file__).parents[1] / "lumen"
    for f in list((root / "layers").glob("*.py")) + [root / "registry.py", root / "cli.py"]:
        assert "lumen.rv" not in f.read_text() and "from .rv" not in f.read_text(), f


def test_h5ad_convert_matches_lognorm(tmp_path):
    anndata = pytest.importorskip("anndata")
    import pandas as pd
    from scipy import sparse
    c = synthetic.make_cells(n_donors=3, n_genes=40, n_types=2, cells_per_unit=8)
    ad = anndata.AnnData(sparse.csr_matrix(c.counts.astype(np.float32)),
                         obs=pd.DataFrame(dict(donor_id=c.donor, cell_type=c.ctype)), var=pd.DataFrame(index=c.genes))
    ad.write_h5ad(tmp_path / "x.h5ad")
    (tmp_path / "lock.json").write_text(json.dumps(dict(donors=["X:D000"])))
    data.main(["vocab", "--h5ad", str(tmp_path / "x.h5ad"), "--out", str(tmp_path / "v.json")])
    data.main(["convert", "--h5ad", str(tmp_path / "x.h5ad"), "--dataset", "X", "--vocab", str(tmp_path / "v.json"),
               "--out", str(tmp_path / "c"), "--lock", str(tmp_path / "lock.json"), "--obs", "donor=donor_id,ctype=cell_type"])
    rep = json.loads((tmp_path / "c" / "X_report.json").read_text())
    assert rep["locked_cells"] == 2 * 2 * 8 and rep["already_normalised"] is False
    X, _ = data.read_shard(tmp_path / "c" / "X_00000.npz")
    assert np.abs(X.toarray() - synthetic.lognorm(c.counts)).max() < 0.01
