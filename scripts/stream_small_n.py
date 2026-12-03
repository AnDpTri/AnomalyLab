"""Ít ảnh hiệu chỉnh + dòng ảnh vận hành: hai nguồn sai số FPR được sửa cùng lúc?

Hai nguồn sai số đã tách được ở chương 3: (1) độ chệch do cỡ mẫu nhỏ, sửa bằng phương pháp có hiệu chỉnh theo n
(giới hạn dung sai chuẩn, tương đương ngưỡng thích nghi mà không cần học); (2) lệch phân phối hiệu chỉnh/vận hành,
sửa bằng dời ngưỡng theo trung vị dòng ảnh không nhãn. Thử kết hợp ở n = 10, 20, 30 ảnh hiệu chỉnh.

Mỗi lần lặp: rút n ảnh từ kho hiệu chỉnh, rút dòng m ảnh kiểm thử (tỉ lệ lỗi eps), ngưỡng t (+ median(dòng) −
median(n ảnh hiệu chỉnh)), đo trên phần kiểm thử không trùng dòng. FPR gộp theo bộ dữ liệu; một phương pháp không
xác định ở một loại thì cả tổ hợp (phương pháp, n) bị bỏ, như quy ước của chương 3.

    python scripts/stream_small_n.py
"""

from __future__ import annotations

import argparse

import numpy as np
import pandas as pd

from _common import resolve

from datn.scores import ScoreFile
from datn.thresholds import compute_threshold

COMBOS = [("mvtec_ad", "patchcore"), ("mvtec_ad", "fastflow"), ("mvtec_ad", "efficient_ad"),
          ("mvtec_ad2", "patchcore"), ("visa", "patchcore"), ("visa", "fastflow"),
          ("ksdd2", "patchcore"), ("ksdd2", "fastflow")]
METHODS = ("kde", "conformal", "normal_tolerance")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--alpha", type=float, default=0.05)
    ap.add_argument("--n", type=int, nargs="+", default=[10, 20, 30])
    ap.add_argument("--m", type=int, default=20)
    ap.add_argument("--eps", type=float, nargs="+", default=[0.0, 0.1])
    ap.add_argument("--repeats", type=int, default=50)
    a = ap.parse_args()
    rng = np.random.default_rng(0)
    rows = []
    for ds, model in COMBOS:
        sdir = resolve(f"scores/{ds}/{model}")
        if not sdir.exists():
            continue
        for f in sorted(sdir.glob("*_seed0.npz")):
            sf = ScoreFile.load(f, maps=False)
            pool, s, y = sf.calib_scores, sf.test_scores, sf.test_labels
            nor, ano = np.flatnonzero(y == 0), np.flatnonzero(y == 1)
            m = int(min(a.m, len(nor) // 2))
            for n in a.n:
                if n > pool.size:
                    continue
                for eps in a.eps:
                    k_a = int(round(eps * m))
                    for r in range(a.repeats):
                        cal = pool[rng.choice(pool.size, n, replace=False)]
                        sn = rng.choice(nor, m - k_a, replace=False)
                        sa = rng.choice(ano, k_a, replace=False) if k_a else np.array([], int)
                        delta = np.median(s[np.concatenate([sn, sa])]) - np.median(cal)
                        rest_n, rest_a = np.setdiff1d(nor, sn), np.setdiff1d(ano, sa)
                        for meth in METHODS:
                            res = compute_threshold(meth, cal, a.alpha)
                            for tag, t in ((meth, res.value), (meth + "+dòng", res.value + delta)):
                                rows.append(dict(dataset=ds, model=model, category=sf.meta["category"], n=n, eps=eps,
                                                 repeat=r, method=tag, defined=res.defined,
                                                 fp=int((s[rest_n] > t).sum()), tn=int((s[rest_n] <= t).sum()),
                                                 fn=int((s[rest_a] <= t).sum()), tp=int((s[rest_a] > t).sum())))
        print("xong", ds, model, flush=True)
    df = pd.DataFrame(rows)
    out = resolve("results/analysis")
    df.to_csv(out / "stream_small_n.csv.gz", index=False)
    keys = ["dataset", "model", "n", "eps", "method"]
    ok = df.groupby(keys).defined.all()
    g = df.groupby(keys + ["repeat"])[["fp", "tn", "fn", "tp"]].sum()
    g["fpr"], g["fnr"] = g.fp / (g.fp + g.tn), g.fn / (g.fn + g.tp)
    summ = g.groupby(level=keys).agg(fpr=("fpr", "mean"), fpr_p90=("fpr", lambda x: x.quantile(0.9)),
                                      fnr=("fnr", "mean"))
    summ = summ[ok.reindex(summ.index)].reset_index()
    summ.to_csv(out / "stream_small_n_summary.csv", index=False)
    pd.set_option("display.width", 220)
    piv = summ[summ.eps == 0].pivot_table(index=["dataset", "model", "method"], columns="n", values="fpr")
    print((100 * piv).round(1).to_string())


if __name__ == "__main__":
    main()
