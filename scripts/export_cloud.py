"""Xuất kết quả tính sẵn cho bản web chỉ xem (cloud/): không cần torch hay checkpoint khi chạy.

    python scripts/export_cloud.py
Chỉ đọc app, bundles/ và bộ đệm; ghi cloud/precomputed/ và cloud/web/.
"""
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "app"), str(ROOT / "src")]
import app as A  # noqa: E402
from fastapi import HTTPException  # noqa: E402
from PIL import Image, ImageOps  # noqa: E402

OUT, WEB = ROOT / "cloud" / "precomputed", ROOT / "cloud" / "web"
ALPHA, METHOD = 0.05, "conformal"


def dump(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")


def main():
    app = A.create_app(ROOT / "bundles")
    api = {r.endpoint.__name__: r.endpoint for r in app.routes if hasattr(r, "endpoint")}
    cat = api["catalog"]()
    for d in (OUT, WEB):
        if d.exists():
            shutil.rmtree(d)
    shutil.copytree(A.WEB, WEB)
    (OUT / "samples").mkdir(parents=True)
    products = {(lot["dataset"], lot["category"]) for lot in cat["lots"]}
    cat["bundles"] = [b for b in cat["bundles"] if (b["dataset"], b["category"]) in products]
    ids = {b["id"] for b in cat["bundles"]}
    cat["replays"] = [r for r in cat["replays"] if r in ids]

    inputs = {}
    for lot in cat["lots"]:
        for s in lot["samples"]:
            kinds = ("image", "mask") if s["mask"] else ("image",)
            inputs[s["id"]] = {}
            for kind in kinds:
                src = Path(api["sample_asset"](s["id"], kind).path)
                with Image.open(src) as raw:
                    im = ImageOps.exif_transpose(raw)
                    if kind == "image":  # chỉ để xem; mô hình đã chạy trên ảnh gốc
                        name, im = f"{s['id']}_image.webp", im.convert("RGB")
                        im.thumbnail((1024, 1024))
                        im.save(OUT / "samples" / name, quality=88)
                    else:
                        name = f"{s['id']}_mask.png"
                        im.save(OUT / "samples" / name, optimize=True)
                inputs[s["id"]][kind] = name
            for b in cat["bundles"]:
                if (b["dataset"], b["category"]) == (lot["dataset"], lot["category"]):
                    result = api["infer"](bundle=b["id"], alpha=ALPHA, method=METHOD, sample=s["id"],
                                          image=None, fresh=False)
                    dump(OUT / "results" / b["id"] / f"{s['id']}.json", result)

    for key in list(cat["replays"]):
        try:
            top = api["replay"](key, ALPHA, METHOD, 14)["max_count"]
        except HTTPException:
            cat["replays"].remove(key)
            continue
        dump(OUT / "replays" / f"{key}.json",
             {str(n): api["replay"](key, ALPHA, METHOD, n) for n in range(3, top + 1)})

    n = len(list((OUT / "results").rglob("*.json")))
    cat.update(readonly=True, methods={METHOD: cat["methods"][METHOD]},
               warmup={"total": n, "done": n, "running": False, "seconds": 0, "loaded": n})
    dump(OUT / "catalog.json", cat)
    dump(OUT / "samples.json", inputs)
    size = sum(f.stat().st_size for f in OUT.rglob("*") if f.is_file()) / 1e6
    print(f"{n} results, {len(inputs)} samples, {len(cat['replays'])} replays, {size:.1f} MB")


if __name__ == "__main__":
    main()
