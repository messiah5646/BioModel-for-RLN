"""R3: therapy -> mechanism feature vector, so therapies share strength instead of being one-hot labels (State's
weakness, STUDY s1.2). numpy only. Each therapy is described by what it targets, which compartment it depletes or
blocks, and how deep (0-1, declared, not fitted). Unknown therapies raise; add them here with a source line.
"""
from __future__ import annotations
import numpy as np

TARGETS = ("CD19", "CD20", "BCMA", "CD38", "BAFF", "IFNAR", "CD40L_CD80", "FcRn", "calcineurin", "IMPDH", "GR")
COMPARTMENTS = ("B", "plasmablast", "plasma", "T_activation", "antibody", "interferon", "broad")
MODES = ("depletion", "blockade", "clearance", "suppression")

# name: (targets, compartments, mode, depth). Depth is a declared prior strength, not a fitted value.
THERAPIES = {
    "cd19_cart":      (("CD19",), ("B", "plasmablast"), "depletion", 1.0),
    "cd19_bcma_cart": (("CD19", "BCMA"), ("B", "plasmablast", "plasma"), "depletion", 1.0),
    "cd3xcd19":       (("CD19",), ("B", "plasmablast"), "depletion", 0.9),
    "rituximab":      (("CD20",), ("B",), "depletion", 0.7),
    "obinutuzumab":   (("CD20",), ("B",), "depletion", 0.85),
    "ocrelizumab":    (("CD20",), ("B",), "depletion", 0.8),
    "daratumumab":    (("CD38",), ("plasma", "plasmablast"), "depletion", 0.6),
    "belimumab":      (("BAFF",), ("B",), "blockade", 0.4),
    "anifrolumab":    (("IFNAR",), ("interferon",), "blockade", 0.8),
    "dazodalibep":    (("CD40L_CD80",), ("T_activation",), "blockade", 0.6),
    "efgartigimod":   (("FcRn",), ("antibody",), "clearance", 0.6),
    "voclosporin":    (("calcineurin",), ("T_activation",), "suppression", 0.5),
    "mmf":            (("IMPDH",), ("B", "T_activation"), "suppression", 0.4),
    "glucocorticoid": (("GR",), ("broad",), "suppression", 0.5),
}

DIM = len(TARGETS) + len(COMPARTMENTS) + len(MODES) + 1


def encode(therapy: str) -> np.ndarray:
    """Concatenate one-or-more-hot target, compartment and mode, plus depth. A combination 'a+b' is the elementwise
    max of its parts (depth max), which is a declared choice, not an interaction model."""
    parts = [p for p in therapy.split("+") if p]
    if not parts:
        return np.zeros(DIM)
    vecs = []
    for p in parts:
        if p not in THERAPIES:
            raise KeyError(f"unknown therapy {p!r}: add it to lumen/rv/actions.py with a source")
        t, c, m, d = THERAPIES[p]
        v = np.zeros(DIM)
        for x in t: v[TARGETS.index(x)] = 1
        for x in c: v[len(TARGETS) + COMPARTMENTS.index(x)] = 1
        v[len(TARGETS) + len(COMPARTMENTS) + MODES.index(m)] = 1
        v[-1] = d
        vecs.append(v)
    return np.max(vecs, 0)
