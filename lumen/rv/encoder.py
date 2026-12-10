"""R2: small transformer cell encoder for LUMEN-RV (needs torch). NOT SHIPPED.

Input: tokenised cell (tokenize.CellTokenizer): gene tokens + value bins + continuous values, CLS at position 0.
No positional encoding: a cell is a set of (gene, value) pairs.
Objectives (used by pretrain.py):
  masked-value  hide `mask_ratio` of value tokens, predict the log value at those positions (MSE). Primary.
  cell-bottleneck (scGPT's MVC) predict the same hidden values from the CLS vector alone, as <W z_cls, gene
                embedding>. Without it CLS is trained only by JEPA and, on the synthetic positive control, did
                not carry the donor programme a 16-PC PCA carries (2026-12-10).
  JEPA          a predictor maps the student's CLS (masked view) to an EMA teacher's CLS (full or surprisal view),
                cosine loss, plus a variance floor on the student CLS against collapse. Secondary, small weight by
                default, because a JEPA-only latent can wash out the therapy change (Cell-JEPA, STUDY s1.6); every
                run reports evaluate.delta_retention against PCA to check this.
After pretraining the encoder is FROZEN; only cell-averaged CLS embeddings leave it (as R1 features).
"""
from __future__ import annotations
import copy, math
from dataclasses import dataclass, asdict
import torch
import torch.nn as nn
import torch.nn.functional as F

from .tokenize import VMASK


@dataclass
class EncoderConfig:
    vocab_size: int
    n_value_tokens: int = 53
    d_model: int = 256
    n_layers: int = 6
    n_heads: int = 8
    ff_mult: int = 4
    dropout: float = 0.1
    max_len: int = 512


PRESETS = {   # max_len counts genes per cell; params are dominated by the gene embedding for large vocabularies
    "tiny":  dict(d_model=64, n_layers=2, n_heads=4, max_len=64, dropout=0.0),
    "pc4gb": dict(d_model=256, n_layers=6, n_heads=8, max_len=512),     # ~10M params at 20k genes; GTX 1650 Ti
    "colab": dict(d_model=384, n_layers=12, n_heads=8, max_len=1024),   # ~30M params; T4 / L4
}


class CellEncoder(nn.Module):
    def __init__(self, cfg: EncoderConfig):
        super().__init__()
        self.cfg = cfg
        d = cfg.d_model
        self.gene = nn.Embedding(cfg.vocab_size, d, padding_idx=0)
        self.vbin = nn.Embedding(cfg.n_value_tokens, d, padding_idx=0)
        self.vlin = nn.Linear(1, d)
        layer = nn.TransformerEncoderLayer(d, cfg.n_heads, cfg.ff_mult * d, cfg.dropout, batch_first=True,
                                           norm_first=True, activation="gelu")
        self.blocks = nn.TransformerEncoder(layer, cfg.n_layers, enable_nested_tensor=False)
        self.norm = nn.LayerNorm(d)

    def forward(self, genes, vbin, value, mask):
        """Returns (cls (B,d), tokens (B,L,d)). Masked value positions must already carry vbin == VMASK and value 0."""
        h = self.gene(genes) + self.vbin(vbin) + self.vlin(value.unsqueeze(-1))
        h = self.blocks(h, src_key_padding_mask=~mask)
        h = self.norm(h)
        return h[:, 0], h


class ValueHead(nn.Module):
    def __init__(self, d):
        super().__init__()
        self.f = nn.Sequential(nn.Linear(d, d), nn.GELU(), nn.Linear(d, 1))

    def forward(self, tokens):
        return self.f(tokens).squeeze(-1)


class Predictor(nn.Module):
    def __init__(self, d):
        super().__init__()
        self.f = nn.Sequential(nn.Linear(d, 2 * d), nn.GELU(), nn.Linear(2 * d, d))

    def forward(self, z):
        return self.f(z)


class BottleneckHead(nn.Module):
    """value_hat(cell, gene) = <W z_cls, e_gene>: forces the cell vector itself to encode the whole cell."""
    def __init__(self, d):
        super().__init__()
        self.w = nn.Linear(d, d)

    def forward(self, z, gene_emb):
        return (gene_emb * self.w(z).unsqueeze(1)).sum(-1)


class RVPretrainModel(nn.Module):
    """Student encoder + value head + JEPA predictor; EMA teacher held outside autograd."""
    def __init__(self, cfg: EncoderConfig):
        super().__init__()
        self.encoder = CellEncoder(cfg)
        self.value_head = ValueHead(cfg.d_model)
        self.predictor = Predictor(cfg.d_model)
        self.bottleneck = BottleneckHead(cfg.d_model)
        self.teacher = copy.deepcopy(self.encoder)
        for p in self.teacher.parameters():
            p.requires_grad_(False)

    @torch.no_grad()
    def ema_update(self, m: float):
        for ps, pt in zip(self.encoder.parameters(), self.teacher.parameters()):
            pt.mul_(m).add_(ps.detach(), alpha=1 - m)

    def losses(self, student_batch, teacher_batch, mask_ratio=0.15, jepa_weight=0.1, var_weight=0.04,
               generator=None, mvc_weight=1.0):
        g, vb, v, m = (student_batch[k] for k in ("genes", "vbin", "value", "mask"))
        real = m.clone(); real[:, 0] = False
        hide = (torch.rand(real.shape, generator=generator, device=real.device) < mask_ratio) & real
        vb_in = torch.where(hide, torch.full_like(vb, VMASK), vb)
        v_in = torch.where(hide, torch.zeros_like(v), v)
        z, tok = self.encoder(g, vb_in, v_in, m)
        pred = self.value_head(tok)
        l_mv = ((pred - v) ** 2)[hide].mean() if hide.any() else pred.sum() * 0
        out = dict(masked_value=l_mv)
        total = l_mv
        if mvc_weight > 0:
            pb = self.bottleneck(z, self.encoder.gene(g).detach())
            l_b = ((pb - v) ** 2)[hide].mean() if hide.any() else pb.sum() * 0
            out["bottleneck"] = l_b
            total = total + mvc_weight * l_b
        if jepa_weight > 0:
            with torch.no_grad():
                zt, _ = self.teacher(*(teacher_batch[k] for k in ("genes", "vbin", "value", "mask")))
            l_j = 1 - F.cosine_similarity(self.predictor(z), zt, dim=-1).mean()
            std = torch.sqrt(z.var(0) + 1e-4)
            l_v = F.relu(1 - std).mean()
            out.update(jepa=l_j, variance=l_v)
            total = total + jepa_weight * l_j + var_weight * l_v
        out["total"] = total
        return out


def n_params(module: nn.Module) -> int:
    return sum(p.numel() for p in module.parameters() if p.requires_grad)


def to_torch(batch: dict, device):
    return {k: torch.as_tensor(v, device=device) for k, v in batch.items()}


@torch.no_grad()
def embed(encoder: CellEncoder, tokenizer, X, device="cpu", batch_size=512, view="expression"):
    """Frozen CLS embeddings for cells X (cells x genes, log-normalised). Returns numpy (cells x d)."""
    encoder.eval()
    out = []
    for s in range(0, len(X), batch_size):
        b = to_torch(tokenizer.encode(X[s:s + batch_size], view), device)
        z, _ = encoder(b["genes"], b["vbin"], b["value"], b["mask"])
        out.append(z.float().cpu().numpy())
    return __import__("numpy").vstack(out)


def config_for(preset: str, vocab_size: int, n_value_tokens: int) -> EncoderConfig:
    return EncoderConfig(vocab_size=vocab_size, n_value_tokens=n_value_tokens, **PRESETS[preset])


def cosine_ema(step, total, base=0.996):
    """EMA momentum schedule base -> 1 (BYOL / I-JEPA)."""
    return 1 - (1 - base) * (math.cos(math.pi * min(step, total) / max(total, 1)) + 1) / 2


__all__ = ["EncoderConfig", "PRESETS", "CellEncoder", "RVPretrainModel", "embed", "config_for", "n_params",
           "cosine_ema", "asdict"]
