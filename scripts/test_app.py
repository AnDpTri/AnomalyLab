"""Kiểm thử ứng dụng đầu–cuối trên CPU: chạy Detector trên toàn bộ ảnh kiểm thử của một loại.

Đo: độ trễ mỗi ảnh (gồm đọc ảnh, tiền xử lý, suy luận, ngưỡng, mô tả vùng), độ khớp điểm với tệp
điểm trích trên GPU, và độ đúng của kết luận ở FPR mục tiêu alpha.

    python scripts/test_app.py --bundle bundles/mvtec_ad_patchcore_carpet --data data/mvtec_ad --scores scores/mvtec_ad/patchcore
"""

from __future__ import annotations

import argparse
import json
import statistics
import time
from pathlib import Path

import numpy as np
import torch
from PIL import Image

from _common import resolve

from datn.inference import Detector
from datn.scores import ScoreFile


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bundle", required=True)
    ap.add_argument("--data", required=True, help="thư mục gốc bộ dữ liệu (đường dẫn trong tệp điểm tương đối với nó)")
    ap.add_argument("--scores", required=True)
    ap.add_argument("--alpha", type=float, default=0.05)
    ap.add_argument("--threads", type=int, default=4, help="giới hạn luồng CPU để không làm máy quá tải")
    a = ap.parse_args()
    torch.set_num_threads(a.threads)

    det = Detector(resolve(a.bundle), device="cpu")
    cat = det.calib["category"]
    sf = ScoreFile.load(Path(resolve(a.scores)) / f"{cat}_seed0.npz", maps=False)
    root = Path(resolve(a.data))
    det.predict(Image.open(root / sf.test_paths[0]))  # khởi động

    lat, diffs, rows = [], [], []
    for path, ref, y in zip(sf.test_paths, sf.test_scores, sf.test_labels):
        t0 = time.perf_counter()
        img = Image.open(root / path)
        p = det.predict(img, alpha=a.alpha)
        lat.append(time.perf_counter() - t0)
        diffs.append(abs(p.score - float(ref)) / max(1e-9, abs(float(ref))))
        rows.append((int(y), int(p.is_anomalous), len(p.regions)))
    r = np.array(rows)
    nor, ano = r[r[:, 0] == 0], r[r[:, 0] == 1]
    res = {
        "category": cat, "model": det.name, "n_images": len(r), "cpu_threads": a.threads,
        "latency_ms_median": round(1000 * statistics.median(lat), 1),
        "latency_ms_p95": round(1000 * float(np.quantile(lat, 0.95)), 1),
        "latency_ms_max": round(1000 * max(lat), 1),
        "score_rel_diff_max": float(max(diffs)),
        "fpr": float(nor[:, 1].mean()), "fnr": float(1 - ano[:, 1].mean()),
        "accuracy": float((r[:, 0] == r[:, 1]).mean()),
        "anomalous_with_region": float((ano[:, 2] > 0).mean()),
    }
    print(json.dumps(res, ensure_ascii=False))
    out = resolve("results/app_tests")
    out.mkdir(parents=True, exist_ok=True)
    (out / f"{det.calib['dataset']}_{det.name}_{cat}.json").write_text(json.dumps(res, ensure_ascii=False, indent=1),
                                                                     encoding="utf-8")


if __name__ == "__main__":
    main()
