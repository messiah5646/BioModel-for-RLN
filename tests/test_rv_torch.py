"""LUMEN-RV encoder and pretraining loop (needs torch; skipped otherwise). Synthetic data only."""
import json
import pytest

torch = pytest.importorskip("torch")
from lumen.rv import pretrain  # noqa: E402


def test_tiny_pretrain_runs_resumes_and_locks(tmp_path):
    cfg = pretrain.TrainConfig(preset="tiny", steps=12, batch_size=16, synthetic=True, log_every=4, ckpt_every=6,
                               stats_batches=3, warmup=2)
    man = pretrain.train(cfg, tmp_path, "cpu")
    assert man["steps"] == 12 and man["locked_cells"] > 0
    assert (tmp_path / "encoder.pt").exists() and (tmp_path / "ckpt.pt").exists()
    assert set(man["delta_retention"]) == {"encoder", "pca"}
    cfg.steps = 16
    man2 = pretrain.train(cfg, tmp_path, "cpu")
    assert man2["steps"] == 16
    lines = [json.loads(l) for l in (tmp_path / "log.jsonl").read_text().splitlines()]
    assert lines[-1]["step"] == 16 and all(l["total"] == l["total"] for l in lines)   # no NaN


def test_real_data_requires_lock(tmp_path):
    cfg = pretrain.TrainConfig(preset="tiny", steps=1, shards=["x.npz"], vocab="", lock="")
    with pytest.raises(SystemExit):
        next(pretrain.batches(cfg, {}))
