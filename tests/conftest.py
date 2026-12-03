import sys
from pathlib import Path

import numpy as np
import pytest
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))


@pytest.fixture
def fake_mvtec(tmp_path):
    """Bộ dữ liệu giả theo bố cục MVTec: 1 loại, 60 ảnh train, test 5 good + 2 lỗi x 3 ảnh."""
    rng = np.random.default_rng(0)
    cat = tmp_path / "widget"

    def img(p, bright=0):
        p.parent.mkdir(parents=True, exist_ok=True)
        a = (rng.integers(100, 140, (64, 64, 3)) + bright).clip(0, 255).astype(np.uint8)
        Image.fromarray(a).save(p)

    for i in range(60):
        img(cat / "train" / "good" / f"{i:03d}.png")
    for i in range(5):
        img(cat / "test" / "good" / f"{i:03d}.png")
    for d in ("scratch", "hole"):
        for i in range(3):
            img(cat / "test" / d / f"{i:03d}.png", bright=80)
            m = np.zeros((64, 64), np.uint8)
            m[20:30, 20:30] = 255
            p = cat / "ground_truth" / d / f"{i:03d}_mask.png"
            p.parent.mkdir(parents=True, exist_ok=True)
            Image.fromarray(m).save(p)
    return tmp_path
