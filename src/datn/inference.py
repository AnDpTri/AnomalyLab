"""Suy luận cho ứng dụng: nạp checkpoint + thống kê hiệu chỉnh, chấm điểm một ảnh.

Gói triển khai (bundle) của một (bộ dữ liệu, mô hình, loại sản phẩm) gồm:
* ``model.pt``: checkpoint do ``models.extract.run`` lưu (state_dict của mô hình torch)
* ``calib.json``: điểm thô của ảnh hiệu chỉnh, giá trị lớn nhất của bản đồ trên từng
  ảnh hiệu chỉnh (cho ngưỡng điểm ảnh) và dải hiển thị bản đồ nhiệt.

Ngưỡng KHÔNG cố định trong gói: ứng dụng tính lại từ điểm hiệu chỉnh theo độ nhạy
(FPR mục tiêu) và phương pháp người dùng chọn.
"""

from __future__ import annotations

import json
import time
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import torch
from PIL import Image

from .regions import Region, describe_regions
from .thresholds import compute_threshold


def build_torch_model(name: str, cfg: dict, image_size: int):
    """Dựng lại mô hình torch và bộ tiền xử lý giống lúc huấn luyện (không tải trọng số pretrained)."""
    cfg = {**cfg, "pre_trained": False}
    size = (image_size, image_size)
    if name == "patchcore":
        from anomalib.models import Patchcore

        m = Patchcore(backbone=cfg.get("backbone", "wide_resnet50_2"), layers=list(cfg.get("layers", ["layer2", "layer3"])),
                      pre_trained=False, num_neighbors=int(cfg.get("num_neighbors", 9)),
                      pre_processor=Patchcore.configure_pre_processor(size),
                      evaluator=False, visualizer=False, post_processor=False)
    elif name == "efficient_ad":
        from anomalib.models import EfficientAd

        m = EfficientAd(model_size=cfg.get("model_size", "small"), pre_processor=EfficientAd.configure_pre_processor(size),
                        evaluator=False, visualizer=False, post_processor=False)
    elif name == "fastflow":
        from anomalib.models import Fastflow

        m = Fastflow(backbone=cfg.get("backbone", "resnet18"), pre_trained=False, flow_steps=int(cfg.get("flow_steps", 8)),
                     conv3x3_only=bool(cfg.get("conv3x3_only", False)), hidden_ratio=float(cfg.get("hidden_ratio", 1.0)),
                     pre_processor=Fastflow.configure_pre_processor(size),
                     evaluator=False, visualizer=False, post_processor=False)
    else:
        raise ValueError(name)
    return m.model, m.pre_processor.transform


@dataclass
class Prediction:
    score: float
    is_anomalous: bool
    threshold: float
    pixel_threshold: float
    anomaly_map: np.ndarray
    regions: list[Region] = field(default_factory=list)
    seconds: float = 0.0


class Detector:
    def __init__(self, bundle_dir: str | Path, device: str = "cpu"):
        bundle_dir = Path(bundle_dir)
        ck = torch.load(bundle_dir / "model.pt", map_location="cpu", weights_only=False)
        self.calib = json.loads((bundle_dir / "calib.json").read_text(encoding="utf-8"))
        self.name, self.cfg, self.image_size = ck["model"], ck["cfg"], int(ck["image_size"])
        self.model, self.transform = build_torch_model(self.name, self.cfg, self.image_size)
        sd = ck["state_dict"]
        if "memory_bank" in sd:  # PatchCore: buffer rỗng lúc khởi tạo, cần đúng kích thước trước khi nạp
            self.model.memory_bank = torch.empty_like(sd["memory_bank"])
        self.model.load_state_dict(sd)
        self.device = torch.device(device)
        self.model.to(self.device).eval()
        self.calib_scores = np.asarray(self.calib["calib_scores"], dtype=np.float64)
        self.calib_map_max = np.asarray(self.calib["calib_map_max"], dtype=np.float64)

    def thresholds(self, alpha: float, method: str = "conformal") -> tuple[float, float]:
        """(ngưỡng cấp ảnh, ngưỡng điểm ảnh) cho FPR mục tiêu alpha; fallback quantile nếu không xác định."""
        def pick(s):
            r = compute_threshold(method, s, alpha)
            return r.value if r.defined else compute_threshold("quantile", s, alpha).value
        return pick(self.calib_scores), pick(self.calib_map_max)

    @torch.no_grad()
    def predict(self, image: Image.Image, alpha: float = 0.05, method: str = "conformal",
                min_area_pct: float = 0.05) -> Prediction:
        t0 = time.perf_counter()
        img = image.convert("RGB").resize((self.image_size, self.image_size), Image.BILINEAR)
        x = torch.from_numpy(np.asarray(img, dtype=np.float32) / 255.0).permute(2, 0, 1)[None].to(self.device)
        out = self.model(self.transform(x))
        score = float(out.pred_score.flatten()[0])
        amap = out.anomaly_map.detach().float().cpu().numpy().reshape(out.anomaly_map.shape[-2:])
        t_img, t_pix = self.thresholds(alpha, method)
        is_anom = score > t_img
        base = self.calib.get("heatmap_range", [None])[0]  # trung vị điểm ảnh của ảnh hiệu chỉnh
        regions = describe_regions(amap, t_pix, min_area_pct, base=base) if is_anom else []
        return Prediction(score, is_anom, t_img, t_pix, amap, regions, time.perf_counter() - t0)


def make_bundle(checkpoint: str | Path, score_file: str | Path, out_dir: str | Path) -> Path:
    """Đóng gói checkpoint + thống kê hiệu chỉnh cho ứng dụng."""
    import shutil

    from .scores import ScoreFile

    sf = ScoreFile.load(score_file)
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    shutil.copy2(checkpoint, out / "model.pt")
    cmax = sf.calib_maps.reshape(len(sf.calib_maps), -1).astype(np.float32).max(axis=1)
    # Dải hiển thị chỉ từ ảnh hiệu chỉnh: trung vị điểm ảnh bình thường -> 1.5 x max quan sát được.
    lo = float(np.quantile(sf.calib_maps.astype(np.float32), 0.5))
    hi = float(1.5 * cmax.max())
    info = {**{k: sf.meta[k] for k in ("dataset", "category", "model", "image_size", "digest")},
            "calib_scores": sf.calib_scores.tolist(), "calib_map_max": cmax.tolist(),
            "heatmap_range": [lo, max(hi, lo + 1e-6)]}
    (out / "calib.json").write_text(json.dumps(info, ensure_ascii=False), encoding="utf-8")
    return out
