"""End-to-end LUMEN-RV on synthetic data: pretrain (or load) the encoder, embed each unit's baseline cells, run the
leave-one-donor-out harness, and print the gate. This is the positive / negative control every RV PREREG must pass
with the exact code it will run (as S6 did for VC-T):
  pos  a planted baseline-dependent response: RV must PASS against the strongest trivial baseline
  neg  a response shared by every donor: RV must NOT pass (INCONCLUSIVE or FAIL)

  python -m lumen.rv.pipeline --encoder runs/rv-synth          # uses a pretrained synthetic encoder
  python -m lumen.rv.pipeline --features pca                   # no encoder (PCA features); numpy only
"""
from __future__ import annotations
import argparse, json, pathlib
import numpy as np

from . import synthetic, evaluate, actions


def unit_features(E, donor, ctype, tp, U, therapy=None):
    """Mean cell embedding of each unit's BASELINE cells (never the post cells) + cell-type one-hot + therapy vector."""
    cts = sorted(set(U["ctype"]))
    rows = []
    for d, c in zip(U["donor"], U["ctype"]):
        m = (donor == d) & (ctype == c) & (tp == "pre")
        oh = np.eye(len(cts))[cts.index(c)]
        a = actions.encode(therapy) if therapy else np.zeros(0)
        rows.append(np.concatenate([E[m].mean(0), oh, a]))
    return np.vstack(rows)


def pca_embed(X, k=16, fit_mask=None):
    fit = X if fit_mask is None else X[fit_mask]
    mu = fit.mean(0)
    _, _, Vt = np.linalg.svd(fit - mu, full_matrices=False)
    return (X - mu) @ Vt[:k].T


def run(kind="pos", features="pca", encoder_dir=None, seed=7, n_donors=14):
    # a fresh draw of donors from world 0 (the pretraining corpus is world 0 with other donors, pretrain.py)
    c = synthetic.make_cells(n_donors=n_donors, n_genes=300, n_types=4, cells_per_unit=40, kind=kind, seed=seed,
                             world=0)
    X = synthetic.lognorm(c.counts).astype(np.float32)
    U = synthetic.units(X, c.donor, c.ctype, c.tp)
    if features == "pca":
        E = pca_embed(X, fit_mask=(c.tp == "pre"))      # unsupervised, baseline cells only, no outcome
    else:
        import torch
        from .tokenize import CellTokenizer, GeneStats
        from .encoder import CellEncoder, config_for, embed
        d = pathlib.Path(encoder_dir)
        tj = json.loads((d / "tokenizer.json").read_text())
        tok = CellTokenizer(tj["n_genes"], tj["max_len"], tj["n_bins"], GeneStats.from_dict(tj["stats"]))
        man = json.loads((d / "run_manifest.json").read_text())
        enc = CellEncoder(config_for(man["config"]["preset"], tok.vocab_size, tok.n_value_tokens))
        enc.load_state_dict(torch.load(d / "encoder.pt", map_location="cpu"))
        E = embed(enc, tok, X)
    F = unit_features(E, c.donor, c.ctype, c.tp, U, therapy="cd19_cart")
    P, sc = evaluate.lodo_predictions(U, F)
    return evaluate.score(U, P, sc)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--features", choices=["pca", "encoder"], default="pca")
    ap.add_argument("--encoder", default=None, help="run dir from lumen.rv.pretrain (implies --features encoder)")
    a = ap.parse_args(argv)
    feats = "encoder" if a.encoder else a.features
    for kind in ("pos", "neg"):
        r = run(kind, feats, a.encoder)
        print(kind, json.dumps({k: r[k] for k in ("verdict", "strongest_trivial", "ratio_to_ref", "ratio_ci95",
                                                  "donor_wins", "n_donors", "sign_test_p")}))


if __name__ == "__main__":
    main()
