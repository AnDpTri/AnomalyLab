"""AnomalyLab local inspection workbench."""

from __future__ import annotations

import argparse
import base64
import csv
import io
import json
import sys
from contextlib import contextmanager
from functools import lru_cache
from pathlib import Path
from statistics import mean
from threading import Lock

import cv2
import numpy as np
from fastapi import FastAPI, Form, HTTPException, UploadFile
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[1]
WEB = Path(__file__).with_name("web")
sys.path.insert(0, str(ROOT / "src"))

from datn.ensemble import DEFAULT_WEIGHTS, EnsembleDetector  # noqa: E402
from datn.inference import Detector  # noqa: E402
from datn.regions import describe_regions  # noqa: E402
from datn.scores import ScoreFile  # noqa: E402
from datn.thresholds import compute_threshold  # noqa: E402

DATASETS = {"mvtec_ad": "MVTec AD", "mvtec_ad2": "MVTec AD 2", "visa": "VisA", "ksdd2": "KolektorSDD2"}
MODELS = {"ensemble": "Ensemble", "patchcore": "PatchCore", "efficient_ad": "EfficientAD", "fastflow": "FastFlow"}
BASE_MODELS = tuple(DEFAULT_WEIGHTS)
METHODS = {"conformal": "Conformal", "quantile": "Phân vị thực nghiệm", "tolerance": "Dung sai Wilks",
           "mean_ksigma": "Trung bình + kσ", "kde": "KDE", "evt": "EVT"}
ITEMS = {
    ("visa", "pcb1"): ("Bo mạch PCB1", (
        ("Anomaly", "050", "Thiếu linh kiện"),
        ("Normal", "0187", "Ảnh đạt"),
        ("Anomaly", "096", "Vết xước"),
        ("Anomaly", "025", "Chảy nhựa"),
        ("Anomaly", "029", "Chảy nhựa"),
        ("Normal", "0011", "Ảnh đạt"),
    )),
    ("visa", "pcb2"): ("Bo mạch PCB2", (
        ("Anomaly", "011", "Cong chân"),
        ("Normal", "0871", "Ảnh đạt"),
        ("Anomaly", "042", "Thiếu linh kiện"),
        ("Anomaly", "044", "Thiếu linh kiện"),
        ("Anomaly", "086", "Vết xước"),
        ("Normal", "0545", "Ảnh đạt"),
        ("Normal", "0024", "Ảnh đạt"),
    )),
    ("visa", "pcb3"): ("Bo mạch PCB3", (
        ("Anomaly", "096", "Vết xước"),
        ("Normal", "0621", "Ảnh đạt"),
        ("Anomaly", "092", "Vết xước"),
        ("Anomaly", "052", "Thiếu linh kiện"),
        ("Anomaly", "082", "Vết xước"),
        ("Normal", "0520", "Ảnh đạt"),
    )),
    ("visa", "pcb4"): ("Bo mạch PCB4", (
        ("Anomaly", "010", "Xước, hư hỏng, bẩn"),
        ("Normal", "0764", "Ảnh đạt"),
        ("Anomaly", "036", "Xước, vật thừa"),
        ("Anomaly", "041", "Vật thừa"),
        ("Anomaly", "052", "Thiếu linh kiện"),
        ("Normal", "0725", "Ảnh đạt"),
    )),
    ("visa", "capsules"): ("Lô viên nang", (
        ("Anomaly", "045", "Bọt khí, đổi màu, rò rỉ"),
        ("Normal", "237", "Ảnh đạt"),
        ("Anomaly", "047", "Méo dạng, bọt khí, rò rỉ"),
        ("Anomaly", "052", "Bọt khí, đổi màu, rò rỉ"),
        ("Anomaly", "048", "Méo dạng, bọt khí, rò rỉ"),
        ("Normal", "174", "Ảnh đạt"),
    )),
    ("mvtec_ad", "bottle"): ("Chai", (
        ("broken_large", "018", "Vỡ miệng chai"),
        ("good", "013", "Ảnh đạt"),
        ("broken_large", "012", "Vỡ miệng chai"),
        ("contamination", "020", "Vết bẩn trong chai"),
        ("broken_small", "010", "Mẻ miệng chai"),
        ("good", "005", "Ảnh đạt"),
    )),
    ("mvtec_ad", "cable"): ("Dây điện", (
        ("bent_wire", "011", "Dây bị cong"),
        ("good", "003", "Ảnh đạt"),
        ("missing_cable", "009", "Thiếu dây"),
        ("cut_inner_insulation", "001", "Rách cách điện trong"),
        ("missing_wire", "005", "Thiếu lõi dây"),
        ("good", "025", "Ảnh đạt"),
    )),
    ("mvtec_ad", "capsule"): ("Viên nang đơn", (
        ("scratch", "019", "Vết xước"),
        ("good", "016", "Ảnh đạt"),
        ("squeeze", "001", "Viên nang móp"),
        ("faulty_imprint", "005", "In lỗi trên viên nang"),
        ("poke", "010", "Vết thủng"),
        ("good", "001", "Ảnh đạt"),
    )),
    ("mvtec_ad", "transistor"): ("Transistor", (
        ("misplaced", "007", "Lệch vị trí"),
        ("good", "050", "Ảnh đạt"),
        ("bent_lead", "008", "Chân bị cong"),
        ("damaged_case", "005", "Hư vỏ linh kiện"),
        ("cut_lead", "009", "Chân bị cắt"),
        ("good", "007", "Ảnh đạt"),
        ("good", "025", "Ảnh đạt"),
    )),
    ("mvtec_ad", "leather"): ("Da", (
        ("cut", "014", "Vết cắt"),
        ("good", "014", "Ảnh đạt"),
        ("color", "000", "Lệch màu"),
        ("poke", "001", "Vết thủng"),
        ("fold", "014", "Nếp gấp"),
        ("good", "001", "Ảnh đạt"),
    )),
    ("mvtec_ad", "carpet"): ("Thảm", (
        ("thread", "017", "Sợi thừa"),
        ("good", "023", "Ảnh đạt"),
        ("hole", "008", "Lỗ thủng"),
        ("metal_contamination", "012", "Lẫn mảnh kim loại"),
        ("cut", "012", "Vết cắt"),
        ("good", "027", "Ảnh đạt"),
        ("good", "006", "Ảnh đạt"),
    )),
    ("mvtec_ad", "grid"): ("Lưới", (
        ("thread", "001", "Sợi thừa"),
        ("good", "013", "Ảnh đạt"),
        ("glue", "004", "Vết keo"),
        ("broken", "003", "Đứt lưới"),
        ("bent", "010", "Cong lưới"),
        ("good", "016", "Ảnh đạt"),
    )),
}
PREFERRED_DEMO_MODELS = {
    ("visa", "pcb1"): "efficient_ad",
    ("visa", "pcb2"): "efficient_ad",
    ("visa", "pcb3"): "efficient_ad",
    ("visa", "pcb4"): "fastflow",
    ("visa", "capsules"): "efficient_ad",
    ("mvtec_ad", "leather"): "efficient_ad",
    ("mvtec_ad", "carpet"): "fastflow",
    ("mvtec_ad", "grid"): "fastflow",
}
INFERENCE_LOCK = Lock()


def list_bundles(root: Path) -> dict[str, dict]:
    bundles = {}
    for folder in sorted(root.iterdir()) if root.is_dir() else ():
        info = folder / "calib.json"
        if info.is_file() and (folder / "model.pt").is_file():
            meta = json.loads(info.read_text(encoding="utf-8"))
            bundles[folder.name] = {**{key: meta[key] for key in ("dataset", "category", "model")},
                                    "path": folder, "n": len(meta["calib_scores"]),
                                    "calib_digest": meta.get("digest", {}).get("calib")}
    return bundles


def add_ensembles(bundles: dict) -> dict:
    """Thêm gói ảo ``<dataset>_ensemble_<category>`` khi đủ 3 mô hình dùng chung kho hiệu chỉnh."""
    groups: dict[tuple, dict] = {}
    for key, b in bundles.items():
        groups.setdefault((b["dataset"], b["category"]), {})[b["model"]] = key
    out = {}
    for (dataset, category), members in groups.items():
        digests = {bundles[k]["calib_digest"] for k in members.values()}
        if set(BASE_MODELS) <= set(members) and len(digests) == 1 and None not in digests:
            ids = {m: members[m] for m in BASE_MODELS}
            out[f"{dataset}_ensemble_{category}"] = {
                "dataset": dataset, "category": category, "model": "ensemble", "path": None,
                "n": bundles[ids["patchcore"]]["n"], "members": ids, "weights": DEFAULT_WEIGHTS}
    return {**out, **bundles}


def sample_inventory(bundles: dict) -> tuple[list[dict], dict]:
    lots, assets = [], {}
    for (dataset, category), (title, cases) in ITEMS.items():
        if not any(b["dataset"] == dataset and b["category"] == category for b in bundles.values()):
            continue
        lot_id = category if dataset == "mvtec_ad" else f"{dataset}-{category}"
        samples = []
        for kind, number, name in cases:
            if dataset == "visa":
                filename = f"{kind}/{number}.JPG"
                relative = Path(category) / "Data"
                sample_root = ROOT / "data" / "samples" / dataset
                if not (sample_root / relative / "Images" / filename).is_file():
                    sample_root = ROOT / "data" / dataset
                path = sample_root / relative / "Images" / filename
                mask = sample_root / relative / "Masks" / "Anomaly" / f"{number}.png"
            elif dataset == "mvtec_ad2":
                filename = f"{kind}/{number}.png"
                relative = Path(category) / "test_public"
                sample_root = ROOT / "data" / "samples" / dataset
                if not (sample_root / relative / filename).is_file():
                    sample_root = ROOT / "data" / dataset
                path = sample_root / relative / filename
                mask = sample_root / relative / "ground_truth" / kind / f"{number}_mask.png"
            else:
                filename = f"{kind}/{number}.png"
                folder = ROOT / "data" / dataset / category
                path = folder / "test" / filename
                if not path.is_file() and category == "bottle":
                    path = ROOT / "data" / "samples" / f"bottle_{kind}_{number}.png"
                mask = folder / "ground_truth" / kind / f"{number}_mask.png"
            if not path.is_file():
                continue
            label = int(kind not in {"good", "Normal"})
            key = f"{lot_id}-{kind.lower()}-{number}"
            mask = mask if label and mask.is_file() else None
            assets[key] = {"image": path, "mask": mask, "dataset": dataset, "category": category}
            samples.append({"id": key, "name": name, "filename": filename, "label": label,
                            "url": f"/api/samples/{key}", "mask": f"/api/samples/{key}/mask" if mask else None})
        if samples:
            has_ensemble = any(b["model"] == "ensemble" and b["dataset"] == dataset and b["category"] == category
                               for b in bundles.values())
            preferred = "ensemble" if has_ensemble else PREFERRED_DEMO_MODELS.get((dataset, category), "patchcore")
            lots.append({"id": lot_id, "name": title, "dataset": dataset, "category": category, "samples": samples,
                         "preferred_model": preferred})
    return lots, assets


@lru_cache(maxsize=4)
def detector(path: Path) -> Detector:
    return Detector(path)


@lru_cache(maxsize=2)
def ensemble_detector(members: tuple[tuple[str, Path], ...]) -> EnsembleDetector:
    return EnsembleDetector({model: detector(path) for model, path in members})


def overlay(image: Image.Image, amap: np.ndarray, lo: float, hi: float) -> tuple[np.ndarray, np.ndarray]:
    base = np.asarray(image.resize((512, 512), Image.Resampling.LANCZOS))
    intensity = np.clip((amap - lo) / (hi - lo), 0, 1)
    scaled = cv2.resize(intensity, (512, 512))
    colors = cv2.applyColorMap((scaled * 255).astype("uint8"), cv2.COLORMAP_INFERNO)[..., ::-1]
    opacity = (scaled[..., None] ** 0.70) * 0.92
    return base, np.rint(base * (1 - opacity) + colors * opacity).astype("uint8")


def region_dicts(regions, amap: np.ndarray, anomalous: bool, base: float) -> list[dict]:
    """Vùng vượt ngưỡng điểm ảnh; nếu ảnh bị kết luận lỗi mà không vùng nào vượt ngưỡng điểm ảnh
    (điểm cấp ảnh vượt ngưỡng nhưng bản đồ thì chưa), khoanh vùng quanh đỉnh của bản đồ và đánh dấu
    ``peak_fallback`` để giao diện ghi rõ đây là vùng có điểm cao nhất, không phải vùng vượt ngưỡng."""
    h, w = amap.shape
    out = [{**r.to_dict(), "peak_fallback": False} for r in regions]
    if anomalous and not out:
        peak = float(amap.max())
        cut = base + 0.5 * (peak - base)
        cands = describe_regions(amap, cut, 0.0, base=base, rel_peak=0.0)
        if cands:
            out = [{**max(cands, key=lambda r: r.peak_score).to_dict(), "peak_fallback": True}]
    for r in out:
        x, y, bw, bh = r["bbox"]
        r["relative"] = [x / w, y / h, bw / w, bh / h]
    return out


def inspect_ensemble(image: Image.Image, model: EnsembleDetector, alpha: float, method: str) -> dict:
    result = model.predict(image, alpha=alpha, method=method)
    lo, _ = result.heatmap_range
    # Thang bản đồ gộp: 1 = ngưỡng điểm ảnh; tô đậm hết ở 2 lần ngưỡng (cố định, không theo từng ảnh).
    base, heat = overlay(image, result.anomaly_map, lo, max(2.0, lo + 1e-6))
    regions = region_dicts(result.regions, result.anomaly_map, result.is_anomalous, lo)
    ref = np.asarray(result.holdout_scores)
    method_used = method if compute_threshold(method, ref, alpha).defined else "quantile"
    return {"score": result.score, "threshold": result.threshold, "anomalous": result.is_anomalous,
            "latency": result.seconds * 1000, "regions": regions, "method": method_used,
            "image": encoded(base), "heat": encoded(heat), "reference": ref.tolist(),
            "rank": float((ref >= result.score).mean() * 100),
            "members": [{**m, "name": MODELS[m["model"]]} for m in result.members]}


def encoded(rgb: np.ndarray) -> str:
    out = io.BytesIO()
    Image.fromarray(rgb).save(out, "WEBP", quality=87)
    return "data:image/webp;base64," + base64.b64encode(out.getvalue()).decode("ascii")


def inspect(image: Image.Image, model: Detector, alpha: float, method: str) -> dict:
    result = model.predict(image, alpha=alpha, method=method)
    amap = result.anomaly_map
    h, w = amap.shape
    # Use the bundle's calibration range for every image from this detector.
    base, heat = overlay(image, amap, *model.calib["heatmap_range"])
    regions = region_dicts(result.regions, amap, result.is_anomalous, model.calib["heatmap_range"][0])
    method_used = method if compute_threshold(method, model.calib_scores, alpha).defined else "quantile"
    return {"score": result.score, "threshold": result.threshold, "anomalous": result.is_anomalous,
            "latency": result.seconds * 1000, "regions": regions, "method": method_used,
            "image": encoded(base), "heat": encoded(heat),
            "reference": model.calib_scores.tolist(),
            "rank": float((model.calib_scores >= result.score).mean() * 100)}


def read_image(data: bytes) -> Image.Image:
    try:
        with Image.open(io.BytesIO(data)) as raw:
            if raw.width * raw.height > 40_000_000:
                raise HTTPException(413, "Ảnh vượt quá 40 megapixel.")
            return ImageOps.exif_transpose(raw).convert("RGB")
    except (OSError, Image.DecompressionBombError) as exc:
        raise HTTPException(422, "Không đọc được tệp ảnh.") from exc


SAMPLE_CACHE: dict[str, dict] = {}
WARMUP = {"done": 0, "total": 0, "seconds": 0.0, "running": False, "loaded": 0}
CACHE_VERSION = 4  # 4: chuẩn hoá bản đồ gộp không phụ thuộc dấu (FastFlow); tăng khi đổi cách tính/hiển thị kết quả để bỏ bộ đệm cũ trên đĩa
CACHE_FILE: Path | None = None
USER_WAITING = [0]  # số lượt quét của người dùng đang chờ: luồng tính sẵn nhường chỗ


@contextmanager
def user_turn():
    """Lượt suy luận của người dùng: báo luồng tính sẵn nhường rồi giữ khoá suy luận."""
    USER_WAITING[0] += 1
    try:
        with INFERENCE_LOCK:
            yield
    finally:
        USER_WAITING[0] -= 1


def fingerprint(target) -> str:
    """Định danh gói theo nội dung trên đĩa: đổi checkpoint hoặc hiệu chỉnh thì bản lưu cũ tự hết hiệu lực."""
    paths = [p for _, p in target] if isinstance(target, tuple) else [target]
    parts = []
    for p in paths:
        m, c = (p / "model.pt").stat(), (p / "calib.json").stat()
        parts.append(f"{p.name}:{m.st_size}:{m.st_mtime_ns}:{c.st_mtime_ns}")
    return "+".join(parts)


def cache_key(target, sample: Path, alpha: float, method: str) -> str:
    return f"v{CACHE_VERSION}|{fingerprint(target)}|{sample.resolve()}|{alpha:.6f}|{method}"


def load_cache(path: Path) -> None:
    import pickle

    global CACHE_FILE
    CACHE_FILE = path
    try:
        with path.open("rb") as f:
            data = pickle.load(f)
        SAMPLE_CACHE.update({k: v for k, v in data.items() if k.startswith(f"v{CACHE_VERSION}|")})
    except (OSError, EOFError, pickle.UnpicklingError, AttributeError):
        pass
    WARMUP["loaded"] = len(SAMPLE_CACHE)


def save_cache() -> None:
    import pickle

    if CACHE_FILE is None:
        return
    CACHE_FILE.parent.mkdir(parents=True, exist_ok=True)
    tmp = CACHE_FILE.with_suffix(".tmp")
    with tmp.open("wb") as f:
        pickle.dump(dict(SAMPLE_CACHE), f, protocol=pickle.HIGHEST_PROTOCOL)
    tmp.replace(CACHE_FILE)


def inspect_sample(target, sample: Path, alpha: float, method: str, source: str = "live",
                   fresh: bool = False) -> dict:
    """Kết quả ảnh mẫu có bộ đệm (lưu cả ra đĩa). Kết quả lặp lại giống hệt (checkpoint và tách hiệu
    chỉnh cố định), nên trả lại bản đã tính; ``latency`` luôn là độ trễ đo THẬT ở lần tính đó.
    ``fresh``: luôn chạy mô hình và thay bản trong bộ đệm."""
    key = cache_key(target, sample, alpha, method)
    hit = None if fresh else SAMPLE_CACHE.get(key)
    if hit is not None:
        return {**hit, "cached": True}
    result = run_inspection(target, read_image(sample.read_bytes()), alpha, method)
    result["computed"] = source
    SAMPLE_CACHE[key] = result
    return {**result, "cached": False}


def warm_up(jobs: list[tuple], alpha: float = 0.05, method: str = "conformal") -> None:
    """Chạy thật các (gói, ảnh mẫu) CHƯA có trong bộ đệm, từng lô một để giữ ít mô hình trong RAM;
    nhường lượt cho người dùng đang quét, lưu bộ đệm ra đĩa khi xong."""
    import time

    WARMUP.update(total=len(jobs), done=0, running=True, seconds=0.0)
    t0 = time.perf_counter()
    computed = 0
    for target, sample in jobs:
        try:
            if cache_key(target, sample, alpha, method) not in SAMPLE_CACHE:
                while USER_WAITING[0]:
                    time.sleep(0.05)
                with INFERENCE_LOCK:
                    inspect_sample(target, sample, alpha, method, source="warmup")
                computed += 1
                if computed % 40 == 0:
                    save_cache()
        except Exception as exc:  # một gói lỗi không chặn phần còn lại
            print(f"[tính sẵn] lỗi {sample.name}: {exc}", file=sys.stderr)
        WARMUP["done"] += 1
    if computed:
        save_cache()
    WARMUP.update(running=False, seconds=time.perf_counter() - t0, computed=computed)
    detector.cache_clear()
    ensemble_detector.cache_clear()


def run_inspection(target, image: Image.Image, alpha: float, method: str) -> dict:
    """``target``: đường dẫn gói đơn, hoặc tuple (mô hình, đường dẫn) của các gói thành phần ensemble."""
    if isinstance(target, tuple):
        return inspect_ensemble(image, ensemble_detector(target), alpha, method)
    return inspect(image, detector(target), alpha, method)


def benchmark() -> list[dict]:
    output = []
    for dataset in DATASETS:
        path = ROOT / "results" / "tables" / f"{dataset}_detection.csv"
        if not path.is_file():
            continue
        with path.open(encoding="utf-8-sig", newline="") as file:
            records = list(csv.DictReader(file))
        for model in MODELS:
            rows = [row for row in records if row["model"] == model]
            if rows:
                output.append({"dataset": dataset, "model": model, "count": len(rows),
                               **{key: mean(float(r[key]) for r in rows)
                                  for key in ("img_auroc", "pix_auroc", "aupro", "ms_per_img")}})
    return output


def choose_threshold(scores: np.ndarray, alpha: float, method: str) -> tuple[float, str]:
    result = compute_threshold(method, scores, alpha)
    if result.defined:
        return float(result.value), method
    return float(compute_threshold("quantile", scores, alpha).value), "quantile"


def replay_options(bundles: dict) -> list[str]:
    return [key for key, bundle in bundles.items() if score_path(bundle).is_file()]


def score_path(bundle: dict) -> Path:
    if bundle["path"] is None:  # ensemble: chưa có phát lại hiệu chỉnh
        return ROOT / "__none__"
    replay = bundle["path"] / "replay.npz"
    if replay.is_file():
        return replay
    return ROOT / "scores" / bundle["dataset"] / bundle["model"] / f"{bundle['category']}_seed0.npz"


@lru_cache(maxsize=8)
def load_scores(path: Path) -> ScoreFile:
    return ScoreFile.load(path, maps=False)


def create_app(bundle_root: Path) -> FastAPI:
    bundles = add_ensembles({key: info for key, info in list_bundles(bundle_root).items()
                             if (info["dataset"], info["category"]) != ("mvtec_ad2", "fruit_jelly")})
    lots, assets = sample_inventory(bundles)
    load_cache(bundle_root / "_cache" / "samples.pkl")  # bundles/ nằm ngoài git

    def target(info: dict):
        if info["model"] == "ensemble":
            return tuple((m, bundles[k]["path"]) for m, k in info["members"].items())
        return info["path"]
    app = FastAPI(title="AnomalyLab")
    app.mount("/assets", StaticFiles(directory=WEB), name="assets")

    def get_bundle(key: str) -> dict:
        if key not in bundles:
            raise HTTPException(404, "Gói mô hình không tồn tại.")
        return bundles[key]

    def settings(alpha: float, method: str) -> None:
        if not 0.005 <= alpha <= 0.2 or method not in METHODS:
            raise HTTPException(422, "Tham số hiệu chỉnh không hợp lệ.")

    @app.get("/")
    def index():
        return FileResponse(WEB / "index.html", headers={"Cache-Control": "no-cache"})

    @app.get("/api/catalog")
    def catalog():
        return {"bundles": [{**{k: v for k, v in value.items() if k not in ("path", "calib_digest")}, "id": key}
                            for key, value in bundles.items()],
                "lots": lots, "datasets": DATASETS, "models": MODELS, "methods": METHODS,
                "benchmark": benchmark(), "replays": replay_options(bundles), "warmup": WARMUP}

    @app.get("/api/warmup")
    def warmup_status():
        return WARMUP

    @app.post("/api/warmup")
    def warmup_restart():
        """Xoá bộ đệm ảnh mẫu và chạy lại toàn bộ phần tính sẵn trong nền."""
        from threading import Thread

        if WARMUP["running"]:
            raise HTTPException(409, "Đang tính sẵn, hãy đợi xong rồi chạy lại.")
        SAMPLE_CACHE.clear()
        WARMUP.update(running=True, done=0)
        Thread(target=warm_up, args=(warmup_jobs(),), daemon=True).start()
        return WARMUP

    def warmup_jobs() -> list[tuple]:
        order = list(MODELS)
        jobs = []
        for lot in lots:  # theo từng lô: 3 mô hình của lô được nạp một lần rồi giải phóng
            lot_bundles = sorted((b for b in bundles.values()
                                  if b["dataset"] == lot["dataset"] and b["category"] == lot["category"]),
                                 key=lambda b: order.index(b["model"]))
            for b in lot_bundles:
                jobs += [(target(b), assets[s["id"]]["image"]) for s in lot["samples"]]
        return jobs

    app.state.warmup_jobs = warmup_jobs

    @app.get("/api/samples/{key}")
    @app.get("/api/samples/{key}/{kind}")
    def sample_asset(key: str, kind: str = "image"):
        path = assets.get(key, {}).get(kind) if kind in {"image", "mask"} else None
        if path is None:
            raise HTTPException(404)
        return FileResponse(path)

    @app.post("/api/infer")
    def infer(bundle: str = Form(), alpha: float = Form(0.05), method: str = Form("conformal"),
              sample: str | None = Form(None), image: UploadFile | None = None, fresh: bool = Form(False)):
        info = get_bundle(bundle)
        settings(alpha, method)
        if sample is not None:
            asset = assets.get(sample)
            if asset is None:
                raise HTTPException(404, "Ảnh mẫu không tồn tại.")
            if (asset["dataset"], asset["category"]) != (info["dataset"], info["category"]):
                raise HTTPException(422, "Ảnh mẫu và gói mô hình khác loại sản phẩm.")
            hit = None if fresh else SAMPLE_CACHE.get(cache_key(target(info), asset["image"], alpha, method))
            if hit is not None:  # bản đã tính: trả ngay, không xếp hàng sau luồng tính sẵn
                return {**hit, "cached": True}
            with user_turn():
                return inspect_sample(target(info), asset["image"], alpha, method, fresh=fresh)
        if image is None:
            raise HTTPException(422, "Hãy chọn ảnh sản phẩm.")
        payload = image.file.read(16 * 1024 * 1024 + 1)
        if len(payload) > 16 * 1024 * 1024:
            raise HTTPException(413, "Mỗi ảnh tối đa 16 MB.")
        raw = read_image(payload)
        with user_turn():
            return run_inspection(target(info), raw, alpha, method)

    @app.get("/api/replay")
    def replay(bundle: str, alpha: float = 0.05, method: str = "conformal", count: int = 14):
        from scipy.stats import mannwhitneyu

        info = get_bundle(bundle)
        settings(alpha, method)
        path = score_path(info)
        if not path.is_file():
            raise HTTPException(404, "Chưa có điểm kiểm thử lưu sẵn cho gói này.")
        sf = load_scores(path)
        normal = np.asarray(sf.test_scores)[np.asarray(sf.test_labels) == 0]
        abnormal = np.asarray(sf.test_scores)[np.asarray(sf.test_labels) == 1]
        if len(normal) < 6 or not len(abnormal):
            raise HTTPException(422, "Không đủ ảnh kiểm thử để tách mẫu và đo lại.")
        normal = np.random.default_rng(0).permutation(normal)
        count = min(max(count, 3), len(normal) - 3)
        incoming, heldout = normal[:count], normal[count:]
        base = np.asarray(sf.calib_scores)
        old, used = choose_threshold(base, alpha, method)
        shift = float(np.median(incoming) - np.median(base))
        p = float(mannwhitneyu(incoming, base, alternative="greater").pvalue)
        candidate = old + shift

        def rates(threshold: float) -> dict:
            return {"fp": int((heldout > threshold).sum()), "fn": int((abnormal <= threshold).sum()),
                    "normal": len(heldout), "abnormal": len(abnormal)}

        return {"reference": base.tolist(), "incoming": incoming.tolist(), "old": old, "candidate": candidate,
                "p": p, "shift": shift, "before": rates(old), "after": rates(candidate),
                "method": used, "max_count": len(normal) - 3}

    return app


def main():
    import torch
    import uvicorn

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bundles", type=Path, default=ROOT / "bundles")
    parser.add_argument("--port", type=int, default=7860)
    parser.add_argument("--no-warmup", action="store_true", help="không tính sẵn kết quả ảnh mẫu khi khởi động")
    args = parser.parse_args()
    torch.set_num_threads(min(4, torch.get_num_threads()))
    app = create_app(args.bundles)
    if not args.no_warmup:
        from threading import Thread

        Thread(target=warm_up, args=(app.state.warmup_jobs(),), daemon=True).start()
    uvicorn.run(app, host="127.0.0.1", port=args.port, log_level="warning")


if __name__ == "__main__":
    main()
