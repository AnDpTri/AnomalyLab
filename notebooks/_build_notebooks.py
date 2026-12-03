"""Sinh notebook .ipynb từ danh sách ô để dễ sửa và review (chạy: python notebooks/_build_notebooks.py)."""

import json
from pathlib import Path

HERE = Path(__file__).parent


def nb(cells):
    out = []
    for kind, src in cells:
        src = src.strip("\n")
        c = {"cell_type": kind, "metadata": {}, "source": src.splitlines(keepends=True)}
        if kind == "code":
            c.update(execution_count=None, outputs=[])
        out.append(c)
    return {"cells": out, "metadata": {"accelerator": "GPU", "kernelspec": {"name": "python3", "display_name": "Python 3"},
                                       "colab": {"provenance": []}},
            "nbformat": 4, "nbformat_minor": 5}


PATCHCORE_MVTEC = [
    ("markdown", """
# 01 · PatchCore trên MVTec AD: huấn luyện và trích điểm thô

Chạy trên Colab (Runtime → Change runtime type → GPU T4) hoặc Kaggle.

Notebook này chỉ làm phần cần GPU: chia dữ liệu → huấn luyện trên phần `fit` → lưu điểm thô của
`calib` và `test` vào Google Drive. Phần chọn ngưỡng và đánh giá chạy trên máy cá nhân bằng
`scripts/run_thresholds.py`.

**Chuẩn bị một lần trên Google Drive:** tạo thư mục `MyDrive/DATN`, chép vào đó thư mục
`code/` gồm `src/`, `scripts/`, `configs/` của dự án (hoặc dùng GitHub, xem ô 2).
"""),
    ("code", """
# 1. Gắn Google Drive và khai báo đường dẫn
from google.colab import drive
drive.mount('/content/drive')

import os
DRIVE = '/content/drive/MyDrive/DATN'          # thư mục gốc trên Drive
OUTPUT_ROOT = DRIVE                             # splits/, scores/, checkpoints/ được ghi ở đây
DATA_ROOT = '/content/data'                     # dữ liệu giải nén ra ổ cục bộ của Colab (nhanh hơn Drive)
ARCHIVES = f'{DRIVE}/archives'                  # nơi giữ file nén gốc của bộ dữ liệu
os.makedirs(ARCHIVES, exist_ok=True)
os.environ['DATN_OUTPUT_ROOT'] = OUTPUT_ROOT
"""),
    ("code", """
# 2. Lấy mã nguồn: chép từ Drive (mặc định) hoặc clone từ GitHub
CODE_SRC = 'drive'      # 'drive' hoặc 'git'
GIT_URL = ''            # vd. https://github.com/<tài khoản>/DATN_AnomalyDetection.git

import shutil, subprocess
CODE = '/content/code'
shutil.rmtree(CODE, ignore_errors=True)
if CODE_SRC == 'git':
    subprocess.run(['git', 'clone', '--depth', '1', GIT_URL, CODE], check=True)
else:
    shutil.copytree(f'{DRIVE}/code', CODE)
print(os.listdir(CODE))
"""),
    ("code", """
# 3. Cài anomalib (giữ nguyên torch có sẵn của Colab)
!pip -q install anomalib==2.7.1
import torch, anomalib
print('torch', torch.__version__, '| anomalib', anomalib.__version__, '| GPU:',
      torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'KHÔNG CÓ')
"""),
    ("code", """
# 4. Lấy MVTec AD (CC BY-NC-SA 4.0, phi thương mại) từ bản mirror công khai trên Kaggle.
# Link mydrive.ch trong anomalib đã chết (404, 11/2026). Trên Colab, kagglehub dùng bộ nhớ đệm nên gần như tức thì;
# trên Kaggle có thể gắn thẳng dataset 'ipythonx/mvtec-ad' vào notebook.
import kagglehub
p = kagglehub.dataset_download('ipythonx/mvtec-ad')
os.makedirs(DATA_ROOT, exist_ok=True)
!rm -rf {DATA_ROOT}/mvtec_ad && ln -s {p} {DATA_ROOT}/mvtec_ad
print(sorted(os.listdir(f'{DATA_ROOT}/mvtec_ad')))
"""),
    ("code", """
# 5. Chia dữ liệu: fit / calib / test (seed cố định, ghi manifest vào Drive)
%cd {CODE}
!python scripts/make_splits.py --dataset mvtec_ad --data-root {DATA_ROOT}
"""),
    ("code", """
# 6. Huấn luyện PatchCore + trích điểm thô. Loại nào đã có file điểm sẽ được bỏ qua,
# nên nếu phiên bị ngắt chỉ cần chạy lại từ ô 1.
# Chạy thử một loại trước: thêm --categories bottle
!python -W ignore scripts/extract_scores.py --dataset mvtec_ad --model patchcore --data-root {DATA_ROOT} --num-workers 2 2>&1 | grep -v Coreset
"""),
    ("code", """
# 7. Kiểm tra nhanh: AUROC cấp ảnh theo từng loại
import sys, glob
sys.path.insert(0, f'{CODE}/src')
from datn.scores import ScoreFile
from datn.eval.metrics import image_auroc
rows = []
for f in sorted(glob.glob(f'{OUTPUT_ROOT}/scores/mvtec_ad/patchcore/*.npz')):
    sf = ScoreFile.load(f, maps=False)
    rows.append((sf.meta['category'], image_auroc(sf.test_scores, sf.test_labels),
                 sf.meta['train_seconds'], sf.meta['predict_seconds_per_image']))
for r in rows:
    print(f'{r[0]:12s} AUROC={r[1]:.4f}  train={r[2]:.0f}s  {r[3]*1000:.0f} ms/ảnh')
if rows:
    print('Trung bình AUROC:', sum(r[1] for r in rows) / len(rows))
"""),
]


ENGINE_MODELS = [
    ("markdown", """
# 02 · Huấn luyện và trích điểm thô: mọi mô hình × mọi bộ dữ liệu

Chọn `MODEL` (patchcore, efficient_ad, fastflow) và `DATASET` (mvtec_ad, visa, ksdd2, mvtec_ad2) ở ô 1,
rồi Runtime → Run all.

Chống rò rỉ: mô hình chỉ thấy ảnh `fit`; validation (EfficientAD dùng để chuẩn hoá bản đồ) lấy 10% từ
`fit`, không lấy từ test như cấu hình mặc định của anomalib; số bước/epoch cố định, không early stopping.
Manifest tạo một lần và dùng chung cho cả ba mô hình nên chúng thấy đúng cùng một cách chia.
"""),
    ("code", """
# 1. Gắn Drive, chọn mô hình và bộ dữ liệu
MODEL = 'efficient_ad'     # 'patchcore', 'efficient_ad' hoặc 'fastflow'
DATASET = 'mvtec_ad'       # 'mvtec_ad', 'visa', 'ksdd2', 'mvtec_ad2'
CATEGORIES = ''            # để trống = tất cả; vd. 'bottle cable' (cách nhau bởi dấu cách)

from google.colab import drive
drive.mount('/content/drive')
import os, shutil
DRIVE = '/content/drive/MyDrive/DATN'
DATA_ROOT = '/content/data'
os.environ['DATN_OUTPUT_ROOT'] = DRIVE
CODE = '/content/code'
shutil.rmtree(CODE, ignore_errors=True)
shutil.copytree(f'{DRIVE}/code', CODE)
!pip -q install anomalib==2.7.1
"""),
    ("code", """
# 2. Chuẩn bị dữ liệu vào /content/data/<DATASET> (file nén gốc giữ trên Drive, tải một lần)
import subprocess, glob, kagglehub
ARCH = f'{DRIVE}/archives'; os.makedirs(ARCH, exist_ok=True); os.makedirs(DATA_ROOT, exist_ok=True)
SOURCES = {  # CC BY-NC-SA 4.0, phi thương mại
    'visa':  ('https://amazon-visual-anomaly.s3.us-west-2.amazonaws.com/VisA_20220922.tar', 'VisA_20220922.tar', 'split_csv'),
    'ksdd2': ('https://data.vicos.si/datasets/KSDD/KolektorSDD2.zip', 'KolektorSDD2.zip', 'train'),
}
def sh(cmd): subprocess.run(cmd, shell=True, check=True)
dst = f'{DATA_ROOT}/{DATASET}'
if DATASET == 'mvtec_ad':
    p = kagglehub.dataset_download('ipythonx/mvtec-ad'); sh(f'rm -rf {dst} && ln -s {p} {dst}')
elif DATASET in SOURCES and not os.path.isdir(dst):
    url, name, marker = SOURCES[DATASET]; arc = f'{ARCH}/{name}'
    if not os.path.exists(arc):
        sh(f'wget -q -O "{arc}.part" "{url}" && mv "{arc}.part" "{arc}"')
    tmp = f'/content/extract_{DATASET}'; os.makedirs(tmp, exist_ok=True)
    sh(f'tar -xf "{arc}" -C {tmp}' if name.endswith('.tar') else f'unzip -q -o "{arc}" -d {tmp}')
    hit = [os.path.dirname(p) for p in glob.glob(f'{tmp}/**/{marker}', recursive=True)]
    sh(f'ln -s {sorted(hit, key=len)[0]} {dst}')   # thư mục chứa marker = gốc của bộ dữ liệu
elif DATASET == 'mvtec_ad2' and not os.path.isdir(dst):
    # mỗi loại một file tar trên Drive (do notebook 03 tạo); chỉ giải nén loại cần dùng
    os.makedirs(dst, exist_ok=True)
    want = CATEGORIES.split() or [os.path.basename(t)[:-4] for t in glob.glob(f'{ARCH}/mvtec_ad2/*.tar')]
    for c in want:
        sh(f'tar -xf "{ARCH}/mvtec_ad2/{c}.tar" -C {dst}')
if MODEL == 'efficient_ad':
    sh(f'[ -d {DATA_ROOT}/imagenette/train ] || (wget -q https://s3.amazonaws.com/fast-ai-imageclas/imagenette2.tgz '
       f'-O /content/imagenette2.tgz && mkdir -p {DATA_ROOT}/imagenette && '
       f'tar -xzf /content/imagenette2.tgz -C {DATA_ROOT}/imagenette --strip-components=1)')
print(sorted(os.listdir(dst))[:20])
"""),
    ("code", """
# 3. Manifest chia dữ liệu (chỉ tạo nếu chưa có trên Drive, để ba mô hình dùng chung một cách chia)
%cd {CODE}
if not glob.glob(f'{DRIVE}/splits/{DATASET}/*.json'):
    !python scripts/make_splits.py --dataset {DATASET} --data-root {DATA_ROOT}
print(len(glob.glob(f'{DRIVE}/splits/{DATASET}/*.json')), 'manifest')
"""),
    ("code", """
# 4. Huấn luyện + trích điểm. Loại nào đã có file điểm sẽ được bỏ qua (chạy lại được sau khi bị ngắt).
cats = f'--categories {CATEGORIES}' if CATEGORIES else ''
!python -W ignore scripts/extract_scores.py --dataset {DATASET} --model {MODEL} --data-root {DATA_ROOT} {cats} --num-workers 2 2>&1 | grep -E "xong|bỏ qua|Error|error"
"""),
]


FETCH_DATASETS = [
    ("markdown", """
# 03 · Đưa bộ dữ liệu lên Google Drive (chạy trên runtime CPU, không tốn GPU)

Tải trên đám mây (Colab ↔ Kaggle/S3) rồi ghi vào `MyDrive/DATN/archives/`, không qua máy cá nhân.
* MVTec AD 2: mỗi loại một file `.tar`, bỏ `test_private*` (không có nhãn nên không dùng).
* VisA, KolektorSDD2: giữ nguyên file nén gốc.
Chạy lại an toàn: file nào đã có trên Drive sẽ được bỏ qua. Mọi bộ đều theo giấy phép CC BY-NC-SA 4.0.
"""),
    ("code", """
from google.colab import drive
drive.mount('/content/drive')
import os, subprocess, kagglehub
ARCH = '/content/drive/MyDrive/DATN/archives'
os.makedirs(f'{ARCH}/mvtec_ad2', exist_ok=True)
def sh(c): print('+', c, flush=True); subprocess.run(c, shell=True, check=True)

# VisA, KolektorSDD2: tải thẳng vào Drive
for url, name in [('https://amazon-visual-anomaly.s3.us-west-2.amazonaws.com/VisA_20220922.tar', 'VisA_20220922.tar'),
                  ('https://data.vicos.si/datasets/KSDD/KolektorSDD2.zip', 'KolektorSDD2.zip')]:
    if not os.path.exists(f'{ARCH}/{name}'):
        sh(f'wget -q -O /content/{name} "{url}" && cp /content/{name} "{ARCH}/{name}.part" && mv "{ARCH}/{name}.part" "{ARCH}/{name}" && rm /content/{name}')
print(os.listdir(ARCH))
"""),
    ("code", """
# MVTec AD 2 (mirror Kaggle 32.7 GB): đóng gói từng loại, bỏ test_private*
p = kagglehub.dataset_download('zaidenthiha/mvtec-ad-2-dataset')
root = os.path.join(p, 'mvtec_ad_2') if os.path.isdir(os.path.join(p, 'mvtec_ad_2')) else p
for cat in sorted(d for d in os.listdir(root) if os.path.isdir(os.path.join(root, d))):
    dst = f'{ARCH}/mvtec_ad2/{cat}.tar'
    if os.path.exists(dst):
        print('đã có', dst); continue
    sh(f'tar -cf /content/{cat}.tar -C {root} --exclude="{cat}/test_private*" {cat} '
       f'&& cp /content/{cat}.tar "{dst}.part" && mv "{dst}.part" "{dst}" && rm /content/{cat}.tar')
sh(f'ls -la {ARCH}/mvtec_ad2')
"""),
]


JOB_QUEUE = [
    ("markdown", """
# 04 · Hàng việc GPU: chạy lần lượt nhiều (mô hình, bộ dữ liệu) trong một phiên

Sửa `JOBS` ở ô 1 rồi Runtime → Run all. Mỗi job: chuẩn bị dữ liệu từ Drive (giải nén ra ổ của Colab) →
tạo manifest nếu chưa có → huấn luyện + trích điểm. Loại nào đã có file điểm trên Drive sẽ được bỏ qua,
nên chạy lại sau khi bị ngắt chỉ tiếp tục phần còn thiếu. Log từng job ghi vào `MyDrive/DATN/logs/`.
"""),
    ("code", """
# 1. Hàng việc theo thứ tự ưu tiên: mô hình nhanh trước, EfficientAD (~40 phút/loại) sau
JOBS = [
    ('fastflow', 'mvtec_ad'), ('patchcore', 'ksdd2'), ('fastflow', 'ksdd2'),
    ('patchcore', 'visa'), ('fastflow', 'visa'), ('patchcore', 'mvtec_ad2'), ('fastflow', 'mvtec_ad2'),
    ('efficient_ad', 'mvtec_ad'),
]
from google.colab import drive
drive.mount('/content/drive')
import os, glob, shutil, subprocess, time
DRIVE = '/content/drive/MyDrive/DATN'; DATA = '/content/data'; ARCH = f'{DRIVE}/archives'; CODE = '/content/code'
os.environ['DATN_OUTPUT_ROOT'] = DRIVE
os.makedirs(DATA, exist_ok=True); os.makedirs(f'{DRIVE}/logs', exist_ok=True)
shutil.rmtree(CODE, ignore_errors=True); shutil.copytree(f'{DRIVE}/code', CODE)
def sh(c, log=None):
    print('+', c, flush=True)
    if log:
        c = f'({c}) >> "{log}" 2>&1'
    return subprocess.run(c, shell=True).returncode
sh('pip -q install anomalib==2.7.1')
"""),
    ("code", """
# 2. Chuẩn bị dữ liệu cho từng bộ (chỉ làm một lần mỗi phiên)
import kagglehub
def prepare(ds):
    dst = f'{DATA}/{ds}'
    if os.path.exists(dst):
        return dst
    if ds == 'mvtec_ad':
        os.symlink(kagglehub.dataset_download('ipythonx/mvtec-ad'), dst)
    elif ds in ('visa', 'ksdd2'):
        arc = {'visa': 'VisA_20220922.tar', 'ksdd2': 'KolektorSDD2.zip'}[ds]
        marker = {'visa': 'split_csv', 'ksdd2': 'train'}[ds]
        tmp = f'/content/extract_{ds}'; os.makedirs(tmp, exist_ok=True)
        sh(f'tar -xf "{ARCH}/{arc}" -C {tmp}' if arc.endswith('.tar') else f'unzip -q -o "{ARCH}/{arc}" -d {tmp}')
        hit = sorted((os.path.dirname(p) for p in glob.glob(f'{tmp}/**/{marker}', recursive=True)), key=len)
        os.symlink(hit[0], dst)
    elif ds == 'mvtec_ad2':
        os.makedirs(dst)
        for t in sorted(glob.glob(f'{ARCH}/mvtec_ad2/*.tar')):
            sh(f'tar -xf "{t}" -C {dst}')
    return dst
def need_imagenette():
    sh(f'[ -d {DATA}/imagenette/train ] || (wget -q https://s3.amazonaws.com/fast-ai-imageclas/imagenette2.tgz '
       f'-O /content/inet.tgz && mkdir -p {DATA}/imagenette && tar -xzf /content/inet.tgz -C {DATA}/imagenette --strip-components=1)')
"""),
    ("code", """
# 3. Chạy hàng việc
os.chdir(CODE)
for model, ds in JOBS:
    t0 = time.time(); log = f'{DRIVE}/logs/{model}_{ds}.log'
    print(f'===== {model} × {ds} =====', flush=True)
    prepare(ds)
    if model == 'efficient_ad':
        need_imagenette()
    if not glob.glob(f'{DRIVE}/splits/{ds}/*.json'):
        sh(f'python scripts/make_splits.py --dataset {ds} --data-root {DATA}', log)
    rc = sh(f'python -W ignore scripts/extract_scores.py --dataset {ds} --model {model} --data-root {DATA} --num-workers 2', log)
    n = len(glob.glob(f'{DRIVE}/scores/{ds}/{model}/*.npz'))
    print(f'-> mã thoát {rc}, {n} file điểm, {(time.time() - t0) / 60:.0f} phút', flush=True)
    sh(f'grep -E "xong|Error|Traceback" "{log}" | tail -5')
"""),
]


if __name__ == "__main__":
    for name, cells in [("01_patchcore_mvtec.ipynb", PATCHCORE_MVTEC), ("02_train_models.ipynb", ENGINE_MODELS),
                        ("03_fetch_datasets.ipynb", FETCH_DATASETS), ("04_job_queue.ipynb", JOB_QUEUE)]:
        path = HERE / name
        path.write_text(json.dumps(nb(cells), ensure_ascii=False, indent=1), encoding="utf-8")
        print("wrote", path)
