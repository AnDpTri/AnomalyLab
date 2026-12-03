"""Chấm lại kho hiệu chỉnh + tập test bằng một checkpoint ĐÃ LƯU (không huấn luyện).

Dùng khi checkpoint được huấn luyện lại sau lần trích điểm gốc (vd. PatchCore VisA/MVTec AD 2
chạy lại ngày 01/12 vì lần đầu dùng --no-checkpoint): điểm trong scores/ là của mô hình cũ,
nên gói ứng dụng phải lấy điểm hiệu chỉnh từ chính checkpoint mới.
Ghi vào scores_ckpt/ để không đè số liệu gốc của báo cáo.

    python scripts/rescore_checkpoint.py --dataset visa --model patchcore --categories pcb1 pcb2
"""

from __future__ import annotations

import argparse
import time
from pathlib import Path

import numpy as np
import torch

from _common import PROJECT_ROOT, resolve

from datn.data.split import load_manifest
from datn.eval.metrics import image_auroc
from datn.inference import build_torch_model
from datn.models.extract import _loader, predict
from datn.scores import ScoreFile


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", required=True)
    ap.add_argument("--model", default="patchcore")
    ap.add_argument("--categories", nargs="+", required=True)
    ap.add_argument("--checkpoints", default=str(PROJECT_ROOT / "checkpoints"))
    ap.add_argument("--data-root", default=str(PROJECT_ROOT / "data"))
    ap.add_argument("--out", default=str(resolve("scores_ckpt")))
    ap.add_argument("--batch-size", type=int, default=8)
    a = ap.parse_args()
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    for cat in a.categories:
        ck_path = Path(a.checkpoints) / a.dataset / a.model / f"{cat}_seed0.pt"
        man = load_manifest(PROJECT_ROOT / "splits" / a.dataset / f"{cat}_seed0.json")
        ck = torch.load(ck_path, map_location="cpu", weights_only=False)
        size = int(ck["image_size"])
        model, transform = build_torch_model(ck["model"], ck["cfg"], size)
        sd = ck["state_dict"]
        if "memory_bank" in sd:
            model.memory_bank = torch.empty_like(sd["memory_bank"])
        model.load_state_dict(sd)
        model.to(device)
        root = Path(a.data_root) / a.dataset
        parts = man["samples"]
        t0 = time.time()
        c_s, c_m, _ = predict(model, transform, _loader(root, parts["calib"], size, a.batch_size, 0), device)
        t_s, t_m, t_k = predict(model, transform, _loader(root, parts["test"], size, a.batch_size, 0), device)
        labels = np.array([s.label for s in parts["test"]])
        sf = ScoreFile(calib_scores=c_s, calib_maps=c_m, calib_paths=[s.path for s in parts["calib"]],
                       test_scores=t_s, test_maps=t_m, test_labels=labels, test_masks=t_k,
                       test_paths=[s.path for s in parts["test"]], test_defects=[s.defect for s in parts["test"]],
                       meta={"dataset": a.dataset, "category": cat, "model": ck["model"], "split_seed": man["seed"],
                             "digest": man["digest"], "model_cfg": ck["cfg"], "image_size": size,
                             "device": str(device), "checkpoint": str(ck_path), "rescored": True})
        out = sf.save(Path(a.out) / a.dataset / a.model / f"{cat}_seed0.npz")
        old = Path(resolve("scores")) / a.dataset / a.model / f"{cat}_seed0.npz"
        old_auc = image_auroc(*(lambda f: (f.test_scores, f.test_labels))(ScoreFile.load(old, maps=False))) if old.exists() else float("nan")
        print(f"[xong] {a.dataset}/{cat}: AUROC ảnh mới {image_auroc(t_s, labels):.4f} (điểm gốc {old_auc:.4f}), "
              f"{len(c_s)} ảnh hiệu chỉnh, {time.time() - t0:.0f}s -> {out}")
        del model
        if device.type == "cuda":
            torch.cuda.empty_cache()


if __name__ == "__main__":
    main()
