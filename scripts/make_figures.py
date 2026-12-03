"""Sinh hình cho báo cáo từ các bảng kết quả (chạy trên CPU).

    python scripts/make_figures.py --dataset mvtec_ad --model patchcore
Hình ghi vào results/figures/<dataset>_<model>_*.png (dpi 200, chữ tiếng Việt).
"""

from __future__ import annotations

import argparse

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from _common import PROJECT_ROOT  # noqa: E402

from datn.experiments.thresholds import pooled_fpr  # noqa: E402

NAMES = {"quantile": "Phân vị", "mean_ksigma": "TB + kσ", "kde": "KDE", "evt": "EVT", "conformal": "Conformal",
         "tolerance": "Dung sai Wilks", "normal_tolerance": "Dung sai chuẩn (90%)",
         "k_const": "k hằng (học)", "adaptive_ridge_clip": "Thích nghi (ridge)"}
ORDER = ["10", "20", "30", "50", "75", "100"]
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.spines.top": False,
                     "axes.spines.right": False})


def load(dataset: str, model: str) -> pd.DataFrame:
    parts = [PROJECT_ROOT / f"results/thresholds/{dataset}_{model}/per_category.csv",
             PROJECT_ROOT / f"results/adaptive/{dataset}_{model}/category/variants.csv"]
    return pd.concat([pd.read_csv(p) for p in parts if p.exists()], ignore_index=True)


def fig_fpr_vs_n(df, alpha, out):
    p = pooled_fpr(df[df.alpha == alpha])
    p = p[p.n_label.isin(ORDER)]
    # chỉ giữ cỡ n mà đa số loại sản phẩm tham gia, tránh điểm chỉ gồm 1-2 loại
    keep = p.groupby("n_label")["n_categories"].max()
    keep = keep[keep >= max(3, int(0.66 * keep.max()))].index
    p = p[p.n_label.isin(keep)]
    fig, ax = plt.subplots(figsize=(6.2, 3.6))
    for m in NAMES:
        g = p[p.method == m]
        if g.empty:
            continue
        s = g.groupby("n_label")["pooled_fpr"].agg(["mean", "std", lambda x: x.notna().mean()])
        s = s.reindex([n for n in ORDER if n in s.index])
        s = s[s.iloc[:, 2] == 1.0]  # chỉ vẽ cỡ n mà phương pháp xác định được ở mọi lần lặp
        if s.empty:
            continue
        x = [int(n) for n in s.index]
        style = "-" if (m.startswith("adaptive") or m == "k_const") else "--"
        ax.errorbar(x, s["mean"], yerr=s["std"], marker="o", ms=3, lw=1.2, capsize=2, ls=style, label=NAMES[m])
    ax.axhline(alpha, color="k", lw=0.8, ls=":")
    ax.text(ax.get_xlim()[1], alpha, f" α = {alpha:.0%}", va="center", fontsize=8)
    ax.set_xlabel("Số ảnh bình thường dùng để hiệu chỉnh (mỗi loại)")
    ax.set_ylabel("FPR gộp trên tập test")
    ax.set_xscale("log")
    shown = [n for n in ORDER if n in set(p.n_label)]
    ax.set_xticks([int(n) for n in shown])
    ax.set_xticklabels(shown)
    ax.minorticks_off()
    ax.legend(fontsize=7, ncol=2, frameon=False)
    fig.tight_layout()
    fig.savefig(out, dpi=200)
    plt.close(fig)


def fig_per_category(df, alpha, out):
    d = df[(df.method == "conformal") & (df.alpha == alpha) & (df.n_label == "all")].copy()
    d["n_norm"] = d.fp + d.tn
    d = d.sort_values("fpr")
    # khoảng tin cậy Wilson 95% cho FPR mỗi loại
    z = 1.96
    p, n = d.fpr.to_numpy(), d.n_norm.to_numpy()
    c = (p + z * z / (2 * n)) / (1 + z * z / n)
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    fig, ax = plt.subplots(figsize=(6.2, 3.8))
    y = np.arange(len(d))
    ax.barh(y, d.fpr, color=["#c0504d" if lo > alpha else "#4f81bd" for lo in c - h], height=0.6)
    ax.errorbar(d.fpr, y, xerr=[d.fpr - (c - h), (c + h) - d.fpr], fmt="none", ecolor="k", lw=0.8, capsize=2)
    ax.axvline(alpha, color="k", ls=":", lw=0.8)
    ax.set_yticks(y)
    ax.set_yticklabels([f"{c} (n={int(k)})" for c, k in zip(d.category, d.n_norm)], fontsize=8)
    ax.set_xlabel(f"FPR thực tế của ngưỡng conformal (mục tiêu {alpha:.0%}), khoảng tin cậy Wilson 95%")
    fig.tight_layout()
    fig.savefig(out, dpi=200)
    plt.close(fig)


def fig_tradeoff(df, alpha, n_label, out):
    p = pooled_fpr(df[(df.alpha == alpha) & (df.n_label == n_label)])
    s = p.groupby("method")[["pooled_fpr", "pooled_fnr"]].mean().dropna()
    fig, ax = plt.subplots(figsize=(4.6, 3.6))
    for m, r in s.iterrows():
        ax.scatter(r.pooled_fpr, r.pooled_fnr, s=25)
        ax.annotate(NAMES.get(m, m), (r.pooled_fpr, r.pooled_fnr), fontsize=7, xytext=(3, 3),
                    textcoords="offset points")
    ax.axvline(alpha, color="k", ls=":", lw=0.8)
    ax.set_xlabel("FPR gộp (báo động nhầm)")
    ax.set_ylabel("FNR gộp (bỏ sót)")
    ax.set_title(f"n = {n_label} ảnh hiệu chỉnh/loại", fontsize=9)
    fig.tight_layout()
    fig.savefig(out, dpi=200)
    plt.close(fig)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", default="mvtec_ad")
    ap.add_argument("--model", default="patchcore")
    ap.add_argument("--alpha", type=float, default=0.05)
    a = ap.parse_args()
    df = load(a.dataset, a.model)
    out = PROJECT_ROOT / "results" / "figures"
    out.mkdir(parents=True, exist_ok=True)
    stem = f"{a.dataset}_{a.model}"
    fig_fpr_vs_n(df, a.alpha, out / f"{stem}_fpr_vs_n.png")
    fig_per_category(df, a.alpha, out / f"{stem}_fpr_per_category.png")
    fig_tradeoff(df, a.alpha, "20", out / f"{stem}_tradeoff_n20.png")
    print("Đã ghi hình vào", out)


if __name__ == "__main__":
    main()
