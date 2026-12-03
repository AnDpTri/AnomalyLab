# Phát hiện bất thường trên sản phẩm công nghiệp sử dụng mô hình học sâu

Đồ án dùng PatchCore, EfficientAD và FastFlow để chấm điểm bất thường và định vị vùng lỗi trên ảnh sản phẩm công nghiệp. Trọng tâm là chọn ngưỡng quyết định chỉ từ điểm của ảnh bình thường trong tập hiệu chỉnh, với mục tiêu kiểm soát tỉ lệ báo động nhầm (FPR) ở mức 5%. Các thực nghiệm khảo sát ảnh hưởng của số ảnh hiệu chỉnh và sự thay đổi phân phối điểm đến FPR và tỉ lệ bỏ sót trên tập kiểm thử.

Bản công khai cho dự án Học sâu Nhóm 18 gồm mã nguồn, cấu hình, manifest, notebook và bảng kết quả. Ensemble gộp điểm của PatchCore, EfficientAD và FastFlow với trọng số 0,6 / 0,3 / 0,1. Xem [kết quả ensemble](results/report_numbers/ensemble.md).

Ảnh mẫu, bộ dữ liệu, checkpoint, gói mô hình và bản báo cáo Word được bàn giao riêng. Để suy luận, chuẩn bị dữ liệu và gói mô hình theo [hướng dẫn ứng dụng](docs/HUONG_DAN_UNG_DUNG.md).

## Luồng xử lý

```text
Pha GPU (Colab, Kaggle hoặc GPU trên máy)
  Chia dữ liệu → manifest fit / calib / test → huấn luyện trên fit
    → trích điểm thô và bản đồ bất thường cho calib, test → scores/<dataset>/<model>/*.npz

Pha CPU (máy cá nhân)
  Đọc tệp .npz → chọn ngưỡng từ điểm calib → đánh giá trên test
    → gộp thống kê theo bộ dữ liệu → sinh bảng, hình và báo cáo
```

Manifest JSON được tạo trước khi huấn luyện và dùng chung giữa các mô hình. Phần lớn bộ dữ liệu lấy ảnh bình thường từ tập huấn luyện để chia thành `fit` và `calib` theo seed trong cấu hình. MVTec AD 2 dùng `validation/good` làm kho hiệu chỉnh. Tệp điểm thô lưu theo `scores/<dataset>/<model>/`. Có thể đồng bộ riêng `scores/` từ Drive về máy để chạy pha CPU.

## Cấu trúc thư mục

| Đường dẫn | Nội dung |
| --- | --- |
| `src/datn/data/` | Lập chỉ mục ảnh và mặt nạ, tạo manifest chia dữ liệu. |
| `src/datn/models/` | Huấn luyện bằng anomalib và trích điểm thô, bản đồ bất thường. |
| `src/datn/scores.py` | Đọc, ghi tệp `.npz` dùng chung giữa hai pha. |
| `src/datn/thresholds/` | Các phương pháp chọn ngưỡng cố định và thích nghi. |
| `src/datn/eval/` | Chỉ số phát hiện, định vị và chất lượng ngưỡng. |
| `src/datn/experiments/` | Lấy mẫu hiệu chỉnh, chạy thực nghiệm và tính FPR gộp. |
| `src/datn/regions.py` | Tách và mô tả vùng lỗi từ bản đồ bất thường. |
| `src/datn/inference.py` | Nạp gói mô hình và suy luận trên ảnh mới. |
| `scripts/` | Các lệnh chia dữ liệu, chạy thực nghiệm, lập báo cáo và đóng gói. |
| `notebooks/` | Notebook chuẩn bị dữ liệu và chạy GPU, sinh từ `_build_notebooks.py`. |
| `configs/` | `experiment.yaml` chứa cấu hình dữ liệu, cách chia, mô hình và ngưỡng. |
| `splits/` | Manifest JSON theo bộ dữ liệu, loại sản phẩm và seed. |
| `results/` | Bảng kết quả, phân tích, hình và số liệu dùng trong báo cáo. |
| `app/` | Bàn kiểm định ảnh sản phẩm AnomalyLab. |
| `docs/` | Tài liệu hướng dẫn sử dụng ứng dụng. |
| `tests/` | Bộ kiểm thử pytest. |

## Dữ liệu

| Bộ dữ liệu | Nguồn tải | Giấy phép |
| --- | --- | --- |
| MVTec AD (`mvtec_ad`) | `kagglehub` tải bản sao Kaggle [ipythonx/mvtec-ad](https://www.kaggle.com/datasets/ipythonx/mvtec-ad). | [CC BY-NC-SA 4.0](https://www.mvtec.com/research-teaching/datasets/mvtec-ad) |
| MVTec AD 2 (`mvtec_ad2`) | Bản sao Kaggle [zaidenthiha/mvtec-ad-2-dataset](https://www.kaggle.com/datasets/zaidenthiha/mvtec-ad-2-dataset). | [CC BY-NC-SA 4.0](https://www.mvtec.com/research-teaching/datasets/mvtec-ad-2) |
| VisA (`visa`) | [VisA_20220922.tar trên Amazon S3](https://amazon-visual-anomaly.s3.us-west-2.amazonaws.com/VisA_20220922.tar). | [CC BY 4.0](https://registry.opendata.aws/visa/) |
| KolektorSDD2 (`ksdd2`) | [KolektorSDD2.zip từ ViCoS](https://data.vicos.si/datasets/KSDD/KolektorSDD2.zip). | [CC BY-NC-SA 4.0](https://www.vicos.si/resources/kolektorsdd2/) |

Google Drive lưu các tệp nén tại `MyDrive/DATN/archives/`, gồm `VisA_20220922.tar`, `KolektorSDD2.zip` và `mvtec_ad2/<loại>.tar`. Các gói MVTec AD 2 bỏ `test_private*`. MVTec AD được lấy trực tiếp từ Kaggle hoặc bộ nhớ đệm của `kagglehub` khi chuẩn bị phiên chạy. Dữ liệu ảnh, điểm thô, checkpoint và gói mô hình (`data/`, `scores/`, `checkpoints/`, `bundles/`) không đưa vào Git. Manifest trong `splits/` được lưu trong Git.

## Cài đặt và kiểm thử

Dùng Python 3.10 trở lên. Từ thư mục gốc của dự án, chạy trong PowerShell để cài phần phân tích CPU và kiểm thử.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
.\.venv\Scripts\python.exe -m pytest -q
```

Để huấn luyện trên máy có GPU NVIDIA và trình điều khiển tương thích CUDA 13.0, cài PyTorch bản `cu130` và anomalib. [Hướng dẫn cài PyTorch](https://pytorch.org/get-started/previous-versions/)

```powershell
.\.venv\Scripts\python.exe -m pip install torch torchvision --index-url https://download.pytorch.org/whl/cu130
.\.venv\Scripts\python.exe -m pip install "anomalib==2.7.1"
```

Trên Colab, notebook giữ bản PyTorch có sẵn trong runtime và cài `anomalib==2.7.1`. Để chạy ứng dụng trên CPU, dùng bản PyTorch CPU và cài nhóm phụ thuộc web theo [hướng dẫn ứng dụng](docs/HUONG_DAN_UNG_DUNG.md).

## Notebook

| Notebook | Cách dùng |
| --- | --- |
| [01_patchcore_mvtec.ipynb](notebooks/01_patchcore_mvtec.ipynb) | Chia dữ liệu, huấn luyện PatchCore trên MVTec AD và lưu điểm thô. |
| [02_train_models.ipynb](notebooks/02_train_models.ipynb) | Chạy một tổ hợp mô hình × bộ dữ liệu. Đặt `MODEL`, `DATASET` và tùy chọn `CATEGORIES`. |
| [03_fetch_datasets.ipynb](notebooks/03_fetch_datasets.ipynb) | Chạy trên Colab CPU để đưa VisA, KolektorSDD2 và MVTec AD 2 vào `MyDrive/DATN/archives/`. |
| [04_job_queue.ipynb](notebooks/04_job_queue.ipynb) | Chạy lần lượt nhiều tổ hợp trên một phiên Colab GPU theo danh sách `JOBS`. Bỏ qua loại đã có tệp điểm và ghi log vào `MyDrive/DATN/logs/`. |

Khi chạy trên Colab, đặt `src/`, `scripts/` và `configs/` trong `MyDrive/DATN/code/` rồi gắn Drive theo notebook. Các notebook huấn luyện ghi `splits/`, `scores/` và `checkpoints/` vào `MyDrive/DATN/`. Trên Kaggle, có thể dùng `scripts/kaggle_job.py` để gửi việc từ PowerShell.

## Các script

Chạy ví dụ từ thư mục gốc của dự án. Các lệnh Kaggle cần cài gói `kaggle` trong `.venv` và cấu hình token tại `~/.kaggle/access_token` hoặc biến môi trường `KAGGLE_API_TOKEN`. Theo đường dẫn trong script, `push-code` đọc manifest từ `G:/My Drive/DATN/splits/`, `pull` lưu kết quả về `G:/My Drive/DATN/` và `watch_jobs` theo dõi thư mục `scores/` ở đó. Dùng `--user` với `watch_jobs` để chỉ định tài khoản Kaggle.

| Script | Công dụng | Lệnh ví dụ (PowerShell) |
| --- | --- | --- |
| `make_splits.py` | Tạo manifest `fit`, `calib` và `test`. | `.\.venv\Scripts\python.exe scripts/make_splits.py --dataset mvtec_ad --data-root data` |
| `extract_scores.py` | Huấn luyện và lưu điểm thô, bản đồ bất thường và checkpoint theo loại. | `.\.venv\Scripts\python.exe scripts/extract_scores.py --dataset mvtec_ad --model patchcore --data-root data --categories bottle` |
| `kaggle_job.py` | Đưa mã nguồn và manifest lên Kaggle, gửi việc GPU, xem trạng thái và tải kết quả. | `.\.venv\Scripts\python.exe scripts/kaggle_job.py push-code`<br>`.\.venv\Scripts\python.exe scripts/kaggle_job.py run --model fastflow --dataset mvtec_ad --categories bottle`<br>`.\.venv\Scripts\python.exe scripts/kaggle_job.py status --model fastflow --dataset mvtec_ad`<br>`.\.venv\Scripts\python.exe scripts/kaggle_job.py pull --model fastflow --dataset mvtec_ad` |
| `watch_jobs.py` | Theo dõi trạng thái job Kaggle và số tệp điểm trên Drive. | `.\.venv\Scripts\python.exe scripts/watch_jobs.py --kernels datn-fastflow-mvtec-ad --timeout 7200` |
| `run_thresholds.py` | Chạy các phương pháp ngưỡng cố định từ điểm thô đã lưu. | `.\.venv\Scripts\python.exe scripts/run_thresholds.py --scores scores/mvtec_ad/patchcore` |
| `run_adaptive.py` | Kiểm chứng ngưỡng thích nghi bằng cách giữ riêng từng loại hoặc từng mô hình. | `.\.venv\Scripts\python.exe scripts/run_adaptive.py --scores scores/mvtec_ad/patchcore --group category` |
| `rerun_threshold_suite.py` | Chạy lại thực nghiệm ngưỡng cố định, thích nghi và tách biến cho một tổ hợp. | `.\.venv\Scripts\python.exe scripts/rerun_threshold_suite.py --dataset mvtec_ad --model patchcore` |
| `report_numbers.py` | Sinh số liệu chuẩn cho báo cáo từ điểm thô và bảng kết quả thực nghiệm ngưỡng. | `.\.venv\Scripts\python.exe scripts/report_numbers.py --dataset mvtec_ad --model patchcore` |
| `cross_model.py` | So sánh các mô hình trên cùng bộ dữ liệu và kiểm chứng giữ riêng từng mô hình. | `.\.venv\Scripts\python.exe scripts/cross_model.py --dataset mvtec_ad` |
| `cross_dataset_adaptive.py` | Học bộ dự đoán ngưỡng trên bộ nguồn và đánh giá trên bộ đích giữ riêng. | `.\.venv\Scripts\python.exe scripts/cross_dataset_adaptive.py --source mvtec_ad/patchcore mvtec_ad/fastflow --target mvtec_ad2/patchcore` |
| `stream_recalibration.py` | Mô phỏng hiệu chỉnh lại ngưỡng từ dòng ảnh vận hành không nhãn. | `.\.venv\Scripts\python.exe scripts/stream_recalibration.py --scores scores/mvtec_ad/patchcore` |
| `eval_regions.py` | Đánh giá vùng lỗi từ bản đồ bất thường và mặt nạ kiểm thử. | `.\.venv\Scripts\python.exe scripts/eval_regions.py --scores scores/mvtec_ad/patchcore` |
| `detection_table.py` | Lập bảng AUROC cấp ảnh, AUROC điểm ảnh và AUPRO. | `.\.venv\Scripts\python.exe scripts/detection_table.py --dataset mvtec_ad` |
| `make_figures.py` | Vẽ hình báo cáo từ bảng kết quả. | `.\.venv\Scripts\python.exe scripts/make_figures.py --dataset mvtec_ad --model patchcore` |
| `make_bundles.py` | Đóng gói checkpoint và thống kê hiệu chỉnh cho ứng dụng. | `.\.venv\Scripts\python.exe scripts/make_bundles.py --source "G:/My Drive/DATN" --dataset mvtec_ad --model patchcore` |
| `test_app.py` | Kiểm thử suy luận đầu cuối, độ trễ CPU và độ khớp điểm trên ảnh kiểm thử của một loại. | `.\.venv\Scripts\python.exe scripts/test_app.py --bundle bundles/mvtec_ad_patchcore_carpet --data data/mvtec_ad --scores scores/mvtec_ad/patchcore` |
| `summarize_thresholds.py` | Lập bảng ghép cặp trên các loại có ngưỡng xác định cho mọi phương pháp được so sánh. | `.\.venv\Scripts\python.exe scripts/summarize_thresholds.py results/thresholds/mvtec_ad_patchcore results/adaptive/mvtec_ad_patchcore/category` |

## Ghi chú phương pháp

- Ảnh được báo bất thường khi `score > t`. Ngưỡng của nhóm đánh giá được tính từ ảnh bình thường trong `calib`. Với phương pháp thích nghi, nhãn dùng để huấn luyện bộ dự đoán hệ số chỉ đến từ các nhóm xây dựng.
- Tại α = 5%, conformal cần ít nhất 19 ảnh hiệu chỉnh. Giới hạn dung sai Wilks với độ tin cậy 90% cần ít nhất 45 ảnh. EVT cần ít nhất 10 điểm vượt ngưỡng đuôi. Thực nghiệm ghi ngưỡng là **không xác định** nếu thiếu mẫu.
- Ngưỡng tham chiếu `oracle_f1` và `oracle_fpr@α` dùng nhãn kiểm thử và chỉ phục vụ so sánh.
- FPR gộp theo bộ dữ liệu bằng cách cộng FP và TN qua các loại sản phẩm, rồi tính `FP / (FP + TN)` trên các tổng đó.

## Báo cáo và nguồn số liệu

Lấy số liệu chính thức của báo cáo từ [results/report_numbers/](results/report_numbers/) (`*.md`). Với từng tổ hợp, chạy `rerun_threshold_suite.py` trước `report_numbers.py`. [Nhật ký thực nghiệm](results/FINDINGS.md) ghi các phát hiện, tệp nguồn và lệnh tái lập.

## Ứng dụng

AnomalyLab chạy trên CPU để kiểm tra cả lô ảnh, soi vùng lỗi, so sánh ba mô hình và phát lại các thí nghiệm hiệu chỉnh ngưỡng. Xem cách cài phụ thuộc, chuẩn bị `bundles/` và kiểm tra ảnh trong [Hướng dẫn sử dụng ứng dụng](docs/HUONG_DAN_UNG_DUNG.md).

```powershell
.\.venv\Scripts\python.exe app/app.py
```

Mở [giao diện trên máy](http://127.0.0.1:7860) sau khi ứng dụng khởi động.
