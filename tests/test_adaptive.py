import numpy as np
import pandas as pd

from datn.experiments.adaptive import evaluate
from datn.experiments.thresholds import pooled_fpr, run_file
from datn.scores import ScoreFile
from datn.thresholds.adaptive import AdaptiveK, build_meta_dataset, features, k_star


def _sf(category, dist, seed, model="m"):
    """Điểm bình thường theo phân phối ``dist`` (đuôi khác nhau giữa các loại)."""
    rng = np.random.default_rng(seed)
    gen = {"normal": lambda n: rng.normal(0, 1, n),
           "heavy": lambda n: rng.standard_t(3, n),
           "skewed": lambda n: rng.gamma(1.5, 1.0, n)}[dist]
    nc, nn, na = 120, 300, 60
    return ScoreFile(
        calib_scores=gen(nc), calib_maps=rng.random((nc, 8, 8)).astype(np.float32), calib_paths=[""] * nc,
        test_scores=np.r_[gen(nn), rng.normal(6, 1, na)], test_maps=None,
        test_labels=np.r_[np.zeros(nn), np.ones(na)].astype(int), test_masks=None,
        test_paths=[""] * (nn + na), test_defects=["good"] * nn + ["x"] * na,
        meta={"dataset": "fake", "category": category, "model": model, "split_seed": 0},
    )


def test_features_and_kstar():
    s = np.random.default_rng(0).normal(size=2000)
    f = features(s, np.random.default_rng(1).random((5, 8, 8)))
    assert abs(f["skew"]) < 0.2 and abs(f["kurt"]) < 0.3 and abs(f["iqr_ratio"] - 1) < 0.1
    assert np.isfinite(f["map_roughness"])
    assert abs(k_star(s, np.random.default_rng(2).normal(size=20000), 0.05) - 1.645) < 0.1


def test_adaptive_learns_tail_dependent_k():
    files = [_sf(f"{d}{i}", d, 10 * i + j) for i in range(4) for j, d in enumerate(["normal", "heavy", "skewed"])]
    meta = build_meta_dataset(files, alpha=0.05, sizes=(50, 100), repeats=10)
    est = AdaptiveK("ridge").fit(meta)
    k = meta.groupby(meta["category"].str.rstrip("0123456789"))["k_star"].mean()
    # Phân phối lệch phải (gamma) cần k lớn hơn phân phối chuẩn; mô hình phải học được điều đó.
    pred = {d: float(np.mean(est.predict_k(meta[meta.category.str.startswith(d)]))) for d in ("normal", "skewed")}
    assert k["skewed"] > k["normal"] and pred["skewed"] > pred["normal"]


def test_leave_one_category_out_pairs_with_fixed_methods():
    files = [_sf(f"{d}{i}", d, 10 * i + j) for i in range(3) for j, d in enumerate(["normal", "heavy", "skewed"])]
    ad = evaluate(files, group="category", calib_sizes=(50,), repeats=10, meta_sizes=(30, 50), meta_repeats=5,
                  variants={"adaptive_ridge": dict(model="ridge")})
    fixed = pd.concat([run_file(f, alphas=(0.05,), calib_sizes=(50,), repeats=10) for f in files])
    both = pd.concat([fixed, ad])
    # cùng tập hiệu chỉnh => mean_ksigma và adaptive có cùng số dòng cho mỗi (category, repeat)
    a = both[both.method == "adaptive_ridge"].set_index(["category", "repeat"]).sort_index()
    b = both[both.method == "mean_ksigma"].set_index(["category", "repeat"]).sort_index()
    assert a.index.equals(b.index) and a["defined"].all()
    p = pooled_fpr(both)
    fpr = p[p.n_label == "50"].groupby("method")["pooled_fpr"].mean()
    # mean+1.645*sd vượt mục tiêu với đuôi dày/lệch; thích nghi phải gần 5% hơn
    assert abs(fpr["adaptive_ridge"] - 0.05) < abs(fpr["mean_ksigma"] - 0.05)
