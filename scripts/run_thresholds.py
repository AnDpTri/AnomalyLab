"""Chạy thực nghiệm chọn ngưỡng trên các file điểm đã có (chạy trên CPU, máy cá nhân).

Ví dụ:
    python scripts/run_thresholds.py --scores scores/mvtec_ad/patchcore
"""

from __future__ import annotations

import argparse

import pandas as pd

from _common import load_config, resolve

from datn.experiments.thresholds import pooled_fpr, run_dir


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scores", help="thư mục file điểm (mặc định: toàn bộ paths.scores)")
    ap.add_argument("--out", default="results/thresholds")
    ap.add_argument("--repeats", type=int)
    ap.add_argument("--config")
    args = ap.parse_args()

    cfg = load_config(args.config)
    tc = cfg["thresholds"]
    df = run_dir(resolve(args.scores or cfg["paths"]["scores"]),
                 alphas=tc["alphas"], calib_sizes=tc["calib_sizes"],
                 repeats=args.repeats or tc["repeats"], methods=tc["methods"])
    out = resolve(args.out)
    out.mkdir(parents=True, exist_ok=True)
    df.to_csv(out / "per_category.csv", index=False)
    pooled = pooled_fpr(df)
    pooled.to_csv(out / "pooled.csv", index=False)

    auroc = df.groupby(["dataset", "model", "category"])["image_auroc"].first()
    print("AUROC cấp ảnh trung bình:")
    print(auroc.groupby(["dataset", "model"]).mean().round(4).to_string())

    summary = (pooled[pooled["alpha"] == 0.05]
               .groupby(["dataset", "model", "method", "n_label"])
               .agg(fpr_mean=("pooled_fpr", "mean"), fpr_std=("pooled_fpr", "std"),
                    fnr_mean=("pooled_fnr", "mean"), n_categories=("n_categories", "max"),
                    undefined_rate=("pooled_fpr", lambda x: x.isna().mean())))
    with pd.option_context("display.width", 160, "display.max_rows", 200):
        print("\nFPR gộp (alpha=0.05) theo phương pháp và số ảnh hiệu chỉnh mỗi loại:")
        print(summary.round(4).to_string())
    print(f"\nĐã ghi {out / 'per_category.csv'} và {out / 'pooled.csv'}")


if __name__ == "__main__":
    main()
