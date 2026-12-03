"""Chạy thật các mô hình anomalib trên CPU với dữ liệu giả (bỏ qua nếu chưa cài anomalib)."""

import numpy as np
import pytest
from PIL import Image

pytest.importorskip("anomalib")

from datn.data.split import load_manifest, make_manifest, save_manifest  # noqa: E402
from datn.models.extract import run  # noqa: E402
from datn.scores import ScoreFile  # noqa: E402


def _manifest(fake_mvtec, tmp_path):
    m = make_manifest("fake", "mvtec", fake_mvtec, "widget", min_fit=30)
    return load_manifest(save_manifest(m, tmp_path / "splits"))


def _check(sf, m, size, separable=True):
    n_test = m["counts"]["test_normal"] + m["counts"]["test_anomalous"]
    assert sf.calib_scores.shape == (m["counts"]["calib"],)
    assert sf.test_scores.shape == (n_test,)
    assert sf.test_maps.shape == (n_test, size, size) and sf.test_masks.shape == (n_test, size, size)
    assert sf.test_masks[sf.test_labels == 1].any() and not sf.test_masks[sf.test_labels == 0].any()
    assert np.isfinite(sf.test_scores).all() and np.isfinite(sf.calib_scores).all()
    if separable:  # ảnh lỗi giả sáng hơn hẳn nên điểm phải cao hơn ảnh bình thường
        assert sf.test_scores[sf.test_labels == 1].min() > sf.test_scores[sf.test_labels == 0].max()


def test_patchcore_end_to_end(fake_mvtec, tmp_path):
    m = _manifest(fake_mvtec, tmp_path)
    cfg = {"backbone": "resnet18", "layers": ["layer2", "layer3"], "coreset_sampling_ratio": 0.1,
           "num_neighbors": 3, "pre_trained": False}
    sf = run("patchcore", cfg, m, fake_mvtec, image_size=64, batch_size=8, num_workers=0, device="cpu",
             checkpoint=tmp_path / "ck.pt")
    _check(sf, m, 64)
    sf2 = ScoreFile.load(sf.save(tmp_path / "s.npz"))
    assert sf2.meta["category"] == "widget" and sf2.test_maps.shape == sf.test_maps.shape
    assert (tmp_path / "ck.pt").exists()


def test_fastflow_end_to_end(fake_mvtec, tmp_path):
    m = _manifest(fake_mvtec, tmp_path)
    cfg = {"backbone": "resnet18", "pre_trained": False, "flow_steps": 2, "batch_size": 8, "max_epochs": 1}
    sf = run("fastflow", cfg, m, fake_mvtec, image_size=64, batch_size=8, num_workers=0, device="cpu")
    _check(sf, m, 64, separable=False)  # 1 epoch, backbone ngẫu nhiên: chỉ kiểm tra hình dạng


def test_efficient_ad_end_to_end(fake_mvtec, tmp_path):
    # imagenette giả: ImageFolder 1 lớp, để không phải tải 1.5 GB
    inet = tmp_path / "imagenette" / "n0"
    inet.mkdir(parents=True)
    rng = np.random.default_rng(0)
    for i in range(4):
        Image.fromarray(rng.integers(0, 255, (64, 64, 3), dtype=np.uint8)).save(inet / f"{i}.png")
    m = _manifest(fake_mvtec, tmp_path)
    cfg = {"model_size": "small", "imagenet_dir": str(tmp_path / "imagenette"), "max_steps": 3}
    sf = run("efficient_ad", cfg, m, fake_mvtec, image_size=256, batch_size=8, num_workers=0, device="cpu")
    _check(sf, m, 256, separable=False)
