"""Chạy huấn luyện/trích điểm trên Kaggle (GPU T4 x2) hoàn toàn bằng dòng lệnh.

Cần token Kaggle ở ~/.kaggle/access_token (hoặc biến môi trường KAGGLE_API_TOKEN).

    python scripts/kaggle_job.py push-code                      # đóng gói src/scripts/configs + splits thành dataset riêng tư
    python scripts/kaggle_job.py run --model efficient_ad --dataset mvtec_ad [--categories bottle cable]
    python scripts/kaggle_job.py status --model efficient_ad --dataset mvtec_ad
    python scripts/kaggle_job.py pull --model efficient_ad --dataset mvtec_ad   # kéo kết quả về Drive

Manifest chia dữ liệu lấy từ Drive (đã tạo trên Colab) nên Kaggle dùng ĐÚNG cùng cách chia.
Trên Kaggle, các loại sản phẩm được chia đều cho số GPU có sẵn và chạy song song.
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from _common import PROJECT_ROOT

KAGGLE = str(Path(sys.executable).with_name("kaggle.exe" if sys.platform == "win32" else "kaggle"))
DRIVE = Path("G:/My Drive/DATN")
CODE_SLUG = "datn-code"
JOBS = PROJECT_ROOT / "kaggle_jobs"

# Nguồn dữ liệu trên Kaggle (gắn vào kernel) và thư mục đánh dấu gốc bộ dữ liệu.
KAGGLE_DATA = {
    "mvtec_ad": ("ipythonx/mvtec-ad", "bottle/train"),
    # bản mirror đầy đủ 32.7 GB (CC BY-NC-SA 4.0), gắn thẳng vào kernel, không tải về máy/Drive
    "mvtec_ad2": ("zaidenthiha/mvtec-ad-2-dataset", "can/validation"),
}
# Bộ dữ liệu tải từ Internet trong kernel (url, marker)
WEB_DATA = {
    "visa": ("https://amazon-visual-anomaly.s3.us-west-2.amazonaws.com/VisA_20220922.tar", "split_csv"),
    "ksdd2": ("https://data.vicos.si/datasets/KSDD/KolektorSDD2.zip", "train"),
}

KERNEL_TEMPLATE = r'''
# Sinh tự động bởi scripts/kaggle_job.py: KHÔNG sửa tay.
import glob, os, shutil, subprocess, sys, time
MODEL, DATASET, CATS = {model!r}, {dataset!r}, {cats!r}
WEB = {web!r}
def sh(c): print("+", c, flush=True); subprocess.run(c, shell=True, check=True)

sh("pip -q install anomalib==2.7.1")
code_src = os.path.dirname(os.path.dirname(glob.glob("/kaggle/input/**/scripts/extract_scores.py", recursive=True)[0]))
shutil.copytree(code_src, "/tmp/code", dirs_exist_ok=True)
OUT = "/kaggle/working"
shutil.copytree("/tmp/code/splits", f"{{OUT}}/splits", dirs_exist_ok=True)
os.environ["DATN_OUTPUT_ROOT"] = OUT
DATA = "/content/data"; os.makedirs(DATA, exist_ok=True)   # cùng đường dẫn với Colab (config imagenet_dir)
dst = f"{{DATA}}/{{DATASET}}"
if {marker!r} and not os.path.exists(dst):
    hit = [p[: -len({marker!r}) - 1] for p in glob.glob("/kaggle/input/**/" + {marker!r}, recursive=True)]
    os.symlink(sorted(hit, key=len)[0], dst)
elif DATASET in WEB and not os.path.exists(dst):
    url, mk = WEB[DATASET]; arc = "/tmp/" + url.rsplit("/", 1)[1]
    sh(f"wget -q -O {{arc}} {{url}}"); os.makedirs("/tmp/x", exist_ok=True)
    sh(f"tar -xf {{arc}} -C /tmp/x" if arc.endswith(".tar") else f"unzip -q {{arc}} -d /tmp/x")
    hit = [os.path.dirname(p) for p in glob.glob(f"/tmp/x/**/{{mk}}", recursive=True)]
    os.symlink(sorted(hit, key=len)[0], dst)
if MODEL == "efficient_ad":
    sh(f"[ -d {{DATA}}/imagenette/train ] || (wget -q https://s3.amazonaws.com/fast-ai-imageclas/imagenette2.tgz "
       f"-O /tmp/inet.tgz && mkdir -p {{DATA}}/imagenette && tar -xzf /tmp/inet.tgz -C {{DATA}}/imagenette --strip-components=1)")
    # Tải trọng số teacher MỘT lần trước khi tách tiến trình: hai tiến trình cùng tải sẽ tranh nhau tệp zip
    # (đã gây FileNotFoundError ở GPU thứ hai).
    sh('python -c "from pathlib import Path; from anomalib.models import EfficientAd; '
       'm = EfficientAd(model_size=\'small\', evaluator=False, visualizer=False, post_processor=False); '
       'm.prepare_pretrained_model(); print(\'teacher weights ready\')"')

if not glob.glob(f"{{OUT}}/splits/{{DATASET}}/*.json"):
    sh(f"cd /tmp/code && python scripts/make_splits.py --dataset {{DATASET}} --data-root {{DATA}}")
import torch
cats = CATS or sorted(os.path.basename(p).rsplit("_seed", 1)[0] for p in glob.glob(f"{{OUT}}/splits/{{DATASET}}/*.json"))
ngpu = max(1, torch.cuda.device_count())
print("GPU:", [torch.cuda.get_device_name(i) for i in range(torch.cuda.device_count())], "| loại:", cats, flush=True)
procs = []
for g in range(ngpu):
    part = cats[g::ngpu]
    if not part:
        continue
    env = dict(os.environ, CUDA_VISIBLE_DEVICES=str(g))
    log = open(f"{{OUT}}/log_gpu{{g}}.txt", "w")
    procs.append(subprocess.Popen([sys.executable, "-W", "ignore", "/tmp/code/scripts/extract_scores.py", "--dataset",
                                   DATASET, "--model", MODEL, "--data-root", DATA, "--num-workers", "2",
                                   *(["--no-checkpoint"] if MODEL == "patchcore" else []),
                                   "--categories", *part], cwd="/tmp/code", env=env, stdout=log, stderr=subprocess.STDOUT))
t0 = time.time()
while any(p.poll() is None for p in procs):
    time.sleep(60)
    done = glob.glob(f"{{OUT}}/scores/{{DATASET}}/{{MODEL}}/*.npz")
    print(f"[{{(time.time()-t0)/60:.0f}} phút] xong {{len(done)}}/{{len(cats)}}", flush=True)
for g in range(ngpu):
    p = f"{{OUT}}/log_gpu{{g}}.txt"
    if os.path.exists(p):
        print(f"===== GPU {{g}} =====")
        print("".join(l for l in open(p) if any(k in l for k in ("xong", "bỏ qua", "Error", "error", "Traceback"))))
codes = [p.returncode for p in procs]
print("mã thoát:", codes)
assert all(c == 0 for c in codes), "có tiến trình lỗi, xem log_gpu*.txt"
'''


def kaggle(*args, check=True) -> subprocess.CompletedProcess:
    print("$ kaggle", " ".join(args))
    r = subprocess.run([KAGGLE, *args], text=True, capture_output=True, encoding="utf-8", errors="replace")
    print(r.stdout.strip() or "", r.stderr.strip() or "", sep="\n" if r.stderr.strip() else "")
    if check and r.returncode != 0:
        raise SystemExit(r.returncode)
    return r


def username() -> str:
    r = kaggle("config", "view", check=False)
    for line in r.stdout.splitlines():
        if "username" in line.lower():
            return line.split(":", 1)[1].strip()
    raise SystemExit("Không đọc được username Kaggle: kiểm tra token ở ~/.kaggle/access_token")


def push_code(user: str) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        d = Path(tmp) / CODE_SLUG
        for sub in ("src", "scripts", "configs"):
            shutil.copytree(PROJECT_ROOT / sub, d / sub, ignore=shutil.ignore_patterns("__pycache__", "*.egg-info"))
        shutil.copytree(DRIVE / "splits", d / "splits")
        (d / "dataset-metadata.json").write_text(json.dumps(
            {"title": CODE_SLUG, "id": f"{user}/{CODE_SLUG}", "licenses": [{"name": "CC0-1.0"}]}), encoding="utf-8")
        exists = kaggle("datasets", "status", f"{user}/{CODE_SLUG}", check=False).returncode == 0
        if exists:
            kaggle("datasets", "version", "-p", str(d), "-m", "cập nhật code", "-r", "zip")
        else:
            kaggle("datasets", "create", "-p", str(d), "-r", "zip")  # mặc định riêng tư


def slug(model: str, dataset: str) -> str:
    return f"datn-{model}-{dataset}".replace("_", "-")


def run(user: str, model: str, dataset: str, cats: list[str]) -> None:
    d = JOBS / slug(model, dataset)
    d.mkdir(parents=True, exist_ok=True)
    src, marker = KAGGLE_DATA.get(dataset, (None, ""))
    (d / "job.py").write_text(KERNEL_TEMPLATE.format(model=model, dataset=dataset, cats=cats, marker=marker,
                                                     web=WEB_DATA), encoding="utf-8")
    meta = {"id": f"{user}/{slug(model, dataset)}", "title": slug(model, dataset), "code_file": "job.py",
            "language": "python", "kernel_type": "script", "is_private": True, "enable_gpu": True,
            "enable_internet": True, "machine_shape": "NvidiaTeslaT4",
            "dataset_sources": [f"{user}/{CODE_SLUG}"] + ([src] if src else []),
            "competition_sources": [], "kernel_sources": []}
    (d / "kernel-metadata.json").write_text(json.dumps(meta, indent=1), encoding="utf-8")
    kaggle("kernels", "push", "-p", str(d))


def pull(user: str, model: str, dataset: str) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        kaggle("kernels", "output", f"{user}/{slug(model, dataset)}", "-p", tmp, "-o")
        n = 0
        for kind in ("scores", "checkpoints", "splits"):
            for f in (Path(tmp) / kind).rglob("*"):
                if f.is_file() and not f.name.endswith(".tmp.npz"):
                    dst = DRIVE / f.relative_to(tmp)
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(f, dst)
                    n += 1
        for log in Path(tmp).glob("log_gpu*.txt"):
            shutil.copy2(log, JOBS / slug(model, dataset) / log.name)
        print(f"Đã chép {n} file về {DRIVE}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("action", choices=["push-code", "run", "status", "pull"])
    ap.add_argument("--model")
    ap.add_argument("--dataset")
    ap.add_argument("--categories", nargs="*", default=[])
    a = ap.parse_args()
    user = username()
    if a.action == "push-code":
        push_code(user)
    elif a.action == "run":
        run(user, a.model, a.dataset, a.categories)
    elif a.action == "status":
        kaggle("kernels", "status", f"{user}/{slug(a.model, a.dataset)}")
    else:
        pull(user, a.model, a.dataset)


if __name__ == "__main__":
    main()
