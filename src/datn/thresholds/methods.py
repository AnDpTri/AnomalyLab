"""Các phương pháp chọn ngưỡng chỉ dùng điểm bất thường của ảnh bình thường.

Quy ước chung: ảnh bị coi là bất thường khi ``score > threshold``.
Mỗi phương pháp nhận mảng điểm hiệu chỉnh ``s`` (chỉ ảnh bình thường) và tỉ lệ
báo động nhầm mục tiêu ``alpha``, trả về :class:`ThresholdResult`.
Khi số ảnh hiệu chỉnh không đủ cho phương pháp, kết quả có ``defined=False``
("không xác định") thay vì một ngưỡng tuỳ tiện.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field

import numpy as np
from scipy import optimize, stats


@dataclass
class ThresholdResult:
    value: float
    defined: bool = True
    info: dict = field(default_factory=dict)

    @classmethod
    def undefined(cls, reason: str, **info) -> "ThresholdResult":
        return cls(float("nan"), False, {"reason": reason, **info})


def _check(s: np.ndarray, alpha: float) -> np.ndarray:
    s = np.asarray(s, dtype=np.float64).ravel()
    if not 0 < alpha < 1:
        raise ValueError("alpha phải nằm trong (0, 1)")
    if s.size == 0 or not np.all(np.isfinite(s)):
        raise ValueError("Điểm hiệu chỉnh rỗng hoặc có giá trị không hữu hạn")
    return s


def quantile(s, alpha: float) -> ThresholdResult:
    """Phân vị thực nghiệm mức 1-alpha (nội suy tuyến tính)."""
    s = _check(s, alpha)
    if s.size < 2:
        return ThresholdResult.undefined("cần ít nhất 2 ảnh", n=s.size)
    return ThresholdResult(float(np.quantile(s, 1 - alpha)))


def mean_ksigma(s, alpha: float, k: float | None = None) -> ThresholdResult:
    """mu + k*sigma; mặc định k = z_{1-alpha} (đúng nếu điểm phân phối chuẩn)."""
    s = _check(s, alpha)
    if s.size < 2:
        return ThresholdResult.undefined("cần ít nhất 2 ảnh", n=s.size)
    k = stats.norm.ppf(1 - alpha) if k is None else k
    return ThresholdResult(float(s.mean() + k * s.std(ddof=1)), info={"k": float(k)})


def kde(s, alpha: float) -> ThresholdResult:
    """Phân vị 1-alpha của ước lượng mật độ nhân Gauss (băng thông Scott)."""
    s = _check(s, alpha)
    if s.size < 3 or np.ptp(s) == 0:
        return ThresholdResult.undefined("cần ít nhất 3 ảnh có điểm khác nhau", n=s.size)
    bw = stats.gaussian_kde(s).factor * s.std(ddof=1)

    def cdf_gap(t):
        return stats.norm.cdf((t - s) / bw).mean() - (1 - alpha)

    lo, hi = s.min() - 10 * bw, s.max() + 10 * bw
    t = optimize.brentq(cdf_gap, lo, hi, xtol=1e-10 * max(1.0, abs(hi)))
    return ThresholdResult(float(t), info={"bandwidth": float(bw)})


def evt(s, alpha: float, tail_fraction: float = 0.2, min_exceedances: int = 10) -> ThresholdResult:
    """Peaks-over-threshold: khớp phân phối Pareto tổng quát cho phần đuôi trên."""
    s = _check(s, alpha)
    n = s.size
    if alpha >= tail_fraction:
        return ThresholdResult.undefined("alpha phải nhỏ hơn tail_fraction")
    u = float(np.quantile(s, 1 - tail_fraction))
    y = s[s > u] - u
    if y.size < min_exceedances:
        return ThresholdResult.undefined("không đủ điểm vượt ngưỡng đuôi", n=n, exceedances=int(y.size))
    xi, _, sigma = stats.genpareto.fit(y, floc=0)
    r = alpha * n / y.size  # xác suất vượt mức t, tính trong phần đuôi
    if abs(xi) < 1e-6:
        t = u - sigma * math.log(r)
    else:
        t = u + sigma / xi * (r ** (-xi) - 1)
    return ThresholdResult(float(t), info={"u": u, "xi": float(xi), "sigma": float(sigma), "exceedances": int(y.size)})


def conformal(s, alpha: float) -> ThresholdResult:
    """Ngưỡng tương đương với luật p-value conformal ``p <= alpha``.

    t = s_(k) với k = ceil((n+1)(1-alpha)). Bảo đảm FPR kỳ vọng <= alpha khi ảnh
    bình thường mới và ảnh hiệu chỉnh hoán đổi được. Cần n >= 1/alpha - 1.
    """
    s = _check(s, alpha)
    n = s.size
    k = math.ceil((n + 1) * (1 - alpha))
    if k > n:
        return ThresholdResult.undefined("cần n >= 1/alpha - 1", n=n, n_min=math.ceil(1 / alpha - 1))
    return ThresholdResult(float(np.sort(s)[k - 1]), info={"k": k})


def tolerance(s, alpha: float, confidence: float = 0.9) -> ThresholdResult:
    """Giới hạn dung sai phi tham số trên (Wilks).

    Chọn thống kê thứ tự nhỏ nhất X_(r) sao cho với xác suất >= confidence, ít nhất
    (1-alpha) phân phối ảnh bình thường nằm dưới ngưỡng. Độ phủ F(X_(r)) ~ Beta(r, n-r+1).
    """
    s = _check(s, alpha)
    n = s.size
    r = np.arange(1, n + 1)
    ok = stats.beta.sf(1 - alpha, r, n - r + 1) >= confidence
    if not ok.any():
        n_min = math.ceil(math.log(1 - confidence) / math.log(1 - alpha))
        return ThresholdResult.undefined("không đủ ảnh cho mức tin cậy", n=n, n_min=n_min)
    r_star = int(r[ok][0])
    return ThresholdResult(float(np.sort(s)[r_star - 1]), info={"r": r_star, "confidence": confidence})


def normal_prediction(s, alpha: float) -> ThresholdResult:
    """Cận trên khoảng dự đoán dưới giả định chuẩn: k(n) = t_{n-1, 1-alpha} * sqrt(1 + 1/n).

    Nếu điểm bình thường ~ N(mu, sigma^2) độc lập, ảnh bình thường mới vượt ngưỡng với xác suất
    ĐÚNG bằng alpha (theo kỳ vọng trên tập hiệu chỉnh), tức phiên bản tham số của conformal:
    hiệu chỉnh độ chệch của mean + z*sd khi n nhỏ mà không cần học. k(n) -> z_{1-alpha} khi n lớn.
    """
    s = _check(s, alpha)
    n = s.size
    if n < 3:
        return ThresholdResult.undefined("cần ít nhất 3 ảnh", n=n)
    k = stats.t.ppf(1 - alpha, n - 1) * math.sqrt(1 + 1 / n)
    return ThresholdResult(float(s.mean() + k * s.std(ddof=1)), info={"k": float(k)})


def normal_tolerance(s, alpha: float, confidence: float = 0.9) -> ThresholdResult:
    """Giới hạn dung sai tham số trên (giả định chuẩn): với xác suất >= confidence, ít nhất
    (1-alpha) phân phối nằm dưới ngưỡng. k(n) = t'_{n-1; confidence}(z_{1-alpha} sqrt(n)) / sqrt(n)
    (Student không trung tâm). Đối chiếu tham số của giới hạn dung sai Wilks.
    """
    s = _check(s, alpha)
    n = s.size
    if n < 3:
        return ThresholdResult.undefined("cần ít nhất 3 ảnh", n=n)
    k = stats.nct.ppf(confidence, df=n - 1, nc=stats.norm.ppf(1 - alpha) * math.sqrt(n)) / math.sqrt(n)
    return ThresholdResult(float(s.mean() + k * s.std(ddof=1)), info={"k": float(k), "confidence": confidence})


METHODS = {
    "quantile": quantile,
    "mean_ksigma": mean_ksigma,
    "kde": kde,
    "evt": evt,
    "conformal": conformal,
    "tolerance": tolerance,
    "normal_prediction": normal_prediction,
    "normal_tolerance": normal_tolerance,
}


def compute_threshold(method: str, s, alpha: float, **kwargs) -> ThresholdResult:
    try:
        fn = METHODS[method]
    except KeyError as e:
        raise ValueError(f"Không có phương pháp {method}; có: {list(METHODS)}") from e
    return fn(s, alpha, **kwargs)


def conformal_pvalues(calib, test) -> np.ndarray:
    """p = (1 + #{calib >= x}) / (n + 1) cho từng điểm test."""
    c = np.sort(np.asarray(calib, dtype=np.float64))
    x = np.asarray(test, dtype=np.float64)
    ge = c.size - np.searchsorted(c, x, side="left")
    return (1 + ge) / (c.size + 1)


def conformal_fpr_beta(n: int, alpha: float):
    """Phân phối của FPR thực tế (có điều kiện theo tập hiệu chỉnh) của ngưỡng conformal.

    FPR ~ Beta(n + 1 - k, k), k = ceil((n+1)(1-alpha)). Trả về ``None`` nếu không xác định.
    Dùng làm mốc lý thuyết khi so sánh phân phối FPR qua các lần lấy mẫu.
    """
    k = math.ceil((n + 1) * (1 - alpha))
    if k > n:
        return None
    return stats.beta(n + 1 - k, k)
