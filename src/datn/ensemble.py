"""Ensemble cấp điểm ảnh: gộp có trọng số điểm đã chuẩn hoá của nhiều mô hình.

Quy trình (chỉ dùng ảnh bình thường của kho hiệu chỉnh, không dùng nhãn test):

1. Tách kho hiệu chỉnh thành phần *tham chiếu* (``ref_fraction``) và phần *giữ lại*.
2. Trên phần tham chiếu, ước lượng thang đo bền vững cho từng mô hình:
   z = (s - median) / max(MAD, 0.1 * std)  (MAD không nhân 1.4826, chỉ cần cùng thang).
3. Điểm gộp = tổng có trọng số của z.
4. Ngưỡng = phương pháp ngưỡng của dự án (mặc định conformal) trên điểm gộp của phần
   giữ lại. Vì phần giữ lại không dùng để ước lượng thang đo, điểm gộp của nó và của
   ảnh bình thường mới vẫn hoán đổi được nên bảo đảm FPR của conformal còn hiệu lực.

Trọng số mặc định PatchCore 0,6 / EfficientAD 0,3 / FastFlow 0,1 được chọn bằng
leave-one-dataset-out (``select_weights``) trên điểm thô đã lưu; xem
``scripts/ensemble_eval.py`` và ``results/report_numbers/ensemble.md``.
"""

from __future__ import annotations

import itertools
from dataclasses import dataclass, field

import numpy as np

from .thresholds import compute_threshold

MODELS = ("patchcore", "efficient_ad", "fastflow")
DEFAULT_WEIGHTS = {"patchcore": 0.6, "efficient_ad": 0.3, "fastflow": 0.1}


@dataclass
class RobustScale:
    """Chuẩn hoá bền vững một mô hình: z = (s - center) / scale."""

    center: float
    scale: float

    @classmethod
    def fit(cls, s) -> "RobustScale":
        s = np.asarray(s, dtype=np.float64).ravel()
        if s.size == 0 or not np.all(np.isfinite(s)):
            raise ValueError("Điểm tham chiếu rỗng hoặc có giá trị không hữu hạn")
        center = float(np.median(s))
        mad = float(np.median(np.abs(s - center)))
        scale = max(mad, 0.1 * float(s.std()))
        return cls(center, scale if scale > 0 else 1.0)

    def __call__(self, s) -> np.ndarray:
        return (np.asarray(s, dtype=np.float64) - self.center) / self.scale


def normalize_weights(weights: dict[str, float]) -> dict[str, float]:
    w = {m: float(v) for m, v in weights.items() if v > 0}
    total = sum(w.values())
    if not w or total <= 0:
        raise ValueError("Cần ít nhất một trọng số dương")
    return {m: v / total for m, v in w.items()}


def split_calibration(n: int, ref_fraction: float = 1 / 3, seed: int = 0) -> tuple[np.ndarray, np.ndarray]:
    """Chỉ số (tham chiếu, giữ lại) của kho hiệu chỉnh n ảnh."""
    if n < 2:
        raise ValueError("Cần ít nhất 2 ảnh hiệu chỉnh")
    n_ref = min(max(1, int(n * ref_fraction)), n - 1)
    perm = np.random.default_rng(seed).permutation(n)
    return np.sort(perm[:n_ref]), np.sort(perm[n_ref:])


@dataclass
class ScoreEnsemble:
    """Ensemble đã hiệu chỉnh cho một loại sản phẩm."""

    weights: dict[str, float]
    scales: dict[str, RobustScale]
    holdout_scores: np.ndarray  # điểm gộp của phần giữ lại, dùng đặt ngưỡng
    info: dict = field(default_factory=dict)

    @classmethod
    def fit(cls, calib_scores: dict[str, np.ndarray], weights: dict[str, float] | None = None,
            ref_fraction: float = 1 / 3, seed: int = 0) -> "ScoreEnsemble":
        """``calib_scores``: điểm thô của *cùng* các ảnh hiệu chỉnh theo từng mô hình."""
        w = normalize_weights(weights or DEFAULT_WEIGHTS)
        missing = [m for m in w if m not in calib_scores]
        if missing:
            raise ValueError(f"Thiếu điểm hiệu chỉnh của mô hình: {missing}")
        arrs = {m: np.asarray(calib_scores[m], dtype=np.float64).ravel() for m in w}
        sizes = {a.size for a in arrs.values()}
        if len(sizes) != 1:
            raise ValueError("Các mô hình phải có cùng số ảnh hiệu chỉnh (cùng thứ tự ảnh)")
        ref, hold = split_calibration(sizes.pop(), ref_fraction, seed)
        scales = {m: RobustScale.fit(a[ref]) for m, a in arrs.items()}
        hold_scores = sum(w[m] * scales[m](arrs[m][hold]) for m in w)
        return cls(w, scales, np.asarray(hold_scores), {"n_ref": int(ref.size), "n_holdout": int(hold.size)})

    def z(self, scores: dict[str, np.ndarray]) -> dict[str, np.ndarray]:
        return {m: self.scales[m](scores[m]) for m in self.weights}

    def score(self, scores: dict[str, np.ndarray | float]) -> np.ndarray:
        """Điểm gộp cho ảnh mới; ``scores``: điểm thô theo mô hình."""
        z = self.z(scores)
        return sum(self.weights[m] * z[m] for m in self.weights)

    def threshold(self, alpha: float = 0.05, method: str = "conformal") -> float:
        """Ngưỡng điểm gộp; nếu phương pháp không xác định (ít ảnh) thì lùi về phân vị."""
        r = compute_threshold(method, self.holdout_scores, alpha)
        if not r.defined:
            r = compute_threshold("quantile", self.holdout_scores, alpha)
        return r.value

    def predict(self, scores: dict[str, np.ndarray | float], alpha: float = 0.05,
                method: str = "conformal") -> np.ndarray:
        return np.asarray(self.score(scores)) > self.threshold(alpha, method)


def normalize_map(amap, base: float, threshold: float) -> np.ndarray:
    """Đưa bản đồ bất thường về thang chung: nền bình thường (trung vị điểm ảnh của ảnh hiệu chỉnh) = 0,
    ngưỡng điểm ảnh = 1. Không phụ thuộc dấu của điểm (FastFlow cho bản đồ âm, ngưỡng âm), khác với
    chia trực tiếp cho ngưỡng."""
    span = float(threshold) - float(base)
    if not np.isfinite(span) or span <= 0:
        span = 1.0
    return (np.asarray(amap, dtype=np.float32) - np.float32(base)) / np.float32(span)


@dataclass
class EnsemblePrediction:
    score: float
    is_anomalous: bool
    threshold: float
    anomaly_map: np.ndarray  # bản đồ gộp, thang "bội số ngưỡng điểm ảnh" (1 = ngưỡng)
    heatmap_range: tuple[float, float]
    regions: list
    members: list[dict]
    holdout_scores: np.ndarray
    seconds: float


class EnsembleDetector:
    """Suy luận ensemble từ các gói (``bundles/<dataset>_<model>_<category>``) của cùng một loại.

    Điểm ảnh: ``ScoreEnsemble`` trên ``calib_scores`` của các gói (cùng ảnh, cùng thứ tự; kiểm tra
    bằng digest của kho hiệu chỉnh). Bản đồ: mỗi bản đồ đưa về thang chung bằng ``normalize_map``
    (nền bình thường = 0, ngưỡng điểm ảnh của chính mô hình = 1) rồi gộp cùng trọng số, nên ngưỡng
    vùng của bản đồ gộp là 1. Đánh giá P-AUROC/AUPRO: ``scripts/report_assets.py --only pixel``.
    """

    def __init__(self, detectors: dict, weights: dict[str, float] | None = None, seed: int = 0):
        w = normalize_weights({m: v for m, v in (weights or DEFAULT_WEIGHTS).items() if m in detectors})
        digests = {d.calib.get("digest", {}).get("calib") for d in detectors.values()}
        if len(digests) != 1 or None in digests:
            raise ValueError("Các gói không dùng cùng kho hiệu chỉnh (digest khác nhau)")
        self.detectors = {m: detectors[m] for m in w}
        self.ensemble = ScoreEnsemble.fit({m: d.calib_scores for m, d in self.detectors.items()}, w, seed=seed)
        self.weights = self.ensemble.weights

    def predict(self, image, alpha: float = 0.05, method: str = "conformal",
                min_area_pct: float = 0.05) -> EnsemblePrediction:
        import time

        import cv2

        from .regions import describe_regions

        t0 = time.perf_counter()
        preds, members = {}, []
        fused_map, lo, hi, base, shape = 0.0, 0.0, 0.0, 0.0, None
        for m, det in self.detectors.items():
            p = det.predict(image, alpha=alpha, method=method, min_area_pct=min_area_pct)
            preds[m] = p
            shape = shape or p.anomaly_map.shape
            amap = p.anomaly_map if p.anomaly_map.shape == shape else cv2.resize(p.anomaly_map, shape[::-1])
            hl, hh = det.calib["heatmap_range"]
            scaled = normalize_map(amap, hl, p.pixel_threshold)
            fused_map = fused_map + self.weights[m] * scaled
            hi += self.weights[m] * float(normalize_map(np.float32(hh), hl, p.pixel_threshold))
            members.append({"model": m, "weight": self.weights[m], "score": p.score,
                            "z": float(self.ensemble.scales[m](p.score)), "anomalous": p.is_anomalous,
                            "threshold": p.threshold})
        score = float(self.ensemble.score({m: p.score for m, p in preds.items()}))
        thr = self.ensemble.threshold(alpha, method)
        anomalous = score > thr
        fused_map = np.asarray(fused_map, dtype=np.float32)
        regions = describe_regions(fused_map, 1.0, min_area_pct, base=0.0) if anomalous else []
        return EnsemblePrediction(score, anomalous, thr, fused_map, (lo, max(hi, lo + 1e-6)), regions, members,
                                  self.ensemble.holdout_scores, time.perf_counter() - t0)


def weight_grid(models=MODELS, step: float = 0.1) -> list[dict[str, float]]:
    """Mọi bộ trọng số không âm, tổng bằng 1, bước ``step``."""
    k = round(1 / step)
    return [{m: c / k for m, c in zip(models, combo)}
            for combo in itertools.product(range(k + 1), repeat=len(models)) if sum(combo) == k]


def select_weights(fused_auroc: np.ndarray, grid: list[dict[str, float]], groups: np.ndarray,
                   held_out) -> dict[str, float]:
    """Chọn bộ trọng số có AUROC trung bình cao nhất trên các nhóm KHÁC ``held_out``.

    ``fused_auroc[i, j]``: AUROC của loại i với bộ trọng số ``grid[j]``; ``groups[i]``:
    nhóm của loại i (bộ dữ liệu cho leave-one-dataset-out). Nhãn của nhóm đang đánh giá
    không được dùng.
    """
    mask = np.asarray(groups) != held_out
    if not mask.any():
        raise ValueError("Không còn nhóm nào để chọn trọng số")
    return grid[int(np.asarray(fused_auroc)[mask].mean(axis=0).argmax())]
