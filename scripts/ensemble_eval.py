"""Thực nghiệm ensemble cấp điểm ảnh trên điểm thô đã lưu (không cần checkpoint).

So sánh trên mọi bộ dữ liệu có đủ 3 mô hình:
  * từng mô hình riêng (cùng quy trình chuẩn hoá + ngưỡng để so sánh công bằng),
  * ensemble có trọng số mặc định (datn.ensemble.DEFAULT_WEIGHTS),
  * ensemble có trọng số chọn leave-one-dataset-out (kiểm tra trọng số mặc định không bị dò theo test),
  * các cách gộp khác: trung bình đều, max, trung bình -log p-value (thứ hạng).
Mỗi lần lặp tách lại kho hiệu chỉnh (1/3 tham chiếu, 2/3 đặt ngưỡng conformal, alpha = 5%).
Bỏ sót "@FPR 5%" dùng ngưỡng chọn BẰNG NHÃN test (oracle_fpr_threshold) chỉ để so sánh các cách
gộp ở cùng mức báo nhầm; không phải ngưỡng triển khai.

    python scripts/ensemble_eval.py [--repeats 30]
Ghi results/ensemble/per_category.csv, results/ensemble/mvtec_ad2_conditions.csv và
results/report_numbers/ensemble.md
"""

from __future__ import annotations

import argparse
import re
from collections import Counter
from pathlib import Path

import numpy as np
import pandas as pd

from _common import resolve

from datn.ensemble import DEFAULT_WEIGHTS, MODELS, RobustScale, ScoreEnsemble, select_weights, split_calibration, weight_grid
from datn.eval.metrics import image_auroc, oracle_fpr_threshold, paired_wilcoxon
from datn.scores import ScoreFile
from datn.thresholds import compute_threshold, conformal_pvalues

ALPHA = 0.05
DATASETS = ("mvtec_ad", "visa", "mvtec_ad2", "ksdd2")
NAMES = {"patchcore": "PatchCore", "efficient_ad": "EfficientAD", "fastflow": "FastFlow"}


def load_all(root: Path):
    cats = []
    for ds in DATASETS:
        files = {m: {f.stem.rsplit("_seed", 1)[0]: f for f in (root / ds / m).glob("*_seed0.npz")} for m in MODELS}
        for c in sorted(set.intersection(*(set(v) for v in files.values()))):
            sf = {m: ScoreFile.load(files[m][c], maps=False) for m in MODELS}
            base = sf[MODELS[0]]
            for m in MODELS[1:]:  # cùng ảnh, cùng thứ tự
                assert np.array_equal(sf[m].calib_paths, base.calib_paths), (ds, c, m)
                assert np.array_equal(sf[m].test_paths, base.test_paths), (ds, c, m)
            y = base.test_labels.astype(bool)
            if y.all() or not y.any():
                continue
            cats.append(dict(dataset=ds, category=c, y=y, paths=base.test_paths,
                             cal={m: sf[m].calib_scores for m in MODELS},
                             test={m: sf[m].test_scores for m in MODELS}))
    return cats


def conformal_threshold(hold: np.ndarray) -> float:
    r = compute_threshold("conformal", hold, ALPHA)
    return (r if r.defined else compute_threshold("quantile", hold, ALPHA)).value


def other_fusions(cat, seed):
    """Cách gộp không trọng số: (điểm giữ lại, điểm test) theo tên."""
    n = cat["cal"][MODELS[0]].size
    ref, hold = split_calibration(n, seed=seed)
    sc = {m: RobustScale.fit(cat["cal"][m][ref]) for m in MODELS}
    zh = np.stack([sc[m](cat["cal"][m][hold]) for m in MODELS])
    zt = np.stack([sc[m](cat["test"][m]) for m in MODELS])
    lp = lambda x: np.stack([-np.log(conformal_pvalues(cat["cal"][m][ref], x[i])) for i, m in enumerate(MODELS)]).mean(0)
    return {"TB đều": (zh.mean(0), zt.mean(0)), "Max": (zh.max(0), zt.max(0)),
            "Thứ hạng (TB -log p)": (lp(np.stack([cat["cal"][m][hold] for m in MODELS])),
                                     lp(np.stack([cat["test"][m] for m in MODELS])))}


def row(method, cat, seed, hold, test):
    y = cat["y"]
    t = conformal_threshold(hold)
    pred = test > t
    miss5 = (test[y] <= oracle_fpr_threshold(test, y, ALPHA)).sum()
    return dict(method=method, dataset=cat["dataset"], category=cat["category"], seed=seed,
                auroc=image_auroc(test, y), fp=int((pred & ~y).sum()), fn=int((~pred & y).sum()),
                miss_at_fpr5=int(miss5), n_normal=int((~y).sum()), n_defect=int(y.sum()))


def condition(path: str) -> str:
    stem = Path(str(path)).stem
    return re.sub(r"^\d+_?", "", stem) or "regular"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repeats", type=int, default=30)
    a = ap.parse_args()
    cats = load_all(Path(resolve("scores")))
    groups = np.array([c["dataset"] for c in cats])
    grid = weight_grid()
    rows, chosen, cond_rows = [], Counter(), []
    for seed in range(a.repeats):
        fitted = {}
        auc_grid = np.empty((len(cats), len(grid)))
        for i, c in enumerate(cats):
            ens = ScoreEnsemble.fit(c["cal"], {m: 1.0 for m in MODELS}, seed=seed)  # chỉ để lấy thang đo
            z = ens.z(c["test"])
            auc_grid[i] = [image_auroc(sum(w[m] * z[m] for m in MODELS), c["y"]) for w in grid]
            fitted[i] = ens
        for i, c in enumerate(cats):
            configs = {NAMES[m]: {m: 1.0} for m in MODELS}
            configs["Ensemble có trọng số"] = DEFAULT_WEIGHTS
            w_lodo = select_weights(auc_grid, grid, groups, c["dataset"])
            chosen[(c["dataset"], tuple(w_lodo[m] for m in MODELS))] += 1
            configs["Ensemble trọng số LODO"] = w_lodo
            for name, w in configs.items():
                ens = ScoreEnsemble.fit(c["cal"], w, seed=seed)
                fused = np.asarray(ens.score(c["test"]))
                rows.append(row(name, c, seed, ens.holdout_scores, fused))
                if c["dataset"] == "mvtec_ad2" and name in ("PatchCore", "EfficientAD", "FastFlow", "Ensemble có trọng số"):
                    t = ens.threshold(ALPHA)
                    conds = np.array([condition(p) for p in c["paths"]])
                    for cd in sorted(set(conds)):
                        s = (~c["y"]) & (conds == cd)
                        if s.any():
                            cond_rows.append(dict(method=name, category=c["category"], condition=cd, seed=seed,
                                                  n=int(s.sum()), fp=int((fused[s] > t).sum()),
                                                  median_z=float(np.median(fused[s]))))
            for name, (hold, test) in other_fusions(c, seed).items():
                rows.append(row(name, c, seed, hold, test))
    df = pd.DataFrame(rows)
    out = Path(resolve("results/ensemble"))
    out.mkdir(parents=True, exist_ok=True)
    df.to_csv(out / "per_category.csv", index=False)
    cd = pd.DataFrame(cond_rows)
    cd.to_csv(out / "mvtec_ad2_conditions.csv", index=False)
    write_report(df, cd, chosen, a.repeats)


def pooled(d: pd.DataFrame) -> pd.Series:
    return pd.Series(dict(auroc=d.groupby(["category", "seed"]).auroc.first().mean(),
                          fpr=d.fp.sum() / d.n_normal.sum(), fnr=d.fn.sum() / d.n_defect.sum(),
                          miss5=d.miss_at_fpr5.sum() / d.n_defect.sum()))


def write_report(df, cd, chosen, repeats):
    order = ["PatchCore", "EfficientAD", "FastFlow", "Ensemble có trọng số", "Ensemble trọng số LODO",
             "TB đều", "Max", "Thứ hạng (TB -log p)"]
    w = DEFAULT_WEIGHTS
    L = ["# Ensemble cấp điểm ảnh", "",
         f"Trọng số mặc định: PatchCore {w['patchcore']}, EfficientAD {w['efficient_ad']}, FastFlow {w['fastflow']}. "
         f"{repeats} lần tách kho hiệu chỉnh (1/3 tham chiếu chuẩn hoá, 2/3 đặt ngưỡng conformal α = {ALPHA:.0%}).",
         "AUROC = trung bình theo loại; báo nhầm/bỏ sót gộp mọi ảnh; bỏ sót @FPR 5% dùng ngưỡng chọn bằng nhãn test, "
         "chỉ để so sánh ở cùng mức báo nhầm.", "",
         "Tái lập: `python scripts/ensemble_eval.py`", ""]
    for ds in DATASETS:
        d = df[df.dataset == ds]
        if d.empty:
            continue
        L += [f"## {ds} ({d.category.nunique()} loại)", "",
              "| Cách | AUROC ảnh | Báo nhầm | Bỏ sót | Bỏ sót @FPR 5% | Lần lặp thắng PatchCore (@FPR 5%) |",
              "|---|---:|---:|---:|---:|---:|"]
        pc = d[d.method == "PatchCore"].groupby("seed").apply(lambda g: g.miss_at_fpr5.sum() / g.n_defect.sum())
        for m in order:
            dm = d[d.method == m]
            p = pooled(dm)
            per_seed = dm.groupby("seed").apply(lambda g: g.miss_at_fpr5.sum() / g.n_defect.sum())
            wins = "" if m == "PatchCore" else f"{int((per_seed < pc).sum())}/{len(pc)}"
            L.append(f"| {m} | {p.auroc:.2%} | {p.fpr:.2%} | {p.fnr:.2%} | {p.miss5:.2%} | {wins} |")
        # Wilcoxon theo loại: bỏ sót @FPR 5% trung bình qua lần lặp
        per_cat = d.groupby(["method", "category"]).apply(lambda g: g.miss_at_fpr5.sum() / g.n_defect.sum()).unstack(0)
        if per_cat.shape[0] >= 2:
            wt = paired_wilcoxon(per_cat["Ensemble có trọng số"].values, per_cat["PatchCore"].values)
            better = (per_cat["Ensemble có trọng số"] < per_cat["PatchCore"] - 0.01)
            worse = (per_cat["Ensemble có trọng số"] > per_cat["PatchCore"] + 0.01)
            L += ["", f"Ensemble có trọng số so với PatchCore theo loại (bỏ sót @FPR 5%): tốt hơn > 1 điểm % ở "
                  f"{int(better.sum())} loại ({', '.join(per_cat.index[better])}); kém hơn ở {int(worse.sum())} loại "
                  f"({', '.join(per_cat.index[worse]) or '—'}); Wilcoxon ghép cặp: {fmt_test(wt)}."]
        picks = sorted(((v, k[1]) for k, v in chosen.items() if k[0] == ds), reverse=True)[:2]
        L += ["", "Trọng số LODO được chọn (PatchCore, EfficientAD, FastFlow): "
              + "; ".join(f"{t} × {v} lần" for v, t in picks), ""]
    if not cd.empty:
        L += ["## MVTec AD 2: báo nhầm theo điều kiện chụp (ảnh bình thường của tập test)", "",
              "Kho hiệu chỉnh chỉ có ảnh chụp điều kiện thường; trung vị điểm gộp tính theo thang z.", "",
              "| Điều kiện | n ảnh | " + " | ".join(f"Báo nhầm {m}" for m in ["PatchCore", "EfficientAD", "FastFlow", "Ensemble có trọng số"])
              + " | Trung vị z Ensemble |", "|---|---:" + "|---:" * 5 + "|"]
        for cond, g in cd.groupby("condition"):
            fpr = {m: g[g.method == m].fp.sum() / g[g.method == m].n.sum() for m in g.method.unique()}
            n = int(g[g.method == "PatchCore"].groupby("category").n.first().sum())
            L.append(f"| {cond} | {n} | " + " | ".join(f"{fpr[m]:.0%}" for m in ["PatchCore", "EfficientAD", "FastFlow", "Ensemble có trọng số"])
                     + f" | {g[g.method == 'Ensemble có trọng số'].median_z.median():.1f} |")
        L.append("")
    p = Path(resolve("results/report_numbers/ensemble.md"))
    p.write_text("\n".join(L), encoding="utf-8")
    print("\n".join(L))


def fmt_test(r: dict) -> str:
    if not r or not np.isfinite(r.get("pvalue", np.nan)):
        return "không đủ dữ liệu"
    return f"p = {r['pvalue']:.3g}, trung vị chênh lệch {r['median_diff']:+.2%} (n = {r['n']} loại)"


if __name__ == "__main__":
    main()
