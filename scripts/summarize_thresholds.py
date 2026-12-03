"""Bảng so sánh ghép cặp các phương pháp chọn ngưỡng (cố định + thích nghi).

Với mỗi cỡ n, chỉ giữ các loại sản phẩm mà MỌI phương pháp đều xác định được ngưỡng ở mọi
lần lặp, rồi gộp FP/TN/FN/TP theo bộ dữ liệu. Vì vậy các phương pháp trong cùng một dòng n
được so trên đúng cùng các loại và cùng các tập hiệu chỉnh.

Ví dụ:
    python scripts/summarize_thresholds.py results/thresholds/mvtec_ad_patchcore results/adaptive/mvtec_ad_patchcore/category
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from _common import resolve

from datn.eval.metrics import paired_wilcoxon


def load(dirs) -> pd.DataFrame:
    df = pd.concat([pd.read_csv(Path(d) / "per_category.csv") for d in dirs], ignore_index=True)
    return df[df["alpha"].notna()]


def paired_table(df: pd.DataFrame, alpha: float, methods: list[str], min_categories: int = 3) -> pd.DataFrame:
    d = df[(df.alpha == alpha) & df.method.isin(methods)]
    rows = []
    for (ds, model, n), g in d.groupby(["dataset", "model", "n_label"]):
        # Phương pháp không xác định ở mọi loại (vd. conformal với n=10): ghi riêng một dòng NaN.
        undefined = [m for m in methods if not g[g.method == m]["defined"].any()]
        live = [m for m in methods if m not in undefined]
        g = g[g.method.isin(live)]
        ok = g.groupby("category")["defined"].all()
        per_cat_methods = g.groupby("category")["method"].nunique()
        cats = [c for c in ok.index if ok[c] and per_cat_methods[c] == len(live)]
        if len(cats) < min_categories:
            continue
        g = g[g.category.isin(cats)]
        rows += [{"dataset": ds, "model": model, "n": n, "n_categories": len(cats), "method": m,
                  "FPR": np.nan, "FPR_sd": np.nan, "FNR": np.nan, "|FPR-α|": np.nan} for m in undefined]
        agg = g.groupby(["method", "repeat"])[["fp", "tn", "fn", "tp"]].sum()
        agg["fpr"] = agg.fp / (agg.fp + agg.tn)
        agg["fnr"] = agg.fn / (agg.fn + agg.tp)
        s = agg.groupby("method").agg(fpr=("fpr", "mean"), fpr_sd=("fpr", "std"), fnr=("fnr", "mean"))
        for m, r in s.iterrows():
            rows.append({"dataset": ds, "model": model, "n": n, "n_categories": len(cats), "method": m,
                         "FPR": r.fpr, "FPR_sd": r.fpr_sd, "FNR": r.fnr, "|FPR-α|": abs(r.fpr - alpha)})
    out = pd.DataFrame(rows)
    order = {"10": 0, "20": 1, "30": 2, "50": 3, "75": 4, "100": 5, "all": 9}
    return out.sort_values(["dataset", "model", "n"], key=lambda c: c.map(order) if c.name == "n" else c)


def per_category_gap(df: pd.DataFrame, alpha: float, a: str, b: str, n: str) -> dict:
    """Wilcoxon ghép cặp theo loại sản phẩm trên |FPR - alpha| (trung bình qua các lần lặp)."""
    d = df[(df.alpha == alpha) & (df.n_label == n) & df.method.isin([a, b]) & df.defined]
    gap = d.assign(gap=(d.fpr - alpha).abs()).groupby(["category", "method"])["gap"].mean().unstack()
    if a not in gap or b not in gap:
        return {"n_calib": n, "a": a, "b": b, "n_pairs": 0, "note": f"{b} không xác định"}
    gap = gap.dropna()
    r = paired_wilcoxon(gap[a], gap[b])
    r["n_pairs"] = r.pop("n")
    return {"n_calib": n, "a": a, "b": b, **r}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dirs", nargs="+")
    ap.add_argument("--alpha", type=float, default=0.05)
    ap.add_argument("--methods", nargs="*",
                    default=["quantile", "mean_ksigma", "kde", "conformal", "adaptive_ridge", "adaptive_gbr"])
    ap.add_argument("--out")
    args = ap.parse_args()
    df = load([resolve(d) for d in args.dirs])
    methods = [m for m in args.methods if m in set(df.method)]
    tab = paired_table(df, args.alpha, methods)
    with pd.option_context("display.width", 160, "display.max_rows", 300):
        print(tab.round(4).to_string(index=False))
        tests = [per_category_gap(df, args.alpha, "adaptive_ridge", m, n)
                 for m in ("kde", "mean_ksigma", "conformal") if m in methods and "adaptive_ridge" in methods
                 for n in ("10", "20", "30")]
        if tests:
            print("\nWilcoxon ghép cặp theo loại trên |FPR-α| (median_diff < 0: adaptive_ridge gần mục tiêu hơn):")
            print(pd.DataFrame(tests).round(4).to_string(index=False))
    if args.out:
        out = resolve(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        tab.to_csv(out, index=False)


if __name__ == "__main__":
    main()
