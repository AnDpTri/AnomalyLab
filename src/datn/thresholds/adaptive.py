"""Ngưỡng thích nghi theo đặc điểm dữ liệu.

Ý tưởng: mọi ngưỡng đều viết được dưới dạng ``t = mean_c + k * std_c`` với mean/std
tính trên tập hiệu chỉnh. Phương pháp cố định dùng chung một k (vd. z_{0.95} = 1.645);
phương pháp thích nghi DỰ ĐOÁN k từ hình dạng phân phối điểm của ảnh bình thường
(phân vị chuẩn hoá, độ lệch, độ nhọn, độ dày đuôi) và độ mượt của bản đồ bất thường.

Xây dựng (meta-learning): với mỗi (loại sản phẩm, mô hình) dùng để XÂY DỰNG, lấy mẫu
nhiều tập hiệu chỉnh cỡ n, tính đặc trưng, và nhãn ``k*`` sao cho FPR trên ảnh bình
thường của tập test đúng bằng alpha. Nhãn test chỉ dùng ở các nhóm xây dựng; khi kiểm
chứng, loại sản phẩm (hoặc mô hình) được giữ riêng hoàn toàn (leave-one-group-out),
và ngưỡng của nhóm giữ riêng chỉ được tính từ ảnh hiệu chỉnh của nó.
"""

from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats

from .methods import ThresholdResult

FEATURES = [
    "log_n", "skew", "kurt", "hill_tail", "q90_z", "q95_z", "max_z",
    "tail_ratio", "iqr_ratio", "map_roughness", "map_peak_ratio",
]


def _hill(s: np.ndarray, frac: float = 0.2) -> float:
    """Chỉ số đuôi Hill trên phần đuôi trên (điểm dịch về dương). Lớn = đuôi dày."""
    x = np.sort(s - s.min() + 1e-6 * (np.ptp(s) + 1e-12))[::-1]
    k = max(2, int(frac * x.size))
    if x.size <= k:
        return 0.0
    return float(np.mean(np.log(x[:k]) - np.log(x[k])))


def map_features(maps) -> dict:
    """Độ nhám (năng lượng gradient so với độ lệch chuẩn) và tỉ số đỉnh/trung bình của bản đồ."""
    if maps is None or len(maps) == 0:
        return {"map_roughness": np.nan, "map_peak_ratio": np.nan}
    m = np.asarray(maps, dtype=np.float32)
    gy, gx = np.gradient(m, axis=(1, 2))
    grad = np.sqrt(gx ** 2 + gy ** 2).mean(axis=(1, 2))
    sd = m.std(axis=(1, 2)) + 1e-8
    peak = (m.max(axis=(1, 2)) - m.mean(axis=(1, 2))) / sd
    return {"map_roughness": float(np.median(grad / sd)), "map_peak_ratio": float(np.median(peak))}


def score_features(s) -> dict:
    s = np.asarray(s, dtype=np.float64)
    mu, sd = s.mean(), s.std(ddof=1) + 1e-12
    z = (s - mu) / sd
    q = np.quantile(z, [0.25, 0.5, 0.75, 0.9, 0.95])
    return {
        "log_n": float(np.log(s.size)),
        "skew": float(stats.skew(s)),
        "kurt": float(stats.kurtosis(s)),
        "hill_tail": _hill(s),
        "q90_z": float(q[3]),
        "q95_z": float(q[4]),
        "max_z": float(z.max()),
        "tail_ratio": float((z.max() - q[1]) / (q[2] - q[1] + 1e-9)),
        "iqr_ratio": float((q[2] - q[0]) / 1.349),  # = 1 nếu phân phối chuẩn
    }


def features(calib_scores, calib_maps=None) -> dict:
    return {**score_features(calib_scores), **map_features(calib_maps)}


def k_star(calib_scores, heldout_normal_scores, alpha: float) -> float:
    """k sao cho mean_c + k*std_c là phân vị (1-alpha) của điểm các ảnh bình thường giữ riêng."""
    s = np.asarray(calib_scores, dtype=np.float64)
    t = np.quantile(np.asarray(heldout_normal_scores, dtype=np.float64), 1 - alpha)
    return float((t - s.mean()) / (s.std(ddof=1) + 1e-12))


def build_meta_dataset(score_files, alpha: float = 0.05, sizes=(10, 20, 30, 50, 75, 100), repeats: int = 20,
                       seed: int = 0, use_maps: bool = True) -> pd.DataFrame:
    """Bảng (đặc trưng, k*) từ nhiều tập hiệu chỉnh lấy mẫu lại trên mỗi file điểm."""
    rows = []
    rng = np.random.default_rng(seed)
    for sf in score_files:
        meta = sf.meta
        normal_test = sf.test_scores[sf.test_labels == 0]
        pool = sf.calib_scores.size
        for n in sizes:
            if n > pool:
                continue
            for r in range(repeats if n < pool else 1):
                idx = rng.choice(pool, size=n, replace=False)
                rest = np.ones(pool, bool)
                rest[idx] = False
                # "Sự thật" cho nhóm xây dựng: mọi ảnh bình thường ngoài mẫu hiệu chỉnh.
                heldout = np.concatenate([sf.calib_scores[rest], normal_test])
                f = features(sf.calib_scores[idx], sf.calib_maps[idx] if (use_maps and sf.calib_maps is not None) else None)
                rows.append({"dataset": meta["dataset"], "category": meta["category"], "model": meta["model"],
                             "n_calib": n, "repeat": r, "alpha": alpha, **f,
                             "k_star": k_star(sf.calib_scores[idx], heldout, alpha)})
    return pd.DataFrame(rows)


class AdaptiveK:
    """Hồi quy k* theo đặc trưng (mặc định: Ridge trên đặc trưng chuẩn hoá).

    Dự đoán được cộng thêm ``margin`` (độ lệch chuẩn phần dư trên tập xây dựng nhân hệ số)
    để thiên về an toàn: báo động nhầm vượt mục tiêu thường tốn kém hơn.
    """

    def __init__(self, model: str = "ridge", alpha_reg: float = 1.0, margin: float = 0.0,
                 feature_names=None, clip_q: float | None = None):
        """model: ridge | gbr | huber | constant (trung vị k*, mốc so sánh không thích nghi).
        clip_q: chặn nhãn k* ở phân vị này trước khi học (giảm ảnh hưởng nhóm ngoại lai)."""
        self.model_name, self.alpha_reg, self.margin, self.clip_q = model, alpha_reg, margin, clip_q
        self.feature_names = list(feature_names or FEATURES)

    def _make(self):
        from sklearn.dummy import DummyRegressor
        from sklearn.ensemble import GradientBoostingRegressor
        from sklearn.impute import SimpleImputer
        from sklearn.linear_model import HuberRegressor, Ridge
        from sklearn.pipeline import make_pipeline
        from sklearn.preprocessing import StandardScaler

        if self.model_name == "ridge":
            reg = Ridge(alpha=self.alpha_reg)
        elif self.model_name == "gbr":
            reg = GradientBoostingRegressor(n_estimators=200, max_depth=2, learning_rate=0.05, subsample=0.8,
                                            random_state=0)
        elif self.model_name == "huber":
            reg = HuberRegressor(alpha=self.alpha_reg, max_iter=1000)
        elif self.model_name == "constant":
            reg = DummyRegressor(strategy="median")
        else:
            raise ValueError(self.model_name)
        return make_pipeline(SimpleImputer(strategy="median"), StandardScaler(), reg)

    def fit(self, df: pd.DataFrame) -> "AdaptiveK":
        X, y = df[self.feature_names].to_numpy(), df["k_star"].to_numpy()
        ok = np.isfinite(y)
        X, y = X[ok], y[ok]
        if self.clip_q is not None:
            y = np.minimum(y, np.quantile(y, self.clip_q))
        self.pipe_ = self._make().fit(X, y)
        resid = y - self.pipe_.predict(X)  # phần dư trên nhãn đã chặn
        self.resid_sd_ = float(resid.std())
        return self

    def predict_k(self, feats: dict | pd.DataFrame) -> np.ndarray:
        X = pd.DataFrame([feats] if isinstance(feats, dict) else feats)[self.feature_names].to_numpy()
        return self.pipe_.predict(X) + self.margin * self.resid_sd_

    def threshold(self, calib_scores, calib_maps=None) -> ThresholdResult:
        s = np.asarray(calib_scores, dtype=np.float64)
        if s.size < 5:
            return ThresholdResult.undefined("cần ít nhất 5 ảnh", n=s.size)
        k = float(self.predict_k(features(s, calib_maps))[0])
        return ThresholdResult(float(s.mean() + k * s.std(ddof=1)), info={"k": k})
