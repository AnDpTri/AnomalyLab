"""Thực nghiệm chọn ngưỡng trên điểm thô đã lưu (chạy trên CPU).

Với mỗi file điểm, mỗi alpha, mỗi cỡ tập hiệu chỉnh n và mỗi lần lặp, lấy mẫu
không hoàn lại n ảnh từ kho hiệu chỉnh, tính ngưỡng theo từng phương pháp rồi
đo trên tập test. Kết quả là bảng dài, mỗi dòng một (phương pháp, alpha, n, lần lặp).
"""

from __future__ import annotations

import zlib
from pathlib import Path

import numpy as np
import pandas as pd

from ..eval.metrics import image_auroc, oracle_f1_threshold, oracle_fpr_threshold, threshold_metrics
from ..scores import ScoreFile
from ..thresholds import compute_threshold


def _sizes(calib_sizes, pool: int) -> list[tuple[int, str]]:
    """(n, nhãn) theo thứ tự cố định: các cỡ số tăng dần rồi "all".

    Một cỡ số bằng đúng kích thước kho vẫn mang nhãn số của nó (trước đây bị gán "all", làm loại có kho
    vừa đủ, vd. toothbrush với 20 ảnh, rơi khỏi nhóm n=20). "all" luôn là toàn bộ kho.
    """
    nums = sorted({int(c) for c in calib_sizes if c != "all" and int(c) <= pool})
    out = [(n, str(n)) for n in nums]
    if "all" in calib_sizes:
        out.append((pool, "all"))
    return out


def run_file(
    sf: ScoreFile,
    alphas=(0.05, 0.01),
    calib_sizes=(10, 20, 30, 50, 75, 100, "all"),
    repeats: int = 50,
    methods: dict | None = None,
    seed: int = 0,
    extra: dict | None = None,
    include_oracle: bool = True,
) -> pd.DataFrame:
    """``extra``: {tên: hàm(calib_scores, calib_maps, alpha) -> ThresholdResult}, vd. ngưỡng thích nghi.

    Các lần lấy mẫu được seed theo (dataset, category, model) nên mọi phương pháp, kể cả
    ``extra`` ở các lần gọi khác nhau, dùng ĐÚNG cùng các tập hiệu chỉnh: so sánh ghép cặp được.
    """
    if methods is None:
        methods = {m: {} for m in ("quantile", "mean_ksigma", "kde", "evt", "conformal", "tolerance")}
    extra = extra or {}
    meta = sf.meta
    base = {"dataset": meta["dataset"], "category": meta["category"], "model": meta["model"],
            "split_seed": meta["split_seed"]}
    pool = sf.calib_scores
    y, s = sf.test_labels, sf.test_scores
    rows = []

    # Ngưỡng tham chiếu dùng nhãn test: chỉ để so sánh, không phải phương pháp hợp lệ.
    oracles = [("oracle_f1", oracle_f1_threshold(s, y))] + [
        (f"oracle_fpr@{a}", oracle_fpr_threshold(s, y, a)) for a in alphas
    ] if include_oracle else []
    for name, t in oracles:
        rows.append({**base, "method": name, "alpha": np.nan, "n_calib": 0, "n_label": "oracle", "repeat": 0,
                     "defined": True, "threshold": t, **threshold_metrics(s, y, t)})

    rng = np.random.default_rng(seed + zlib.crc32(f"{base['dataset']}/{base['category']}/{base['model']}".encode()))
    for n, label in _sizes(calib_sizes, pool.size):
        # "all": một lần. Cỡ số bằng đúng kho (vd. toothbrush n=20) vẫn phải có mặt ở MỌI lần lặp, vì FPR gộp
        # được tính theo từng lần lặp; tập rút luôn là cả kho nên kết quả các lần giống nhau.
        reps = 1 if label == "all" else repeats
        for r in range(reps):
            idx = rng.choice(pool.size, size=n, replace=False)
            calib = pool[idx]
            cmaps = sf.calib_maps[idx] if sf.calib_maps is not None else None
            for alpha in alphas:
                todo = [(m, lambda m=m, kw=kw: compute_threshold(m, calib, alpha, **kw)) for m, kw in methods.items()]
                todo += [(m, lambda fn=fn: fn(calib, cmaps, alpha)) for m, fn in extra.items()]
                for m, fn in todo:
                    res = fn()
                    row = {**base, "method": m, "alpha": alpha, "n_calib": n,
                           "n_label": label, "repeat": r,
                           "defined": res.defined, "threshold": res.value}
                    if res.defined:
                        row.update(threshold_metrics(s, y, res.value))
                    rows.append(row)
    df = pd.DataFrame(rows)
    df["image_auroc"] = image_auroc(s, y)
    return df


def pooled_fpr(df: pd.DataFrame) -> pd.DataFrame:
    """FPR gộp theo bộ dữ liệu: tổng FP / tổng ảnh bình thường trên mọi loại sản phẩm.

    Nhóm theo ``n_label`` (cỡ tập hiệu chỉnh mỗi loại, hoặc "all" = cả kho).
    Loại có kho hiệu chỉnh nhỏ hơn n không tham gia nhóm đó (xem ``n_categories``).
    Lần lặp có loại "không xác định" ngưỡng thì FPR gộp để NaN (xem ``n_undefined``).
    """
    d = df[df["alpha"].notna()]
    keys = ["dataset", "model", "method", "alpha", "n_label", "repeat"]
    g = d.groupby(keys)
    out = g.agg(fp=("fp", "sum"), tn=("tn", "sum"), fn=("fn", "sum"), tp=("tp", "sum"),
                n_categories=("category", "nunique"), n_undefined=("defined", lambda x: int((~x).sum())))
    out["pooled_fpr"] = out["fp"] / (out["fp"] + out["tn"])
    out["pooled_fnr"] = out["fn"] / (out["fn"] + out["tp"])
    out.loc[out["n_undefined"] > 0, ["pooled_fpr", "pooled_fnr"]] = np.nan
    return out.reset_index()


def run_dir(scores_dir: str | Path, **kwargs) -> pd.DataFrame:
    files = sorted(Path(scores_dir).rglob("*.npz"))
    if not files:
        raise FileNotFoundError(f"Không có file điểm trong {scores_dir}")
    return pd.concat([run_file(ScoreFile.load(f, maps=False), **kwargs) for f in files], ignore_index=True)
