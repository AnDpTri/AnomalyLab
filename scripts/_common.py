"""Tiện ích dùng chung cho các script: đọc cấu hình và thêm src/ vào sys.path."""

from __future__ import annotations

import os
import sys
from pathlib import Path

import yaml

PROJECT_ROOT = Path(__file__).resolve().parents[1]
# Nơi ghi splits/scores/checkpoints/results. Trên Colab đặt DATN_OUTPUT_ROOT trỏ vào Google Drive.
OUTPUT_ROOT = Path(os.environ.get("DATN_OUTPUT_ROOT", PROJECT_ROOT))
sys.path.insert(0, str(PROJECT_ROOT / "src"))
for _s in (sys.stdout, sys.stderr):  # console Windows mặc định cp1258 không in được tiếng Việt
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="replace")


def load_config(path: str | Path | None = None) -> dict:
    path = Path(path) if path else PROJECT_ROOT / "configs" / "experiment.yaml"
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def resolve(p: str | Path, base: Path = OUTPUT_ROOT) -> Path:
    p = Path(p)
    return p if p.is_absolute() else base / p


def dataset_root(cfg: dict, dataset: str, data_root: str | None) -> Path:
    """Thư mục gốc của một bộ dữ liệu: <data_root>/<dataset>."""
    return resolve(data_root or cfg["paths"]["data_root"]) / dataset
