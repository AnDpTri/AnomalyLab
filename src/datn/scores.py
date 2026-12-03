"""Định dạng file điểm thô (.npz): cầu nối giữa phần GPU và phần CPU.

Mỗi file ứng với một (bộ dữ liệu, loại sản phẩm, mô hình, seed chia dữ liệu) và chứa:

* ``calib_scores`` (n_c,), ``calib_maps`` (n_c, H, W) float16, ``calib_paths``
* ``test_scores`` (n_t,), ``test_maps`` (n_t, H, W) float16, ``test_labels``,
  ``test_masks`` (n_t, H, W) uint8, ``test_paths``, ``test_defects``
* ``meta``: chuỗi JSON (mô hình, cấu hình, digest manifest, thời gian chạy)

Điểm là điểm THÔ của mô hình, chưa qua chuẩn hoá của anomalib.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

import numpy as np


@dataclass
class ScoreFile:
    calib_scores: np.ndarray
    calib_maps: np.ndarray
    calib_paths: np.ndarray
    test_scores: np.ndarray
    test_maps: np.ndarray
    test_labels: np.ndarray
    test_masks: np.ndarray
    test_paths: np.ndarray
    test_defects: np.ndarray
    meta: dict

    def save(self, path: str | Path) -> Path:
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_suffix(".tmp.npz")
        np.savez_compressed(
            tmp,
            calib_scores=self.calib_scores.astype(np.float32),
            calib_maps=self.calib_maps.astype(np.float16),
            calib_paths=np.asarray(self.calib_paths, dtype=str),
            test_scores=self.test_scores.astype(np.float32),
            test_maps=self.test_maps.astype(np.float16),
            test_labels=self.test_labels.astype(np.uint8),
            test_masks=self.test_masks.astype(np.uint8),
            test_paths=np.asarray(self.test_paths, dtype=str),
            test_defects=np.asarray(self.test_defects, dtype=str),
            meta=np.array(json.dumps(self.meta, ensure_ascii=False)),
        )
        tmp.replace(path)  # ghi nguyên tử: phiên Colab bị ngắt không để lại file hỏng
        return path

    @classmethod
    def load(cls, path: str | Path, maps: bool = True) -> "ScoreFile":
        with np.load(path, allow_pickle=False) as z:
            get = (lambda k: z[k]) if maps else (lambda k: z[k] if not k.endswith(("_maps", "_masks")) else None)
            return cls(
                calib_scores=z["calib_scores"].astype(np.float64),
                calib_maps=get("calib_maps"),
                calib_paths=z["calib_paths"],
                test_scores=z["test_scores"].astype(np.float64),
                test_maps=get("test_maps"),
                test_labels=z["test_labels"].astype(int),
                test_masks=get("test_masks"),
                test_paths=z["test_paths"],
                test_defects=z["test_defects"],
                meta=json.loads(str(z["meta"])),
            )


def score_path(scores_dir: str | Path, dataset: str, model: str, category: str, seed: int) -> Path:
    return Path(scores_dir) / dataset / model / f"{category}_seed{seed}.npz"
