"""Phát hiện lệch phân phối KHÔNG nhãn từ dòng ảnh vận hành, và dời ngưỡng có điều kiện.

Câu hỏi: không có nhãn, có biết được loại nào đang lệch (để chỉ hiệu chỉnh lại khi cần) không?
Bộ phát hiện so một dòng m ảnh không nhãn với điểm hiệu chỉnh:
  - kiểm định dấu: số ảnh dòng vượt trung vị hiệu chỉnh ~ Binomial(m, 1/2) khi không lệch;
  - Mann–Whitney một phía (dòng > hiệu chỉnh).
Báo động khi p < mức kiểm định (mặc định 0,05), riêng từng loại như một bộ giám sát trên dây chuyền.
Nhãn "lệch thật" lấy từ kiểm định có nhãn ở results/analysis/<bộ>_<mô hình>_shift.csv (p Holm < 0,05),
chỉ dùng để chấm bộ phát hiện, không dùng để ra quyết định.

Ngưỡng có điều kiện: t = t_conformal + (median(dòng) − median(hiệu chỉnh)) nếu báo động, ngược lại giữ t_conformal.
FPR/FNR đo trên phần kiểm thử không trùng dòng, như scripts/stream_recalibration.py.

    python scripts/shift_monitor.py
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

from _common import resolve

from datn.scores import ScoreFile
from datn.thresholds import compute_threshold

COMBOS = [("mvtec_ad", "patchcore"), ("mvtec_ad", "fastflow"), ("mvtec_ad", "efficient_ad"),
          ("mvtec_ad2", "patchcore"), ("visa", "patchcore"), ("visa", "fastflow"),
          ("ksdd2", "patchcore"), ("ksdd2", "fastflow")]


def run(sf: ScoreFile, shifted: bool, alpha: float, level: float, eps_list, m_max: int, repeats: int, rng):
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
            st = s[np.concatenate([sn, sa])]
            rest_n, rest_a = np.setdiff1d(nor, sn), np.setdiff1d(ano, sa)
            p_sign = stats.binom.sf(int((st > med_c).sum()) - 1, m, 0.5)
            p_mw = stats.mannwhitneyu(st, calib, alternative="greater").pvalue
            t_rec = t0 + np.median(st) - med_c
            base = dict(category=sf.meta["category"], eps=eps, m=m, repeat=r, shifted=shifted,
                        alarm_sign=p_sign < level, alarm_mw=p_mw < level)
            for name, t in (("conformal", t0), ("luôn dời", t_rec),
                            ("dời khi báo động (MW)", t_rec if p_mw < level else t0)):
                rows.append(dict(base, method=name, fp=int((s[rest_n] > t).sum()), tn=int((s[rest_n] <= t).sum()),
                                 fn=int((s[rest_a] <= t).sum()), tp=int((s[rest_a] > t).sum())))
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--alpha", type=float, default=0.05)
    ap.add_argument("--level", type=float, default=0.05, help="mức kiểm định của bộ báo động")
    ap.add_argument("--m", type=int, nargs="+", default=[20, 40])
    ap.add_argument("--repeats", type=int, default=100)
    a = ap.parse_args()
    rng = np.random.default_rng(0)
    out = resolve("results/analysis")
    det_rows, perf_rows = [], []
    for ds, model in COMBOS:
        sdir = resolve(f"scores/{ds}/{model}")
        shift_csv = out / f"{ds}_{model}_shift.csv"
        if not sdir.exists() or not shift_csv.exists():
            print("bỏ qua", ds, model)
            continue
        truth = pd.read_csv(shift_csv).set_index("category").p_holm.lt(0.05).to_dict()
        for m_max in a.m:
            rows = []
            for f in sorted(sdir.glob("*_seed0.npz")):
                sf = ScoreFile.load(f, maps=False)
                rows += run(sf, bool(truth.get(sf.meta["category"], False)), a.alpha, a.level,
                            (0.0, 0.1, 0.2), m_max, a.repeats, rng)
            df = pd.DataFrame(rows).assign(dataset=ds, model=model, m_max=m_max)
            one = df[df.method == "conformal"]
            for (eps, sh), g in one.groupby(["eps", "shifted"]):
                det_rows.append(dict(dataset=ds, model=model, m_max=m_max, eps=eps, shifted=sh,
                                     n_cat=g.category.nunique(), alarm_sign=g.alarm_sign.mean(),
                                     alarm_mw=g.alarm_mw.mean()))
            agg = df.groupby(["eps", "method", "repeat"])[["fp", "tn", "fn", "tp"]].sum()
            agg["fpr"] = agg.fp / (agg.fp + agg.tn)
            agg["fnr"] = agg.fn / (agg.fn + agg.tp)
            for (eps, meth), g in agg.groupby(level=["eps", "method"]):
                perf_rows.append(dict(dataset=ds, model=model, m_max=m_max, eps=eps, method=meth,
                                      fpr=g.fpr.mean(), fnr=g.fnr.mean()))
        print("xong", ds, model, flush=True)
    det, perf = pd.DataFrame(det_rows), pd.DataFrame(perf_rows)
    det.to_csv(out / "shift_monitor_detection.csv", index=False)
    perf.to_csv(out / "shift_monitor_performance.csv", index=False)
    pd.set_option("display.width", 200)
    print(det.round(3).to_string(index=False))
    print(perf.round(3).to_string(index=False))


if __name__ == "__main__":
    main()
