"""Đóng gói checkpoint + thống kê hiệu chỉnh thành gói cho ứng dụng.

Ví dụ (đọc thẳng từ Google Drive đã đồng bộ về máy):
    python scripts/make_bundles.py --source "G:/My Drive/DATN" --dataset mvtec_ad --model patchcore
"""

from __future__ import annotations

import argparse
from pathlib import Path

from _common import PROJECT_ROOT

from datn.inference import make_bundle


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", required=True, help="thư mục chứa checkpoints/ và scores/")
    ap.add_argument("--dataset", required=True)
    ap.add_argument("--model", required=True)
    ap.add_argument("--categories", nargs="*")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--out", default=str(PROJECT_ROOT / "bundles"))
    args = ap.parse_args()

    src = Path(args.source)
    ck_dir = src / "checkpoints" / args.dataset / args.model
    cats = args.categories or sorted(p.stem.rsplit("_seed", 1)[0] for p in ck_dir.glob(f"*_seed{args.seed}.pt"))
    for cat in cats:
        ck = ck_dir / f"{cat}_seed{args.seed}.pt"
        sc = src / "scores" / args.dataset / args.model / f"{cat}_seed{args.seed}.npz"
        if not (ck.exists() and sc.exists()):
            print(f"[thiếu] {cat}")
            continue
        out = make_bundle(ck, sc, Path(args.out) / f"{args.dataset}_{args.model}_{cat}")
        print(f"[xong] {out}")


if __name__ == "__main__":
    main()
