import json

import pytest

from datn.data.datasets import index_dataset
from datn.data.split import load_manifest, make_manifest, save_manifest


def test_index_mvtec(fake_mvtec):
    s = index_dataset("mvtec", fake_mvtec, "widget")
    assert sum(x.split == "train" for x in s) == 60
    test = [x for x in s if x.split == "test"]
    assert len(test) == 11 and sum(x.label for x in test) == 6
    assert all(x.mask for x in test if x.label == 1)


def test_split_disjoint_and_deterministic(fake_mvtec):
    m1 = make_manifest("fake", "mvtec", fake_mvtec, "widget", calib_ratio=0.3, min_calib=20, min_fit=30, seed=0)
    m2 = make_manifest("fake", "mvtec", fake_mvtec, "widget", calib_ratio=0.3, min_calib=20, min_fit=30, seed=0)
    m3 = make_manifest("fake", "mvtec", fake_mvtec, "widget", calib_ratio=0.3, min_calib=20, min_fit=30, seed=1)
    assert m1["digest"] == m2["digest"] and m1["digest"]["calib"] != m3["digest"]["calib"]
    assert m1["counts"] == {"fit": 40, "calib": 20, "test_normal": 5, "test_anomalous": 6}
    fit = {d["path"] for d in m1["fit"]}
    calib = {d["path"] for d in m1["calib"]}
    test = {d["path"] for d in m1["test"]}
    assert not (fit & calib) and not (fit & test) and not (calib & test)


def test_min_fit_respected(fake_mvtec):
    m = make_manifest("fake", "mvtec", fake_mvtec, "widget", calib_ratio=0.5, min_calib=20, min_fit=45)
    assert m["counts"]["fit"] == 45 and m["counts"]["calib"] == 15


def test_manifest_tamper_detected(fake_mvtec, tmp_path):
    m = make_manifest("fake", "mvtec", fake_mvtec, "widget")
    p = save_manifest(m, tmp_path / "splits")
    load_manifest(p)  # nguyên vẹn thì đọc được
    d = json.loads(p.read_text(encoding="utf-8"))
    d["fit"].append(d["calib"][0])  # đưa một ảnh hiệu chỉnh vào tập huấn luyện
    p.write_text(json.dumps(d), encoding="utf-8")
    with pytest.raises(AssertionError, match="Rò rỉ"):
        load_manifest(p)
