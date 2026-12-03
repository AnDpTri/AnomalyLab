"""Mô tả vùng lỗi từ bản đồ bất thường (mức minh hoạ).

Ngưỡng điểm ảnh cũng chỉ lấy từ ảnh bình thường: dùng giá trị LỚN NHẤT của bản đồ
trên từng ảnh hiệu chỉnh, rồi áp cùng các phương pháp chọn ngưỡng như cấp ảnh. Như vậy
với alpha=5%, khoảng 5% ảnh bình thường sẽ có ít nhất một điểm ảnh vượt ngưỡng.

Mỗi vùng liên thông (8-lân cận) sau khi lọc vùng quá nhỏ được mô tả bởi: diện tích
(điểm ảnh và % ảnh), khung bao, tâm, vị trí 3x3, độ dãn dài, độ đặc, độ tròn và nhãn
hình dạng (điểm, vết dài, mảng, mảng không đều).
"""

from __future__ import annotations

from dataclasses import asdict, dataclass

import cv2
import numpy as np

from .thresholds import compute_threshold

_ROWS = ("trên", "giữa", "dưới")
_COLS = ("trái", "giữa", "phải")


@dataclass
class Region:
    area_px: int
    area_pct: float
    bbox: tuple[int, int, int, int]  # x, y, w, h
    centroid: tuple[float, float]    # x, y
    position: str
    elongation: float   # căn tỉ số trị riêng hiệp phương sai toạ độ (>= 1)
    solidity: float     # diện tích / diện tích bao lồi
    circularity: float  # 4*pi*A / P^2
    shape: str
    peak_score: float

    def to_dict(self) -> dict:
        return asdict(self)


def pixel_threshold(calib_maps, alpha: float = 0.05, method: str = "conformal", **kw) -> float:
    """Ngưỡng điểm ảnh từ giá trị lớn nhất của bản đồ trên ảnh bình thường."""
    maps = np.asarray(calib_maps, dtype=np.float64)
    maxima = maps.reshape(len(maps), -1).max(axis=1)
    r = compute_threshold(method, maxima, alpha, **kw)
    return r.value if r.defined else float(maxima.max())  # quá ít ảnh: lấy max quan sát được


def _position(cx: float, cy: float, w: int, h: int) -> str:
    r = _ROWS[min(int(3 * cy / h), 2)]
    c = _COLS[min(int(3 * cx / w), 2)]
    return "giữa" if r == "giữa" and c == "giữa" else f"{r}-{c}"


def _shape(elongation: float, solidity: float, area_pct: float) -> str:
    if area_pct < 0.2:
        return "điểm"
    if elongation >= 3.0:
        return "vết dài"
    if solidity < 0.6:
        return "mảng không đều"
    return "mảng"


def describe_regions(anomaly_map, threshold: float, min_area_pct: float = 0.05, base: float | None = None,
                     rel_peak: float = 0.5) -> list[Region]:
    """Phát hiện vùng bằng ``threshold`` (chỉ từ ảnh hiệu chỉnh), rồi trong mỗi vùng chỉ giữ điểm ảnh có
    giá trị >= base + rel_peak * (đỉnh - base) để ước lượng diện tích/hình dạng ("nửa chiều cao đỉnh" khi
    rel_peak = 0.5). ``base`` là mức nền của bản đồ bình thường (vd. trung vị điểm ảnh ảnh hiệu chỉnh);
    rel_peak = 0 giữ nguyên vùng vượt ngưỡng. Bản đồ được làm mượt nên vùng vượt ngưỡng thường rộng hơn
    lỗi thật; cắt theo đỉnh giảm sai lệch diện tích mà không đổi tỉ lệ phát hiện vùng.
    """
    amap = np.asarray(anomaly_map, dtype=np.float32)
    h, w = amap.shape
    base = float(np.min(amap)) if base is None else float(base)
    binary = (amap > threshold).astype(np.uint8)
    n0, labels0 = cv2.connectedComponents(binary, connectivity=8)
    if rel_peak > 0:
        trimmed = np.zeros_like(binary)
        for i in range(1, n0):
            comp = labels0 == i
            if 100.0 * comp.sum() / (h * w) < min_area_pct:
                continue
            peak = amap[comp].max()
            trimmed |= (comp & (amap >= base + rel_peak * (peak - base))).astype(np.uint8)
        binary = trimmed
    n, labels, stats, cents = cv2.connectedComponentsWithStats(binary, connectivity=8)
    out: list[Region] = []
    for i in range(1, n):
        area = int(stats[i, cv2.CC_STAT_AREA])
        area_pct = 100.0 * area / (h * w)
        if area_pct < min_area_pct:
            continue
        x, y, bw, bh = (int(stats[i, k]) for k in (cv2.CC_STAT_LEFT, cv2.CC_STAT_TOP,
                                                  cv2.CC_STAT_WIDTH, cv2.CC_STAT_HEIGHT))
        comp = (labels == i).astype(np.uint8)
        contours, _ = cv2.findContours(comp, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        cnt = max(contours, key=cv2.contourArea)
        hull_area = cv2.contourArea(cv2.convexHull(cnt))
        perim = cv2.arcLength(cnt, True)
        solidity = min(1.0, area / hull_area) if hull_area > 0 else 1.0
        circularity = min(1.0, 4 * np.pi * area / perim ** 2) if perim > 0 else 1.0
        ys, xs = np.nonzero(comp)
        elongation = 1.0
        if area >= 3:
            ev = np.linalg.eigvalsh(np.cov(np.vstack([xs, ys]).astype(np.float64)) + 1e-6 * np.eye(2))
            elongation = float(min(100.0, np.sqrt(ev[-1] / ev[0])))
        cx, cy = float(cents[i][0]), float(cents[i][1])
        out.append(Region(
            area_px=area, area_pct=round(area_pct, 3), bbox=(x, y, bw, bh), centroid=(round(cx, 1), round(cy, 1)),
            position=_position(cx, cy, w, h), elongation=round(elongation, 2), solidity=round(float(solidity), 3),
            circularity=round(float(circularity), 3), shape=_shape(elongation, solidity, area_pct),
            peak_score=float(amap[comp.astype(bool)].max()),
        ))
    out.sort(key=lambda r: r.peak_score, reverse=True)
    return out


def summarize(regions: list[Region]) -> str:
    if not regions:
        return "Không phát hiện vùng lỗi."
    lines = [f"{len(regions)} vùng lỗi, tổng diện tích {sum(r.area_pct for r in regions):.2f}% ảnh."]
    for k, r in enumerate(regions, 1):
        lines.append(f"Vùng {k}: {r.shape}, {r.area_pct:.2f}% ảnh ({r.area_px} px), vị trí {r.position}, "
                     f"khung {r.bbox[2]}x{r.bbox[3]} tại ({r.bbox[0]}, {r.bbox[1]}).")
    return "\n".join(lines)
