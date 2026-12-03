# Số liệu báo cáo: visa × fastflow (α = 5%)

AUROC cấp ảnh TB: 88.7% (12 loại)

## Lệch phân phối (Mann–Whitney một phía, Holm)

| Loại | P(test > calib) | p | p Holm |
|---|---|---|---|
| pcb1 | 0.56 | 0.0298 | 0.3581 |
| cashew | 0.53 | 0.2832 | 1.0000 |
| pcb4 | 0.52 | 0.3232 | 1.0000 |
| macaroni2 | 0.51 | 0.3337 | 1.0000 |
| pipe_fryum | 0.51 | 0.4210 | 1.0000 |
| pcb2 | 0.51 | 0.4134 | 1.0000 |
| pcb3 | 0.51 | 0.4231 | 1.0000 |
| macaroni1 | 0.49 | 0.6168 | 1.0000 |
| candle | 0.49 | 0.6651 | 1.0000 |
| fryum | 0.48 | 0.6464 | 1.0000 |
| capsules | 0.46 | 0.8153 | 1.0000 |
| chewinggum | 0.46 | 0.8039 | 1.0000 |

Lệch có ý nghĩa: không; Spearman(lệch, AUROC) ρ = -0.26, p = 0.42

## FPR gộp: mọi phương pháp

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| adaptive_gbr | 6.8 (8.4) /12 | 6.6 (8.0) /12 | 6.6 (7.8) /12 | 6.4 (7.2) /12 | 6.4 (6.4) /12 |
| adaptive_huber | 7.7 (9.6) /12 | 7.1 (8.6) /12 | 6.9 (8.2) /12 | 6.6 (7.6) /12 | 6.7 (6.7) /12 |
| adaptive_n_only | 7.3 (9.3) /12 | 7.0 (8.4) /12 | 6.5 (7.9) /12 | 6.2 (7.1) /12 | 6.2 (6.2) /12 |
| adaptive_ridge | 6.8 (8.2) /12 | 6.5 (8.0) /12 | 6.5 (7.9) /12 | 6.4 (7.2) /12 | 7.1 (7.1) /12 |
| adaptive_ridge_clip | 7.5 (9.2) /12 | 6.9 (8.4) /12 | 6.7 (8.0) /12 | 6.5 (7.3) /12 | 6.8 (6.8) /12 |
| adaptive_shape_only | 7.5 (9.2) /12 | 6.9 (8.4) /12 | 6.7 (8.0) /12 | 6.5 (7.3) /12 | 6.8 (6.8) /12 |
| conformal | – | 5.2 (6.8) /12 | 4.2 (5.6) /12 | 5.0 (6.0) /12 | 5.9 (5.9) /12 |
| evt | – | – | – | 6.1 (7.3) /12 | 6.0 (6.0) /12 |
| k_const | 8.1 (9.9) /12 | 7.5 (8.7) /12 | 6.8 (8.3) /12 | 6.3 (7.2) /12 | 6.0 (6.0) /12 |
| kde | 7.5 (9.2) /12 | 6.0 (7.5) /12 | 6.1 (7.2) /12 | 5.9 (7.1) /12 | 5.8 (5.8) /12 |
| mean_ksigma | 10.3 (12.1) /12 | 8.9 (10.6) /12 | 8.8 (10.6) /12 | 8.5 (9.6) /12 | 7.9 (7.9) /12 |
| normal_prediction | 7.9 (9.8) /12 | 7.9 (9.6) /12 | 8.1 (9.8) /12 | 8.0 (8.9) /12 | 7.6 (7.6) /12 |
| normal_tolerance | 4.3 (5.9) /12 | 5.1 (6.5) /12 | 5.5 (6.9) /12 | 6.1 (7.0) /12 | 6.7 (6.7) /12 |
| quantile | 12.4 (14.6) /12 | 9.6 (12.4) /12 | 8.5 (9.8) /12 | 7.6 (9.2) /12 | 6.2 (6.2) /12 |
| tolerance | – | – | – | 2.9 (3.7) /12 | 4.7 (4.7) /12 |

Ô: FPR gộp TB (phân vị 90% qua lần lặp) /số loại tham gia.

## FNR gộp

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| adaptive_gbr | 40.5 | 37.8 | 37.5 | 37.1 | 36.1 |
| adaptive_huber | 37.3 | 36.3 | 36.2 | 36.1 | 34.6 |
| adaptive_n_only | 38.8 | 36.7 | 36.6 | 36.6 | 35.1 |
| adaptive_ridge | 39.9 | 37.8 | 37.2 | 36.5 | 33.7 |
| adaptive_ridge_clip | 37.9 | 36.5 | 36.4 | 36.3 | 34.9 |
| adaptive_shape_only | 38.0 | 36.6 | 36.5 | 36.2 | 34.3 |
| conformal | – | 45.2 | 47.9 | 42.3 | 37.3 |
| evt | – | – | – | 37.7 | 36.1 |
| k_const | 36.8 | 35.5 | 35.9 | 36.4 | 36.1 |
| kde | 39.7 | 40.2 | 38.5 | 37.9 | 37.2 |
| mean_ksigma | 32.2 | 32.1 | 31.7 | 31.6 | 31.9 |
| normal_prediction | 37.1 | 34.4 | 33.0 | 32.4 | 32.0 |
| normal_tolerance | 49.5 | 43.1 | 39.3 | 37.1 | 34.1 |
| quantile | 29.5 | 32.3 | 33.0 | 34.0 | 35.5 |
| tolerance | – | – | – | 53.9 | 41.8 |

## Bootstrap 95% theo loại (FPR gộp)

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| quantile | 12.4 [10.5; 13.9] | 9.6 [8.0; 11.1] | 8.5 [6.7; 10.2] | 7.6 [5.7; 9.4] | 6.2 [4.3; 8.1] |
| mean_ksigma | 10.3 [8.5; 11.8] | 8.9 [7.1; 10.5] | 8.8 [6.8; 10.6] | 8.5 [6.3; 10.4] | 7.9 [5.9; 9.7] |
| kde | 7.5 [6.1; 8.7] | 6.0 [4.7; 7.4] | 6.1 [4.4; 7.6] | 5.9 [4.2; 7.5] | 5.8 [4.1; 7.4] |
| evt | – | – | – | 6.1 [4.4; 7.8] | 6.0 [4.3; 7.6] |
| conformal | – | 5.2 [4.0; 6.4] | 4.2 [2.7; 5.6] | 5.0 [3.3; 6.6] | 5.9 [4.0; 7.8] |
| tolerance | – | – | – | 2.9 [1.6; 4.2] | 4.7 [2.9; 6.3] |
| normal_prediction | 7.9 [6.4; 9.1] | 7.9 [6.1; 9.4] | 8.1 [6.1; 9.9] | 8.0 [5.9; 9.9] | 7.6 [5.5; 9.3] |
| normal_tolerance | 4.3 [3.2; 5.4] | 5.1 [3.7; 6.4] | 5.5 [3.9; 7.2] | 6.1 [4.2; 7.8] | 6.7 [4.5; 8.5] |
| k_const | 8.1 [6.5; 9.6] | 7.5 [5.8; 8.9] | 6.8 [5.0; 8.4] | 6.3 [4.4; 8.0] | 6.0 [4.0; 7.8] |
| adaptive_n_only | 7.3 [5.9; 8.7] | 7.0 [5.4; 8.4] | 6.5 [4.7; 8.1] | 6.2 [4.3; 7.9] | 6.2 [4.1; 8.2] |
| adaptive_shape_only | 7.5 [5.9; 8.8] | 6.9 [5.2; 8.3] | 6.7 [4.7; 8.3] | 6.5 [4.5; 8.2] | 6.8 [4.6; 8.6] |
| adaptive_ridge | 6.8 [5.3; 8.1] | 6.5 [4.8; 7.9] | 6.5 [4.6; 8.0] | 6.4 [4.4; 8.1] | 7.1 [4.8; 8.9] |
| adaptive_ridge_clip | 7.5 [5.9; 8.8] | 6.9 [5.2; 8.3] | 6.7 [4.7; 8.3] | 6.5 [4.5; 8.2] | 6.8 [4.6; 8.6] |
| adaptive_huber | 7.7 [6.1; 9.1] | 7.1 [5.3; 8.6] | 6.9 [4.8; 8.6] | 6.6 [4.6; 8.3] | 6.7 [4.4; 8.6] |
| adaptive_gbr | 6.8 [5.1; 8.2] | 6.6 [4.8; 8.1] | 6.6 [4.6; 8.2] | 6.4 [4.3; 8.1] | 6.4 [4.5; 8.0] |

## Wilcoxon ghép cặp theo loại trên |FPR − α| (median_diff < 0: a gần mục tiêu hơn)

| a | b | n | p | median_diff | số cặp |
|---|---|---|---|---|---|
| adaptive_ridge | k_const | 10 | 0.0024 | -0.0093 | 12 |
| adaptive_ridge | k_const | 20 | 0.1050 | -0.0035 | 12 |
| adaptive_ridge | k_const | 30 | 0.5562 | -0.0001 | 12 |
| adaptive_ridge | k_const | 50 | 0.3013 | +0.0023 | 12 |
| adaptive_ridge_clip | k_const | 10 | 0.0068 | -0.0043 | 12 |
| adaptive_ridge_clip | k_const | 20 | 0.0840 | -0.0020 | 12 |
| adaptive_ridge_clip | k_const | 30 | 0.7734 | +0.0006 | 12 |
| adaptive_ridge_clip | k_const | 50 | 0.1172 | +0.0025 | 12 |
| adaptive_huber | k_const | 10 | 0.0640 | -0.0030 | 12 |
| adaptive_huber | k_const | 20 | 0.3804 | -0.0005 | 12 |
| adaptive_huber | k_const | 30 | 0.5054 | +0.0014 | 12 |
| adaptive_huber | k_const | 50 | 0.0830 | +0.0030 | 12 |
| adaptive_gbr | k_const | 10 | 0.0161 | -0.0077 | 12 |
| adaptive_gbr | k_const | 20 | 0.2603 | -0.0044 | 12 |
| adaptive_gbr | k_const | 30 | 0.8984 | -0.0000 | 12 |
| adaptive_gbr | k_const | 50 | 0.3394 | +0.0027 | 12 |
| adaptive_n_only | k_const | 10 | 0.0010 | -0.0027 | 12 |
| adaptive_n_only | k_const | 20 | 0.0244 | -0.0016 | 12 |
| adaptive_n_only | k_const | 30 | 0.0029 | -0.0013 | 12 |
| adaptive_n_only | k_const | 50 | 0.0625 | +0.0000 | 12 |
| adaptive_shape_only | k_const | 10 | 0.0029 | -0.0043 | 12 |
| adaptive_shape_only | k_const | 20 | 0.0645 | -0.0022 | 12 |
| adaptive_shape_only | k_const | 30 | 0.8501 | +0.0003 | 12 |
| adaptive_shape_only | k_const | 50 | 0.1992 | +0.0025 | 12 |
| adaptive_ridge_clip | adaptive_n_only | 10 | 0.3394 | -0.0005 | 12 |
| adaptive_ridge_clip | adaptive_n_only | 20 | 0.4238 | -0.0013 | 12 |
| adaptive_ridge_clip | adaptive_n_only | 30 | 0.3013 | +0.0016 | 12 |
| adaptive_ridge_clip | adaptive_n_only | 50 | 0.0986 | +0.0027 | 12 |
| adaptive_n_only | normal_prediction | 10 | 0.5322 | -0.0001 | 12 |
| adaptive_n_only | normal_prediction | 20 | 0.0830 | -0.0032 | 12 |
| adaptive_n_only | normal_prediction | 30 | 0.0640 | -0.0049 | 12 |
| adaptive_n_only | normal_prediction | 50 | 0.0425 | -0.0077 | 12 |
| adaptive_ridge_clip | normal_tolerance | 10 | 0.0210 | +0.0088 | 12 |
| adaptive_ridge_clip | normal_tolerance | 20 | 0.0771 | +0.0041 | 12 |
| adaptive_ridge_clip | normal_tolerance | 30 | 0.2036 | +0.0031 | 12 |
| adaptive_ridge_clip | normal_tolerance | 50 | 0.2036 | +0.0018 | 12 |
| adaptive_ridge | normal_tolerance | 10 | 0.0923 | +0.0056 | 12 |
| adaptive_ridge | normal_tolerance | 20 | 0.1514 | +0.0031 | 12 |
| adaptive_ridge | normal_tolerance | 30 | 0.1763 | +0.0026 | 12 |
| adaptive_ridge | normal_tolerance | 50 | 0.3804 | +0.0005 | 12 |
| adaptive_ridge | kde | 10 | 0.0093 | -0.0084 | 12 |
| adaptive_ridge | kde | 20 | 0.7910 | -0.0017 | 12 |
| adaptive_ridge | kde | 30 | 0.4697 | +0.0018 | 12 |
| adaptive_ridge | kde | 50 | 0.0923 | +0.0024 | 12 |
| adaptive_ridge | conformal | 20 | 0.7334 | +0.0002 | 12 |
| adaptive_ridge | conformal | 30 | 0.9097 | +0.0000 | 12 |
| adaptive_ridge | conformal | 50 | 0.2402 | +0.0041 | 12 |
| normal_prediction | kde | 10 | 0.4131 | -0.0010 | 12 |
| normal_prediction | kde | 20 | 0.0425 | +0.0025 | 12 |
| normal_prediction | kde | 30 | 0.0771 | +0.0033 | 12 |
| normal_prediction | kde | 50 | 0.0610 | +0.0083 | 12 |

## F1 (ngưỡng tham chiếu dùng nhãn: F1 TB = 0.854)

| α | Phương pháp | n | F1 TB | chênh F1 | tỉ lệ xác định |
|---|---|---|---|---|---|
| 5% | quantile | 20 | 0.753 | 0.101 | 1.00 |
| 5% | quantile | 50 | 0.748 | 0.107 | 1.00 |
| 5% | quantile | all | 0.741 | 0.114 | 1.00 |
| 5% | mean_ksigma | 20 | 0.759 | 0.096 | 1.00 |
| 5% | mean_ksigma | 50 | 0.765 | 0.090 | 1.00 |
| 5% | mean_ksigma | all | 0.765 | 0.090 | 1.00 |
| 5% | kde | 20 | 0.701 | 0.153 | 1.00 |
| 5% | kde | 50 | 0.722 | 0.132 | 1.00 |
| 5% | kde | all | 0.729 | 0.126 | 1.00 |
| 5% | evt | 20 | nan | nan | 0.00 |
| 5% | evt | 50 | 0.723 | 0.132 | 1.00 |
| 5% | evt | all | 0.739 | 0.116 | 1.00 |
| 5% | conformal | 20 | 0.654 | 0.200 | 1.00 |
| 5% | conformal | 50 | 0.687 | 0.167 | 1.00 |
| 5% | conformal | all | 0.728 | 0.127 | 1.00 |
| 5% | tolerance | 20 | nan | nan | 0.00 |
| 5% | tolerance | 50 | 0.580 | 0.274 | 1.00 |
| 5% | tolerance | all | 0.697 | 0.157 | 1.00 |
| 5% | normal_prediction | 20 | 0.744 | 0.110 | 1.00 |
| 5% | normal_prediction | 50 | 0.761 | 0.094 | 1.00 |
| 5% | normal_prediction | all | 0.765 | 0.089 | 1.00 |
| 5% | normal_tolerance | 20 | 0.681 | 0.174 | 1.00 |
| 5% | normal_tolerance | 50 | 0.729 | 0.125 | 1.00 |
| 5% | normal_tolerance | all | 0.753 | 0.102 | 1.00 |
| 1% | quantile | 20 | 0.680 | 0.174 | 1.00 |
| 1% | quantile | 50 | 0.641 | 0.213 | 1.00 |
| 1% | quantile | all | 0.582 | 0.272 | 1.00 |
| 1% | mean_ksigma | 20 | 0.660 | 0.195 | 1.00 |
| 1% | mean_ksigma | 50 | 0.676 | 0.179 | 1.00 |
| 1% | mean_ksigma | all | 0.674 | 0.180 | 1.00 |
| 1% | kde | 20 | 0.548 | 0.306 | 1.00 |
| 1% | kde | 50 | 0.545 | 0.310 | 1.00 |
| 1% | kde | all | 0.543 | 0.312 | 1.00 |
| 1% | evt | 20 | nan | nan | 0.00 |
| 1% | evt | 50 | 0.612 | 0.243 | 1.00 |
| 1% | evt | all | 0.579 | 0.276 | 1.00 |
| 1% | conformal | 20 | nan | nan | 0.00 |
| 1% | conformal | 50 | nan | nan | 0.00 |
| 1% | conformal | all | 0.482 | 0.373 | 1.00 |
| 1% | tolerance | 20 | nan | nan | 0.00 |
| 1% | tolerance | 50 | nan | nan | 0.00 |
| 1% | tolerance | all | 0.289 | 0.537 | 0.58 |
| 1% | normal_prediction | 20 | 0.607 | 0.247 | 1.00 |
| 1% | normal_prediction | 50 | 0.658 | 0.196 | 1.00 |
| 1% | normal_prediction | all | 0.669 | 0.186 | 1.00 |
| 1% | normal_tolerance | 20 | 0.508 | 0.347 | 1.00 |
| 1% | normal_tolerance | 50 | 0.601 | 0.253 | 1.00 |
| 1% | normal_tolerance | all | 0.638 | 0.216 | 1.00 |
