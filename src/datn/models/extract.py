"""Huấn luyện mô hình trên phần ``fit`` và trích điểm thô cho ``calib`` và ``test`` (chạy trên GPU).

Sau khi huấn luyện, mô hình torch của anomalib được gọi trực tiếp (không qua
PostProcessor) để lấy điểm THÔ, không bị chuẩn hoá hay áp ngưỡng sẵn.

Chống rò rỉ:
* Huấn luyện chỉ thấy ảnh ``fit`` của manifest.
* Mô hình cần tập validation (EfficientAD dùng nó để tính phân vị chuẩn hoá bản đồ)
  lấy validation từ chính ``fit`` (10% ảnh bình thường, như bài báo gốc), KHÔNG
  dùng tập test như cấu hình mặc định của anomalib, và cũng không dùng ``calib``.
* Không dùng early stopping theo chỉ số trên test.

Mọi mô hình dùng chung đường trích điểm: ảnh đọc ở thang [0, 1], resize về
``image_size``, rồi áp đúng bộ tiền xử lý của mô hình (``pre_processor.transform``).
"""

from __future__ import annotations

import os
import shutil
import tempfile
import time
from pathlib import Path

import numpy as np
import torch
from PIL import Image
from torch.utils.data import DataLoader, Dataset

from ..data.datasets import Sample
from ..scores import ScoreFile


def load_image(path: str | Path, size: int) -> torch.Tensor:
    """Ảnh RGB thang [0, 1], kích thước size x size (chưa chuẩn hoá)."""
    img = Image.open(path).convert("RGB").resize((size, size), Image.BILINEAR)
    return torch.from_numpy(np.asarray(img, dtype=np.float32) / 255.0).permute(2, 0, 1)


class ImageList(Dataset):
    def __init__(self, root: str | Path, samples: list[Sample], size: int = 256):
        self.root, self.samples, self.size = Path(root), samples, size

    def __len__(self):
        return len(self.samples)

    def __getitem__(self, i):
        s = self.samples[i]
        x = load_image(self.root / s.path, self.size)
        if s.mask:
            m = Image.open(self.root / s.mask).convert("L").resize((self.size, self.size), Image.NEAREST)
            m = torch.from_numpy((np.asarray(m) > 0).astype(np.uint8))
        else:
            m = torch.zeros(self.size, self.size, dtype=torch.uint8)
        return x, m


def _loader(root, samples, size, batch_size, num_workers):
    return DataLoader(ImageList(root, samples, size), batch_size=batch_size, shuffle=False,
                      num_workers=num_workers, pin_memory=torch.cuda.is_available())


@torch.no_grad()
def predict(torch_model, transform, loader, device):
    """Điểm thô, bản đồ bất thường (float16) và mặt nạ cho mọi ảnh trong loader."""
    torch_model.eval()
    scores, maps, masks = [], [], []
    for x, m in loader:
        out = torch_model(transform(x.to(device)))
        scores.append(out.pred_score.detach().float().cpu().view(-1))
        amap = out.anomaly_map.detach().float().cpu()
        amap = amap.view(amap.shape[0], *amap.shape[-2:])
        if amap.shape[-2:] != m.shape[-2:]:
            amap = torch.nn.functional.interpolate(amap[:, None], size=m.shape[-2:], mode="bilinear",
                                                   align_corners=False)[:, 0]
        maps.append(amap.half())
        masks.append(m)
    return torch.cat(scores).numpy(), torch.cat(maps).numpy(), torch.cat(masks).numpy()


# ---------------------------------------------------------------- PatchCore (huấn luyện thủ công)


def train_patchcore(cfg: dict, root, fit: list[Sample], image_size: int, batch_size: int, num_workers: int,
                    device, work_dir: Path):
    from anomalib.models import Patchcore

    module = Patchcore(backbone=cfg.get("backbone", "wide_resnet50_2"),
                       layers=list(cfg.get("layers", ["layer2", "layer3"])),
                       pre_trained=bool(cfg.get("pre_trained", True)),
                       coreset_sampling_ratio=float(cfg.get("coreset_sampling_ratio", 0.1)),
                       num_neighbors=int(cfg.get("num_neighbors", 9)),
                       pre_processor=Patchcore.configure_pre_processor((image_size, image_size)),
                       evaluator=False, visualizer=False, post_processor=False)
    model = module.model.to(device)
    transform = module.pre_processor.transform
    cap = int(cfg.get("max_fit_images", 0) or 0)
    if cap and len(fit) > cap:
        # Bộ nhớ patch tỉ lệ với số ảnh: KolektorSDD2 có ~1460 ảnh fit -> ~8,5 GB, vượt GPU T4. Lấy tập con cố định
        # (rút ngẫu nhiên theo hạt giống) để xây bộ nhớ; các bộ dữ liệu khác nhỏ hơn ngưỡng nên không bị ảnh hưởng.
        idx = np.sort(np.random.default_rng(0).choice(len(fit), cap, replace=False))
        fit = [fit[i] for i in idx]
    model.train()  # chế độ train: forward chỉ gom embedding vào memory bank
    with torch.no_grad():
        for x, _ in _loader(root, fit, image_size, batch_size, num_workers):
            model(transform(x.to(device)))
    model.subsample_embedding(sampling_ratio=float(cfg.get("coreset_sampling_ratio", 0.1)))
    model.eval()
    return module, model, transform


# ---------------------------------------------------------------- EfficientAD, FastFlow (qua Engine)


def _materialize_fit(root: Path, fit: list[Sample], dst: Path) -> Path:
    """Thư mục chỉ chứa ảnh fit (symlink, hoặc chép nếu hệ thống không cho symlink)."""
    good = dst / "fit" / "good"
    good.mkdir(parents=True, exist_ok=True)
    for i, s in enumerate(fit):
        src = (root / s.path).resolve()
        link = good / f"{i:05d}{src.suffix.lower()}"
        try:
            os.symlink(src, link)
        except OSError:
            shutil.copy2(src, link)
    return dst


def _build_engine_module(name: str, cfg: dict, image_size: int):
    common = dict(evaluator=False, visualizer=False, post_processor=False)
    if name == "efficient_ad":
        from anomalib.models import EfficientAd

        module = EfficientAd(imagenet_dir=cfg.get("imagenet_dir", "./datasets/imagenette"),
                             model_size=cfg.get("model_size", "small"),
                             lr=float(cfg.get("lr", 1e-4)), weight_decay=float(cfg.get("weight_decay", 1e-5)),
                             pre_processor=EfficientAd.configure_pre_processor((image_size, image_size)), **common)
        return module, 1  # bài báo: batch 1
    if name == "fastflow":
        from anomalib.models import Fastflow

        module = Fastflow(backbone=cfg.get("backbone", "resnet18"), pre_trained=bool(cfg.get("pre_trained", True)),
                          flow_steps=int(cfg.get("flow_steps", 8)), conv3x3_only=bool(cfg.get("conv3x3_only", False)),
                          hidden_ratio=float(cfg.get("hidden_ratio", 1.0)),
                          pre_processor=Fastflow.configure_pre_processor((image_size, image_size)), **common)
        return module, int(cfg.get("batch_size", 32))
    raise ValueError(f"Mô hình không hỗ trợ: {name}")


def train_with_engine(name: str, cfg: dict, root, fit: list[Sample], image_size: int, batch_size: int,
                      num_workers: int, device, work_dir: Path):
    from anomalib.data import Folder
    from anomalib.engine import Engine

    module, train_bs = _build_engine_module(name, cfg, image_size)
    data_dir = _materialize_fit(Path(root), fit, work_dir / "data")
    dm = Folder(name="fit", root=data_dir, normal_dir="fit/good",
                test_split_mode="none", val_split_mode="from_train", val_split_ratio=0.1,
                train_batch_size=train_bs, eval_batch_size=batch_size, num_workers=num_workers,
                seed=int(cfg.get("seed", 0)))
    # anomalib không bật persistent_workers: worker bị tạo lại mỗi epoch (trên Windows ~10 s/lần vì phải import
    # lại torch/anomalib). EfficientAD batch 1 có ~77 epoch với 10k bước -> giữ worker sống suốt quá trình.
    orig_train_dl = dm.train_dataloader

    def _train_dl():
        dl = orig_train_dl()
        if dl.num_workers > 0:
            return DataLoader(dl.dataset, batch_size=dl.batch_size, shuffle=True, num_workers=dl.num_workers,
                              collate_fn=dl.collate_fn, persistent_workers=True)
        return dl

    dm.train_dataloader = _train_dl
    limits = {k: int(cfg[k]) for k in ("max_steps", "max_epochs") if k in cfg}
    # Không validation giữa các epoch: chỉ tốn thời gian (EfficientAD batch 1 ~ 77 lần với 10k bước) và không
    # ảnh hưởng trọng số; phân vị chuẩn hoá được tính MỘT lần bằng engine.validate() bên dưới.
    engine = Engine(logger=False, default_root_dir=str(work_dir / "engine"), check_val_every_n_epoch=10**6,
                    num_sanity_val_steps=0,
                    accelerator="gpu" if device.type == "cuda" else "cpu", devices=1, **limits)
    engine.fit(module, datamodule=dm)
    # Chạy validation một lần sau khi train xong: EfficientAD cập nhật phân vị chuẩn hoá
    # bản đồ theo mô hình cuối cùng, trên ảnh validation lấy từ fit.
    engine.validate(module, datamodule=dm, verbose=False)
    model = module.model.to(device).eval()
    return module, model, module.pre_processor.transform


TRAINERS = {
    "patchcore": train_patchcore,
    "efficient_ad": lambda *a, **k: train_with_engine("efficient_ad", *a, **k),
    "fastflow": lambda *a, **k: train_with_engine("fastflow", *a, **k),
}


def run(
    model_name: str,
    model_cfg: dict,
    manifest: dict,
    data_root: str | Path,
    image_size: int = 256,
    batch_size: int = 16,
    num_workers: int = 2,
    device: str | None = None,
    checkpoint: str | Path | None = None,
) -> ScoreFile:
    device = torch.device(device or ("cuda" if torch.cuda.is_available() else "cpu"))
    torch.manual_seed(manifest["seed"])
    parts = manifest["samples"]

    t0 = time.time()
    with tempfile.TemporaryDirectory(prefix="datn_") as tmp:
        module, model, transform = TRAINERS[model_name](
            model_cfg, data_root, parts["fit"], image_size, batch_size, num_workers, device, Path(tmp))
    t_train = time.time() - t0

    t0 = time.time()
    c_scores, c_maps, _ = predict(model, transform, _loader(data_root, parts["calib"], image_size, batch_size,
                                                            num_workers), device)
    t_scores, t_maps, t_masks = predict(model, transform, _loader(data_root, parts["test"], image_size, batch_size,
                                                                  num_workers), device)
    t_pred = time.time() - t0

    if checkpoint:
        Path(checkpoint).parent.mkdir(parents=True, exist_ok=True)
        torch.save({"model": model_name, "cfg": model_cfg, "image_size": image_size,
                    "state_dict": model.state_dict()}, checkpoint)

    n_pred = len(parts["calib"]) + len(parts["test"])
    return ScoreFile(
        calib_scores=c_scores, calib_maps=c_maps, calib_paths=[s.path for s in parts["calib"]],
        test_scores=t_scores, test_maps=t_maps,
        test_labels=np.array([s.label for s in parts["test"]]), test_masks=t_masks,
        test_paths=[s.path for s in parts["test"]], test_defects=[s.defect for s in parts["test"]],
        meta={
            "dataset": manifest["dataset"], "category": manifest["category"], "model": model_name,
            "split_seed": manifest["seed"], "digest": manifest["digest"], "model_cfg": model_cfg,
            "image_size": image_size, "device": str(device),
            "gpu": torch.cuda.get_device_name(0) if torch.cuda.is_available() else None,
            "train_seconds": round(t_train, 2), "predict_seconds_per_image": round(t_pred / n_pred, 4),
        },
    )
