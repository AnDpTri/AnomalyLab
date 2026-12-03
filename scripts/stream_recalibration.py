"""Mô phỏng hiệu chỉnh lại ngưỡng bằng dòng ảnh vận hành KHÔNG nhãn (hướng mở rộng).

Ý tưởng: lệch phân phối làm điểm bình thường lúc vận hành cao hơn lúc hiệu chỉnh. Trong vận hành phần lớn
ảnh là bình thường, nên trung vị điểm của một dòng ảnh không nhãn ước lượng được vị trí phân phối bình thường
mới, kể cả khi lẫn một tỉ lệ nhỏ ảnh lỗi. Ngưỡng được dời: t' = t_conformal + (median(dòng) - median(hiệu chỉnh)).

Mô phỏng trên tập kiểm thử: rút dòng m ảnh (tỉ lệ lỗi eps), dời ngưỡng, đo FPR/FNR trên phần kiểm thử CÒN LẠI
(không trùng dòng). Không dùng nhãn để tính ngưỡng; nhãn chỉ dùng để tạo dòng có tỉ lệ lỗi cho trước và để đo.

    python scripts/stream_recalibration.py --scores scores/mvtec_ad/patchcore
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from _common import resolve

from datn.scores import ScoreFile
from datn.thresholds import compute_threshold


def run(sf: ScoreFile, alpha: float, eps_list, m_max: int, repeats: int, rng) -> list[dict]:
    calib = sf.calib_scores
    t0 = compute_threshold("conformal", calib, alpha).value
    med_c = np.median(calib)
    s, y = sf.test_scores, sf.test_labels
    nor, ano = np.flatnonzero(y == 0), np.flatnonzero(y == 1)
    m = int(min(m_max, len(nor) // 2))
    rows = []
    for eps in eps_list:
        k_a = int(round(eps * m))
        for r in range(repeats):
            sn = rng.choice(nor, m - k_a, replace=False)
            sa = rng.choice(ano, k_a, replace=False) if k_a else np.array([], int)
            stream = np.concatenate([sn, sa])
            rest_n = np.setdiff1d(nor, sn)
            rest_a = np.setdiff1d(ano, sa)
            delta = np.median(s[stream]) - med_c
            mad_c = np.median(np.abs(calib - med_c)) + 1e-12
            mad_s = np.median(np.abs(s[stream] - np.median(s[stream]))) + 1e-12
            # vị trí + độ phân tán (trung vị, MAD): t' = med_s + (t0 - med_c) * MAD_s / MAD_c
            t_ls = np.median(s[stream]) + (t0 - med_c) * mad_s / mad_c
            for name, t in (("conformal", t0), ("conformal+dòng", t0 + delta), ("conformal+dòng (vị trí+tỉ lệ)", t_ls)):
                rows.append(dict(category=sf.meta["category"], model=sf.meta["model"], eps=eps, m=m, repeat=r,
                                 method=name, fp=int((s[rest_n] > t).sum()), tn=int((s[rest_n] <= t).sum()),
                                 fn=int((s[rest_a] <= t).sum()), tp=int((s[rest_a] > t).sum())))
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scores", required=True)
    ap.add_argument("--alpha", type=float, default=0.05)
    ap.add_argument("--m", type=int, default=20)
    ap.add_argument("--repeats", type=int, default=50)
    a = ap.parse_args()
    rng = np.random.default_rng(0)
    rows = []
    for f in sorted(Path(resolve(a.scores)).rglob("*.npz")):
        rows += run(ScoreFile.load(f, maps=False), a.alpha, (0.0, 0.05, 0.1, 0.2), a.m, a.repeats, rng)
    df = pd.DataFrame(rows)
    out = resolve("results/analysis")
    out.mkdir(parents=True, exist_ok=True)
    df.to_csv(out / f"stream_recal_{'_'.join(Path(a.scores).parts[-2:])}.csv", index=False)
    g = df.groupby(["eps", "method", "repeat"])[["fp", "tn", "fn", "tp"]].sum()
    g["fpr"] = g.fp / (g.fp + g.tn)
    g["fnr"] = g.fn / (g.fn + g.tp)
    print(g.groupby(["eps", "method"])[["fpr", "fnr"]].agg(["mean", "std"]).round(3).to_string())


if __name__ == "__main__":
    main()
