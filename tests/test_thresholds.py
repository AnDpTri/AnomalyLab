import math

import numpy as np
import pytest
from scipy import stats

from datn.thresholds import METHODS, compute_threshold, conformal_fpr_beta, conformal_pvalues


def test_conformal_needs_enough_images():
    assert not compute_threshold("conformal", np.arange(18.0), 0.05).defined
    assert compute_threshold("conformal", np.arange(19.0), 0.05).defined
    assert not compute_threshold("conformal", np.arange(98.0), 0.01).defined


def test_tolerance_min_n():
    # 1 - 0.95^n >= 0.9  <=>  n >= 45
    assert not compute_threshold("tolerance", np.arange(44.0), 0.05, confidence=0.9).defined
    r = compute_threshold("tolerance", np.arange(45.0), 0.05, confidence=0.9)
    assert r.defined and r.info["r"] == 45


def test_evt_undefined_with_few_images():
    r = compute_threshold("evt", np.random.default_rng(0).normal(size=20), 0.05)
    assert not r.defined and r.info["exceedances"] == 4


def test_conformal_marginal_fpr_matches_theory():
    """Trên nhiều lần lặp, FPR trung bình của ngưỡng conformal khớp mốc Beta và <= alpha."""
    rng = np.random.default_rng(1)
    n, alpha, reps = 30, 0.05, 4000
    fprs = []
    for _ in range(reps):
        t = compute_threshold("conformal", rng.gamma(2.0, size=n), alpha).value
        fprs.append(stats.gamma(2.0).sf(t))  # FPR đúng trên phân phối bình thường
    beta = conformal_fpr_beta(n, alpha)
    assert np.mean(fprs) <= alpha + 0.005
    assert abs(np.mean(fprs) - beta.mean()) < 0.005


def test_tolerance_confidence_holds():
    rng = np.random.default_rng(2)
    n, alpha, conf, reps = 100, 0.05, 0.9, 3000
    ok = [stats.norm.sf(compute_threshold("tolerance", rng.normal(size=n), alpha, confidence=conf).value) <= alpha
          for _ in range(reps)]
    assert np.mean(ok) >= conf - 0.02


@pytest.mark.parametrize("method", ["quantile", "mean_ksigma", "kde", "evt"])
def test_parametric_methods_close_on_large_normal_sample(method):
    s = np.random.default_rng(3).normal(size=5000)
    t = compute_threshold(method, s, 0.05).value
    assert abs(t - stats.norm.ppf(0.95)) < 0.1


def test_all_methods_return_finite_on_typical_input():
    s = np.random.default_rng(4).lognormal(size=100)
    for m in METHODS:
        r = compute_threshold(m, s, 0.05)
        assert r.defined and math.isfinite(r.value), m


def test_normal_tolerance_corrects_small_samples():
    """Với dữ liệu chuẩn, mean+1.645sd ở n=10 vượt mục tiêu; hiệu chỉnh cỡ mẫu đưa FPR về ~alpha."""
    rng = np.random.default_rng(6)
    n, alpha, reps = 10, 0.05, 4000
    naive, corr = [], []
    for _ in range(reps):
        s = rng.normal(size=n)
        naive.append(stats.norm.sf(compute_threshold("mean_ksigma", s, alpha).value))
        corr.append(stats.norm.sf(compute_threshold("normal_prediction", s, alpha).value))
    assert np.mean(naive) > 0.06
    assert abs(np.mean(corr) - alpha) < 0.005
    # k(n) tiến về z_{1-alpha} khi n lớn
    r = compute_threshold("normal_prediction", np.random.default_rng(7).normal(size=20000), alpha)
    assert abs(r.info["k"] - stats.norm.ppf(1 - alpha)) < 0.02
    # dung sai tham số 90%: ít nhất 90% số lần FPR thật <= alpha
    ok = [stats.norm.sf(compute_threshold("normal_tolerance", rng.normal(size=30), alpha).value) <= alpha
          for _ in range(2000)]
    assert np.mean(ok) >= 0.88


def test_pvalue_rule_equals_threshold_rule():
    rng = np.random.default_rng(5)
    calib, test = rng.normal(size=50), rng.normal(size=1000)
    t = compute_threshold("conformal", calib, 0.05).value
    assert np.array_equal(conformal_pvalues(calib, test) <= 0.05, test > t)
