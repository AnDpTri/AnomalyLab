# Số liệu báo cáo: visa × efficient_ad (α = 5%)

AUROC cấp ảnh TB: 88.2% (12 loại)

## Lệch phân phối (Mann–Whitney một phía, Holm)

| Loại | P(test > calib) | p | p Holm |
|---|---|---|---|
| pcb1 | 0.59 | 0.0044 | 0.0529 |
| fryum | 0.57 | 0.0590 | 0.6365 |
| pcb3 | 0.55 | 0.0579 | 0.6365 |
| pcb2 | 0.55 | 0.0776 | 0.6988 |
| macaroni2 | 0.50 | 0.4449 | 1.0000 |
| macaroni1 | 0.50 | 0.5564 | 1.0000 |
| candle | 0.49 | 0.6338 | 1.0000 |
| chewinggum | 0.48 | 0.6352 | 1.0000 |
| pcb4 | 0.48 | 0.7508 | 1.0000 |
| capsules | 0.47 | 0.7627 | 1.0000 |
| cashew | 0.42 | 0.9482 | 1.0000 |
| pipe_fryum | 0.41 | 0.9667 | 1.0000 |

Lệch có ý nghĩa: không; Spearman(lệch, AUROC) ρ = 0.16, p = 0.62

## FPR gộp: mọi phương pháp

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| adaptive_gbr | 5.4 (7.6) /12 | 5.2 (7.0) /12 | 5.5 (6.6) /12 | 5.2 (6.1) /12 | 5.3 (5.3) /12 |
| adaptive_huber | 7.4 (10.6) /12 | 7.0 (9.7) /12 | 8.2 (11.9) /12 | 8.9 (11.8) /12 | 8.3 (8.3) /12 |
| adaptive_n_only | 6.6 (9.3) /12 | 5.6 (7.1) /12 | 5.5 (6.5) /12 | 5.7 (6.9) /12 | 8.6 (8.6) /12 |
| adaptive_ridge | 6.0 (8.7) /12 | 6.6 (10.2) /12 | 8.6 (11.7) /12 | 11.3 (15.1) /12 | 10.3 (10.3) /12 |
| adaptive_ridge_clip | 6.9 (9.6) /12 | 6.6 (10.2) /12 | 8.0 (11.2) /12 | 9.2 (12.1) /12 | 10.1 (10.1) /12 |
| adaptive_shape_only | 7.2 (10.4) /12 | 7.1 (10.4) /12 | 8.4 (11.8) /12 | 9.8 (12.1) /12 | 10.4 (10.4) /12 |
| conformal | – | 4.7 (7.6) /12 | 3.1 (4.5) /12 | 3.7 (5.1) /12 | 4.8 (4.8) /12 |
| evt | – | – | – | 5.8 (7.1) /12 | 5.5 (5.5) /12 |
| k_const | 10.0 (12.6) /12 | 7.3 (9.4) /12 | 6.4 (7.6) /12 | 5.5 (6.5) /12 | 3.4 (3.4) /12 |
| kde | 8.7 (11.2) /12 | 5.6 (8.2) /12 | 5.6 (7.5) /12 | 5.1 (6.7) /12 | 5.1 (5.1) /12 |
| mean_ksigma | 11.3 (14.3) /12 | 8.2 (11.3) /12 | 7.7 (9.7) /12 | 6.7 (8.3) /12 | 4.7 (4.7) /12 |
| normal_prediction | 9.7 (12.1) /12 | 7.5 (10.6) /12 | 7.2 (9.1) /12 | 6.5 (8.2) /12 | 4.7 (4.7) /12 |
| normal_tolerance | 6.8 (9.1) /12 | 5.6 (8.0) /12 | 5.5 (7.4) /12 | 5.2 (6.6) /12 | 3.7 (3.7) /12 |
| quantile | 12.1 (15.6) /12 | 8.6 (11.5) /12 | 7.7 (9.3) /12 | 6.7 (8.3) /12 | 5.9 (5.9) /12 |
| tolerance | – | – | – | 1.8 (2.8) /12 | 2.7 (2.7) /12 |

Ô: FPR gộp TB (phân vị 90% qua lần lặp) /số loại tham gia.

## FNR gộp

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| adaptive_gbr | 42.4 | 41.5 | 41.1 | 40.4 | 39.4 |
| adaptive_huber | 38.4 | 38.4 | 37.5 | 36.0 | 38.5 |
| adaptive_n_only | 41.7 | 43.5 | 42.9 | 43.0 | 35.2 |
| adaptive_ridge | 41.5 | 39.9 | 37.8 | 34.8 | 40.1 |
| adaptive_ridge_clip | 39.4 | 39.1 | 37.8 | 36.0 | 38.2 |
| adaptive_shape_only | 38.7 | 38.8 | 37.7 | 35.9 | 38.3 |
| conformal | – | 48.0 | 52.9 | 45.9 | 41.0 |
| evt | – | – | – | 39.3 | 39.2 |
| k_const | 35.6 | 39.8 | 40.9 | 43.6 | 46.5 |
| kde | 39.1 | 43.6 | 41.1 | 41.3 | 40.5 |
| mean_ksigma | 34.0 | 37.6 | 38.0 | 39.9 | 43.7 |
| normal_prediction | 36.4 | 38.8 | 38.9 | 40.4 | 43.8 |
| normal_tolerance | 41.5 | 42.9 | 42.3 | 43.3 | 45.3 |
| quantile | 33.4 | 35.2 | 35.7 | 36.9 | 38.2 |
| tolerance | – | – | – | 59.1 | 46.1 |

## Bootstrap 95% theo loại (FPR gộp)

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| quantile | 12.1 [9.3; 14.9] | 8.6 [6.7; 10.7] | 7.7 [5.9; 9.6] | 6.7 [4.7; 9.0] | 5.9 [3.6; 8.5] |
| mean_ksigma | 11.3 [8.6; 13.8] | 8.2 [6.6; 10.0] | 7.7 [6.0; 9.3] | 6.7 [4.6; 8.9] | 4.7 [2.5; 7.1] |
| kde | 8.7 [6.4; 11.0] | 5.6 [4.2; 7.0] | 5.6 [4.2; 7.1] | 5.1 [3.3; 7.0] | 5.1 [3.1; 7.2] |
| evt | – | – | – | 5.8 [3.8; 8.1] | 5.5 [3.5; 7.8] |
| conformal | – | 4.7 [3.6; 5.9] | 3.1 [2.3; 3.9] | 3.7 [2.4; 5.1] | 4.8 [3.0; 6.6] |
| tolerance | – | – | – | 1.8 [1.0; 2.6] | 2.7 [1.8; 3.5] |
| normal_prediction | 9.7 [7.2; 12.0] | 7.5 [5.9; 9.2] | 7.2 [5.5; 8.8] | 6.5 [4.4; 8.6] | 4.7 [2.5; 7.1] |
| normal_tolerance | 6.8 [5.0; 8.7] | 5.6 [4.3; 6.9] | 5.5 [4.2; 6.8] | 5.2 [3.5; 7.1] | 3.7 [2.0; 5.8] |
| k_const | 10.0 [7.6; 12.6] | 7.3 [5.5; 9.3] | 6.4 [4.2; 8.7] | 5.5 [3.6; 7.3] | 3.4 [1.8; 5.2] |
| adaptive_n_only | 6.6 [4.9; 8.8] | 5.6 [4.2; 7.1] | 5.5 [3.6; 7.5] | 5.7 [3.9; 7.7] | 8.6 [5.0; 12.4] |
| adaptive_shape_only | 7.2 [5.3; 9.0] | 7.1 [4.7; 9.6] | 8.4 [4.5; 14.6] | 9.8 [4.8; 18.2] | 10.4 [4.0; 22.5] |
| adaptive_ridge | 6.0 [4.3; 7.6] | 6.6 [4.3; 8.9] | 8.6 [4.6; 14.9] | 11.3 [5.5; 19.6] | 10.3 [3.4; 22.7] |
| adaptive_ridge_clip | 6.9 [5.0; 8.6] | 6.6 [4.6; 8.7] | 8.0 [4.4; 13.7] | 9.2 [4.9; 16.0] | 10.1 [3.8; 22.2] |
| adaptive_huber | 7.4 [5.4; 9.2] | 7.0 [4.9; 9.0] | 8.2 [4.7; 13.5] | 8.9 [5.1; 14.4] | 8.3 [3.8; 16.5] |
| adaptive_gbr | 5.4 [3.3; 7.5] | 5.2 [2.9; 7.4] | 5.5 [3.2; 8.1] | 5.2 [3.0; 7.6] | 5.3 [2.6; 8.3] |

## Wilcoxon ghép cặp theo loại trên |FPR − α| (median_diff < 0: a gần mục tiêu hơn)

| a | b | n | p | median_diff | số cặp |
|---|---|---|---|---|---|
| adaptive_ridge | k_const | 10 | 0.0522 | -0.0264 | 12 |
| adaptive_ridge | k_const | 20 | 0.8501 | -0.0023 | 12 |
| adaptive_ridge | k_const | 30 | 1.0000 | -0.0010 | 12 |
| adaptive_ridge | k_const | 50 | 0.4697 | +0.0053 | 12 |
| adaptive_ridge_clip | k_const | 10 | 0.0522 | -0.0256 | 12 |
| adaptive_ridge_clip | k_const | 20 | 0.5186 | -0.0048 | 12 |
| adaptive_ridge_clip | k_const | 30 | 0.5693 | -0.0048 | 12 |
| adaptive_ridge_clip | k_const | 50 | 0.7334 | -0.0010 | 12 |
| adaptive_huber | k_const | 10 | 0.0811 | -0.0202 | 12 |
| adaptive_huber | k_const | 20 | 0.9097 | -0.0040 | 12 |
| adaptive_huber | k_const | 30 | 0.7334 | -0.0042 | 12 |
| adaptive_huber | k_const | 50 | 0.6221 | -0.0010 | 12 |
| adaptive_gbr | k_const | 10 | 0.0049 | -0.0246 | 12 |
| adaptive_gbr | k_const | 20 | 0.4697 | -0.0052 | 12 |
| adaptive_gbr | k_const | 30 | 0.7334 | -0.0031 | 12 |
| adaptive_gbr | k_const | 50 | 0.6221 | -0.0056 | 12 |
| adaptive_n_only | k_const | 10 | 0.0024 | -0.0209 | 12 |
| adaptive_n_only | k_const | 20 | 0.0068 | -0.0059 | 12 |
| adaptive_n_only | k_const | 30 | 0.3203 | -0.0015 | 12 |
| adaptive_n_only | k_const | 50 | 0.1016 | +0.0012 | 12 |
| adaptive_shape_only | k_const | 10 | 0.0640 | -0.0241 | 12 |
| adaptive_shape_only | k_const | 20 | 0.5186 | -0.0058 | 12 |
| adaptive_shape_only | k_const | 30 | 0.5195 | -0.0017 | 12 |
| adaptive_shape_only | k_const | 50 | 0.6772 | -0.0033 | 12 |
| adaptive_ridge_clip | adaptive_n_only | 10 | 0.5186 | -0.0057 | 12 |
| adaptive_ridge_clip | adaptive_n_only | 20 | 0.6221 | +0.0025 | 12 |
| adaptive_ridge_clip | adaptive_n_only | 30 | 0.6772 | -0.0060 | 12 |
| adaptive_ridge_clip | adaptive_n_only | 50 | 0.9097 | -0.0020 | 12 |
| adaptive_n_only | normal_prediction | 10 | 0.0063 | -0.0132 | 12 |
| adaptive_n_only | normal_prediction | 20 | 0.0049 | -0.0104 | 12 |
| adaptive_n_only | normal_prediction | 30 | 0.0342 | -0.0066 | 12 |
| adaptive_n_only | normal_prediction | 50 | 0.8345 | +0.0012 | 12 |
| adaptive_ridge_clip | normal_tolerance | 10 | 0.5693 | -0.0050 | 12 |
| adaptive_ridge_clip | normal_tolerance | 20 | 0.9697 | -0.0014 | 12 |
| adaptive_ridge_clip | normal_tolerance | 30 | 0.6772 | -0.0072 | 12 |
| adaptive_ridge_clip | normal_tolerance | 50 | 0.3652 | +0.0030 | 12 |
| adaptive_ridge | normal_tolerance | 10 | 0.3013 | -0.0077 | 12 |
| adaptive_ridge | normal_tolerance | 20 | 0.6221 | +0.0005 | 12 |
| adaptive_ridge | normal_tolerance | 30 | 0.9697 | -0.0065 | 12 |
| adaptive_ridge | normal_tolerance | 50 | 0.2334 | +0.0065 | 12 |
| adaptive_ridge | kde | 10 | 0.0923 | -0.0229 | 12 |
| adaptive_ridge | kde | 20 | 0.8501 | -0.0020 | 12 |
| adaptive_ridge | kde | 30 | 0.9097 | -0.0059 | 12 |
| adaptive_ridge | kde | 50 | 0.1514 | +0.0069 | 12 |
| adaptive_ridge | conformal | 20 | 0.9697 | -0.0032 | 12 |
| adaptive_ridge | conformal | 30 | 0.7910 | -0.0043 | 12 |
| adaptive_ridge | conformal | 50 | 0.2334 | +0.0077 | 12 |
| normal_prediction | kde | 10 | 0.0361 | +0.0023 | 12 |
| normal_prediction | kde | 20 | 0.0098 | +0.0066 | 12 |
| normal_prediction | kde | 30 | 0.0146 | +0.0085 | 12 |
| normal_prediction | kde | 50 | 0.0674 | +0.0031 | 12 |

## F1 (ngưỡng tham chiếu dùng nhãn: F1 TB = 0.853)

| α | Phương pháp | n | F1 TB | chênh F1 | tỉ lệ xác định |
|---|---|---|---|---|---|
| 5% | quantile | 20 | 0.724 | 0.129 | 1.00 |
| 5% | quantile | 50 | 0.716 | 0.137 | 1.00 |
| 5% | quantile | all | 0.711 | 0.142 | 1.00 |
| 5% | mean_ksigma | 20 | 0.704 | 0.149 | 1.00 |
| 5% | mean_ksigma | 50 | 0.695 | 0.158 | 1.00 |
| 5% | mean_ksigma | all | 0.678 | 0.176 | 1.00 |
| 5% | kde | 20 | 0.661 | 0.192 | 1.00 |
| 5% | kde | 50 | 0.687 | 0.166 | 1.00 |
| 5% | kde | all | 0.695 | 0.159 | 1.00 |
| 5% | evt | 20 | nan | nan | 0.00 |
| 5% | evt | 50 | 0.700 | 0.153 | 1.00 |
| 5% | evt | all | 0.704 | 0.150 | 1.00 |
| 5% | conformal | 20 | 0.620 | 0.234 | 1.00 |
| 5% | conformal | 50 | 0.650 | 0.203 | 1.00 |
| 5% | conformal | all | 0.691 | 0.162 | 1.00 |
| 5% | tolerance | 20 | nan | nan | 0.00 |
| 5% | tolerance | 50 | 0.530 | 0.324 | 1.00 |
| 5% | tolerance | all | 0.655 | 0.199 | 1.00 |
| 5% | normal_prediction | 20 | 0.697 | 0.157 | 1.00 |
| 5% | normal_prediction | 50 | 0.691 | 0.162 | 1.00 |
| 5% | normal_prediction | all | 0.676 | 0.177 | 1.00 |
| 5% | normal_tolerance | 20 | 0.668 | 0.185 | 1.00 |
| 5% | normal_tolerance | 50 | 0.670 | 0.183 | 1.00 |
| 5% | normal_tolerance | all | 0.666 | 0.188 | 1.00 |
| 1% | quantile | 20 | 0.636 | 0.218 | 1.00 |
| 1% | quantile | 50 | 0.577 | 0.277 | 1.00 |
| 1% | quantile | all | 0.551 | 0.302 | 1.00 |
| 1% | mean_ksigma | 20 | 0.660 | 0.193 | 1.00 |
| 1% | mean_ksigma | 50 | 0.645 | 0.208 | 1.00 |
| 1% | mean_ksigma | all | 0.622 | 0.231 | 1.00 |
| 1% | kde | 20 | 0.593 | 0.260 | 1.00 |
| 1% | kde | 50 | 0.526 | 0.327 | 1.00 |
| 1% | kde | all | 0.526 | 0.327 | 1.00 |
| 1% | evt | 20 | nan | nan | 0.00 |
| 1% | evt | 50 | 0.544 | 0.309 | 1.00 |
| 1% | evt | all | 0.512 | 0.341 | 1.00 |
| 1% | conformal | 20 | nan | nan | 0.00 |
| 1% | conformal | 50 | nan | nan | 0.00 |
| 1% | conformal | all | 0.375 | 0.479 | 1.00 |
| 1% | tolerance | 20 | nan | nan | 0.00 |
| 1% | tolerance | 50 | nan | nan | 0.00 |
| 1% | tolerance | all | 0.235 | 0.616 | 0.58 |
| 1% | normal_prediction | 20 | 0.644 | 0.209 | 1.00 |
| 1% | normal_prediction | 50 | 0.638 | 0.215 | 1.00 |
| 1% | normal_prediction | all | 0.620 | 0.233 | 1.00 |
| 1% | normal_tolerance | 20 | 0.619 | 0.234 | 1.00 |
| 1% | normal_tolerance | 50 | 0.618 | 0.235 | 1.00 |
| 1% | normal_tolerance | all | 0.601 | 0.253 | 1.00 |
