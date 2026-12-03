"""Kiểm chứng ngưỡng thích nghi CHÉO bộ dữ liệu: học bộ dự đoán k trên nguồn, áp dụng cho đích.

Nhóm đích (bộ dữ liệu khác, có thể mô hình khác) hoàn toàn không tham gia xây dựng; ngưỡng của nó chỉ tính từ ảnh
hiệu chỉnh của chính nó. So với các phương pháp cố định trên cùng các tập hiệu chỉnh (cùng hạt giống lấy mẫu).

    python scripts/cross_dataset_adaptive.py --source mvtec_ad/patchcore mvtec_ad/fastflow --target mvtec_ad2/patchcore
"""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

from _common import load_config, resolve

from datn.experiments.thresholds import pooled_fpr, run_file
from datn.scores import ScoreFile
from datn.thresholds.adaptive import AdaptiveK, build_meta_dataset

VARIANTS = {"k_const": dict(model="constant"), "adaptive_ridge_clip": dict(model="ridge", clip_q=0.95),
            "adaptive_n_only": dict(model="ridge", feature_names=["log_n"], clip_q=0.95),
            "adaptive_gbr": dict(model="gbr")}


def load(spec):
    out = []
    for f in sorted(Path(resolve(f"scores/{spec}")).glob("*.npz")):
        sf = ScoreFile.load(f)
        sf.test_maps = sf.test_masks = None
        out.append(sf)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", nargs="+", required=True)
    ap.add_argument("--target", nargs="+", required=True)
    ap.add_argument("--repeats", type=int, default=30)
    a = ap.parse_args()
    cfg = load_config()
    src = [sf for s in a.source for sf in load(s)]
    meta = build_meta_dataset(src, alpha=0.05, sizes=(10, 20, 30, 50, 75, 100), repeats=20)
    est = {name: AdaptiveK(**kw).fit(meta) for name, kw in VARIANTS.items()}
    extra = {name: (lambda c, m, alpha, e=e: e.threshold(c, m)) for name, e in est.items()}
    fixed = {k: v for k, v in cfg["thresholds"]["methods"].items()
             if k in ("kde", "conformal", "normal_prediction", "normal_tolerance", "quantile", "mean_ksigma")}
    rows = [run_file(sf, alphas=(0.05,), calib_sizes=(10, 20, 30, 50, "all"), repeats=a.repeats, methods=fixed,
                     extra=extra, include_oracle=False) for t in a.target for sf in load(t)]
    df = pd.concat(rows, ignore_index=True)
    tag = "+".join(s.replace("/", "_") for s in a.source) + "__to__" + "+".join(t.replace("/", "_") for t in a.target)
    out = resolve("results/adaptive")
    df.to_csv(out / f"cross_{tag}.csv", index=False)
    p = pooled_fpr(df)
    t = p.groupby(["method", "n_label"]).agg(fpr=("pooled_fpr", "mean"), fnr=("pooled_fnr", "mean")).unstack("n_label")
    with pd.option_context("display.width", 200):
        print(f"Nguồn: {a.source} -> Đích: {a.target}")
        print((100 * t).round(1).to_string())


if __name__ == "__main__":
    main()
