# Số liệu báo cáo: mvtec_ad2 × fastflow (α = 5%)

AUROC cấp ảnh TB: 55.9% (8 loại)

## Lệch phân phối (Mann–Whitney một phía, Holm)

| Loại | P(test > calib) | p | p Holm |
|---|---|---|---|
| can | 0.86 | 0.0000 | 0.0000 |
| sheet_metal | 0.81 | 0.0002 | 0.0005 |
| fruit_jelly | 0.80 | 0.0001 | 0.0004 |
| wallplugs | 0.79 | 0.0000 | 0.0000 |
| vial | 0.78 | 0.0000 | 0.0001 |
| rice | 0.78 | 0.0000 | 0.0001 |
| walnuts | 0.70 | 0.0002 | 0.0005 |
| fabric | 0.60 | 0.0335 | 0.0335 |

Lệch có ý nghĩa: can, fabric, fruit_jelly, rice, sheet_metal, vial, wallplugs, walnuts; Spearman(lệch, AUROC) ρ = -0.71, p = 0.05

## FPR gộp: mọi phương pháp

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| adaptive_gbr | 17.2 (23.5) /8 | 18.3 (24.0) /7 | 20.4 (22.6) /7 |  | 21.9 (21.9) /8 |
| adaptive_huber | 21.4 (26.6) /8 | 21.6 (25.7) /7 | 22.6 (23.7) /7 |  | 24.8 (24.8) /8 |
| adaptive_n_only | 18.8 (26.4) /8 | 18.9 (25.8) /7 | 19.7 (22.3) /7 |  | 20.8 (20.8) /8 |
| adaptive_ridge | 19.3 (24.3) /8 | 20.8 (24.6) /7 | 21.9 (22.8) /7 |  | 23.2 (23.2) /8 |
| adaptive_ridge_clip | 19.9 (24.6) /8 | 21.3 (24.8) /7 | 21.9 (22.9) /7 |  | 23.0 (23.0) /8 |
| adaptive_shape_only | 20.2 (24.9) /8 | 21.4 (24.8) /7 | 21.7 (22.8) /7 |  | 23.0 (23.0) /8 |
| conformal | – | 36.1 (41.4) /7 | 31.9 (35.2) /7 |  | 33.2 (33.2) /8 |
| evt | – | – | – |  | – |
| k_const | 21.5 (29.3) /8 | 21.3 (27.1) /7 | 21.6 (23.9) /7 |  | 23.7 (23.7) /8 |
| kde | 41.4 (47.3) /8 | 39.8 (43.7) /7 | 39.2 (41.8) /7 |  | 39.6 (39.6) /8 |
| mean_ksigma | 47.1 (51.7) /8 | 45.3 (48.7) /7 | 43.9 (46.5) /7 |  | 45.4 (45.4) /8 |
| normal_prediction | 43.2 (48.1) /8 | 43.5 (46.8) /7 | 42.8 (45.1) /7 |  | 43.5 (43.5) /8 |
| normal_tolerance | 35.5 (40.7) /8 | 37.9 (40.6) /7 | 38.9 (40.8) /7 |  | 39.8 (39.8) /8 |
| quantile | 49.4 (54.7) /8 | 46.8 (51.0) /7 | 44.5 (47.6) /7 |  | 46.2 (46.2) /8 |
| tolerance | – | – | – |  | – |

Ô: FPR gộp TB (phân vị 90% qua lần lặp) /số loại tham gia.

## FPR gộp: nhóm KHÔNG lệch (0 loại)

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|

Ô: FPR gộp TB (phân vị 90% qua lần lặp) /số loại tham gia.

## FPR gộp: nhóm LỆCH (can, fabric, fruit_jelly, rice, sheet_metal, vial, wallplugs, walnuts)

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| conformal | – | 36.1 (41.4) /7 | 31.9 (35.2) /7 |  | 33.2 (33.2) /8 |
| evt | – | – | – |  | – |
| kde | 41.4 (47.3) /8 | 39.8 (43.7) /7 | 39.2 (41.8) /7 |  | 39.6 (39.6) /8 |
| mean_ksigma | 47.1 (51.7) /8 | 45.3 (48.7) /7 | 43.9 (46.5) /7 |  | 45.4 (45.4) /8 |
| normal_prediction | 43.2 (48.1) /8 | 43.5 (46.8) /7 | 42.8 (45.1) /7 |  | 43.5 (43.5) /8 |
| normal_tolerance | 35.5 (40.7) /8 | 37.9 (40.6) /7 | 38.9 (40.8) /7 |  | 39.8 (39.8) /8 |
| quantile | 49.4 (54.7) /8 | 46.8 (51.0) /7 | 44.5 (47.6) /7 |  | 46.2 (46.2) /8 |
| tolerance | – | – | – |  | – |

Ô: FPR gộp TB (phân vị 90% qua lần lặp) /số loại tham gia.

## FNR gộp

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| adaptive_gbr | 80.2 | 80.5 | 78.5 |  | 76.5 |
| adaptive_huber | 76.9 | 78.9 | 77.6 |  | 73.5 |
| adaptive_n_only | 79.3 | 81.3 | 82.5 |  | 78.7 |
| adaptive_ridge | 79.7 | 79.8 | 78.0 |  | 73.8 |
| adaptive_ridge_clip | 79.0 | 79.3 | 78.1 |  | 74.0 |
| adaptive_shape_only | 78.6 | 79.2 | 78.5 |  | 75.0 |
| conformal | – | 57.9 | 63.1 |  | 60.4 |
| evt | – | – | – |  | – |
| k_const | 75.7 | 78.1 | 79.5 |  | 75.3 |
| kde | 51.1 | 52.8 | 52.8 |  | 52.2 |
| mean_ksigma | 43.8 | 45.8 | 46.4 |  | 45.4 |
| normal_prediction | 48.2 | 47.9 | 47.8 |  | 46.5 |
| normal_tolerance | 57.9 | 54.6 | 53.2 |  | 51.2 |
| quantile | 41.6 | 45.5 | 47.4 |  | 44.8 |
| tolerance | – | – | – |  | – |

## Bootstrap 95% theo loại (FPR gộp)

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| quantile | 49.4 [38.0; 62.0] | 46.8 [34.1; 60.6] | 44.5 [31.2; 59.3] | – | 46.2 [34.1; 59.2] |
| mean_ksigma | 47.1 [35.3; 60.4] | 45.3 [32.4; 59.2] | 43.9 [30.5; 58.5] | – | 45.4 [33.2; 59.6] |
| kde | 41.4 [28.7; 56.5] | 39.8 [26.1; 56.2] | 39.2 [24.4; 56.1] | – | 39.6 [25.9; 55.4] |
| evt | – | – | – | – | – |
| conformal | – | 36.1 [22.6; 54.1] | 31.9 [17.3; 51.9] | – | 33.2 [17.8; 52.8] |
| tolerance | – | – | – | – | – |
| normal_prediction | 43.2 [30.7; 58.0] | 43.5 [29.7; 58.4] | 42.8 [29.0; 58.1] | – | 43.5 [30.9; 58.4] |
| normal_tolerance | 35.5 [22.2; 52.1] | 37.9 [23.6; 55.2] | 38.9 [24.2; 56.3] | – | 39.8 [26.4; 55.4] |
| k_const | 21.5 [10.1; 36.1] | 21.3 [7.9; 38.8] | 21.6 [6.4; 42.7] | – | 23.7 [6.6; 44.8] |
| adaptive_n_only | 18.8 [8.5; 32.5] | 18.9 [6.2; 35.2] | 19.7 [4.2; 40.7] | – | 20.8 [5.7; 40.6] |
| adaptive_shape_only | 20.2 [6.6; 36.7] | 21.4 [5.6; 43.2] | 21.7 [4.7; 45.8] | – | 23.0 [5.4; 44.6] |
| adaptive_ridge | 19.3 [5.7; 36.3] | 20.8 [5.4; 42.0] | 21.9 [4.6; 46.1] | – | 23.2 [6.0; 44.6] |
| adaptive_ridge_clip | 19.9 [6.2; 36.6] | 21.3 [5.6; 42.8] | 21.9 [4.8; 45.9] | – | 23.0 [5.6; 44.3] |
| adaptive_huber | 21.4 [7.4; 38.1] | 21.6 [5.9; 42.9] | 22.6 [5.4; 46.8] | – | 24.8 [7.9; 45.6] |
| adaptive_gbr | 17.2 [7.2; 30.6] | 18.3 [6.1; 36.5] | 20.4 [4.6; 42.7] | – | 21.9 [5.5; 43.6] |

## Wilcoxon ghép cặp theo loại trên |FPR − α| (median_diff < 0: a gần mục tiêu hơn)

| a | b | n | p | median_diff | số cặp |
|---|---|---|---|---|---|
| adaptive_ridge | k_const | 10 | 0.2188 | -0.0187 | 8 |
| adaptive_ridge | k_const | 20 | 0.8125 | -0.0006 | 7 |
| adaptive_ridge | k_const | 30 | 0.5781 | +0.0023 | 7 |
| adaptive_ridge_clip | k_const | 10 | 0.4609 | -0.0085 | 8 |
| adaptive_ridge_clip | k_const | 20 | 0.8125 | -0.0006 | 7 |
| adaptive_ridge_clip | k_const | 30 | 0.5781 | +0.0023 | 7 |
| adaptive_huber | k_const | 10 | 0.7422 | +0.0050 | 8 |
| adaptive_huber | k_const | 20 | 0.9375 | +0.0011 | 7 |
| adaptive_huber | k_const | 30 | 0.5781 | +0.0032 | 7 |
| adaptive_gbr | k_const | 10 | 0.2500 | -0.0190 | 8 |
| adaptive_gbr | k_const | 20 | 0.0156 | -0.0057 | 7 |
| adaptive_gbr | k_const | 30 | 0.6875 | -0.0033 | 7 |
| adaptive_n_only | k_const | 10 | 0.0078 | -0.0083 | 8 |
| adaptive_n_only | k_const | 20 | 0.0469 | -0.0100 | 7 |
| adaptive_n_only | k_const | 30 | 0.2969 | -0.0028 | 7 |
| adaptive_shape_only | k_const | 10 | 0.4609 | -0.0074 | 8 |
| adaptive_shape_only | k_const | 20 | 0.6875 | +0.0000 | 7 |
| adaptive_shape_only | k_const | 30 | 0.6875 | +0.0023 | 7 |
| adaptive_ridge_clip | adaptive_n_only | 10 | 0.6875 | +0.0016 | 8 |
| adaptive_ridge_clip | adaptive_n_only | 20 | 0.8125 | -0.0015 | 7 |
| adaptive_ridge_clip | adaptive_n_only | 30 | 0.3125 | +0.0050 | 7 |
| adaptive_n_only | normal_prediction | 10 | 0.0078 | -0.2126 | 8 |
| adaptive_n_only | normal_prediction | 20 | 0.0156 | -0.2389 | 7 |
| adaptive_n_only | normal_prediction | 30 | 0.0156 | -0.2547 | 7 |
| adaptive_ridge_clip | normal_tolerance | 10 | 0.0078 | -0.1189 | 8 |
| adaptive_ridge_clip | normal_tolerance | 20 | 0.0156 | -0.1583 | 7 |
| adaptive_ridge_clip | normal_tolerance | 30 | 0.0312 | -0.1148 | 7 |
| adaptive_ridge | normal_tolerance | 10 | 0.0078 | -0.1270 | 8 |
| adaptive_ridge | normal_tolerance | 20 | 0.0156 | -0.1583 | 7 |
| adaptive_ridge | normal_tolerance | 30 | 0.0312 | -0.1116 | 7 |
| adaptive_ridge | kde | 10 | 0.0078 | -0.2001 | 8 |
| adaptive_ridge | kde | 20 | 0.0156 | -0.1847 | 7 |
| adaptive_ridge | kde | 30 | 0.0312 | -0.1492 | 7 |
| adaptive_ridge | conformal | 20 | 0.0156 | -0.1367 | 7 |
| adaptive_ridge | conformal | 30 | 0.0312 | -0.0516 | 7 |
| normal_prediction | kde | 10 | 0.0781 | +0.0168 | 8 |
| normal_prediction | kde | 20 | 0.0312 | +0.0395 | 7 |
| normal_prediction | kde | 30 | 0.0312 | +0.0297 | 7 |

## F1 (ngưỡng tham chiếu dùng nhãn: F1 TB = 0.807)

| α | Phương pháp | n | F1 TB | chênh F1 | tỉ lệ xác định |
|---|---|---|---|---|---|
| 5% | quantile | 20 | 0.596 | 0.201 | 1.00 |
| 5% | quantile | all | 0.614 | 0.194 | 1.00 |
| 5% | mean_ksigma | 20 | 0.598 | 0.198 | 1.00 |
| 5% | mean_ksigma | all | 0.608 | 0.199 | 1.00 |
| 5% | kde | 20 | 0.545 | 0.252 | 1.00 |
| 5% | kde | all | 0.562 | 0.245 | 1.00 |
| 5% | evt | 20 | nan | nan | 0.00 |
| 5% | evt | all | 0.642 | 0.111 | 0.12 |
| 5% | conformal | 20 | 0.496 | 0.301 | 1.00 |
| 5% | conformal | all | 0.481 | 0.326 | 1.00 |
| 5% | tolerance | 20 | nan | nan | 0.00 |
| 5% | tolerance | all | 0.539 | 0.202 | 0.25 |
| 5% | normal_prediction | 20 | 0.584 | 0.213 | 1.00 |
| 5% | normal_prediction | all | 0.602 | 0.206 | 1.00 |
| 5% | normal_tolerance | 20 | 0.532 | 0.264 | 1.00 |
| 5% | normal_tolerance | all | 0.568 | 0.239 | 1.00 |
| 1% | quantile | 20 | 0.525 | 0.272 | 1.00 |
| 1% | quantile | all | 0.488 | 0.320 | 1.00 |
| 1% | mean_ksigma | 20 | 0.512 | 0.285 | 1.00 |
| 1% | mean_ksigma | all | 0.538 | 0.270 | 1.00 |
| 1% | kde | 20 | 0.388 | 0.409 | 1.00 |
| 1% | kde | all | 0.377 | 0.430 | 1.00 |
| 1% | evt | 20 | nan | nan | 0.00 |
| 1% | evt | all | 0.452 | 0.302 | 0.12 |
| 1% | conformal | 20 | nan | nan | 0.00 |
| 1% | conformal | all | nan | nan | 0.00 |
| 1% | tolerance | 20 | nan | nan | 0.00 |
| 1% | tolerance | all | nan | nan | 0.00 |
| 1% | normal_prediction | 20 | 0.463 | 0.334 | 1.00 |
| 1% | normal_prediction | all | 0.513 | 0.294 | 1.00 |
| 1% | normal_tolerance | 20 | 0.377 | 0.420 | 1.00 |
| 1% | normal_tolerance | all | 0.478 | 0.330 | 1.00 |
