"""LUMEN-RV: residual virtual-cell model (architecture chosen by Thomas, 2026-12-10). NOT SHIPPED.

Candidate code, synthetic tests only (module lifecycle, SYSTEM-DESIGN-v4 section 4). Nothing in lumen.layers or
lumen.registry imports this package, and the `cell_state` slot stays FAILED until a pre-registered test passes the gate.

Layers (docs/PRETRAIN-RV-DESIGN.md):
  R0 prior     prior.py      pooled post-therapy shift per cell type, similarity-weighted, shrunk to "no change"
  R1 residual  residual.py   ridge head on encoder features, shrunk to zero by inner leave-one-donor-out
  R2 encoder   encoder.py    small transformer cell encoder (masked-value + JEPA), pretrained by pretrain.py (torch)
  R3 actions   actions.py    therapy -> mechanism feature vector (target, compartment, depth)
  R5 scoring   evaluate.py   B0-B4 baselines, MSE / Pearson-delta / normalised recovery, donor sign test, gate
  data         data.py, tokenize.py, manifest.py, synthetic.py

numpy-only modules import without torch; encoder.py and pretrain.py need `pip install -e .[rv]`.
"""
