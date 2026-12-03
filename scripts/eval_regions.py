"""Đánh giá định lượng phần mô tả vùng lỗi (ngưỡng điểm ảnh chỉ lấy từ ảnh hiệu chỉnh).

Với mỗi loại sản phẩm: ngưỡng điểm ảnh = conformal trên giá trị lớn nhất của bản đồ ở từng ảnh hiệu chỉnh.
Trên tập kiểm thử đo:
* ảnh bình thường: tỉ lệ ảnh bị vẽ ít nhất một vùng lỗi (FPR mức vùng);
* ảnh lỗi: tỉ lệ ảnh có vùng dự đoán chạm mặt nạ thật (phát hiện vùng), IoU điểm ảnh,
  và sai lệch tương đối của tổng diện tích dự đoán so với diện tích thật.

    python scripts/eval_regions.py --scores scores/mvtec_ad/patchcore
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from _common import resolve

from datn.regions import describe_regions, pixel_threshold
from datn.scores import ScoreFile


def evaluate_file(sf: ScoreFile, alpha: float = 0.05, min_area_pct: float = 0.05, rel_peak: float = 0.5) -> dict:
    t_pix = pixel_threshold(sf.calib_maps, alpha)
    base = float(np.median(sf.calib_maps.astype(np.float32)))  # chỉ từ ảnh hiệu chỉnh
    rows = []
    for amap, mask, y in zip(sf.test_maps.astype(np.float32), sf.test_masks.astype(bool), sf.test_labels):
        regs = describe_regions(amap, t_pix, min_area_pct, base=base, rel_peak=rel_peak)
        pred = np.zeros_like(mask)
        for r in regs:
            x, yb, w, h = r.bbox
            pred[yb:yb + h, x:x + w] |= amap[yb:yb + h, x:x + w] >= base + rel_peak * (r.peak_score - base)
        inter, union = (pred & mask).sum(), (pred | mask).sum()
        rows.append(dict(label=int(y), n_regions=len(regs), hit=bool(inter > 0),
                         iou=inter / union if union else np.nan,
                         area_rel_err=(pred.sum() - mask.sum()) / mask.sum() if mask.sum() else np.nan))
    d = pd.DataFrame(rows)
    nor, ano = d[d.label == 0], d[d.label == 1]
    return {"dataset": sf.meta["dataset"], "model": sf.meta["model"], "category": sf.meta["category"],
            "n_normal": len(nor), "n_anomalous": len(ano),
            "region_fpr": float((nor.n_regions > 0).mean()),
            "region_hit_rate": float(ano.hit.mean()),
            "iou_mean": float(ano.iou.mean()),
            "area_rel_err_median": float(ano.area_rel_err.median())}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scores", required=True)
    ap.add_argument("--alpha", type=float, default=0.05)
    ap.add_argument("--out", default="results/regions")
    a = ap.parse_args()
    files = sorted(Path(resolve(a.scores)).rglob("*.npz"))
    df = pd.DataFrame([evaluate_file(ScoreFile.load(f), a.alpha) for f in files])
    out = resolve(a.out)
    out.mkdir(parents=True, exist_ok=True)
    name = "_".join(Path(a.scores).parts[-2:])
    df.to_csv(out / f"{name}.csv", index=False)
    with pd.option_context("display.width", 160):
        print(df.round(3).to_string(index=False))
    tot_n = df.n_normal.sum()
    print(f"\nGộp: FPR vùng = {(df.region_fpr * df.n_normal).sum() / tot_n:.3f}; "
          f"tỉ lệ trúng vùng = {(df.region_hit_rate * df.n_anomalous).sum() / df.n_anomalous.sum():.3f}; "
          f"IoU TB theo loại = {df.iou_mean.mean():.3f}")


if __name__ == "__main__":
    main()
