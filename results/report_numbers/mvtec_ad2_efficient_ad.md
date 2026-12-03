# Số liệu báo cáo: mvtec_ad2 × efficient_ad (α = 5%)

AUROC cấp ảnh TB: 62.8% (8 loại)

## Lệch phân phối (Mann–Whitney một phía, Holm)

| Loại | P(test > calib) | p | p Holm |
|---|---|---|---|
| can | 0.94 | 0.0000 | 0.0000 |
| rice | 0.89 | 0.0000 | 0.0000 |
| fabric | 0.87 | 0.0000 | 0.0000 |
| sheet_metal | 0.84 | 0.0001 | 0.0003 |
| wallplugs | 0.79 | 0.0000 | 0.0000 |
| walnuts | 0.71 | 0.0001 | 0.0003 |
| vial | 0.60 | 0.0667 | 0.1334 |
| fruit_jelly | 0.36 | 0.9567 | 0.9567 |

Lệch có ý nghĩa: can, fabric, rice, sheet_metal, wallplugs, walnuts; Spearman(lệch, AUROC) ρ = -0.86, p = 0.01

## FPR gộp: mọi phương pháp

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| adaptive_gbr | 17.5 (28.1) /8 | 13.3 (15.8) /7 | 12.8 (14.4) /7 |  | 12.7 (12.7) /8 |
| adaptive_huber | 28.7 (33.0) /8 | 29.0 (29.0) /7 | 28.5 (29.0) /7 |  | 26.6 (26.6) /8 |
| adaptive_n_only | 13.0 (15.0) /8 | 12.2 (13.0) /7 | 12.0 (12.4) /7 |  | 11.1 (11.1) /8 |
| adaptive_ridge | 28.0 (32.3) /8 | 26.7 (29.6) /7 | 25.0 (26.2) /7 |  | 22.7 (22.7) /8 |
| adaptive_ridge_clip | 27.9 (31.8) /8 | 26.2 (27.6) /7 | 25.2 (26.5) /7 |  | 23.0 (23.0) /8 |
| adaptive_shape_only | 25.4 (28.8) /8 | 26.4 (27.3) /7 | 26.4 (27.3) /7 |  | 24.8 (24.8) /8 |
| conformal | – | 50.0 (52.2) /7 | 48.0 (49.0) /7 |  | 50.1 (50.1) /8 |
| evt | – | – | – |  | – |
| k_const | 24.5 (28.5) /8 | 24.6 (26.8) /7 | 24.7 (27.0) /7 |  | 23.7 (23.7) /8 |
| kde | 52.5 (56.8) /8 | 51.2 (53.2) /7 | 50.7 (52.4) /7 |  | 50.9 (50.9) /8 |
| mean_ksigma | 55.0 (58.6) /8 | 53.7 (56.3) /7 | 53.4 (55.8) /7 |  | 53.8 (53.8) /8 |
| normal_prediction | 53.1 (56.6) /8 | 52.8 (55.5) /7 | 52.4 (54.4) /7 |  | 52.5 (52.5) /8 |
| normal_tolerance | 49.5 (52.8) /8 | 50.3 (51.9) /7 | 50.0 (51.3) /7 |  | 50.1 (50.1) /8 |
| quantile | 57.0 (61.8) /8 | 55.0 (58.0) /7 | 54.1 (56.6) /7 |  | 53.6 (53.6) /8 |
| tolerance | – | – | – |  | – |

Ô: FPR gộp TB (phân vị 90% qua lần lặp) /số loại tham gia.

## FPR gộp: nhóm KHÔNG lệch (2 loại)

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| conformal | – | 1.2 (7.3) /2 | 0.3 (0.0) /2 |  | 0.0 (0.0) /2 |
| evt | – | – | – |  | – |
| kde | 4.6 (9.5) /2 | 2.5 (7.3) /2 | 2.1 (5.5) /2 |  | 3.6 (3.6) /2 |
| mean_ksigma | 6.8 (13.5) /2 | 3.7 (7.3) /2 | 4.1 (7.3) /2 |  | 5.5 (5.5) /2 |
| normal_prediction | 5.5 (10.0) /2 | 3.6 (7.3) /2 | 3.0 (7.3) /2 |  | 3.6 (3.6) /2 |
| normal_tolerance | 3.5 (7.5) /2 | 2.9 (7.3) /2 | 1.1 (7.3) /2 |  | 0.0 (0.0) /2 |
| quantile | 6.9 (13.5) /2 | 5.3 (7.3) /2 | 5.2 (7.3) /2 |  | 7.3 (7.3) /2 |
| tolerance | – | – | – |  | – |

Ô: FPR gộp TB (phân vị 90% qua lần lặp) /số loại tham gia.

## FPR gộp: nhóm LỆCH (can, fabric, rice, sheet_metal, wallplugs, walnuts)

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| conformal | – | 58.9 (61.7) /5 | 56.7 (58.0) /5 |  | 58.6 (58.6) /6 |
| evt | – | – | – |  | – |
| kde | 60.7 (64.7) /6 | 60.2 (62.1) /5 | 59.6 (61.3) /5 |  | 59.0 (59.0) /6 |
| mean_ksigma | 63.2 (66.7) /6 | 62.9 (65.7) /5 | 62.5 (65.3) /5 |  | 62.0 (62.0) /6 |
| normal_prediction | 61.2 (64.5) /6 | 61.8 (64.3) /5 | 61.5 (63.7) /5 |  | 60.8 (60.8) /6 |
| normal_tolerance | 57.3 (60.2) /6 | 59.0 (60.7) /5 | 58.9 (60.3) /5 |  | 58.6 (58.6) /6 |
| quantile | 65.5 (69.4) /6 | 64.1 (67.4) /5 | 63.1 (66.4) /5 |  | 61.4 (61.4) /6 |
| tolerance | – | – | – |  | – |

Ô: FPR gộp TB (phân vị 90% qua lần lặp) /số loại tham gia.

## FNR gộp

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| adaptive_gbr | 77.8 | 86.9 | 89.1 |  | 87.2 |
| adaptive_huber | 72.3 | 71.8 | 73.5 |  | 77.2 |
| adaptive_n_only | 86.5 | 87.0 | 87.7 |  | 89.6 |
| adaptive_ridge | 73.0 | 73.6 | 77.2 |  | 80.9 |
| adaptive_ridge_clip | 73.2 | 75.0 | 77.0 |  | 80.6 |
| adaptive_shape_only | 76.3 | 74.3 | 75.8 |  | 78.7 |
| conformal | – | 41.6 | 46.7 |  | 39.6 |
| evt | – | – | – |  | – |
| k_const | 73.9 | 76.5 | 77.5 |  | 77.4 |
| kde | 36.4 | 38.5 | 37.1 |  | 36.3 |
| mean_ksigma | 32.3 | 33.5 | 34.6 |  | 34.3 |
| normal_prediction | 34.3 | 34.9 | 35.4 |  | 34.8 |
| normal_tolerance | 38.8 | 38.6 | 39.1 |  | 37.3 |
| quantile | 31.4 | 31.4 | 32.1 |  | 31.5 |
| tolerance | – | – | – |  | – |

## Bootstrap 95% theo loại (FPR gộp)

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| quantile | 57.0 [38.6; 72.7] | 55.0 [31.3; 72.4] | 54.1 [30.3; 71.8] | – | 53.6 [35.1; 70.0] |
| mean_ksigma | 55.0 [37.2; 70.6] | 53.7 [29.6; 71.3] | 53.4 [29.5; 71.1] | – | 53.8 [34.6; 70.4] |
| kde | 52.5 [34.2; 68.8] | 51.2 [26.6; 69.5] | 50.7 [25.9; 69.5] | – | 50.9 [31.8; 68.0] |
| evt | – | – | – | – | – |
| conformal | – | 50.0 [25.0; 68.9] | 48.0 [22.9; 67.0] | – | 50.1 [30.1; 67.9] |
| tolerance | – | – | – | – | – |
| normal_prediction | 53.1 [35.1; 69.2] | 52.8 [28.6; 70.5] | 52.4 [27.7; 70.5] | – | 52.5 [33.3; 69.4] |
| normal_tolerance | 49.5 [31.0; 66.2] | 50.3 [26.2; 68.6] | 50.0 [24.5; 68.7] | – | 50.1 [30.3; 67.6] |
| k_const | 24.5 [8.1; 39.2] | 24.6 [7.6; 40.5] | 24.7 [7.7; 40.7] | – | 23.7 [8.0; 38.6] |
| adaptive_n_only | 13.0 [2.0; 25.8] | 12.2 [1.1; 25.2] | 12.0 [0.8; 25.2] | – | 11.1 [0.6; 23.4] |
| adaptive_shape_only | 25.4 [3.4; 53.8] | 26.4 [3.3; 56.2] | 26.4 [2.8; 56.2] | – | 24.8 [2.5; 53.5] |
| adaptive_ridge | 28.0 [6.2; 56.9] | 26.7 [3.5; 56.6] | 25.0 [2.4; 55.1] | – | 22.7 [1.6; 51.5] |
| adaptive_ridge_clip | 27.9 [6.1; 56.9] | 26.2 [3.3; 56.1] | 25.2 [2.5; 55.2] | – | 23.0 [1.9; 51.8] |
| adaptive_huber | 28.7 [5.3; 55.2] | 29.0 [3.5; 58.8] | 28.5 [3.3; 58.0] | – | 26.6 [2.9; 54.9] |
| adaptive_gbr | 17.5 [5.7; 30.9] | 13.3 [2.1; 28.7] | 12.8 [1.8; 28.3] | – | 12.7 [2.9; 27.5] |

## Wilcoxon ghép cặp theo loại trên |FPR − α| (median_diff < 0: a gần mục tiêu hơn)

| a | b | n | p | median_diff | số cặp |
|---|---|---|---|---|---|
| adaptive_ridge | k_const | 10 | 1.0000 | -0.0090 | 8 |
| adaptive_ridge | k_const | 20 | 0.8125 | +0.0000 | 7 |
| adaptive_ridge | k_const | 30 | 0.8750 | +0.0000 | 7 |
| adaptive_ridge_clip | k_const | 10 | 1.0000 | -0.0090 | 8 |
| adaptive_ridge_clip | k_const | 20 | 0.8750 | +0.0000 | 7 |
| adaptive_ridge_clip | k_const | 30 | 0.8750 | +0.0000 | 7 |
| adaptive_huber | k_const | 10 | 0.9375 | -0.0090 | 8 |
| adaptive_huber | k_const | 20 | 0.8125 | +0.0000 | 7 |
| adaptive_huber | k_const | 30 | 0.8750 | +0.0000 | 7 |
| adaptive_gbr | k_const | 10 | 0.8125 | +0.0002 | 8 |
| adaptive_gbr | k_const | 20 | 0.3750 | +0.0000 | 7 |
| adaptive_gbr | k_const | 30 | 0.2500 | +0.0000 | 7 |
| adaptive_n_only | k_const | 10 | 0.0938 | -0.0103 | 8 |
| adaptive_n_only | k_const | 20 | 0.1250 | -0.0100 | 7 |
| adaptive_n_only | k_const | 30 | 0.1250 | -0.0122 | 7 |
| adaptive_shape_only | k_const | 10 | 0.6875 | -0.0090 | 8 |
| adaptive_shape_only | k_const | 20 | 0.8750 | +0.0000 | 7 |
| adaptive_shape_only | k_const | 30 | 0.8750 | +0.0000 | 7 |
| adaptive_ridge_clip | adaptive_n_only | 10 | 0.5625 | +0.0007 | 8 |
| adaptive_ridge_clip | adaptive_n_only | 20 | 1.0000 | +0.0000 | 7 |
| adaptive_ridge_clip | adaptive_n_only | 30 | 1.0000 | +0.0000 | 7 |
| adaptive_n_only | normal_prediction | 10 | 0.0156 | -0.2882 | 8 |
| adaptive_n_only | normal_prediction | 20 | 0.0312 | -0.2961 | 7 |
| adaptive_n_only | normal_prediction | 30 | 0.0625 | -0.2943 | 7 |
| adaptive_ridge_clip | normal_tolerance | 10 | 0.4609 | -0.3076 | 8 |
| adaptive_ridge_clip | normal_tolerance | 20 | 0.5625 | -0.3360 | 7 |
| adaptive_ridge_clip | normal_tolerance | 30 | 0.4375 | -0.3772 | 7 |
| adaptive_ridge | normal_tolerance | 10 | 0.4609 | -0.3114 | 8 |
| adaptive_ridge | normal_tolerance | 20 | 0.5781 | -0.3395 | 7 |
| adaptive_ridge | normal_tolerance | 30 | 0.4375 | -0.3822 | 7 |
| adaptive_ridge | kde | 10 | 0.4609 | -0.3638 | 8 |
| adaptive_ridge | kde | 20 | 0.5781 | -0.3449 | 7 |
| adaptive_ridge | kde | 30 | 0.5625 | -0.3804 | 7 |
| adaptive_ridge | conformal | 20 | 0.4688 | -0.3316 | 7 |
| adaptive_ridge | conformal | 30 | 0.4375 | -0.3377 | 7 |
| normal_prediction | kde | 10 | 0.1094 | +0.0036 | 8 |
| normal_prediction | kde | 20 | 0.0625 | +0.0129 | 7 |
| normal_prediction | kde | 30 | 0.1562 | +0.0124 | 7 |

## F1 (ngưỡng tham chiếu dùng nhãn: F1 TB = 0.809)

| α | Phương pháp | n | F1 TB | chênh F1 | tỉ lệ xác định |
|---|---|---|---|---|---|
| 5% | quantile | 20 | 0.680 | 0.119 | 1.00 |
| 5% | quantile | all | 0.694 | 0.115 | 1.00 |
| 5% | mean_ksigma | 20 | 0.662 | 0.137 | 1.00 |
| 5% | mean_ksigma | all | 0.657 | 0.152 | 1.00 |
| 5% | kde | 20 | 0.626 | 0.173 | 1.00 |
| 5% | kde | all | 0.656 | 0.153 | 1.00 |
| 5% | evt | 20 | nan | nan | 0.00 |
| 5% | evt | all | 0.671 | 0.102 | 0.12 |
| 5% | conformal | 20 | 0.593 | 0.206 | 1.00 |
| 5% | conformal | all | 0.616 | 0.194 | 1.00 |
| 5% | tolerance | 20 | nan | nan | 0.00 |
| 5% | tolerance | all | 0.566 | 0.179 | 0.25 |
| 5% | normal_prediction | 20 | 0.654 | 0.145 | 1.00 |
| 5% | normal_prediction | all | 0.656 | 0.153 | 1.00 |
| 5% | normal_tolerance | 20 | 0.630 | 0.169 | 1.00 |
| 5% | normal_tolerance | all | 0.644 | 0.166 | 1.00 |
| 1% | quantile | 20 | 0.613 | 0.186 | 1.00 |
| 1% | quantile | all | 0.584 | 0.226 | 1.00 |
| 1% | mean_ksigma | 20 | 0.624 | 0.175 | 1.00 |
| 1% | mean_ksigma | all | 0.617 | 0.192 | 1.00 |
| 1% | kde | 20 | 0.566 | 0.233 | 1.00 |
| 1% | kde | all | 0.536 | 0.274 | 1.00 |
| 1% | evt | 20 | nan | nan | 0.00 |
| 1% | evt | all | 0.448 | 0.325 | 0.12 |
| 1% | conformal | 20 | nan | nan | 0.00 |
| 1% | conformal | all | nan | nan | 0.00 |
| 1% | tolerance | 20 | nan | nan | 0.00 |
| 1% | tolerance | all | nan | nan | 0.00 |
| 1% | normal_prediction | 20 | 0.612 | 0.187 | 1.00 |
| 1% | normal_prediction | all | 0.613 | 0.196 | 1.00 |
| 1% | normal_tolerance | 20 | 0.597 | 0.202 | 1.00 |
| 1% | normal_tolerance | all | 0.602 | 0.208 | 1.00 |
