# Số liệu, hình và ảnh chụp cho báo cáo môn Học sâu

Sinh bởi `python scripts/report_assets.py` (chỉ đọc điểm/bản đồ đã lưu, không huấn luyện lại) và ảnh chụp demo AnomalyLab.
Bảng ensemble chính (trọng số 0,6/0,3/0,1, 30 lần tách, so sánh các cách gộp, MVTec AD 2 theo điều kiện chụp):
`results/report_numbers/ensemble.md`. Kết quả từng mô hình, ngưỡng, lệch phân phối: `results/report_numbers/<bộ dữ liệu>_<mô hình>.md`.

## Ánh xạ mục lục báo cáo → tệp

| Mục | Nội dung | Bảng / số liệu | Hình |
|---|---|---|---|
| 2.2, 3.1.1 | Dữ liệu và cách tách fit/hiệu chỉnh/test | §Thống kê dữ liệu; `dataset_stats_per_category.csv` | – |
| 2.3, 3.2 | Mô hình thành phần: AUROC, P-AUROC, AUPRO, thời gian GPU; bộ nhớ PatchCore | §Kết quả các mô hình thành phần; `component_models.csv`, `patchcore_memory_bank.csv` | – |
| 2.4, 3.4.2 | Trọng số ensemble, kiểm chứng giữ lại bộ dữ liệu | §Ảnh hưởng của trọng số; `weight_grid.csv`; `results/report_numbers/ensemble.md` (trọng số LODO) | `figures/ensemble_weight_surface.png` |
| 2.5, 3.4.3, 3.4.4 | Phương pháp đặt ngưỡng cho điểm ensemble, theo số ảnh hiệu chỉnh | §Phương pháp đặt ngưỡng; `ensemble_threshold_methods_summary.csv` | `figures/ensemble_threshold_methods_vs_n.png` |
| 2.6.2 | Gộp bản đồ và khoanh vùng | §Định vị lỗi cấp điểm ảnh; `pixel_level.csv` | `figures/qualitative_heatmaps.png` |
| 3.3.1 | AUROC ảnh ensemble vs từng mô hình | `results/report_numbers/ensemble.md`; §Ensemble theo từng loại | `figures/ensemble_auroc_by_dataset.png` |
| 3.3.2 | Báo nhầm/bỏ sót tại ngưỡng conformal | `results/report_numbers/ensemble.md` | `figures/ensemble_fpr_conformal_by_dataset.png` |
| 3.3.3 | Bỏ sót tại cùng mức báo nhầm 5% | `results/report_numbers/ensemble.md` | `figures/ensemble_miss_at_fpr5_by_dataset.png` |
| 3.3.4 | Theo loại sản phẩm, ca dự đoán sai | §Ensemble theo từng loại; §Phân tích ca sai; `error_analysis_by_defect.csv` | `figures/ensemble_delta_per_category_mvtec_ad.png`, `screenshots/inspect_pcb1_miss.png` |
| 3.4.1 | So sánh cách gộp (trọng số, đều, max, thứ hạng) | `results/report_numbers/ensemble.md` | – |
| 3.5.1–3.5.2 | VisA, KolektorSDD2 | `results/report_numbers/ensemble.md`; §Ensemble theo từng loại | `figures/ensemble_delta_per_category_visa.png` |
| 3.5.3 | MVTec AD 2 theo điều kiện chụp | `results/report_numbers/ensemble.md`; `results/ensemble/mvtec_ad2_conditions.csv` | `figures/mvtec_ad2_fpr_by_condition.png` |
| 3.5.4 | Hiệu chỉnh lại ngưỡng khi phân phối thay đổi | có sẵn cho mô hình đơn: `results/analysis/stream_recal_*.csv`, `shift_monitor_*.csv` | – |
| 3.6 | Thời gian suy luận GPU, độ trễ CPU của ứng dụng | §Thời gian huấn luyện và suy luận; §Độ trễ CPU; `latency_cpu_samples.csv` | `figures/latency_cpu.png` |
| 3.7.1 | Ổn định qua các lần tách | §Độ ổn định; `stability_over_splits.csv` | – |
| 3.7.2 | Tái lập | lệnh: `python scripts/ensemble_eval.py`, `python scripts/report_assets.py`; kết quả suy luận lặp lại giống hệt (đã kiểm chứng 6 lần chạy / 2 tiến trình) | – |
| 3.8 | Demo | – | `screenshots/inspect_pcb2.png`, `inspect_transistor.png`, `inspect_pcb1_miss.png`, `compare_pcb1.png`, `compare_capsule.png`, `settings.png`, `benchmark.png`, `calibrate.png`, `report.png` |

## Điểm cần lưu ý khi viết

- **Độ trễ ensemble trên VisA vượt mục tiêu 2 s/ảnh**: trung vị 2.084 ms, p95 2.202 ms (CPU máy thử). MVTec AD đạt (trung vị 1.436 ms). Ghi rõ là giới hạn; hướng xử lý: chạy 3 mô hình song song hoặc thu nhỏ bộ nhớ PatchCore (VisA 32–65 nghìn vector).
- **Báo nhầm trên MVTec AD vượt 5% với mọi mô hình** (ensemble 10,0%, PatchCore 8,9% tại conformal) do lệch phân phối train/test; trên VisA và KolektorSDD2 đạt (4,6–4,9%).
- **Ensemble cải thiện cả định vị lỗi** trên MVTec AD (AUPRO 92,8% → 94,4%) và VisA (85,8% → 89,3%); KolektorSDD2 và MVTec AD 2 kém PatchCore một chút.
- Cột n = 50 trong bảng ngưỡng theo n chỉ gồm các loại có ≥ 50 ảnh giữ lại nên tập loại khác cột 30/“tất cả”; không so trực tiếp.
- Nhãn kiểu lỗi của VisA trong điểm đã lưu chỉ là “anomaly”; kiểu lỗi chi tiết nằm ở `image_anno.csv` của bộ dữ liệu.
- Bộ trọng số “tốt nhất” ở bảng trọng số chọn bằng nhãn test, chỉ để minh họa bề mặt; trọng số dùng thật chọn leave-one-dataset-out.

## Thống kê dữ liệu và cách tách

| Bộ dữ liệu | Số loại | Ảnh huấn luyện (bình thường) | Ảnh hiệu chỉnh (bình thường) | Ảnh test bình thường | Ảnh test lỗi |
|---|---|---|---|---|---|
| MVTec AD | 15 | 2533 | 1096 | 467 | 1258 |
| VisA | 12 | 6058 | 2601 | 962 | 1200 |
| KolektorSDD2 | 1 | 1459 | 626 | 894 | 110 |
| MVTec AD 2 | 8 | 2528 | 302 | 379 | 705 |

Chi tiết từng loại: `dataset_stats_per_category.csv`. Ảnh hiệu chỉnh tách từ ảnh bình thường của tập train (30%, tối thiểu 20 ảnh) trước khi huấn luyện; ảnh test không dùng để hiệu chỉnh.


## Kết quả các mô hình thành phần (điểm đã lưu)

| Bộ dữ liệu | Mô hình | Số loại | AUROC ảnh | P-AUROC | AUPRO |
|---|---|---|---|---|---|
| MVTec AD | EfficientAD | 15 | 94.99% | 94.25% | 86.66% |
| MVTec AD | FastFlow | 15 | 92.89% | 96.82% | 87.91% |
| MVTec AD | PatchCore | 15 | 98.00% | 97.95% | 92.80% |
| VisA | EfficientAD | 12 | 88.15% | 96.22% | 76.27% |
| VisA | FastFlow | 12 | 88.72% | 96.89% | 80.20% |
| VisA | PatchCore | 12 | 90.06% | 98.04% | 85.83% |
| KolektorSDD2 | EfficientAD | 1 | 94.81% | 83.12% | 70.35% |
| KolektorSDD2 | FastFlow | 1 | 94.41% | 97.37% | 92.81% |
| KolektorSDD2 | PatchCore | 1 | 96.85% | 98.78% | 94.69% |
| MVTec AD 2 | EfficientAD | 8 | 62.76% | 73.99% | 29.34% |
| MVTec AD 2 | FastFlow | 8 | 55.88% | 71.19% | 23.85% |
| MVTec AD 2 | PatchCore | 8 | 66.87% | 84.78% | 45.14% |

### Thời gian huấn luyện và suy luận (GPU)

| Bộ dữ liệu | Mô hình | Huấn luyện TB (phút/loại) | Suy luận GPU T4 (ms/ảnh) |
|---|---|---|---|
| MVTec AD | EfficientAD | 28.5 | 66.9 |
| MVTec AD | FastFlow | 7.1 | 44.6 |
| MVTec AD | PatchCore | 1.0 | 59.2 |
| VisA | EfficientAD | 38.1 | 24.2 |
| VisA | FastFlow | 9.3 | 17.5 |
| VisA | PatchCore | 8.1 | 63.8 |
| KolektorSDD2 | EfficientAD | 39.6 | 22.0 |
| KolektorSDD2 | FastFlow | 10.3 | 4.8 |
| KolektorSDD2 | PatchCore | 15.4 | 90.7 |
| MVTec AD 2 | EfficientAD | 45.4 | 179.8 |
| MVTec AD 2 | FastFlow | 33.9 | 198.3 |
| MVTec AD 2 | PatchCore | 4.1 | 173.4 |


### Bộ nhớ đặc trưng PatchCore (coreset 10%, WideResNet-50 layer2+3)

| Bộ dữ liệu | Số loại | Bộ nhớ nhỏ nhất (vector) | Lớn nhất | Chiều đặc trưng | Checkpoint TB (MB) |
|---|---|---|---|---|---|
| MVTec AD | 15 | 4096 | 27955 | 1536 | 196 |
| VisA | 12 | 32256 | 64819 | 1536 | 398 |
| KolektorSDD2 | 1 | 71680 | 71680 | 1536 | 515 |
| MVTec AD 2 | 8 | 14028 | 44236 | 1536 | 285 |


## Ensemble theo từng loại sản phẩm

### MVTec AD: AUROC ảnh theo loại (TB 30 lần tách)

| Loại | PatchCore | EfficientAD | FastFlow | Ensemble |
|---|---|---|---|---|
| bottle | 1.000 | 1.000 | 1.000 | 1.000 |
| cable | 0.983 | 0.929 | 0.920 | 0.989 |
| capsule | 0.995 | 0.761 | 0.920 | 0.971 |
| carpet | 0.986 | 0.998 | 0.962 | 0.995 |
| grid | 0.983 | 0.998 | 0.983 | 0.993 |
| hazelnut | 1.000 | 0.893 | 0.809 | 1.000 |
| leather | 1.000 | 0.967 | 1.000 | 1.000 |
| metal_nut | 0.995 | 0.982 | 0.968 | 0.998 |
| pill | 0.950 | 0.966 | 0.928 | 0.977 |
| screw | 0.934 | 0.896 | 0.737 | 0.943 |
| tile | 1.000 | 1.000 | 0.968 | 1.000 |
| toothbrush | 0.917 | 0.997 | 0.839 | 0.936 |
| transistor | 0.993 | 0.907 | 0.959 | 0.972 |
| wood | 0.988 | 0.986 | 0.982 | 0.997 |
| zipper | 0.976 | 0.967 | 0.957 | 0.983 |

### VisA: AUROC ảnh theo loại (TB 30 lần tách)

| Loại | PatchCore | EfficientAD | FastFlow | Ensemble |
|---|---|---|---|---|
| candle | 0.975 | 0.778 | 0.969 | 0.961 |
| capsules | 0.738 | 0.714 | 0.776 | 0.751 |
| cashew | 0.953 | 0.899 | 0.884 | 0.961 |
| chewinggum | 0.992 | 0.940 | 0.989 | 0.989 |
| fryum | 0.955 | 0.888 | 0.943 | 0.965 |
| macaroni1 | 0.819 | 0.918 | 0.885 | 0.932 |
| macaroni2 | 0.643 | 0.734 | 0.706 | 0.717 |
| pcb1 | 0.926 | 0.906 | 0.866 | 0.964 |
| pcb2 | 0.913 | 0.961 | 0.863 | 0.967 |
| pcb3 | 0.919 | 0.957 | 0.858 | 0.971 |
| pcb4 | 0.982 | 0.983 | 0.953 | 0.985 |
| pipe_fryum | 0.993 | 0.899 | 0.954 | 0.995 |

### KolektorSDD2: AUROC ảnh theo loại (TB 30 lần tách)

| Loại | PatchCore | EfficientAD | FastFlow | Ensemble |
|---|---|---|---|---|
| ksdd2 | 0.968 | 0.948 | 0.944 | 0.974 |

### MVTec AD 2: AUROC ảnh theo loại (TB 30 lần tách)

| Loại | PatchCore | EfficientAD | FastFlow | Ensemble |
|---|---|---|---|---|
| can | 0.464 | 0.495 | 0.534 | 0.506 |
| fabric | 0.671 | 0.565 | 0.624 | 0.589 |
| fruit_jelly | 0.781 | 0.683 | 0.521 | 0.848 |
| rice | 0.513 | 0.515 | 0.648 | 0.519 |
| sheet_metal | 0.702 | 0.633 | 0.514 | 0.660 |
| vial | 0.856 | 0.890 | 0.545 | 0.923 |
| wallplugs | 0.492 | 0.547 | 0.427 | 0.502 |
| walnuts | 0.870 | 0.694 | 0.656 | 0.813 |

Bỏ sót @FPR 5% theo loại: `ensemble_miss5_per_category_<bộ dữ liệu>.csv`.

## Độ ổn định qua các lần tách kho hiệu chỉnh (ngưỡng conformal, α = 5%)

| Bộ dữ liệu | Cách | Báo nhầm TB | Độ lệch chuẩn | Thấp nhất | Cao nhất | Bỏ sót TB | Độ lệch chuẩn bỏ sót | Độ lệch chuẩn bỏ sót @FPR5% |
|---|---|---|---|---|---|---|---|---|
| KolektorSDD2 | EfficientAD | 3.99% | 0.32% | 3.47% | 4.47% | 17.27% | 0.00% | 0.00% |
| KolektorSDD2 | Ensemble có trọng số | 4.57% | 0.71% | 3.36% | 6.71% | 11.06% | 0.79% | 0.70% |
| KolektorSDD2 | FastFlow | 4.66% | 0.75% | 3.36% | 7.16% | 20.12% | 1.19% | 0.00% |
| KolektorSDD2 | PatchCore | 3.59% | 0.60% | 2.80% | 5.26% | 14.52% | 0.84% | 0.00% |
| MVTec AD | EfficientAD | 8.83% | 1.17% | 7.07% | 13.70% | 21.70% | 0.96% | 0.00% |
| MVTec AD | Ensemble có trọng số | 10.01% | 1.24% | 8.35% | 13.28% | 7.84% | 1.15% | 0.77% |
| MVTec AD | FastFlow | 10.06% | 1.17% | 8.14% | 12.21% | 25.32% | 1.76% | 0.00% |
| MVTec AD | PatchCore | 8.86% | 1.09% | 6.85% | 11.13% | 8.71% | 0.99% | 0.00% |
| MVTec AD 2 | EfficientAD | 49.34% | 0.88% | 47.49% | 50.66% | 42.95% | 3.73% | 0.00% |
| MVTec AD 2 | Ensemble có trọng số | 44.46% | 2.45% | 39.31% | 48.02% | 41.31% | 2.93% | 0.56% |
| MVTec AD 2 | FastFlow | 33.77% | 2.59% | 31.13% | 42.74% | 59.49% | 2.99% | 0.00% |
| MVTec AD 2 | PatchCore | 11.95% | 1.17% | 10.29% | 13.98% | 68.97% | 2.18% | 0.00% |
| VisA | EfficientAD | 4.70% | 0.58% | 3.33% | 5.93% | 40.45% | 0.95% | 0.00% |
| VisA | Ensemble có trọng số | 4.86% | 0.30% | 4.26% | 5.51% | 26.04% | 1.25% | 0.38% |
| VisA | FastFlow | 5.92% | 0.38% | 5.30% | 6.65% | 37.24% | 1.04% | 0.00% |
| VisA | PatchCore | 4.39% | 0.41% | 3.53% | 5.30% | 33.36% | 0.68% | 0.00% |


## Phân tích ca sai (seed 0, ngưỡng conformal α = 5%)

12 nhóm lỗi bị ensemble bỏ sót nhiều nhất:

| Bộ dữ liệu | Loại | Kiểu lỗi | Số ảnh | Ensemble bỏ sót | PatchCore bỏ sót |
|---|---|---|---|---|---|
| VisA | macaroni2 | anomaly | 100 | 73 | 76 |
| VisA | capsules | anomaly | 100 | 54 | 58 |
| VisA | macaroni1 | anomaly | 100 | 35 | 67 |
| VisA | cashew | anomaly | 100 | 33 | 29 |
| VisA | fryum | anomaly | 100 | 32 | 43 |
| VisA | candle | anomaly | 100 | 24 | 20 |
| MVTec AD | screw | thread_side | 23 | 14 | 14 |
| VisA | pcb2 | anomaly | 100 | 12 | 33 |
| VisA | pcb3 | anomaly | 100 | 12 | 34 |
| MVTec AD | capsule | scratch | 23 | 10 | 11 |
| MVTec AD | screw | manipulated_front | 24 | 9 | 9 |
| VisA | pcb1 | anomaly | 100 | 9 | 27 |

Đầy đủ theo kiểu lỗi và số báo nhầm: `error_analysis_by_defect.csv`.


## Độ trễ suy luận trên CPU (ứng dụng, ảnh mẫu, đo thật lúc tính sẵn)

| Bộ dữ liệu | Mô hình | Số ảnh | Trung vị (ms) | p95 (ms) | Lớn nhất (ms) |
|---|---|---|---|---|---|
| MVTec AD | EfficientAD | 44 | 863 | 1,087 | 1,136 |
| MVTec AD | Ensemble | 44 | 1,436 | 1,700 | 1,782 |
| MVTec AD | FastFlow | 44 | 79 | 90 | 96 |
| MVTec AD | PatchCore | 44 | 451 | 516 | 538 |
| VisA | EfficientAD | 31 | 748 | 979 | 994 |
| VisA | Ensemble | 31 | 2,084 | 2,202 | 2,222 |
| VisA | FastFlow | 31 | 80 | 91 | 101 |
| VisA | PatchCore | 31 | 1,265 | 1,324 | 1,340 |

Đo trên máy thử (CPU, torch 4 luồng); không gồm thời gian nạp mô hình. Ensemble = chạy lần lượt 3 mô hình + gộp.

## Ảnh hưởng của trọng số (lưới bước 0,1; TB 10 lần tách)

| Bộ dữ liệu | Bộ trọng số tốt nhất theo AUROC (PC/EAD/FF) | AUROC | AUROC của 0,6/0,3/0,1 | AUROC chỉ PatchCore |
|---|---|---:|---:|---:|
| MVTec AD | 0.8/0.2/0.0 | 98.47% | 98.41% | 98.00% |
| VisA | 0.4/0.3/0.3 | 93.41% | 92.98% | 90.06% |
| KolektorSDD2 | 0.6/0.2/0.2 | 97.53% | 97.42% | 96.85% |
| MVTec AD 2 | 0.8/0.2/0.0 | 67.37% | 67.12% | 66.87% |

Bộ tốt nhất ở đây chọn BẰNG NHÃN test, chỉ để xem bề mặt; trọng số dùng thật chọn leave-one-dataset-out.


## Phương pháp đặt ngưỡng cho điểm ensemble (mục tiêu báo nhầm 5%)

Báo nhầm gộp khi dùng toàn bộ phần giữ lại của kho hiệu chỉnh:

| Phương pháp | MVTec AD | VisA | KolektorSDD2 | MVTec AD 2 |
|---|---|---|---|---|
| quantile | 13.92% | 5.28% | 5.25% | 49.08% |
| mean_ksigma | 14.20% | 4.92% | 6.01% | 49.02% |
| kde | 11.37% | 4.58% | 4.72% | 45.44% |
| evt | 17.74% | 4.78% | 5.19% | – |
| conformal | 8.95% | 4.85% | 4.68% | 44.37% |
| tolerance | 4.06% | 3.12% | 3.55% | – |
| normal_prediction | 13.81% | 4.86% | 5.97% | 47.78% |
| normal_tolerance | 11.56% | 4.47% | 5.31% | 43.98% |

MVTec AD, báo nhầm theo số ảnh hiệu chỉnh n (– = phương pháp không xác định được ngưỡng với n đó):

| Phương pháp | 10 | 20 | 30 | 50 | all |
|---|---|---|---|---|---|
| quantile | 19.70% | 17.47% | 15.12% | 18.65% | 13.92% |
| mean_ksigma | 17.49% | 15.78% | 14.73% | 20.00% | 14.20% |
| kde | 13.85% | 11.82% | 11.87% | 15.70% | 11.37% |
| evt | – | – | – | 17.54% | 17.74% |
| conformal | – | 9.52% | 6.68% | 11.74% | 8.95% |
| tolerance | – | – | – | 3.86% | 4.06% |
| normal_prediction | 14.63% | 14.70% | 14.09% | 19.28% | 13.81% |
| normal_tolerance | 10.32% | 11.03% | 11.38% | 15.56% | 11.56% |

Đủ FPR/FNR và tỉ lệ xác định: `ensemble_threshold_methods_summary.csv`.

## Định vị lỗi cấp điểm ảnh (mỗi bản đồ đưa về thang nền = 0, ngưỡng điểm ảnh = 1; gộp trọng số 0,6/0,3/0,1)

P-AUROC:

| Mô hình | MVTec AD | VisA | KolektorSDD2 | MVTec AD 2 |
|---|---|---|---|---|
| Ensemble | 98.45% | 98.75% | 98.27% | 82.94% |
| PatchCore | 97.95% | 98.04% | 98.78% | 84.78% |
| EfficientAD | 94.25% | 96.22% | 83.12% | 73.99% |
| FastFlow | 96.82% | 96.89% | 97.37% | 71.19% |

AUPRO (FPR ≤ 30%):

| Mô hình | MVTec AD | VisA | KolektorSDD2 | MVTec AD 2 |
|---|---|---|---|---|
| Ensemble | 94.35% | 89.34% | 93.60% | 42.81% |
| PatchCore | 92.80% | 85.83% | 94.69% | 45.14% |
| EfficientAD | 86.66% | 76.27% | 70.35% | 29.34% |
| FastFlow | 87.91% | 80.20% | 92.81% | 23.85% |
