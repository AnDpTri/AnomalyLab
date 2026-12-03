import numpy as np
from PIL import Image

from datn.data.datasets import index_dataset
from datn.data.split import split_samples


def _img(p, mask=False):
    p.parent.mkdir(parents=True, exist_ok=True)
    a = np.zeros((16, 16), np.uint8)
    if mask:
        a[4:8, 4:8] = 255
    Image.fromarray(a).save(p)


def test_visa_from_split_csv(tmp_path):
    rows = ["object,split,label,image,mask"]
    for i in range(5):
        _img(tmp_path / f"candle/Data/Images/Normal/{i}.JPG")
        rows.append(f"candle,{'train' if i < 3 else 'test'},normal,candle/Data/Images/Normal/{i}.JPG,")
    _img(tmp_path / "candle/Data/Images/Anomaly/9.JPG")
    _img(tmp_path / "candle/Data/Masks/Anomaly/9.png", mask=True)
    rows.append("candle,test,anomaly,candle/Data/Images/Anomaly/9.JPG,candle/Data/Masks/Anomaly/9.png")
    rows.append("pcb1,train,normal,pcb1/x.JPG,")
    (tmp_path / "split_csv").mkdir()
    (tmp_path / "split_csv" / "1cls.csv").write_text("\n".join(rows), encoding="utf-8")
    s = index_dataset("visa", tmp_path, "candle")
    assert len(s) == 6 and sum(x.label for x in s) == 1
    assert [x.mask for x in s if x.label] == ["candle/Data/Masks/Anomaly/9.png"]
    assert sum(x.split == "train" for x in s) == 3


def test_ksdd2_skips_stray_copy_files(tmp_path):
    for split in ("train", "test"):
        for i in range(3):
            _img(tmp_path / split / f"{i}.png")
            _img(tmp_path / split / f"{i}_GT.png", mask=(split == "test" and i == 0))
    _img(tmp_path / "train" / "1 (copy).png")  # tệp thừa không có mặt nạ trong bản phát hành gốc
    s = index_dataset("ksdd2", tmp_path, "ksdd2")
    assert not any("copy" in x.path for x in s)
    assert sum(x.split == "train" for x in s) == 3 and sum(x.label for x in s) == 1


def test_mvtec2_uses_validation_as_calib(tmp_path):
    c = tmp_path / "can"
    for i in range(6):
        _img(c / "train/good" / f"{i:03d}.png")
    for i in range(3):
        _img(c / "validation/good" / f"{i:03d}.png")
        _img(c / "test_public/good" / f"{i:03d}.png")
    _img(c / "test_public/bad/000.png")
    _img(c / "test_public/ground_truth/bad/000_mask.png", mask=True)
    s = index_dataset("mvtec2", tmp_path, "can")
    parts = split_samples(s)
    assert len(parts["fit"]) == 6 and len(parts["calib"]) == 3 and len(parts["test"]) == 4
    assert all("validation" in x.path for x in parts["calib"])
