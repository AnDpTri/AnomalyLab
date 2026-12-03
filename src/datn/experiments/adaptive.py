"""Kiểm chứng ngưỡng thích nghi theo kiểu giữ riêng nhóm (leave-one-group-out).

* ``group="category"``: lần lượt giữ riêng từng loại sản phẩm (mọi mô hình của loại đó);
  bộ dự đoán k học trên các loại còn lại.
* ``group="model"``: giữ riêng từng mô hình (cần >= 2 mô hình).

Nhóm giữ riêng được đánh giá bằng ``run_file`` với cùng các tập hiệu chỉnh như các
phương pháp cố định, nên kết quả ghép cặp được với bảng của ``thresholds.run_file``.
"""

from __future__ import annotations

import pandas as pd

from ..scores import ScoreFile
from ..thresholds.adaptive import AdaptiveK, build_meta_dataset
from .thresholds import run_file


def _key(sf: ScoreFile, group: str) -> str:
    m = sf.meta
    return f"{m['dataset']}/{m['category']}" if group == "category" else m["model"]


def evaluate(
    score_files: list[ScoreFile],
    group: str = "category",
    alphas=(0.05,),
    calib_sizes=(10, 20, 30, 50, 75, 100, "all"),
    repeats: int = 50,
    variants: dict | None = None,
    meta_sizes=(10, 20, 30, 50, 75, 100),
    meta_repeats: int = 20,
) -> pd.DataFrame:
    variants = variants or {"adaptive_ridge": dict(model="ridge"), "adaptive_gbr": dict(model="gbr")}
    metas = {a: build_meta_dataset(score_files, alpha=a, sizes=meta_sizes, repeats=meta_repeats) for a in alphas}
    for a, df in metas.items():
        df["key"] = df.apply(lambda r: f"{r['dataset']}/{r['category']}" if group == "category" else r["model"],
                             axis=1)
    keys = sorted({_key(sf, group) for sf in score_files})
    if len(keys) < 2:
        raise ValueError(f"Cần >= 2 nhóm '{group}' để giữ riêng, chỉ có {keys}")

    out = []
    for held in keys:
        fitted = {(name, a): AdaptiveK(**kw).fit(metas[a][metas[a]["key"] != held])
                  for name, kw in variants.items() for a in alphas}
        for sf in (f for f in score_files if _key(f, group) == held):
            for a in alphas:
                extra = {name: (lambda c, m, alpha, est=fitted[(name, a)]: est.threshold(c, m))
                         for name in variants}
                df = run_file(sf, alphas=(a,), calib_sizes=calib_sizes, repeats=repeats, methods={},
                              extra=extra, include_oracle=False)
                df["heldout_group"] = group
                out.append(df)
    return pd.concat(out, ignore_index=True)
