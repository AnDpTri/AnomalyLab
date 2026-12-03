"""Huấn luyện + trích điểm thô cho từng loại sản phẩm (chạy trên Colab/Kaggle).

Bỏ qua loại đã có file điểm, nên chạy lại sau khi phiên bị ngắt sẽ tiếp tục từ chỗ dừng.

Ví dụ:
    python scripts/extract_scores.py --dataset mvtec_ad --model patchcore --data-root /content/data
"""

from __future__ import annotations

import argparse
import json
import os
import time

from _common import load_config, resolve, dataset_root

from datn.data.split import load_manifest
from datn.scores import score_path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", required=True)
    ap.add_argument("--model", default="patchcore")
    ap.add_argument("--data-root")
    ap.add_argument("--categories", nargs="*")
    ap.add_argument("--seed", type=int)
    ap.add_argument("--batch-size", type=int, default=16)
    ap.add_argument("--num-workers", type=int, default=2)
    ap.add_argument("--overwrite", action="store_true")
    ap.add_argument("--no-checkpoint", action="store_true",
                    help="không lưu checkpoint (PatchCore ~200 MB/loại; chỉ cần cho ứng dụng)")
    ap.add_argument("--config")
    args = ap.parse_args()

    from datn.models.extract import run  # import torch/anomalib chỉ khi thật sự chạy

    cfg = load_config(args.config)
    seed = cfg["split"]["seed"] if args.seed is None else args.seed
    root = dataset_root(cfg, args.dataset, args.data_root)
    splits = resolve(cfg["paths"]["splits"])
    scores_dir = resolve(cfg["paths"]["scores"])
    ckpt_dir = resolve(cfg["paths"]["checkpoints"])
    mcfg = dict(cfg["models"][args.model])
    if os.environ.get("DATN_IMAGENET_DIR"):  # chạy ngoài Colab (máy cá nhân, Kaggle)
        mcfg["imagenet_dir"] = os.environ["DATN_IMAGENET_DIR"]

    for cat in args.categories or cfg["datasets"][args.dataset]["categories"]:
        out = score_path(scores_dir, args.dataset, args.model, cat, seed)
        if out.exists() and not args.overwrite:
            print(f"[bỏ qua] {cat}: đã có {out}")
            continue
        manifest = load_manifest(splits / args.dataset / f"{cat}_seed{seed}.json")
        t0 = time.time()
        sf = run(args.model, mcfg, manifest, root, cfg["image_size"], args.batch_size, args.num_workers,
                 checkpoint=None if args.no_checkpoint else ckpt_dir / args.dataset / args.model / f"{cat}_seed{seed}.pt")
        sf.save(out)
        print(f"[xong] {cat}: {time.time() - t0:.0f}s  " + json.dumps(
            {k: sf.meta[k] for k in ("train_seconds", "predict_seconds_per_image")}))


if __name__ == "__main__":
    main()
