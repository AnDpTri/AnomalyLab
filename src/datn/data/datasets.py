"""Lập chỉ mục ảnh của các bộ dữ liệu về một dạng chung.

Hỗ trợ hai bố cục thư mục:

* ``mvtec``: ``<root>/<category>/{train,test}/<defect>/*.png`` và
  ``<root>/<category>/ground_truth/<defect>/<stem>[_mask].png``.
  Dùng cho MVTec AD và bản VisA đã được anomalib chuyển đổi (``visa_pytorch``).
* ``ksdd2``: ``<root>/{train,test}/<id>.png`` với mặt nạ ``<id>_GT.png``;
  nhãn lỗi suy ra từ mặt nạ khác 0.

Đường dẫn lưu trong bản ghi là đường dẫn tương đối so với ``root`` để manifest
dùng được cả trên máy cá nhân lẫn Colab/Kaggle.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import Path

import numpy as np
from PIL import Image

IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff"}


@dataclass(frozen=True)
class Sample:
    path: str               # tương đối so với root
    split: str              # "train" | "val" | "test"
    label: int              # 0 bình thường, 1 bất thường
    defect: str             # "good" hoặc tên loại lỗi
    mask: str | None = None  # tương đối so với root

    def to_dict(self) -> dict:
        return asdict(self)


def _images(folder: Path) -> list[Path]:
    if not folder.is_dir():
        return []
    return sorted(p for p in folder.iterdir() if p.suffix.lower() in IMAGE_EXTS)


def _find_mask(gt_dir: Path, stem: str) -> Path | None:
    for name in (f"{stem}_mask", stem):
        for ext in (".png", ".PNG", ".bmp", ".jpg", ".JPG"):
            cand = gt_dir / f"{name}{ext}"
            if cand.exists():
                return cand
    return None


def index_mvtec(root: str | Path, category: str) -> list[Sample]:
    root = Path(root)
    cat = root / category
    if not cat.is_dir():
        raise FileNotFoundError(f"Không thấy thư mục loại sản phẩm: {cat}")
    out: list[Sample] = []
    for split in ("train", "test"):
        split_dir = cat / split
        if not split_dir.is_dir():
            raise FileNotFoundError(f"Thiếu thư mục {split_dir}")
        for defect_dir in sorted(d for d in split_dir.iterdir() if d.is_dir()):
            defect = defect_dir.name
            label = 0 if defect == "good" else 1
            if split == "train" and label == 1:
                # Bố cục chuẩn không có ảnh lỗi trong train; bỏ qua nếu có.
                continue
            for img in _images(defect_dir):
                mask = None
                if label == 1:
                    m = _find_mask(cat / "ground_truth" / defect, img.stem)
                    if m is None:
                        raise FileNotFoundError(f"Thiếu mặt nạ cho {img}")
                    mask = m.relative_to(root).as_posix()
                out.append(Sample(img.relative_to(root).as_posix(), split, label, defect, mask))
    return out


def index_ksdd2(root: str | Path, category: str = "ksdd2") -> list[Sample]:
    """KolektorSDD2. Ảnh lỗi trong tập train bị loại: chỉ giữ ảnh bình thường để huấn luyện."""
    root = Path(root)
    out: list[Sample] = []
    for split in ("train", "test"):
        split_dir = root / split
        if not split_dir.is_dir():
            raise FileNotFoundError(f"Thiếu thư mục {split_dir}")
        for img in _images(split_dir):
            if img.stem.endswith("_GT"):
                continue
            if "(copy)" in img.stem:
                # Bản phát hành KolektorSDD2 có lẫn tệp sao chép thừa (vd. "10301 (copy).png") không kèm mặt nạ:
                # bỏ qua để không trùng ảnh.
                continue
            gt = split_dir / f"{img.stem}_GT{img.suffix}"
            if not gt.exists():
                raise FileNotFoundError(f"Thiếu mặt nạ cho {img}")
            label = int(np.asarray(Image.open(gt)).max() > 0)
            if split == "train" and label == 1:
                continue
            out.append(Sample(
                img.relative_to(root).as_posix(), split, label,
                "good" if label == 0 else "defect",
                gt.relative_to(root).as_posix() if label == 1 else None,
            ))
    return out


def index_visa(root: str | Path, category: str) -> list[Sample]:
    """VisA gốc (VisA_20220922.tar): dùng cách chia chính thức ``split_csv/1cls.csv``.

    Cột: object, split (train/test), label (normal/anomaly), image, mask (đường dẫn tương đối so với root).
    """
    import csv

    root = Path(root)
    csv_path = root / "split_csv" / "1cls.csv"
    if not csv_path.exists():
        raise FileNotFoundError(f"Thiếu {csv_path}")
    out: list[Sample] = []
    with open(csv_path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["object"] != category:
                continue
            label = int(row["label"].strip().lower() == "anomaly")
            if row["split"] == "train" and label == 1:
                continue
            mask = row.get("mask", "").strip() or None
            if label == 1 and not mask:
                raise FileNotFoundError(f"Thiếu mặt nạ cho {row['image']}")
            out.append(Sample(row["image"], row["split"], label, "anomaly" if label else "good",
                              mask if label else None))
    if not out:
        raise FileNotFoundError(f"Không có ảnh nào của loại {category} trong {csv_path}")
    return out


def index_mvtec2(root: str | Path, category: str) -> list[Sample]:
    """MVTec AD 2: train/good (huấn luyện), validation/good (bình thường, dùng làm kho hiệu chỉnh),
    test_public/{good,bad} với mặt nạ ground_truth/bad. Bộ test riêng (private) không có nhãn nên không dùng."""
    root = Path(root)
    cat = root / category
    out: list[Sample] = []
    for split, sub in (("train", "train/good"), ("val", "validation/good"), ("test", "test_public/good")):
        imgs = _images(cat / sub)
        if not imgs:
            raise FileNotFoundError(f"Thiếu ảnh trong {cat / sub}")
        out += [Sample(p.relative_to(root).as_posix(), split, 0, "good") for p in imgs]
    for img in _images(cat / "test_public" / "bad"):
        m = _find_mask(cat / "test_public" / "ground_truth" / "bad", img.stem)
        if m is None:
            raise FileNotFoundError(f"Thiếu mặt nạ cho {img}")
        out.append(Sample(img.relative_to(root).as_posix(), "test", 1, "bad", m.relative_to(root).as_posix()))
    return out


LAYOUTS = {"mvtec": index_mvtec, "ksdd2": index_ksdd2, "visa": index_visa, "mvtec2": index_mvtec2}


def index_dataset(layout: str, root: str | Path, category: str) -> list[Sample]:
    try:
        fn = LAYOUTS[layout]
    except KeyError as e:
        raise ValueError(f"Bố cục không hỗ trợ: {layout}") from e
    return fn(root, category)
