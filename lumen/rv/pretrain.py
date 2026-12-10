"""R2 pretraining loop for the LUMEN-RV cell encoder (needs torch). NOT SHIPPED; produces a frozen encoder only.

  python -m lumen.rv.pretrain --synthetic --preset tiny --steps 300 --out runs/rv-synth     # smoke test, CPU
  python -m lumen.rv.pretrain --shards 'corpus/*.npz' --vocab corpus/vocab.json \\
         --lock experiments/rv/EVAL-LOCK.json --preset pc4gb --steps 200000 --out runs/rv-pc  # PC / Colab

Resumable: re-running with the same --out continues from out/ckpt.pt. Outputs in --out:
  encoder.pt (student encoder weights), tokenizer.json (vocab size, max_len, bins, gene stats),
  log.jsonl (losses every --log-every steps), run_manifest.json (config, git head, shard md5s, locked-cell count,
  parameter count, timings, end-of-run delta-retention check when it can be computed).
Pretraining reads NO outcome and NO evaluation donor (data.shard_reader drops locked donors), so it is not an analysis
under rule 12b; any use of the encoder's features against a lupus outcome needs its own PREREG.
"""
from __future__ import annotations
import argparse, glob, hashlib, json, math, pathlib, time
from dataclasses import dataclass, asdict, field
import numpy as np
import torch

from . import data as rvdata, synthetic, evaluate
from .tokenize import CellTokenizer, GeneStats
from .encoder import RVPretrainModel, config_for, n_params, to_torch, embed, cosine_ema


@dataclass
class TrainConfig:
    preset: str = "tiny"
    steps: int = 300
    batch_size: int = 64
    grad_accum: int = 1
    lr: float = 3e-4
    weight_decay: float = 0.05
    warmup: int = 50
    mask_ratio: float = 0.15
    jepa_weight: float = 0.1        # RV default: masked-value is primary (JEPA can blunt delta)
    var_weight: float = 0.04
    mvc_weight: float = 1.0
    ema_base: float = 0.996
    teacher_view: str = "expression"   # or "surprisal"
    n_bins: int = 51
    stats_batches: int = 50
    amp: bool = True
    seed: int = 0
    log_every: int = 25
    ckpt_every: int = 500
    shards: list = field(default_factory=list)
    vocab: str = ""
    lock: str = ""
    synthetic: bool = False


def _lr(step, cfg):
    if step < cfg.warmup:
        return cfg.lr * (step + 1) / cfg.warmup
    p = (step - cfg.warmup) / max(1, cfg.steps - cfg.warmup)
    return cfg.lr * 0.5 * (1 + math.cos(math.pi * min(p, 1.0)))


def _git_head():
    import subprocess
    try:
        return subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], text=True,
                                       cwd=pathlib.Path(__file__).parent, stderr=subprocess.DEVNULL).strip()
    except Exception:
        return "NA"


def synthetic_corpus(seed=0):
    """Synthetic atlas: world 0 (the same biology pipeline.py evaluates on), its own donors. Pretraining uses only
    untreated ('pre') cells, as a real atlas would; the last quarter of donors is locked out and used for the
    end-of-run delta-retention check."""
    c = synthetic.make_cells(n_donors=24, n_genes=300, n_types=4, cells_per_unit=40, seed=100 + seed, world=0)
    X = synthetic.lognorm(c.counts).astype(np.float32)
    donors = sorted(set(c.donor)); lock = {f"synth:{d}" for d in donors[18:]}
    return c, X, lock


def batches(cfg: TrainConfig, stats_out: dict):
    if cfg.synthetic:
        c, X, lock = synthetic_corpus(cfg.seed)
        lk = rvdata.locked(np.full(len(c.donor), "synth"), c.donor, lock)
        keep = ~lk & (c.tp == "pre")
        stats_out["locked_cells"] = int(lk.sum())
        Xk = X[keep]
        r = np.random.default_rng(cfg.seed)
        while True:
            yield Xk[r.integers(0, len(Xk), cfg.batch_size)]
    else:
        lock = rvdata.load_lock(cfg.lock) if cfg.lock else set()
        if not lock:
            raise SystemExit("refusing to pretrain on real data without an eval lock file (--lock)")
        while True:
            for X, _ in rvdata.shard_reader(cfg.shards, cfg.batch_size, lock, seed=cfg.seed, stats_out=stats_out):
                yield X


def train(cfg: TrainConfig, out: pathlib.Path, device=None):
    out.mkdir(parents=True, exist_ok=True)
    device = device or ("cuda" if torch.cuda.is_available() else "cpu")
    torch.manual_seed(cfg.seed); np.random.seed(cfg.seed)
    gen_stats = {}
    it = batches(cfg, gen_stats)
    n_genes = (synthetic_corpus(cfg.seed)[1].shape[1] if cfg.synthetic else len(rvdata.GeneVocab.load(cfg.vocab)))
    tok_path = out / "tokenizer.json"
    if tok_path.exists():
        tj = json.loads(tok_path.read_text()); stats = GeneStats.from_dict(tj["stats"])
    else:
        stats = GeneStats(n_genes)
        for _ in range(cfg.stats_batches):
            stats.update(next(it))
    ecfg = config_for(cfg.preset, n_genes + 2, cfg.n_bins + 2)
    tok = CellTokenizer(n_genes, ecfg.max_len, cfg.n_bins, stats)
    tok_path.write_text(json.dumps(dict(n_genes=n_genes, max_len=ecfg.max_len, n_bins=cfg.n_bins,
                                        stats=stats.to_dict())))
    model = RVPretrainModel(ecfg).to(device)
    params = [p for n, p in model.named_parameters() if p.requires_grad]
    opt = torch.optim.AdamW(params, lr=cfg.lr, weight_decay=cfg.weight_decay)
    use_amp = cfg.amp and device == "cuda"
    scaler = torch.amp.GradScaler("cuda", enabled=use_amp)
    step, ck = 0, out / "ckpt.pt"
    if ck.exists():
        s = torch.load(ck, map_location=device, weights_only=False)
        model.load_state_dict(s["model"]); opt.load_state_dict(s["opt"]); step = s["step"]
    gen = torch.Generator(device=device).manual_seed(cfg.seed + step)
    t0 = time.time(); last = {}
    with (out / "log.jsonl").open("a") as log:
        while step < cfg.steps:
            for gq in opt.param_groups:
                gq["lr"] = _lr(step, cfg)
            opt.zero_grad(set_to_none=True)
            for _ in range(cfg.grad_accum):
                X = next(it)
                sb = to_torch(tok.encode(X, "expression"), device)
                tb = sb if cfg.teacher_view == "expression" else to_torch(tok.encode(X, "surprisal"), device)
                with torch.autocast(device_type="cuda", dtype=torch.float16, enabled=use_amp):
                    L = model.losses(sb, tb, cfg.mask_ratio, cfg.jepa_weight, cfg.var_weight, gen,
                                     cfg.mvc_weight)
                scaler.scale(L["total"] / cfg.grad_accum).backward()
            scaler.unscale_(opt); torch.nn.utils.clip_grad_norm_(params, 1.0)
            scaler.step(opt); scaler.update()
            model.ema_update(cosine_ema(step, cfg.steps, cfg.ema_base))
            step += 1
            last = {k: float(v.detach()) for k, v in L.items()}
            if step % cfg.log_every == 0 or step == cfg.steps:
                log.write(json.dumps(dict(step=step, lr=_lr(step - 1, cfg), **last)) + "\n"); log.flush()
            if step % cfg.ckpt_every == 0 or step == cfg.steps:
                torch.save(dict(model=model.state_dict(), opt=opt.state_dict(), step=step), ck)
    torch.save(model.encoder.state_dict(), out / "encoder.pt")
    man = dict(config=asdict(cfg), encoder=asdict(ecfg), n_params_encoder=n_params(model.encoder),
               device=device, torch=torch.__version__, git_head=_git_head(), final_losses=last, steps=step,
               wall_s=round(time.time() - t0, 1), locked_cells=gen_stats.get("locked_cells", 0),
               shard_md5={p: hashlib.md5(pathlib.Path(p).read_bytes()).hexdigest() for p in cfg.shards},
               vocab_md5=(rvdata.GeneVocab.load(cfg.vocab).md5() if cfg.vocab else None))
    if cfg.synthetic:
        man["delta_retention"] = synthetic_delta_check(model.encoder, tok, cfg.seed, device)
    (out / "run_manifest.json").write_text(json.dumps(man, indent=1))
    return man


def synthetic_delta_check(encoder, tok, seed, device):
    """On the locked (never seen) synthetic donors: does the frozen encoder keep the pre->post change, compared with
    PCA of the same cells? Procedural check only, synthetic data."""
    c, X, lock = synthetic_corpus(seed)
    held = rvdata.locked(np.full(len(c.donor), "synth"), c.donor, lock)
    E = embed(encoder, tok, X[held], device)
    Z = X[held] - X[held].mean(0); _, _, Vt = np.linalg.svd(Z, full_matrices=False); P = Z @ Vt[:E.shape[1]].T
    out = {}
    for name, M in (("encoder", E), ("pca", P)):
        U = synthetic.units(M, c.donor[held], c.ctype[held], c.tp[held], min_cells=5)
        out[name] = evaluate.delta_retention(U["pre"], U["post"], U["donor"])
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", required=True)
    ap.add_argument("--synthetic", action="store_true")
    ap.add_argument("--shards", default="")
    ap.add_argument("--device", default=None)
    for f, v in asdict(TrainConfig()).items():
        if f in ("shards", "synthetic"):
            continue
        ap.add_argument("--" + f.replace("_", "-"), type=type(v) if not isinstance(v, bool) else
                        (lambda s: s.lower() in ("1", "true", "yes")), default=v)
    a = ap.parse_args(argv)
    cfg = TrainConfig(**{k: getattr(a, k) for k in asdict(TrainConfig()) if k not in ("shards", "synthetic")},
                      shards=sorted(glob.glob(a.shards)) if a.shards else [], synthetic=a.synthetic)
    if not cfg.synthetic and not cfg.shards:
        raise SystemExit("give --synthetic or --shards")
    man = train(cfg, pathlib.Path(a.out), a.device)
    print(json.dumps({k: man[k] for k in ("n_params_encoder", "steps", "wall_s", "final_losses", "locked_cells")
                      + (("delta_retention",) if "delta_retention" in man else ())}, indent=1))


if __name__ == "__main__":
    main()
