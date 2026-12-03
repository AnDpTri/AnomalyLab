"""Tách ảnh bình thường của tập train thành phần huấn luyện (fit) và kho hiệu chỉnh (calib).

Việc tách diễn ra một lần, trước khi huấn luyện, với seed cố định, và được ghi
thành manifest JSON. Mọi bước sau (huấn luyện, trích điểm, chọn ngưỡng) đọc
manifest này nên không thể vô tình dùng ảnh hiệu chỉnh để huấn luyện hay dùng
ảnh test để hiệu chỉnh.
"""

from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path

import numpy as np

from .datasets import Sample, index_dataset

ROLES = ("fit", "calib", "test")


def split_samples(
    samples: list[Sample],
    calib_ratio: float = 0.3,
    min_calib: int = 20,
    min_fit: int = 40,
    seed: int = 0,
) -> dict[str, list[Sample]]:
    train = [s for s in samples if s.split == "train" and s.label == 0]
    test = [s for s in samples if s.split == "test"]
    val = [s for s in samples if s.split == "val" and s.label == 0]
    if val:
        # Bộ dữ liệu có sẵn tập validation toàn ảnh bình thường (MVTec AD 2): dùng làm kho hiệu chỉnh,
        # toàn bộ train để huấn luyện. Không cần chia ngẫu nhiên.
        return {"fit": sorted(train, key=lambda s: s.path), "calib": sorted(val, key=lambda s: s.path),
                "test": sorted(test, key=lambda s: s.path)}
    n = len(train)
    n_calib = max(min_calib, math.ceil(calib_ratio * n))
    if n - n_calib < min_fit:
        n_calib = n - min_fit
    if n_calib < 1:
        raise ValueError(f"Chỉ có {n} ảnh bình thường, không đủ để tách tập hiệu chỉnh")
    # Sắp theo đường dẫn trước khi xáo để kết quả không phụ thuộc thứ tự hệ điều hành.
    train = sorted(train, key=lambda s: s.path)
    perm = np.random.default_rng(seed).permutation(n)
    calib = [train[i] for i in sorted(perm[:n_calib])]
    fit = [train[i] for i in sorted(perm[n_calib:])]
    return {"fit": fit, "calib": calib, "test": sorted(test, key=lambda s: s.path)}


def _digest(paths: list[str]) -> str:
    return hashlib.sha1("\n".join(paths).encode()).hexdigest()[:12]


def check_disjoint(parts: dict[str, list[Sample]]) -> None:
    seen: dict[str, str] = {}
    for role, items in parts.items():
        for s in items:
            if s.path in seen:
                raise AssertionError(f"Rò rỉ dữ liệu: {s.path} nằm ở cả {seen[s.path]} và {role}")
            seen[s.path] = role


def make_manifest(
    dataset: str,
    layout: str,
    root: str | Path,
    category: str,
    calib_ratio: float = 0.3,
    min_calib: int = 20,
    min_fit: int = 40,
    seed: int = 0,
) -> dict:
    samples = index_dataset(layout, root, category)
    parts = split_samples(samples, calib_ratio, min_calib, min_fit, seed)
    check_disjoint(parts)
    return {
        "dataset": dataset,
        "layout": layout,
        "category": category,
        "seed": seed,
        "calib_ratio": calib_ratio,
        "counts": {
            "fit": len(parts["fit"]),
            "calib": len(parts["calib"]),
            "test_normal": sum(s.label == 0 for s in parts["test"]),
            "test_anomalous": sum(s.label == 1 for s in parts["test"]),
        },
        "digest": {r: _digest([s.path for s in parts[r]]) for r in ROLES},
        **{r: [s.to_dict() for s in parts[r]] for r in ROLES},
    }


def save_manifest(manifest: dict, out_dir: str | Path) -> Path:
    out = Path(out_dir) / manifest["dataset"] / f"{manifest['category']}_seed{manifest['seed']}.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
    return out


def load_manifest(path: str | Path) -> dict:
    m = json.loads(Path(path).read_text(encoding="utf-8"))
    parts = {r: [Sample(**d) for d in m[r]] for r in ROLES}
    check_disjoint(parts)
    for r in ROLES:
        if _digest([s.path for s in parts[r]]) != m["digest"][r]:
            raise AssertionError(f"Manifest {path} bị sửa: digest của {r} không khớp")
    m["samples"] = parts
    return m
