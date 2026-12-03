"""Kiểm chứng ngưỡng thích nghi (giữ riêng từng loại sản phẩm, hoặc từng mô hình).

Ví dụ:
    python scripts/run_adaptive.py --scores scores --group category
"""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

from _common import load_config, resolve

from datn.experiments.adaptive import evaluate
from datn.experiments.thresholds import pooled_fpr
from datn.scores import ScoreFile


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scores", help="thư mục file điểm (mặc định: paths.scores)")
    ap.add_argument("--group", choices=["category", "model"], default="category")
    ap.add_argument("--out", default="results/adaptive")
    ap.add_argument("--repeats", type=int)
    ap.add_argument("--config")
    args = ap.parse_args()

    cfg = load_config(args.config)
    tc = cfg["thresholds"]
    files = [ScoreFile.load(f) for f in sorted(Path(resolve(args.scores or cfg["paths"]["scores"])).rglob("*.npz"))]
    # chỉ cần bản đồ hiệu chỉnh cho đặc trưng; bỏ bản đồ test cho nhẹ bộ nhớ
    for sf in files:
        sf.test_maps = sf.test_masks = None
    df = evaluate(files, group=args.group, alphas=tuple(tc["alphas"]), calib_sizes=tc["calib_sizes"],
                  repeats=args.repeats or tc["repeats"])
    out = resolve(args.out) / args.group
    out.mkdir(parents=True, exist_ok=True)
    df.to_csv(out / "per_category.csv", index=False)
    pooled = pooled_fpr(df)
    pooled.to_csv(out / "pooled.csv", index=False)
    with pd.option_context("display.width", 160, "display.max_rows", 200):
        print(pooled[pooled.alpha == 0.05].groupby(["dataset", "model", "method", "n_label"])["pooled_fpr"]
              .agg(["mean", "std"]).round(4).to_string())
    print(f"Đã ghi {out}")


if __name__ == "__main__":
    main()
