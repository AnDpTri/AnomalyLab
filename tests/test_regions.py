import numpy as np

from datn.regions import describe_regions, pixel_threshold, summarize


def test_regions_shapes_and_positions():
    m = np.zeros((100, 100), np.float32)
    m[10:13, 5:60] = 5.0     # vết dài ở trên-trái/giữa
    m[70:90, 70:90] = 3.0    # mảng ở dưới-phải
    m[50, 50] = 9.0          # điểm lẻ 1 px: bị lọc (0.01% < 0.05%)
    regs = describe_regions(m, threshold=1.0)
    assert len(regs) == 2
    by_shape = {r.shape: r for r in regs}
    assert by_shape["vết dài"].area_px == 3 * 55 and by_shape["vết dài"].elongation > 3
    assert by_shape["mảng"].area_px == 400 and by_shape["mảng"].position == "dưới-phải"
    assert by_shape["mảng"].bbox == (70, 70, 20, 20)
    assert regs[0].peak_score == 5.0  # sắp theo điểm cao nhất
    assert "2 vùng lỗi" in summarize(regs)
    assert summarize([]) == "Không phát hiện vùng lỗi."


def test_pixel_threshold_from_normal_maxima():
    rng = np.random.default_rng(0)
    maps = rng.random((40, 16, 16))
    t = pixel_threshold(maps, 0.05)
    maxima = maps.reshape(40, -1).max(1)
    assert (maxima > t).mean() <= 0.05
    assert pixel_threshold(maps[:5], 0.05) == maps[:5].max()  # quá ít ảnh: lấy max
