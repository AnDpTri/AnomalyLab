"""Bảng chỉ số phát hiện và định vị (AUROC ảnh, AUROC điểm ảnh, AUPRO) theo loại × mô hình.

    python scripts/detection_table.py --dataset mvtec_ad
Ghi results/tables/<dataset>_detection.csv và in bảng LaTeX (các dòng) để chép vào báo cáo.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

from _common import resolve

from datn.eval.metrics import aupro, image_auroc, pixel_auroc
from datn.scores import ScoreFile

ORDER = ["patchcore", "efficient_ad", "fastflow"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", default="mvtec_ad")
    ap.add_argument("--scores", default="scores")
    a = ap.parse_args()
    rows = []
    for f in sorted(Path(resolve(a.scores), a.dataset).rglob("*.npz")):
        sf = ScoreFile.load(f)
        has_mask = sf.test_masks is not None and sf.test_masks.any()
        rows.append(dict(model=sf.meta["model"], category=sf.meta["category"],
                         img_auroc=image_auroc(sf.test_scores, sf.test_labels),
                         pix_auroc=pixel_auroc(sf.test_maps, sf.test_masks) if has_mask else float("nan"),
                         aupro=aupro(sf.test_maps, sf.test_masks) if has_mask else float("nan"),
                         train_s=sf.meta.get("train_seconds"), ms_per_img=1000 * sf.meta.get("predict_seconds_per_image", 0)))
    df = pd.DataFrame(rows)
    out = resolve("results/tables")
    out.mkdir(parents=True, exist_ok=True)
    df.to_csv(out / f"{a.dataset}_detection.csv", index=False)
    piv = df.pivot_table(index="category", columns="model", values=["img_auroc", "pix_auroc", "aupro"])
    models = [m for m in ORDER if m in set(df.model)]
    print(df.groupby("model")[["img_auroc", "pix_auroc", "aupro", "train_s", "ms_per_img"]].agg(["mean", "count"]).round(3).to_string())
    print("\n% LaTeX: loại & (AUROC ảnh, AUROC điểm ảnh, AUPRO) cho từng mô hình")
    for cat, r in piv.iterrows():
        cells = []
        for m in models:
            for k in ("img_auroc", "pix_auroc", "aupro"):
                v = r.get((k, m))
                cells.append("--" if pd.isna(v) else f"{100 * v:.1f}")
        print(cat.replace("_", r"\_") + " & " + " & ".join(cells) + r" \\")
    means = df.groupby("model")[["img_auroc", "pix_auroc", "aupro"]].mean()
    print(r"\textbf{Trung bình} & " + " & ".join(f"{100 * means.loc[m, k]:.1f}" for m in models
                                              for k in ("img_auroc", "pix_auroc", "aupro")) + r" \\")


if __name__ == "__main__":
    main()
