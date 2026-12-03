"""So sánh giữa các mô hình trên cùng một bộ dữ liệu.

1. Lệch phân phối theo mô hình: nếu cùng các loại lệch ở mọi mô hình thì độ lệch nằm ở dữ liệu.
2. FPR/FNR gộp của các phương pháp ngưỡng, chỉ trên các loại có đủ cả các mô hình (so sánh công bằng).
3. Ngưỡng thích nghi giữ riêng từng mô hình (leave-one-model-out).

    python scripts/cross_model.py --dataset mvtec_ad
Ghi results/report_numbers/<dataset>_cross_model.md và results/adaptive/<dataset>_lomo.csv
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

from _common import resolve

from datn.experiments.adaptive import evaluate
from datn.experiments.thresholds import pooled_fpr
from datn.scores import ScoreFile

ALPHA = 0.05
METHODS = ["quantile", "mean_ksigma", "kde", "conformal", "tolerance", "normal_prediction", "normal_tolerance"]


def holm(p):
    p = np.asarray(p, float)
    order = np.argsort(p)
    adj = np.empty_like(p)
    run = 0.0
    for r, i in enumerate(order):
        run = max(run, min(1.0, (len(p) - r) * p[i]))
        adj[i] = run
    return adj


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", default="mvtec_ad")
    ap.add_argument("--lomo-repeats", type=int, default=30)
    a = ap.parse_args()
    root = Path(resolve(f"scores/{a.dataset}"))
    models = sorted(p.name for p in root.iterdir() if p.is_dir() and any(p.glob("*.npz")))
    files = {m: {f.stem.rsplit("_seed", 1)[0]: f for f in (root / m).glob("*.npz")} for m in models}
    common = sorted(set.intersection(*(set(v) for v in files.values())))
    L = [f"# So sánh giữa các mô hình: {a.dataset}", "", f"Mô hình: {', '.join(models)}; loại chung: {len(common)} ({', '.join(common)})", ""]

    # 1. lệch phân phối theo mô hình
    rows = []
    for m in models:
        for c in common:
            sf = ScoreFile.load(files[m][c], maps=False)
            cal, tn = sf.calib_scores, sf.test_scores[sf.test_labels == 0]
            mw = stats.mannwhitneyu(tn, cal, alternative="greater")
            rows.append(dict(model=m, category=c, shift_auc=mw.statistic / (len(tn) * len(cal)), p=mw.pvalue))
    sh = pd.DataFrame(rows)
    sh["p_holm"] = sh.groupby("model")["p"].transform(lambda p: holm(p.values))
    piv = sh.pivot(index="category", columns="model", values="shift_auc")
    sig = sh.pivot(index="category", columns="model", values="p_holm") < 0.05
    L += ["## Lệch phân phối: P(điểm test bình thường > điểm hiệu chỉnh), * = có ý nghĩa sau Holm", "",
          "| Loại | " + " | ".join(models) + " |", "|---" * (len(models) + 1) + "|"]
    for c in piv.sort_values(models[0], ascending=False).index:
        L.append(f"| {c} | " + " | ".join(f"{piv.loc[c, m]:.2f}{'*' if sig.loc[c, m] else ''}" for m in models) + " |")
    corr = piv.corr(method="spearman")
    L += ["", "Tương quan Spearman của mức lệch giữa các mô hình:", "", corr.round(2).to_markdown(), ""]

    # 2. FPR/FNR theo mô hình trên loại chung
    dfs = []
    for m in models:
        p = Path(resolve(f"results/thresholds/{a.dataset}_{m}/per_category.csv"))
        if p.exists():
            dfs.append(pd.read_csv(p))
    if dfs:
        d = pd.concat(dfs)
        d = d[(d.alpha == ALPHA) & d.category.isin(common) & d.method.isin(METHODS) & d.n_label.isin(["10", "20", "30", "50", "all"])]
        pf = pooled_fpr(d)
        t = pf.groupby(["method", "n_label", "model"]).agg(fpr=("pooled_fpr", "mean"), fnr=("pooled_fnr", "mean")).reset_index()
        for n in ["20", "50", "all"]:
            tt = t[t.n_label == n].pivot(index="method", columns="model", values=["fpr", "fnr"])
            L += [f"## FPR / FNR gộp (%) theo mô hình, n = {n}, {len(common)} loại chung", "",
                  "| Phương pháp | " + " | ".join(f"{m} FPR / FNR" for m in models) + " |", "|---" * (len(models) + 1) + "|"]
            for meth in [x for x in METHODS if x in tt.index]:
                cells = []
                for m in models:
                    fp, fn = tt.loc[meth].get(("fpr", m)), tt.loc[meth].get(("fnr", m))
                    cells.append("–" if fp is None or pd.isna(fp) else f"{100 * fp:.1f} / {100 * fn:.1f}")
                L.append(f"| {meth} | " + " | ".join(cells) + " |")
            L.append("")

    # 3. leave-one-model-out
    if len(models) >= 2:
        sfs = []
        for m in models:
            for c in common:
                sf = ScoreFile.load(files[m][c])
                sf.test_maps = sf.test_masks = None
                sfs.append(sf)
        lomo = evaluate(sfs, group="model", alphas=(ALPHA,), calib_sizes=(10, 20, 30, 50, "all"), repeats=a.lomo_repeats,
                        variants={"k_const": dict(model="constant"),
                                  "adaptive_ridge_clip": dict(model="ridge", clip_q=0.95),
                                  "adaptive_n_only": dict(model="ridge", feature_names=["log_n"], clip_q=0.95)})
        out = Path(resolve("results/adaptive"))
        lomo.to_csv(out / f"{a.dataset}_lomo.csv", index=False)
        p = pooled_fpr(lomo)
        t = p.groupby(["model", "method", "n_label"]).agg(fpr=("pooled_fpr", "mean"), fnr=("pooled_fnr", "mean")).reset_index()
        L += ["## Ngưỡng thích nghi giữ riêng từng mô hình (FPR / FNR gộp %, mô hình đánh giá không tham gia xây dựng)", "",
              "| Mô hình | Phương pháp | n=10 | n=20 | n=30 | n=50 |", "|---|---|---|---|---|---|"]
        for (m, meth), g in t.groupby(["model", "method"]):
            g = g.set_index("n_label")
            L.append(f"| {m} | {meth} | " + " | ".join(
                f"{100 * g.loc[n, 'fpr']:.1f} / {100 * g.loc[n, 'fnr']:.1f}" if n in g.index else "" for n in ["10", "20", "30", "50"]) + " |")
        L.append("")

    out = Path(resolve("results/report_numbers"))
    out.mkdir(parents=True, exist_ok=True)
    (out / f"{a.dataset}_cross_model.md").write_text("\n".join(L), encoding="utf-8")
    print(f"Đã ghi {out / (a.dataset + '_cross_model.md')}")


if __name__ == "__main__":
    main()
