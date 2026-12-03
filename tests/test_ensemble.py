import numpy as np
import pytest

from datn.ensemble import (DEFAULT_WEIGHTS, MODELS, RobustScale, ScoreEnsemble, normalize_weights,
                           select_weights, split_calibration, weight_grid)


def test_robust_scale_is_affine_and_robust():
    s = np.array([1.0, 2.0, 3.0, 4.0, 100.0])  # 1 ngoại lai không làm lệch tâm/thang
    sc = RobustScale.fit(s)
    assert sc.center == 3.0
    assert sc.scale == pytest.approx(max(1.0, 0.1 * s.std()))
    assert sc(5.0) == pytest.approx((5.0 - sc.center) / sc.scale)


def test_robust_scale_constant_scores():
    sc = RobustScale.fit(np.full(10, 7.0))
    assert sc.scale == 1.0 and sc(8.0) == 1.0


def test_default_weights_sum_to_one():
    assert sum(DEFAULT_WEIGHTS.values()) == pytest.approx(1.0)
    assert normalize_weights({"a": 2, "b": 2, "c": 0}) == {"a": 0.5, "b": 0.5}
    with pytest.raises(ValueError):
        normalize_weights({"a": 0})


def test_split_disjoint_and_complete():
    ref, hold = split_calibration(30, seed=3)
    assert len(ref) == 10 and len(hold) == 20
    assert set(ref).isdisjoint(hold) and set(ref) | set(hold) == set(range(30))


def test_fit_rejects_mismatched_models():
    with pytest.raises(ValueError):
        ScoreEnsemble.fit({"patchcore": np.ones(30)}, DEFAULT_WEIGHTS)
    with pytest.raises(ValueError):
        ScoreEnsemble.fit({m: np.arange(30 + i, dtype=float) for i, m in enumerate(MODELS)})


def test_single_model_weight_keeps_ranking():
    rng = np.random.default_rng(0)
    cal = {m: rng.normal(size=60) for m in MODELS}
    ens = ScoreEnsemble.fit(cal, {"patchcore": 1.0})
    x = rng.normal(size=20)
    assert np.array_equal(np.argsort(ens.score({"patchcore": x})), np.argsort(x))


def test_conformal_fpr_holds_for_fused_score():
    """Ảnh bình thường mới cùng phân phối với kho hiệu chỉnh: FPR trung bình <= alpha."""
    rng = np.random.default_rng(1)
    scales = {"patchcore": 1.0, "efficient_ad": 30.0, "fastflow": 0.01}  # thang đo rất khác nhau
    fprs = []
    for seed in range(300):
        cal = {m: rng.gamma(2.0, s, size=60) for m, s in scales.items()}
        new = {m: rng.gamma(2.0, s, size=200) for m, s in scales.items()}
        ens = ScoreEnsemble.fit(cal, seed=seed)
        fprs.append(ens.predict(new, alpha=0.05).mean())
    assert np.mean(fprs) <= 0.05 + 0.01


def test_ensemble_combines_complementary_models():
    """Hai mô hình mỗi cái chỉ thấy một nửa số lỗi: gộp tốt hơn từng mô hình."""
    from datn.eval.metrics import image_auroc
    rng = np.random.default_rng(2)
    n_norm, n_def = 200, 100
    y = np.r_[np.zeros(n_norm, bool), np.ones(n_def, bool)]
    a = rng.normal(size=y.size); b = rng.normal(size=y.size)
    a[n_norm:n_norm + 50] += 4; b[n_norm + 50:] += 4
    cal = {"patchcore": rng.normal(size=60), "efficient_ad": rng.normal(size=60)}
    w = {"patchcore": 0.5, "efficient_ad": 0.5}
    ens = ScoreEnsemble.fit(cal, w)
    fused = ens.score({"patchcore": a, "efficient_ad": b})
    assert image_auroc(fused, y) > max(image_auroc(a, y), image_auroc(b, y))


def test_weight_grid_and_selection_ignore_held_out_group():
    grid = weight_grid(step=0.5)
    assert len(grid) == 6 and all(sum(w.values()) == pytest.approx(1) for w in grid)
    auc = np.zeros((3, len(grid)))
    auc[0, 1] = auc[1, 1] = 1.0   # nhóm A thích grid[1]
    auc[2, 4] = 5.0               # nhóm B (đang giữ lại) thích grid[4], không được ảnh hưởng
    groups = np.array(["A", "A", "B"])
    assert select_weights(auc, grid, groups, "B") == grid[1]
    with pytest.raises(ValueError):
        select_weights(auc, grid, np.array(["B", "B", "B"]), "B")


def test_normalize_map_is_sign_safe():
    """FastFlow cho bản đồ và ngưỡng âm: chuẩn hoá phải giữ thứ tự (vùng lỗi vẫn cao hơn nền)."""
    from datn.ensemble import normalize_map
    amap = np.array([[-0.6, -0.6], [-0.13, -0.05]], dtype=np.float32)  # nền ~ -0.6, lỗi gần 0
    z = normalize_map(amap, base=-0.6, threshold=-0.13)
    assert z[0, 0] == pytest.approx(0.0) and z[1, 0] == pytest.approx(1.0)
    assert z[1, 1] > z[1, 0] > z[0, 0]
    assert np.all(np.isfinite(normalize_map(amap, base=1.0, threshold=1.0)))  # ngưỡng không hợp lệ: không chia cho 0
