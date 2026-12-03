"""Tạo manifest chia dữ liệu (fit / calib / test) cho một bộ dữ liệu.

Ví dụ:
    python scripts/make_splits.py --dataset mvtec_ad --data-root /content/data
"""

from __future__ import annotations

import argparse

from _common import load_config, resolve, dataset_root

from datn.data.split import make_manifest, save_manifest


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", required=True)
    ap.add_argument("--data-root", help="thư mục chứa các bộ dữ liệu (mặc định theo config)")
    ap.add_argument("--categories", nargs="*")
    ap.add_argument("--seed", type=int)
    ap.add_argument("--config")
    args = ap.parse_args()

    cfg = load_config(args.config)
    dcfg = cfg["datasets"][args.dataset]
    sc = cfg["split"]
    seed = sc["seed"] if args.seed is None else args.seed
    root = dataset_root(cfg, args.dataset, args.data_root)
    out_dir = resolve(cfg["paths"]["splits"])
    for cat in args.categories or dcfg["categories"]:
        m = make_manifest(args.dataset, dcfg["layout"], root, cat,
                          sc["calib_ratio"], sc["min_calib"], sc["min_fit"], seed)
        path = save_manifest(m, out_dir)
        c = m["counts"]
        print(f"{cat:12s} fit={c['fit']:4d} calib={c['calib']:4d} "
              f"test={c['test_normal']}+{c['test_anomalous']}  -> {path.name}")


if __name__ == "__main__":
    main()
