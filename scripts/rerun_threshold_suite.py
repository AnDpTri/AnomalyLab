"""Chạy lại trọn bộ thực nghiệm ngưỡng cho một (bộ dữ liệu, mô hình): cố định + thích nghi + tách biến.

    python scripts/rerun_threshold_suite.py --dataset mvtec_ad --model patchcore
Ghi: results/thresholds/<ds>_<model>/, results/adaptive/<ds>_<model>/category/{variants,variants_ablation}.csv
"""

from __future__ import annotations

import argparse
import time
from pathlib import Path

import pandas as pd

from _common import load_config, resolve

from datn.experiments.adaptive import evaluate
from datn.experiments.thresholds import pooled_fpr, run_dir
from datn.scores import ScoreFile
from datn.thresholds.adaptive import FEATURES

VARIANTS = {
    "k_const": dict(model="constant"),
    "adaptive_ridge": dict(model="ridge"),
    "adaptive_ridge_clip": dict(model="ridge", clip_q=0.95),
    "adaptive_huber": dict(model="huber"),
    "adaptive_gbr": dict(model="gbr"),
}
ABLATION = {
    "adaptive_n_only": dict(model="ridge", feature_names=["log_n"], clip_q=0.95),
    "adaptive_shape_only": dict(model="ridge", feature_names=[f for f in FEATURES if f != "log_n"], clip_q=0.95),
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", required=True)
    ap.add_argument("--model", required=True)
    ap.add_argument("--scores", default="scores")
    ap.add_argument("--repeats", type=int, default=50)
    ap.add_argument("--adaptive-repeats", type=int, default=30)
    a = ap.parse_args()
    cfg = load_config()
    tc = cfg["thresholds"]
    src = Path(resolve(a.scores)) / a.dataset / a.model
    stem = f"{a.dataset}_{a.model}"

    t0 = time.time()
    df = run_dir(src, alphas=tc["alphas"], calib_sizes=tc["calib_sizes"], repeats=a.repeats, methods=tc["methods"])
    out = resolve(f"results/thresholds/{stem}")
    out.mkdir(parents=True, exist_ok=True)
    df.to_csv(out / "per_category.csv", index=False)
    pooled_fpr(df).to_csv(out / "pooled.csv", index=False)
    print(f"[cố định] xong {time.time() - t0:.0f}s", flush=True)

    files = [ScoreFile.load(f) for f in sorted(src.glob("*.npz"))]
    if len(files) < 2:
        print("[thích nghi] bỏ qua: cần >= 2 loại sản phẩm để giữ riêng từng loại", flush=True)
        return
    for sf in files:
        sf.test_maps = sf.test_masks = None
    aout = resolve(f"results/adaptive/{stem}/category")
    aout.mkdir(parents=True, exist_ok=True)
    for name, variants in (("variants", VARIANTS), ("variants_ablation", ABLATION)):
        t0 = time.time()
        d = evaluate(files, group="category", alphas=(0.05,), calib_sizes=(10, 20, 30, 50, "all"),
                     repeats=a.adaptive_repeats, variants=variants)
        d.to_csv(aout / f"{name}.csv", index=False)
        print(f"[{name}] xong {time.time() - t0:.0f}s", flush=True)
    stale = aout / "per_category.csv"
    if stale.exists():
        stale.unlink()  # bản cũ (trước khi sửa nhãn n) không còn dùng


if __name__ == "__main__":
    main()
