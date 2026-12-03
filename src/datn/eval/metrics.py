"""Chỉ số đánh giá phát hiện, định vị và chất lượng ngưỡng."""

from __future__ import annotations

import numpy as np
from scipy import ndimage, stats
from sklearn.metrics import roc_auc_score

# ---------------------------------------------------------------- phát hiện / định vị


def image_auroc(scores, labels) -> float:
    return float(roc_auc_score(np.asarray(labels), np.asarray(scores)))


def pixel_auroc(maps, masks) -> float:
    m = np.asarray(masks).astype(bool).ravel()
    if m.all() or not m.any():
        return float("nan")
    return float(roc_auc_score(m, np.asarray(maps, dtype=np.float32).ravel()))


def aupro(maps, masks, fpr_limit: float = 0.3, n_steps: int = 300) -> float:
    """Diện tích dưới đường PRO-FPR đến ``fpr_limit``, chuẩn hoá về [0, 1].

    PRO tại một ngưỡng là trung bình, trên mọi vùng lỗi liên thông (8-lân cận),
    của tỉ lệ điểm ảnh trong vùng bị đánh dấu. FPR tính trên điểm ảnh bình thường
    của toàn bộ ảnh test.
    """
    maps = np.asarray(maps, dtype=np.float32)
    masks = np.asarray(masks).astype(bool)
    if maps.shape != masks.shape:
        raise ValueError(f"Kích thước bản đồ {maps.shape} khác mặt nạ {masks.shape}")
    structure = np.ones((3, 3), dtype=bool)
    regions: list[np.ndarray] = []
    for amap, mask in zip(maps, masks):
        if not mask.any():
            continue
        lab, k = ndimage.label(mask, structure=structure)
        for i in range(1, k + 1):
            regions.append(np.sort(amap[lab == i]))
    if not regions:
        return float("nan")
    normal = np.sort(maps[~masks])
    n = normal.size
    fprs = np.linspace(0, fpr_limit, n_steps + 1)
    # Ngưỡng t_j sao cho tỉ lệ điểm ảnh bình thường > t_j xấp xỉ fprs[j].
    idx = np.clip(np.ceil((1 - fprs) * n).astype(int) - 1, 0, n - 1)
    thr = normal[idx]
    actual_fpr = 1 - np.searchsorted(normal, thr, side="right") / n
    pro = np.zeros_like(thr, dtype=np.float64)
    for r in regions:
        pro += 1 - np.searchsorted(r, thr, side="right") / r.size
    pro /= len(regions)
    order = np.argsort(actual_fpr)
    x, y = actual_fpr[order], pro[order]
    keep = x <= fpr_limit
    x, y = np.append(x[keep], fpr_limit), np.append(y[keep], np.interp(fpr_limit, x, y))
    return float(np.trapezoid(y, x) / fpr_limit)


# ---------------------------------------------------------------- chất lượng ngưỡng


def threshold_metrics(scores, labels, threshold: float) -> dict:
    """Quyết định bất thường khi ``score > threshold``."""
    s = np.asarray(scores, dtype=np.float64)
    y = np.asarray(labels).astype(bool)
    pred = s > threshold
    tp = int((pred & y).sum())
    fp = int((pred & ~y).sum())
    fn = int((~pred & y).sum())
    tn = int((~pred & ~y).sum())
    fpr = fp / (fp + tn) if fp + tn else float("nan")
    fnr = fn / (fn + tp) if fn + tp else float("nan")
    prec = tp / (tp + fp) if tp + fp else 0.0
    rec = tp / (tp + fn) if tp + fn else float("nan")
    f1 = 2 * prec * rec / (prec + rec) if prec + rec else 0.0
    return {"fpr": fpr, "fnr": fnr, "precision": prec, "recall": rec, "f1": f1,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn}


def oracle_f1_threshold(scores, labels) -> float:
    """Ngưỡng tham chiếu chọn BẰNG NHÃN test: tối đa F1. Chỉ dùng để so sánh."""
    s = np.asarray(scores, dtype=np.float64)
    y = np.asarray(labels).astype(bool)
    cands = np.unique(s)
    # Thử ngưỡng nằm ngay dưới từng giá trị điểm.
    cands = np.concatenate([[cands[0] - 1e-12], cands])
    best_t, best_f1 = cands[0], -1.0
    for t in cands:
        f1 = threshold_metrics(s, y, t)["f1"]
        if f1 > best_f1:
            best_t, best_f1 = t, f1
    return float(best_t)


def oracle_fpr_threshold(scores, labels, alpha: float) -> float:
    """Ngưỡng tham chiếu chọn BẰNG NHÃN test: nhỏ nhất mà FPR test <= alpha."""
    s = np.sort(np.asarray(scores, dtype=np.float64)[~np.asarray(labels).astype(bool)])
    n = s.size
    k = int(np.floor(alpha * n))  # số ảnh bình thường được phép báo nhầm
    return float(s[n - k - 1])


# ---------------------------------------------------------------- thống kê


def bootstrap_ci(values, stat=np.mean, n_boot: int = 2000, ci: float = 0.95, seed: int = 0):
    v = np.asarray(values, dtype=np.float64)
    v = v[np.isfinite(v)]
    if v.size == 0:
        return float("nan"), float("nan"), float("nan")
    rng = np.random.default_rng(seed)
    boots = np.array([stat(v[rng.integers(0, v.size, v.size)]) for _ in range(n_boot)])
    lo, hi = np.quantile(boots, [(1 - ci) / 2, (1 + ci) / 2])
    return float(stat(v)), float(lo), float(hi)


def paired_wilcoxon(a, b) -> dict:
    """Kiểm định Wilcoxon ghép cặp (vd. theo loại sản phẩm) giữa hai phương pháp."""
    a, b = np.asarray(a, dtype=np.float64), np.asarray(b, dtype=np.float64)
    ok = np.isfinite(a) & np.isfinite(b)
    a, b = a[ok], b[ok]
    if a.size < 2 or np.allclose(a, b):
        return {"n": int(a.size), "statistic": float("nan"), "pvalue": float("nan")}
    r = stats.wilcoxon(a, b)
    return {"n": int(a.size), "statistic": float(r.statistic), "pvalue": float(r.pvalue),
            "median_diff": float(np.median(a - b))}
