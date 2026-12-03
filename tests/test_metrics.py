import numpy as np
import pandas as pd

from datn.eval.metrics import aupro, oracle_f1_threshold, oracle_fpr_threshold, pixel_auroc, threshold_metrics
from datn.experiments.thresholds import pooled_fpr, run_file
from datn.scores import ScoreFile


def _masks(n=6, size=32):
    m = np.zeros((n, size, size), np.uint8)
    for i in range(n // 2):
        m[i, 5:12, 5:12] = 1
        m[i, 20:28, 18:30] = 1  # hai vùng lỗi tách rời
    return m


def test_aupro_perfect_and_random():
    m = _masks()
    assert abs(aupro(m.astype(np.float32), m) - 1.0) < 1e-6
    rnd = np.random.default_rng(0).random(m.shape).astype(np.float32)
    # Bản đồ ngẫu nhiên: PRO ~ FPR nên AUPRO@0.3 ~ 0.15
    assert abs(aupro(rnd, m) - 0.15) < 0.03
    assert abs(pixel_auroc(m.astype(np.float32), m) - 1.0) < 1e-9


def test_threshold_metrics_counts():
    s = np.array([0.1, 0.2, 0.3, 0.8, 0.9])
    y = np.array([0, 0, 0, 1, 1])
    r = threshold_metrics(s, y, 0.25)
    assert (r["tp"], r["fp"], r["fn"], r["tn"]) == (2, 1, 0, 2)
    assert np.isclose(r["fpr"], 1 / 3) and r["fnr"] == 0
    assert threshold_metrics(s, y, oracle_f1_threshold(s, y))["f1"] == 1.0
    assert threshold_metrics(s, y, oracle_fpr_threshold(s, y, 0.34))["fpr"] <= 0.34


def _fake_scorefile(category, seed):
    rng = np.random.default_rng(seed)
    nc, nn, na = 80, 200, 60
    test_scores = np.concatenate([rng.normal(0, 1, nn), rng.normal(3, 1, na)])
    return ScoreFile(
        calib_scores=rng.normal(0, 1, nc), calib_maps=np.zeros((nc, 4, 4)), calib_paths=[f"c{i}" for i in range(nc)],
        test_scores=test_scores, test_maps=np.zeros((nn + na, 4, 4)),
        test_labels=np.r_[np.zeros(nn), np.ones(na)].astype(int), test_masks=np.zeros((nn + na, 4, 4)),
        test_paths=[f"t{i}" for i in range(nn + na)], test_defects=["good"] * nn + ["x"] * na,
        meta={"dataset": "fake", "category": category, "model": "m", "split_seed": 0},
    )


def test_size_equal_to_pool_keeps_numeric_label():
    """Kho đúng 20 ảnh: cỡ n=20 phải mang nhãn '20' (không bị gộp vào 'all'), và 'all' vẫn có riêng."""
    from datn.experiments.thresholds import _sizes
    assert _sizes((10, 20, 30, "all"), 20) == [(10, "10"), (20, "20"), (20, "all")]
    assert _sizes((10, 50), 20) == [(10, "10")]
    # loại có kho đúng 20 ảnh phải có mặt ở mọi lần lặp của n=20 (FPR gộp tính theo từng lần lặp)
    sf = _fake_scorefile("tb", 1)
    sf.calib_scores = sf.calib_scores[:20]
    sf.calib_maps = sf.calib_maps[:20]
    df = run_file(sf, alphas=(0.05,), calib_sizes=(20, "all"), repeats=7, methods={"quantile": {}})
    assert sorted(df[df.n_label == "20"].repeat.unique()) == list(range(7))
    assert (df.n_label == "all").sum() == 1


def test_experiment_pipeline_and_save_load(tmp_path):
    sf = _fake_scorefile("a", 0)
    p = sf.save(tmp_path / "a.npz")
    sf2 = ScoreFile.load(p, maps=False)
    assert sf2.test_maps is None and np.allclose(sf2.calib_scores, sf.calib_scores, atol=1e-6)

    df = pd.concat([run_file(_fake_scorefile(c, i), repeats=20) for i, c in enumerate("abc")])
    assert set(df["n_label"]) >= {"10", "20", "50", "all", "oracle"}
    # n=10 < 19: conformal không xác định; n=20: xác định
    conf = df[(df.method == "conformal") & (df.alpha == 0.05)]
    assert not conf[conf.n_label == "10"]["defined"].any()
    assert conf[conf.n_label == "20"]["defined"].all()

    pooled = pooled_fpr(df)
    c = pooled[(pooled.method == "conformal") & (pooled.alpha == 0.05) & (pooled.n_label == "50")]
    assert len(c) == 20 and (c.n_categories == 3).all()
    assert abs(c.pooled_fpr.mean() - 0.05) < 0.02
    assert pooled[(pooled.method == "conformal") & (pooled.n_label == "10")].pooled_fpr.isna().all()
