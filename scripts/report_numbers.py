"""Sinh MỌI con số dùng trong báo cáo cho một (bộ dữ liệu, mô hình) từ các tệp kết quả, để số liệu luôn nhất quán.

    python scripts/report_numbers.py --dataset mvtec_ad --model patchcore
Đầu vào: scores/<ds>/<model>/*.npz, results/thresholds/<ds>_<model>/per_category.csv,
         results/adaptive/<ds>_<model>/category/{variants,variants_ablation}.csv
Đầu ra:  results/report_numbers/<ds>_<model>.md (+ các CSV phụ trong results/analysis/)
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

from _common import resolve

from datn.eval.metrics import paired_wilcoxon
from datn.experiments.thresholds import pooled_fpr
from datn.scores import ScoreFile

ALPHA = 0.05
NS = ["10", "20", "30", "50", "all"]


def holm(p):
    p = np.asarray(p, float)
    order = np.argsort(p)
    adj = np.empty_like(p)
    run = 0.0
    for r, i in enumerate(order):
        run = max(run, min(1.0, (len(p) - r) * p[i]))
        adj[i] = run
    return adj


def shift_tests(files) -> pd.DataFrame:
    rows = []
    for sf in files:
        c, t = sf.calib_scores, sf.test_scores[sf.test_labels == 0]
        mw = stats.mannwhitneyu(t, c, alternative="greater")
        rows.append(dict(category=sf.meta["category"], n_cal=len(c), n_tn=len(t),
                         shift_auc=mw.statistic / (len(t) * len(c)), p=mw.pvalue,
                         auroc=stats.mannwhitneyu(sf.test_scores[sf.test_labels == 1], t).statistic
                         / ((sf.test_labels == 1).sum() * len(t))))
    df = pd.DataFrame(rows)
    df["p_holm"] = holm(df.p)
    return df


def pooled_table(df, methods, groups=None):
    """FPR, FNR gộp TB qua lần lặp và phân vị 90%; mỗi (method, n) chỉ gồm các loại tham gia."""
    d = df[(df.alpha == ALPHA) & df.method.isin(methods) & df.n_label.isin(NS)]
    if groups is not None:
        d = d[d.category.isin(groups)]
    p = pooled_fpr(d)
    return p.groupby(["method", "n_label"]).agg(fpr=("pooled_fpr", "mean"), fpr_p90=("pooled_fpr", lambda x: x.quantile(0.9)),
                                                fnr=("pooled_fnr", "mean"), n_cat=("n_categories", "max"),
                                                undef=("pooled_fpr", lambda x: x.isna().mean()))


def bootstrap_ci(df, method, n, B=2000, seed=0):
    d = df[(df.alpha == ALPHA) & (df.method == method) & (df.n_label == n)]
    if d.empty or not d.defined.all():
        return None
    per = d.groupby("category")[["fp", "tn"]].sum()
    est = per.fp.sum() / (per.fp.sum() + per.tn.sum())
    rng = np.random.default_rng(seed)
    cats = per.index.to_numpy()
    boots = [(lambda s: s.fp.sum() / (s.fp.sum() + s.tn.sum()))(per.loc[rng.choice(cats, len(cats))]) for _ in range(B)]
    lo, hi = np.quantile(boots, [0.025, 0.975])
    return est, lo, hi


def wilcoxon_pair(df, a, b, n):
    d = df[(df.alpha == ALPHA) & (df.n_label == n) & df.method.isin([a, b]) & df.defined]
    gap = d.assign(g=(d.fpr - ALPHA).abs()).groupby(["category", "method"])["g"].mean().unstack()
    if a not in gap or b not in gap:
        return None
    gap = gap.dropna()
    r = paired_wilcoxon(gap[a], gap[b])
    return r["pvalue"], r.get("median_diff", np.nan), int(r["n"])


def pct(x):
    return "–" if x is None or (isinstance(x, float) and np.isnan(x)) else f"{100 * x:.1f}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", required=True)
    ap.add_argument("--model", required=True)
    a = ap.parse_args()
    stem = f"{a.dataset}_{a.model}"
    files = [ScoreFile.load(f, maps=False) for f in sorted(Path(resolve(f"scores/{a.dataset}/{a.model}")).glob("*.npz"))]
    fixed = pd.read_csv(resolve(f"results/thresholds/{stem}/per_category.csv"))
    ad = Path(resolve(f"results/adaptive/{stem}/category"))
    parts = [pd.read_csv(p) for p in (ad / "variants.csv", ad / "variants_ablation.csv") if p.exists()]
    df = pd.concat([fixed, *parts], ignore_index=True)  # bộ 1 loại (KSDD2): không có kết quả thích nghi
    out_an = resolve("results/analysis")
    out_an.mkdir(parents=True, exist_ok=True)
    L = [f"# Số liệu báo cáo: {a.dataset} × {a.model} (α = {ALPHA:.0%})", ""]

    auroc = fixed.groupby("category")["image_auroc"].first()
    L += [f"AUROC cấp ảnh TB: {100 * auroc.mean():.1f}% ({len(auroc)} loại)", ""]

    sh = shift_tests(files)
    sh.to_csv(out_an / f"{stem}_shift.csv", index=False)
    shifted = sorted(sh[sh.p_holm < 0.05].category)
    rho = stats.spearmanr(sh.shift_auc, sh.auroc)
    L += ["## Lệch phân phối (Mann–Whitney một phía, Holm)", "",
          "| Loại | P(test > calib) | p | p Holm |", "|---|---|---|---|"]
    L += [f"| {r.category} | {r.shift_auc:.2f} | {r.p:.4f} | {r.p_holm:.4f} |" for r in sh.sort_values("shift_auc", ascending=False).itertuples()]
    L += ["", f"Lệch có ý nghĩa: {', '.join(shifted) or 'không'}; Spearman(lệch, AUROC) ρ = {rho[0]:.2f}, p = {rho[1]:.2f}", ""]

    methods_fixed = [m for m in ["quantile", "mean_ksigma", "kde", "evt", "conformal", "tolerance", "normal_prediction",
                                 "normal_tolerance"] if m in set(df.method)]
    methods_ad = [m for m in ["k_const", "adaptive_n_only", "adaptive_shape_only", "adaptive_ridge", "adaptive_ridge_clip",
                              "adaptive_huber", "adaptive_gbr"] if m in set(df.method)]

    def table(title, tab):
        rows = [f"## {title}", "", "| Phương pháp | " + " | ".join(f"n={n}" for n in NS) + " |",
                "|---" * (len(NS) + 1) + "|"]
        for m in tab.index.get_level_values(0).unique():
            cells = []
            for n in NS:
                if (m, n) in tab.index:
                    r = tab.loc[(m, n)]
                    cells.append("–" if r.undef == 1 else f"{pct(r.fpr)} ({pct(r.fpr_p90)}) /{int(r.n_cat)}")
                else:
                    cells.append("")
            rows.append(f"| {m} | " + " | ".join(cells) + " |")
        return rows + ["", "Ô: FPR gộp TB (phân vị 90% qua lần lặp) /số loại tham gia.", ""]

    L += table("FPR gộp: mọi phương pháp", pooled_table(df, methods_fixed + methods_ad))
    if shifted:
        others = sorted(set(sh.category) - set(shifted))
        L += table(f"FPR gộp: nhóm KHÔNG lệch ({len(others)} loại)", pooled_table(df, methods_fixed, others))
        L += table(f"FPR gộp: nhóm LỆCH ({', '.join(shifted)})", pooled_table(df, methods_fixed, shifted))

    fn = pooled_table(df, methods_fixed + methods_ad)
    L += ["## FNR gộp", "", "| Phương pháp | " + " | ".join(f"n={n}" for n in NS) + " |", "|---" * (len(NS) + 1) + "|"]
    for m in fn.index.get_level_values(0).unique():
        L.append(f"| {m} | " + " | ".join(pct(fn.loc[(m, n)].fnr) if (m, n) in fn.index else "" for n in NS) + " |")
    L.append("")

    L += ["## Bootstrap 95% theo loại (FPR gộp)", "", "| Phương pháp | " + " | ".join(f"n={n}" for n in NS) + " |",
          "|---" * (len(NS) + 1) + "|"]
    for m in methods_fixed + methods_ad:
        cells = []
        for n in NS:
            r = bootstrap_ci(df, m, n)
            cells.append("–" if r is None else f"{pct(r[0])} [{pct(r[1])}; {pct(r[2])}]")
        L.append(f"| {m} | " + " | ".join(cells) + " |")
    L.append("")

    pairs = [("adaptive_ridge", "k_const"), ("adaptive_ridge_clip", "k_const"), ("adaptive_huber", "k_const"),
             ("adaptive_gbr", "k_const"), ("adaptive_n_only", "k_const"), ("adaptive_shape_only", "k_const"),
             ("adaptive_ridge_clip", "adaptive_n_only"), ("adaptive_n_only", "normal_prediction"),
             ("adaptive_ridge_clip", "normal_tolerance"), ("adaptive_ridge", "normal_tolerance"),
             ("adaptive_ridge", "kde"), ("adaptive_ridge", "conformal"), ("normal_prediction", "kde")]
    L += ["## Wilcoxon ghép cặp theo loại trên |FPR − α| (median_diff < 0: a gần mục tiêu hơn)", "",
          "| a | b | n | p | median_diff | số cặp |", "|---|---|---|---|---|---|"]
    for x, y in pairs:
        if x not in set(df.method) or y not in set(df.method):
            continue
        for n in ["10", "20", "30", "50"]:
            r = wilcoxon_pair(df, x, y, n)
            if r:
                L.append(f"| {x} | {y} | {n} | {r[0]:.4f} | {r[1]:+.4f} | {r[2]} |")
    L.append("")

    orc = fixed[fixed.method == "oracle_f1"].set_index("category")["f1"]
    L += [f"## F1 (ngưỡng tham chiếu dùng nhãn: F1 TB = {orc.mean():.3f})", "",
          "| α | Phương pháp | n | F1 TB | chênh F1 | tỉ lệ xác định |", "|---|---|---|---|---|---|"]
    for al in (0.05, 0.01):
        for m in methods_fixed:
            for n in ["20", "50", "all"]:
                d = fixed[(fixed.alpha == al) & (fixed.method == m) & (fixed.n_label == n)]
                if d.empty:
                    continue
                dd = d[d.defined]
                gap = (orc.reindex(dd.category).values - dd.f1).mean() if len(dd) else np.nan
                L.append(f"| {al:.0%} | {m} | {n} | {dd.f1.mean():.3f} | {gap:.3f} | {d.defined.mean():.2f} |")
    L.append("")

    out = resolve("results/report_numbers")
    out.mkdir(parents=True, exist_ok=True)
    (out / f"{stem}.md").write_text("\n".join(L), encoding="utf-8")
    print(f"Đã ghi {out / (stem + '.md')}")


if __name__ == "__main__":
    main()
