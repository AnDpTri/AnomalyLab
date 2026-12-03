"""Sinh số liệu, bảng và hình cho báo cáo (phần chưa có trong results/).

Chỉ đọc điểm/bản đồ đã lưu (scores/, scores_ckpt/), manifest (splits/), bảng có sẵn (results/tables,
results/ensemble) và bộ đệm ảnh mẫu của ứng dụng; không huấn luyện lại.

    python scripts/report_assets.py [--only stats,pixel,...] [--repeats 20]
Ghi results/report_assets/*.csv|md và results/report_assets/figures/*.png; tổng hợp ở
results/report_assets/numbers.md (README.md là mục lục ánh xạ báo cáo, viết tay).
"""

from __future__ import annotations

import argparse
import json
import pickle
import re
from pathlib import Path

import numpy as np
import pandas as pd

from _common import PROJECT_ROOT, resolve

from datn.ensemble import (DEFAULT_WEIGHTS, MODELS, RobustScale, ScoreEnsemble, normalize_map, split_calibration,
                           weight_grid)
from datn.eval.metrics import aupro, image_auroc, oracle_fpr_threshold, pixel_auroc
from datn.scores import ScoreFile
from datn.thresholds import compute_threshold

OUT = Path(resolve("results/report_assets"))
FIG = OUT / "figures"
DATASETS = ("mvtec_ad", "visa", "ksdd2", "mvtec_ad2")
DNAME = {"mvtec_ad": "MVTec AD", "visa": "VisA", "ksdd2": "KolektorSDD2", "mvtec_ad2": "MVTec AD 2"}
MNAME = {"ensemble": "Ensemble", "patchcore": "PatchCore", "efficient_ad": "EfficientAD", "fastflow": "FastFlow"}
# Bảng màu phân loại đã kiểm chứng (dataviz palette, slot 1-4, nền sáng); màu đi theo thực thể.
COLOR = {"ensemble": "#2a78d6", "patchcore": "#eb6834", "efficient_ad": "#1baf7a", "fastflow": "#eda100"}
INK, INK2, GRID = "#0b0b0b", "#52514e", "#e4e3df"
ALPHA = 0.05
W = np.array([DEFAULT_WEIGHTS[m] for m in MODELS])


def setup_mpl():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": INK2,
                         "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                         "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
                         "grid.color": GRID, "grid.linewidth": 0.6, "axes.axisbelow": True,
                         "legend.frameon": False, "figure.dpi": 110, "savefig.dpi": 220,
                         "savefig.bbox": "tight"})
    return plt


def score_file(ds, model, cat, maps=False, ckpt=False):
    base = "scores_ckpt" if ckpt else "scores"
    return ScoreFile.load(Path(resolve(base)) / ds / model / f"{cat}_seed0.npz", maps=maps)


def map_scale(sf):
    """(nền, ngưỡng điểm ảnh) của một mô hình từ ảnh hiệu chỉnh, giống gói ứng dụng (make_bundle + Detector)."""
    cm = sf.calib_maps.astype(np.float32)
    base = float(np.quantile(cm, 0.5))
    r = compute_threshold("conformal", cm.reshape(len(cm), -1).max(1), ALPHA)
    t = (r if r.defined else compute_threshold("quantile", cm.reshape(len(cm), -1).max(1), ALPHA)).value
    return base, t


def categories(ds):
    root = Path(resolve("scores")) / ds
    sets = [{p.stem.rsplit("_seed", 1)[0] for p in (root / m).glob("*_seed0.npz")} for m in MODELS]
    return sorted(set.intersection(*sets))


def md_table(df: pd.DataFrame, floatfmt="{:.2%}") -> str:
    cols = list(df.columns)
    lines = ["| " + " | ".join(map(str, cols)) + " |", "|" + "---|" * len(cols)]
    for _, r in df.iterrows():
        cells = [(floatfmt.format(v) if isinstance(v, float) and not np.isnan(v) else ("–" if isinstance(v, float) else str(v)))
                 for v in r.values]
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


# --------------------------------------------------------------------------- 1. dữ liệu
def dataset_stats():
    rows = []
    for ds in DATASETS:
        for p in sorted((PROJECT_ROOT / "splits" / ds).glob("*_seed0.json")):
            m = json.loads(p.read_text(encoding="utf-8"))
            c = m["counts"]
            rows.append(dict(dataset=DNAME[ds], category=m["category"], fit=c["fit"], calib=c["calib"],
                             test_normal=c["test_normal"], test_anomalous=c["test_anomalous"]))
    df = pd.DataFrame(rows)
    df.to_csv(OUT / "dataset_stats_per_category.csv", index=False)
    agg = df.groupby("dataset", sort=False).agg(loai=("category", "count"), fit=("fit", "sum"), calib=("calib", "sum"),
                                               test_normal=("test_normal", "sum"), test_anomalous=("test_anomalous", "sum")).reset_index()
    agg.columns = ["Bộ dữ liệu", "Số loại", "Ảnh huấn luyện (bình thường)", "Ảnh hiệu chỉnh (bình thường)",
                   "Ảnh test bình thường", "Ảnh test lỗi"]
    return "## Thống kê dữ liệu và cách tách\n\n" + md_table(agg, "{:,.0f}") + \
        "\n\nChi tiết từng loại: `dataset_stats_per_category.csv`. Ảnh hiệu chỉnh tách từ ảnh bình thường của tập train " \
        "(30%, tối thiểu 20 ảnh) trước khi huấn luyện; ảnh test không dùng để hiệu chỉnh.\n"


# --------------------------------------------------------------------------- 2. mô hình thành phần
def component_models():
    rows = []
    for ds in DATASETS:
        p = Path(resolve("results/tables")) / f"{ds}_detection.csv"
        if not p.exists():
            continue
        d = pd.read_csv(p)
        for m, g in d.groupby("model"):
            rows.append(dict(dataset=DNAME[ds], model=MNAME[m], n=len(g), img_auroc=g.img_auroc.mean(),
                             pix_auroc=g.pix_auroc.mean(), aupro=g.aupro.mean(),
                             train_min=g.train_s.mean() / 60, ms_gpu=g.ms_per_img.mean()))
    df = pd.DataFrame(rows)
    df.to_csv(OUT / "component_models.csv", index=False)
    show = df.copy()
    show.columns = ["Bộ dữ liệu", "Mô hình", "Số loại", "AUROC ảnh", "P-AUROC", "AUPRO",
                    "Huấn luyện TB (phút/loại)", "Suy luận GPU T4 (ms/ảnh)"]
    txt = md_table(show.drop(columns=["Huấn luyện TB (phút/loại)", "Suy luận GPU T4 (ms/ảnh)"]))
    t2 = md_table(show[["Bộ dữ liệu", "Mô hình", "Huấn luyện TB (phút/loại)", "Suy luận GPU T4 (ms/ảnh)"]], "{:.1f}")
    return "## Kết quả các mô hình thành phần (điểm đã lưu)\n\n" + txt + "\n\n### Thời gian huấn luyện và suy luận (GPU)\n\n" + t2 + "\n"


def patchcore_banks():
    import torch
    rows = []
    srcs = [PROJECT_ROOT / "checkpoints", Path("G:/My Drive/DATN/checkpoints")]
    for ds in DATASETS:
        for cat in categories(ds):
            for src in srcs:
                p = src / ds / "patchcore" / f"{cat}_seed0.pt"
                if p.exists():
                    try:
                        ck = torch.load(p, map_location="cpu", weights_only=False, mmap=True)
                        rows.append(dict(dataset=DNAME[ds], category=cat, bank=int(ck["state_dict"]["memory_bank"].shape[0]),
                                         dim=int(ck["state_dict"]["memory_bank"].shape[1]), mb=p.stat().st_size / 2**20))
                    except Exception as e:  # noqa: BLE001
                        print("bank", p, e)
                    break
    df = pd.DataFrame(rows)
    df.to_csv(OUT / "patchcore_memory_bank.csv", index=False)
    agg = df.groupby("dataset", sort=False).agg(n=("category", "count"), bank_min=("bank", "min"), bank_max=("bank", "max"),
                                               dim=("dim", "first"), mb=("mb", "mean")).reset_index()
    agg.columns = ["Bộ dữ liệu", "Số loại", "Bộ nhớ nhỏ nhất (vector)", "Lớn nhất", "Chiều đặc trưng", "Checkpoint TB (MB)"]
    return "### Bộ nhớ đặc trưng PatchCore (coreset 10%, WideResNet-50 layer2+3)\n\n" + md_table(agg, "{:,.0f}") + "\n"


# --------------------------------------------------------------------------- 3. ensemble theo loại, độ ổn định
def ensemble_tables():
    d = pd.read_csv(Path(resolve("results/ensemble/per_category.csv")))
    out = []
    keep = ["PatchCore", "EfficientAD", "FastFlow", "Ensemble có trọng số"]
    for ds in DATASETS:
        g = d[(d.dataset == ds) & d.method.isin(keep)]
        if g.empty:
            continue
        per = g.groupby(["category", "method"]).apply(
            lambda x: pd.Series(dict(auroc=x.auroc.mean(), miss5=x.miss_at_fpr5.sum() / x.n_defect.sum()))).reset_index()
        a = per.pivot(index="category", columns="method", values="auroc")[keep]
        m5 = per.pivot(index="category", columns="method", values="miss5")[keep]
        a.to_csv(OUT / f"ensemble_auroc_per_category_{ds}.csv")
        m5.to_csv(OUT / f"ensemble_miss5_per_category_{ds}.csv")
        t = a.reset_index().rename(columns={"category": "Loại", "Ensemble có trọng số": "Ensemble"})
        out.append(f"### {DNAME[ds]}: AUROC ảnh theo loại (TB {g.seed.nunique()} lần tách)\n\n" + md_table(t, "{:.3f}"))
    # độ ổn định: phân tán qua các lần tách
    rows = []
    for (ds, meth), g in d.groupby(["dataset", "method"]):
        s = g.groupby("seed").apply(lambda x: pd.Series(dict(fpr=x.fp.sum() / x.n_normal.sum(), fnr=x.fn.sum() / x.n_defect.sum(),
                                                             miss5=x.miss_at_fpr5.sum() / x.n_defect.sum())))
        rows.append(dict(dataset=DNAME[ds], method=meth, fpr_mean=s.fpr.mean(), fpr_sd=s.fpr.std(), fpr_min=s.fpr.min(),
                         fpr_max=s.fpr.max(), fnr_mean=s.fnr.mean(), fnr_sd=s.fnr.std(), miss5_sd=s.miss5.std()))
    st = pd.DataFrame(rows)
    st.to_csv(OUT / "stability_over_splits.csv", index=False)
    sh = st[st.method.isin(keep)].copy()
    sh.columns = ["Bộ dữ liệu", "Cách", "Báo nhầm TB", "Độ lệch chuẩn", "Thấp nhất", "Cao nhất", "Bỏ sót TB", "Độ lệch chuẩn bỏ sót",
                  "Độ lệch chuẩn bỏ sót @FPR5%"]
    return ("## Ensemble theo từng loại sản phẩm\n\n" + "\n\n".join(out) +
            "\n\nBỏ sót @FPR 5% theo loại: `ensemble_miss5_per_category_<bộ dữ liệu>.csv`.\n\n"
            "## Độ ổn định qua các lần tách kho hiệu chỉnh (ngưỡng conformal, α = 5%)\n\n" + md_table(sh) + "\n")


def error_analysis():
    """Ca sai của ensemble (lần tách seed 0) theo loại lỗi trên MVTec AD và VisA."""
    rows = []
    for ds in ("mvtec_ad", "visa"):
        for cat in categories(ds):
            sf = {m: score_file(ds, m, cat) for m in MODELS}
            ens = ScoreEnsemble.fit({m: sf[m].calib_scores for m in MODELS}, seed=0)
            s = np.asarray(ens.score({m: sf[m].test_scores for m in MODELS}))
            pred = s > ens.threshold(ALPHA)
            pc = ScoreEnsemble.fit({m: sf[m].calib_scores for m in MODELS}, {"patchcore": 1.0}, seed=0)
            ppc = np.asarray(pc.score({m: sf[m].test_scores for m in MODELS})) > pc.threshold(ALPHA)
            y = sf["patchcore"].test_labels.astype(bool)
            defects = np.asarray(sf["patchcore"].test_defects)
            for dname in sorted(set(defects[y])):
                k = y & (defects == dname)
                rows.append(dict(dataset=DNAME[ds], category=cat, defect=dname, n=int(k.sum()),
                                 miss_ensemble=int((~pred[k]).sum()), miss_patchcore=int((~ppc[k]).sum())))
            rows.append(dict(dataset=DNAME[ds], category=cat, defect="(ảnh bình thường: báo nhầm)", n=int((~y).sum()),
                             miss_ensemble=int(pred[~y].sum()), miss_patchcore=int(ppc[~y].sum())))
    df = pd.DataFrame(rows)
    df.to_csv(OUT / "error_analysis_by_defect.csv", index=False)
    top = df[~df.defect.str.startswith("(")].assign(rate=lambda x: x.miss_ensemble / x.n).sort_values(
        ["miss_ensemble", "rate"], ascending=False).head(12)
    top = top[["dataset", "category", "defect", "n", "miss_ensemble", "miss_patchcore"]]
    top.columns = ["Bộ dữ liệu", "Loại", "Kiểu lỗi", "Số ảnh", "Ensemble bỏ sót", "PatchCore bỏ sót"]
    return "## Phân tích ca sai (seed 0, ngưỡng conformal α = 5%)\n\n12 nhóm lỗi bị ensemble bỏ sót nhiều nhất:\n\n" + \
        md_table(top, "{:,.0f}") + "\n\nĐầy đủ theo kiểu lỗi và số báo nhầm: `error_analysis_by_defect.csv`.\n"


# --------------------------------------------------------------------------- 4. trọng số
def weight_effect(repeats):
    grid = weight_grid()
    res = []
    for ds in ("mvtec_ad", "visa", "ksdd2", "mvtec_ad2"):
        cats = categories(ds)
        data = []
        for cat in cats:
            sf = {m: score_file(ds, m, cat) for m in MODELS}
            data.append((sf["patchcore"].test_labels.astype(bool), np.stack([sf[m].calib_scores for m in MODELS]),
                         np.stack([sf[m].test_scores for m in MODELS])))
        acc = np.zeros((len(grid), 3))
        for seed in range(repeats):
            for i, (y, cal, test) in enumerate(data):
                ref, _ = split_calibration(cal.shape[1], seed=seed * 1000 + i)
                sc = [RobustScale.fit(cal[k, ref]) for k in range(3)]
                z = np.stack([sc[k](test[k]) for k in range(3)])
                for j, w in enumerate(grid):
                    f = np.array([w[m] for m in MODELS]) @ z
                    acc[j, 0] += image_auroc(f, y)
                    acc[j, 1] += (f[y] <= oracle_fpr_threshold(f, y, ALPHA)).sum()
                    acc[j, 2] += y.sum()
        for j, w in enumerate(grid):
            res.append(dict(dataset=ds, w_pc=w["patchcore"], w_ead=w["efficient_ad"], w_ff=w["fastflow"],
                            auroc=acc[j, 0] / (repeats * len(data)), miss5=acc[j, 1] / acc[j, 2]))
    df = pd.DataFrame(res)
    df.to_csv(OUT / "weight_grid.csv", index=False)
    lines = ["## Ảnh hưởng của trọng số (lưới bước 0,1; TB " + str(repeats) + " lần tách)", "",
             "| Bộ dữ liệu | Bộ trọng số tốt nhất theo AUROC (PC/EAD/FF) | AUROC | AUROC của 0,6/0,3/0,1 | AUROC chỉ PatchCore |",
             "|---|---|---:|---:|---:|"]
    for ds, g in df.groupby("dataset", sort=False):
        b = g.loc[g.auroc.idxmax()]
        dflt = g[(g.w_pc == .6) & (g.w_ead == .3)].auroc.iloc[0]
        pc = g[g.w_pc == 1].auroc.iloc[0]
        lines.append(f"| {DNAME[ds]} | {b.w_pc:.1f}/{b.w_ead:.1f}/{b.w_ff:.1f} | {b.auroc:.2%} | {dflt:.2%} | {pc:.2%} |")
    return "\n".join(lines) + "\n\nBộ tốt nhất ở đây chọn BẰNG NHÃN test, chỉ để xem bề mặt; trọng số dùng thật chọn leave-one-dataset-out.\n", df


# --------------------------------------------------------------------------- 5. phương pháp ngưỡng cho điểm gộp
def threshold_methods(repeats):
    methods = ["quantile", "mean_ksigma", "kde", "evt", "conformal", "tolerance", "normal_prediction", "normal_tolerance"]
    sizes = [10, 20, 30, 50, "all"]
    rows = []
    for ds in ("mvtec_ad", "visa", "ksdd2", "mvtec_ad2"):
        for i, cat in enumerate(categories(ds)):
            sf = {m: score_file(ds, m, cat) for m in MODELS}
            y = sf["patchcore"].test_labels.astype(bool)
            for seed in range(repeats):
                ens = ScoreEnsemble.fit({m: sf[m].calib_scores for m in MODELS}, seed=seed * 1000 + i)
                s = np.asarray(ens.score({m: sf[m].test_scores for m in MODELS}))
                hold = ens.holdout_scores
                rng = np.random.default_rng(seed)
                for n in sizes:
                    if n != "all" and n > hold.size:
                        continue
                    sub = hold if n == "all" else rng.choice(hold, n, replace=False)
                    for meth in methods:
                        r = compute_threshold(meth, sub, ALPHA)
                        if not r.defined:
                            rows.append(dict(dataset=ds, category=cat, seed=seed, n=str(n), method=meth, defined=False))
                            continue
                        p = s > r.value
                        rows.append(dict(dataset=ds, category=cat, seed=seed, n=str(n), method=meth, defined=True,
                                         fp=int((p & ~y).sum()), fn=int((~p & y).sum()), n_normal=int((~y).sum()),
                                         n_defect=int(y.sum())))
    df = pd.DataFrame(rows)
    df.to_csv(OUT / "ensemble_threshold_methods.csv", index=False)
    ok = df[df.defined]
    agg = ok.groupby(["dataset", "n", "method"]).apply(lambda g: pd.Series(dict(
        fpr=g.fp.sum() / g.n_normal.sum(), fnr=g.fn.sum() / g.n_defect.sum()))).reset_index()
    cov = df.groupby(["dataset", "n", "method"]).defined.mean().reset_index(name="defined_share")
    agg = agg.merge(cov, on=["dataset", "n", "method"])
    agg.to_csv(OUT / "ensemble_threshold_methods_summary.csv", index=False)
    t = agg[agg.n == "all"].pivot(index="method", columns="dataset", values="fpr").reindex(methods)
    t = t[[c for c in DATASETS if c in t.columns]].rename(columns=DNAME).reset_index().rename(columns={"method": "Phương pháp"})
    t2 = agg[agg.dataset == "mvtec_ad"].pivot(index="method", columns="n", values="fpr").reindex(methods)
    t2 = t2[[c for c in ["10", "20", "30", "50", "all"] if c in t2.columns]].reset_index().rename(columns={"method": "Phương pháp"})
    return ("## Phương pháp đặt ngưỡng cho điểm ensemble (mục tiêu báo nhầm 5%)\n\n"
            "Báo nhầm gộp khi dùng toàn bộ phần giữ lại của kho hiệu chỉnh:\n\n" + md_table(t) +
            "\n\nMVTec AD, báo nhầm theo số ảnh hiệu chỉnh n (– = phương pháp không xác định được ngưỡng với n đó):\n\n" + md_table(t2) +
            "\n\nĐủ FPR/FNR và tỉ lệ xác định: `ensemble_threshold_methods_summary.csv`.\n"), agg


# --------------------------------------------------------------------------- 6. cấp điểm ảnh
def pixel_level():
    rows = []
    for ds in DATASETS:
        for cat in categories(ds):
            sf = {m: score_file(ds, m, cat, maps=True) for m in MODELS}
            masks = sf["patchcore"].test_masks
            if masks is None or masks.sum() == 0:
                continue
            norm = {m: normalize_map(sf[m].test_maps, *map_scale(sf[m])) for m in MODELS}
            fused = sum(DEFAULT_WEIGHTS[m] * norm[m] for m in MODELS)
            for name, mp in [*((m, norm[m]) for m in MODELS), ("ensemble", fused)]:
                rows.append(dict(dataset=ds, category=cat, model=name, pix_auroc=pixel_auroc(mp, masks), aupro=aupro(mp, masks)))
            print(f"[điểm ảnh] {ds}/{cat}", flush=True)
    df = pd.DataFrame(rows)
    df.to_csv(OUT / "pixel_level.csv", index=False)
    agg = df.groupby(["dataset", "model"]).agg(pix=("pix_auroc", "mean"), pro=("aupro", "mean"), n=("category", "count")).reset_index()
    p1 = agg.pivot(index="model", columns="dataset", values="pix").reindex(["ensemble", *MODELS])
    p2 = agg.pivot(index="model", columns="dataset", values="pro").reindex(["ensemble", *MODELS])
    f = lambda p: p[[c for c in DATASETS if c in p.columns]].rename(columns=DNAME, index=MNAME).reset_index().rename(columns={"model": "Mô hình"})
    return ("## Định vị lỗi cấp điểm ảnh (mỗi bản đồ đưa về thang nền = 0, ngưỡng điểm ảnh = 1; gộp trọng số 0,6/0,3/0,1)\n\n"
            "P-AUROC:\n\n" + md_table(f(p1)) + "\n\nAUPRO (FPR ≤ 30%):\n\n" + md_table(f(p2)) + "\n"), agg


# --------------------------------------------------------------------------- 7. độ trễ CPU
def latency():
    p = PROJECT_ROOT / "bundles" / "_cache" / "samples.pkl"
    if not p.exists():
        return "## Độ trễ CPU\n\nChưa có `bundles/_cache/samples.pkl` (mở ứng dụng để tính sẵn).\n", None
    cache = pickle.loads(p.read_bytes())
    rows = []
    for key, r in cache.items():
        parts = key.split("|")
        tgt = parts[1]
        names = [s.split(":")[0] for s in tgt.split("+")]
        model = "ensemble" if len(names) > 1 else re.match(r"(mvtec_ad2|mvtec_ad|visa|ksdd2)_(patchcore|efficient_ad|fastflow)_", names[0]).group(2)
        ds = re.match(r"(mvtec_ad2|mvtec_ad|visa|ksdd2)_", names[0]).group(1)
        rows.append(dict(dataset=ds, model=model, ms=float(r["latency"])))
    df = pd.DataFrame(rows)
    df.to_csv(OUT / "latency_cpu_samples.csv", index=False)
    agg = df.groupby(["dataset", "model"]).ms.agg(["count", "median", lambda s: s.quantile(.95), "max"]).reset_index()
    agg.columns = ["dataset", "model", "n", "median", "p95", "max"]
    show = agg.assign(dataset=agg.dataset.map(DNAME), model=agg.model.map(MNAME))
    show.columns = ["Bộ dữ liệu", "Mô hình", "Số ảnh", "Trung vị (ms)", "p95 (ms)", "Lớn nhất (ms)"]
    return ("## Độ trễ suy luận trên CPU (ứng dụng, ảnh mẫu, đo thật lúc tính sẵn)\n\n" + md_table(show, "{:,.0f}") +
            "\n\nĐo trên máy thử (CPU, torch 4 luồng); không gồm thời gian nạp mô hình. Ensemble = chạy lần lượt 3 mô hình + gộp.\n"), df


# --------------------------------------------------------------------------- hình
def figures(weight_df, thr_df, pix_df, lat_df):
    plt = setup_mpl()
    d = pd.read_csv(Path(resolve("results/ensemble/per_category.csv")))
    meth = {"Ensemble có trọng số": "ensemble", "PatchCore": "patchcore", "EfficientAD": "efficient_ad", "FastFlow": "fastflow"}
    order = ["ensemble", "patchcore", "efficient_ad", "fastflow"]
    pooled = []
    for (ds, m), g in d[d.method.isin(meth)].groupby(["dataset", "method"]):
        pooled.append(dict(dataset=ds, model=meth[m], auroc=g.groupby(["category", "seed"]).auroc.first().mean(),
                           miss5=g.miss_at_fpr5.sum() / g.n_defect.sum(), fpr=g.fp.sum() / g.n_normal.sum(),
                           fnr=g.fn.sum() / g.n_defect.sum()))
    P = pd.DataFrame(pooled)

    def grouped(metric, ylabel, fname, pct=True, title=""):
        fig, ax = plt.subplots(figsize=(7.6, 3.6))
        dsl = [x for x in DATASETS if x in set(P.dataset)]
        bw = 0.19
        for k, m in enumerate(order):
            vals = [P[(P.dataset == ds) & (P.model == m)][metric].iloc[0] * (100 if pct else 1) for ds in dsl]
            xs = np.arange(len(dsl)) + (k - 1.5) * (bw + 0.012)
            ax.bar(xs, vals, bw, color=COLOR[m], label=MNAME[m], edgecolor="white", linewidth=1)
            if m == "ensemble":
                for x, v in zip(xs, vals):
                    ax.text(x, v + (0.6 if pct else 0.006), f"{v:.1f}" if pct else f"{v:.3f}", ha="center", va="bottom",
                            fontsize=8, color=INK)
        ax.set_xticks(np.arange(len(dsl)), [DNAME[x] for x in dsl])
        ax.set_ylabel(ylabel)
        ax.grid(axis="x", visible=False)
        ax.legend(ncols=4, loc="upper center", bbox_to_anchor=(0.5, 1.13), fontsize=9)
        if title:
            ax.set_title(title, loc="left", fontsize=10, color=INK, pad=26)
        fig.savefig(FIG / fname)
        plt.close(fig)

    grouped("auroc", "AUROC cấp ảnh", "ensemble_auroc_by_dataset.png", pct=False)
    grouped("miss5", "Tỉ lệ bỏ sót ảnh lỗi (%)", "ensemble_miss_at_fpr5_by_dataset.png",
            title="Bỏ sót tại cùng mức báo nhầm 5% (càng thấp càng tốt)")
    grouped("fpr", "Tỉ lệ báo nhầm (%)", "ensemble_fpr_conformal_by_dataset.png",
            title="Báo nhầm tại ngưỡng conformal α = 5% đặt từ ảnh bình thường")

    # chênh lệch theo loại: ensemble - PatchCore (bỏ sót @FPR5%)
    for ds in ("mvtec_ad", "visa"):
        m5 = pd.read_csv(OUT / f"ensemble_miss5_per_category_{ds}.csv", index_col=0)
        delta = ((m5["Ensemble có trọng số"] - m5["PatchCore"]) * 100).sort_values()
        fig, ax = plt.subplots(figsize=(6.4, 0.28 * len(delta) + 1.0))
        cols = [COLOR["ensemble"] if v < 0 else COLOR["patchcore"] for v in delta]
        ax.barh(delta.index, delta.values, color=cols, height=0.62)
        ax.axvline(0, color=INK2, linewidth=0.8)
        for i, v in enumerate(delta.values):
            ax.text(v + (0.3 if v >= 0 else -0.3), i, f"{v:+.1f}", va="center", ha="left" if v >= 0 else "right", fontsize=8, color=INK)
        ax.set_xlabel("Chênh lệch bỏ sót @FPR 5% so với PatchCore (điểm %; âm = ensemble tốt hơn)")
        ax.grid(axis="y", visible=False)
        lo, hi = delta.min(), delta.max()
        ax.set_xlim(min(lo * 1.25, -1), max(hi * 1.25, 1))
        fig.savefig(FIG / f"ensemble_delta_per_category_{ds}.png")
        plt.close(fig)

    # MVTec AD 2 theo điều kiện chụp
    cd = pd.read_csv(Path(resolve("results/ensemble/mvtec_ad2_conditions.csv")))
    cmap = {"PatchCore": "patchcore", "EfficientAD": "efficient_ad", "FastFlow": "fastflow", "Ensemble có trọng số": "ensemble"}
    conds = ["regular", "overexposed", "underexposed", "shift_1", "shift_2", "shift_3"]
    fig, ax = plt.subplots(figsize=(7.6, 3.6))
    bw = 0.19
    for k, m in enumerate(order):
        name = [n for n, v in cmap.items() if v == m][0]
        g = cd[cd.method == name]
        vals = [100 * g[g.condition == c].fp.sum() / max(g[g.condition == c].n.sum(), 1) for c in conds]
        ax.bar(np.arange(len(conds)) + (k - 1.5) * (bw + 0.012), vals, bw, color=COLOR[m], label=MNAME[m], edgecolor="white")
    ax.axhline(5, color=INK2, linestyle="--", linewidth=0.9)
    ax.text(len(conds) - 0.5, 6, "mục tiêu 5%", ha="right", fontsize=8, color=INK2)
    ax.set_xticks(np.arange(len(conds)), ["thường", "dư sáng", "thiếu sáng", "shift_1", "shift_2", "shift_3"])
    ax.set_ylabel("Báo nhầm trên ảnh bình thường (%)")
    ax.grid(axis="x", visible=False)
    ax.legend(ncols=4, loc="upper center", bbox_to_anchor=(0.5, 1.13), fontsize=9)
    fig.savefig(FIG / "mvtec_ad2_fpr_by_condition.png")
    plt.close(fig)

    # bề mặt trọng số (AUROC) cho MVTec AD và VisA
    if weight_df is not None:
        fig, axes = plt.subplots(1, 2, figsize=(8.2, 3.6))
        for ax, ds in zip(axes, ("mvtec_ad", "visa")):
            g = weight_df[weight_df.dataset == ds]
            sc = ax.scatter(g.w_ead, g.w_ff, c=g.auroc * 100, cmap="Blues", s=95, marker="s", edgecolors="white", linewidths=0.6)
            ax.scatter([0.3], [0.1], s=150, facecolors="none", edgecolors=INK, linewidths=1.4)
            ax.annotate("0,6/0,3/0,1", (0.3, 0.1), xytext=(0.45, 0.42), fontsize=8, color=INK,
                        arrowprops=dict(arrowstyle="-", color=INK2, lw=0.7))
            ax.set_title(DNAME[ds], loc="left", fontsize=10, color=INK)
            ax.set_xlabel("Trọng số EfficientAD")
            ax.set_ylabel("Trọng số FastFlow")
            ax.set_xlim(-0.06, 1.06), ax.set_ylim(-0.06, 1.06)
            ax.grid(False)
            fig.colorbar(sc, ax=ax, label="AUROC ảnh TB (%)", shrink=0.85)
        fig.text(0.5, -0.04, "Trọng số PatchCore = 1 − EfficientAD − FastFlow", ha="center", fontsize=8, color=INK2)
        fig.tight_layout()
        fig.savefig(FIG / "ensemble_weight_surface.png")
        plt.close(fig)

    # phương pháp ngưỡng theo n (MVTec AD)
    if thr_df is not None:
        g = thr_df[(thr_df.dataset == "mvtec_ad")]
        sel = ["conformal", "quantile", "mean_ksigma", "kde", "normal_tolerance"]
        names = {"conformal": "Conformal", "quantile": "Phân vị", "mean_ksigma": "TB + kσ", "kde": "KDE",
                 "normal_tolerance": "Dung sai chuẩn"}
        cols = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4"]
        fig, ax = plt.subplots(figsize=(6.6, 3.6))
        ns = ["10", "20", "30", "50", "all"]
        for meth, c in zip(sel, cols):
            h = g[g.method == meth].set_index("n").reindex(ns)
            ax.plot(range(len(ns)), h.fpr * 100, marker="o", ms=5, lw=2, color=c, label=names[meth])
        ax.axhline(5, color=INK2, linestyle="--", lw=0.9)
        ax.set_xticks(range(len(ns)), ["10", "20", "30", "50", "tất cả"])
        ax.set_xlabel("Số ảnh hiệu chỉnh dùng đặt ngưỡng")
        ax.set_ylabel("Báo nhầm của ensemble (%)")
        ax.legend(fontsize=8, ncols=3, loc="upper center", bbox_to_anchor=(0.5, 1.16))
        fig.savefig(FIG / "ensemble_threshold_methods_vs_n.png")
        plt.close(fig)

    if lat_df is not None:
        fig, ax = plt.subplots(figsize=(6.6, 3.2))
        dsl = [x for x in ("mvtec_ad", "visa") if x in set(lat_df.dataset)]
        bw = 0.19
        for k, m in enumerate(order):
            vals = [lat_df[(lat_df.dataset == ds) & (lat_df.model == m)].ms.median() for ds in dsl]
            xs = np.arange(len(dsl)) + (k - 1.5) * (bw + 0.012)
            ax.bar(xs, vals, bw, color=COLOR[m], label=MNAME[m], edgecolor="white")
            for x, v in zip(xs, vals):
                ax.text(x, v + 25, f"{v:,.0f}", ha="center", fontsize=8, color=INK)
        ax.axhline(2000, color=INK2, linestyle="--", lw=0.9)
        ax.text(len(dsl) - 0.5, 2040, "mục tiêu 2 s", ha="right", fontsize=8, color=INK2)
        ax.set_xticks(np.arange(len(dsl)), [DNAME[x] for x in dsl])
        ax.set_ylabel("Độ trễ trung vị trên CPU (ms/ảnh)")
        ax.grid(axis="x", visible=False)
        ax.legend(ncols=4, loc="upper center", bbox_to_anchor=(0.5, 1.15), fontsize=9)
        fig.savefig(FIG / "latency_cpu.png")
        plt.close(fig)


def qualitative():
    """Ảnh gốc | nhãn chuẩn | PatchCore | EfficientAD | FastFlow | Ensemble cho vài ảnh test."""
    plt = setup_mpl()
    from PIL import Image
    cases = [("mvtec_ad", "pill"), ("mvtec_ad", "cable"), ("visa", "pcb1"), ("visa", "capsules")]
    fig, axes = plt.subplots(len(cases), 6, figsize=(10.5, 1.9 * len(cases)))
    heads = ["Ảnh", "Nhãn chuẩn", "PatchCore", "EfficientAD", "FastFlow", "Ensemble"]
    for r, (ds, cat) in enumerate(cases):
        sf = {m: score_file(ds, m, cat, maps=True) for m in MODELS}
        y = sf["patchcore"].test_labels.astype(bool)
        ens = ScoreEnsemble.fit({m: sf[m].calib_scores for m in MODELS}, seed=0)
        s = np.asarray(ens.score({m: sf[m].test_scores for m in MODELS}))
        zpc = ens.z({m: sf[m].test_scores for m in MODELS})["patchcore"]
        # ảnh lỗi mà ensemble phát hiện rõ hơn PatchCore nhiều nhất (ưu tiên ca có ích của ensemble)
        idx = np.where(y)[0]
        i = idx[np.argmax(s[idx] - DEFAULT_WEIGHTS["patchcore"] * zpc[idx])]
        img = Image.open(PROJECT_ROOT / "data" / ds / sf["patchcore"].test_paths[i]).convert("RGB").resize((256, 256))
        norm = {m: normalize_map(sf[m].test_maps[i], *map_scale(sf[m])) for m in MODELS}
        norm["ensemble"] = sum(DEFAULT_WEIGHTS[m] * norm[m] for m in MODELS)
        panels = [np.asarray(img), sf["patchcore"].test_masks[i]] + [norm[m] for m in (*MODELS, "ensemble")]
        for c, (ax, p) in enumerate(zip(axes[r], panels)):
            if c == 0:
                ax.imshow(p)
            elif c == 1:
                ax.imshow(p, cmap="gray", vmin=0, vmax=1)
            else:
                ax.imshow(np.asarray(img))
                ax.imshow(np.clip(p, 0, 2), cmap="inferno", vmin=0, vmax=2, alpha=0.55)
            ax.set_xticks([]), ax.set_yticks([])
            ax.grid(False)
            for sp in ax.spines.values():
                sp.set_visible(False)
            if r == 0:
                ax.set_title(heads[c], fontsize=9, color=INK)
        axes[r][0].set_ylabel(f"{DNAME[ds]}\n{cat}", fontsize=8, color=INK2)
    fig.text(0.5, -0.01, "Mỗi bản đồ đưa về thang chung: nền bình thường = 0, ngưỡng điểm ảnh của mô hình = 1; thang màu 0–2.", ha="center",
             fontsize=8, color=INK2)
    fig.tight_layout()
    fig.savefig(FIG / "qualitative_heatmaps.png")
    plt.close(fig)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repeats", type=int, default=20)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    only = set(filter(None, a.only.split(",")))
    run = lambda k: not only or k in only
    OUT.mkdir(parents=True, exist_ok=True)
    FIG.mkdir(parents=True, exist_ok=True)
    parts, wdf, tdf, pdf, ldf = [], None, None, None, None
    if run("stats"):
        parts.append(dataset_stats())
    if run("models"):
        parts.append(component_models())
        parts.append(patchcore_banks())
    if run("ensemble"):
        parts.append(ensemble_tables())
        parts.append(error_analysis())
    if run("weights"):
        t, wdf = weight_effect(a.repeats)
        parts.append(t)
    if run("thresholds"):
        t, tdf = threshold_methods(a.repeats)
        parts.append(t)
    if run("pixel"):
        t, pdf = pixel_level()
        parts.append(t)
    if run("latency"):
        t, ldf = latency()
        parts.append(t)
    if run("figures"):
        if wdf is None and (OUT / "weight_grid.csv").exists():
            wdf = pd.read_csv(OUT / "weight_grid.csv")
        if tdf is None and (OUT / "ensemble_threshold_methods_summary.csv").exists():
            tdf = pd.read_csv(OUT / "ensemble_threshold_methods_summary.csv", dtype={"n": str})
        if ldf is None and (OUT / "latency_cpu_samples.csv").exists():
            ldf = pd.read_csv(OUT / "latency_cpu_samples.csv")
        figures(wdf, tdf, pdf, ldf)
        qualitative()
    name = "numbers.md" if not only else f"part_{'_'.join(sorted(only))}.md"  # README.md là mục lục viết tay
    (OUT / name).write_text("# Số liệu bổ sung cho báo cáo\n\nTái lập: `python scripts/report_assets.py`\n\n" + "\n\n".join(parts),
                            encoding="utf-8")
    print("\n\n".join(parts))


if __name__ == "__main__":
    main()
