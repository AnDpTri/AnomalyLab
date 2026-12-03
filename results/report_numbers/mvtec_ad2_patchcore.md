# Số liệu báo cáo: mvtec_ad2 × patchcore (α = 5%)

AUROC cấp ảnh TB: 66.9% (8 loại)

## Lệch phân phối (Mann–Whitney một phía, Holm)

| Loại | P(test > calib) | p | p Holm |
|---|---|---|---|
| can | 0.79 | 0.0000 | 0.0000 |
| fabric | 0.75 | 0.0000 | 0.0001 |
| rice | 0.71 | 0.0008 | 0.0046 |
| fruit_jelly | 0.67 | 0.0158 | 0.0633 |
| walnuts | 0.64 | 0.0062 | 0.0310 |
| wallplugs | 0.61 | 0.0383 | 0.1150 |
| sheet_metal | 0.56 | 0.2585 | 0.5169 |
| vial | 0.45 | 0.7858 | 0.7858 |

Lệch có ý nghĩa: can, fabric, rice, walnuts; Spearman(lệch, AUROC) ρ = -0.55, p = 0.16

## FPR gộp: mọi phương pháp

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| adaptive_gbr | 9.0 (14.3) /8 | 6.7 (8.8) /7 | 6.0 (6.8) /7 |  | 5.3 (5.3) /8 |
| adaptive_huber | 11.9 (17.4) /8 | 10.3 (13.2) /7 | 10.3 (11.6) /7 |  | 9.5 (9.5) /8 |
| adaptive_n_only | 11.8 (19.8) /8 | 10.6 (13.0) /7 | 9.8 (11.0) /7 |  | 8.7 (8.7) /8 |
| adaptive_ridge | 10.3 (14.6) /8 | 9.0 (12.1) /7 | 10.0 (11.5) /7 |  | 9.5 (9.5) /8 |
| adaptive_ridge_clip | 11.3 (15.9) /8 | 9.7 (12.4) /7 | 10.2 (11.5) /7 |  | 9.2 (9.2) /8 |
| adaptive_shape_only | 11.0 (16.1) /8 | 8.8 (11.0) /7 | 8.9 (9.9) /7 |  | 8.4 (8.4) /8 |
| conformal | – | 13.7 (17.0) /7 | 11.5 (12.4) /7 |  | 11.1 (11.1) /8 |
| evt | – | – | – |  | – |
| k_const | 13.2 (21.3) /8 | 11.8 (14.7) /7 | 11.0 (12.1) /7 |  | 10.0 (10.0) /8 |
| kde | 13.6 (20.9) /8 | 11.5 (14.4) /7 | 11.3 (13.0) /7 |  | 10.6 (10.6) /8 |
| mean_ksigma | 18.9 (28.5) /8 | 16.0 (18.9) /7 | 15.5 (18.0) /7 |  | 14.2 (14.2) /8 |
| normal_prediction | 14.6 (23.5) /8 | 14.0 (16.9) /7 | 14.3 (16.1) /7 |  | 13.2 (13.2) /8 |
| normal_tolerance | 8.3 (14.0) /8 | 8.6 (10.7) /7 | 9.5 (11.0) /7 |  | 9.2 (9.2) /8 |
| quantile | 24.8 (34.9) /8 | 20.3 (24.3) /7 | 18.0 (20.9) /7 |  | 15.8 (15.8) /8 |
| tolerance | – | – | – |  | – |

Ô: FPR gộp TB (phân vị 90% qua lần lặp) /số loại tham gia.

## FPR gộp: nhóm KHÔNG lệch (4 loại)

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| conformal | – | 6.3 (8.7) /3 | 4.9 (7.0) /3 |  | 3.6 (3.6) /4 |
| evt | – | – | – |  | – |
| kde | 9.6 (17.4) /4 | 7.3 (10.4) /3 | 7.0 (8.7) /3 |  | 5.8 (5.8) /4 |
| mean_ksigma | 13.5 (20.9) /4 | 11.1 (16.5) /3 | 10.1 (11.3) /3 |  | 9.4 (9.4) /4 |
| normal_prediction | 11.0 (17.3) /4 | 10.2 (11.6) /3 | 9.8 (11.3) /3 |  | 7.9 (7.9) /4 |
| normal_tolerance | 6.4 (13.7) /4 | 7.1 (9.6) /3 | 7.9 (9.6) /3 |  | 7.2 (7.2) /4 |
| quantile | 16.4 (25.9) /4 | 11.4 (18.3) /3 | 10.1 (11.3) /3 |  | 9.4 (9.4) /4 |
| tolerance | – | – | – |  | – |

Ô: FPR gộp TB (phân vị 90% qua lần lặp) /số loại tham gia.

## FPR gộp: nhóm LỆCH (can, fabric, rice, walnuts)

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| conformal | – | 17.2 (23.0) /4 | 14.7 (16.2) /4 |  | 15.4 (15.4) /4 |
| evt | – | – | – |  | – |
| kde | 15.9 (26.8) /4 | 13.5 (17.5) /4 | 13.4 (15.9) /4 |  | 13.3 (13.3) /4 |
| mean_ksigma | 22.0 (33.5) /4 | 18.3 (22.2) /4 | 18.2 (21.3) /4 |  | 17.1 (17.1) /4 |
| normal_prediction | 16.7 (27.7) /4 | 15.8 (20.4) /4 | 16.4 (19.2) /4 |  | 16.2 (16.2) /4 |
| normal_tolerance | 9.4 (18.8) /4 | 9.4 (11.7) /4 | 10.3 (12.5) /4 |  | 10.4 (10.4) /4 |
| quantile | 29.7 (43.8) /4 | 24.5 (31.3) /4 | 21.8 (26.2) /4 |  | 19.6 (19.6) /4 |
| tolerance | – | – | – |  | – |

Ô: FPR gộp TB (phân vị 90% qua lần lặp) /số loại tham gia.

## FNR gộp

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| adaptive_gbr | 71.9 | 72.9 | 73.3 |  | 73.9 |
| adaptive_huber | 67.6 | 68.1 | 68.0 |  | 69.4 |
| adaptive_n_only | 68.4 | 69.6 | 70.2 |  | 71.1 |
| adaptive_ridge | 69.4 | 69.4 | 68.5 |  | 69.2 |
| adaptive_ridge_clip | 68.1 | 68.9 | 68.4 |  | 69.2 |
| adaptive_shape_only | 68.4 | 69.1 | 68.8 |  | 69.4 |
| conformal | – | 67.3 | 70.5 |  | 69.8 |
| evt | – | – | – |  | – |
| k_const | 67.0 | 68.8 | 69.5 |  | 70.5 |
| kde | 66.1 | 67.3 | 66.9 |  | 68.1 |
| mean_ksigma | 60.3 | 62.9 | 63.6 |  | 64.7 |
| normal_prediction | 64.7 | 65.0 | 64.9 |  | 65.5 |
| normal_tolerance | 72.5 | 70.3 | 69.2 |  | 69.6 |
| quantile | 55.2 | 59.1 | 60.8 |  | 62.4 |
| tolerance | – | – | – |  | – |

## Bootstrap 95% theo loại (FPR gộp)

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| quantile | 24.8 [15.2; 36.3] | 20.3 [9.8; 33.1] | 18.0 [8.4; 30.6] | – | 15.8 [7.2; 26.8] |
| mean_ksigma | 18.9 [11.6; 26.2] | 16.0 [8.4; 23.1] | 15.5 [7.8; 22.9] | – | 14.2 [8.0; 20.1] |
| kde | 13.6 [7.2; 20.2] | 11.5 [4.9; 19.4] | 11.3 [4.8; 19.6] | – | 10.6 [4.0; 18.0] |
| evt | – | – | – | – | – |
| conformal | – | 13.7 [4.6; 26.6] | 11.5 [2.5; 24.4] | – | 11.1 [2.3; 22.6] |
| tolerance | – | – | – | – | – |
| normal_prediction | 14.6 [8.2; 20.6] | 14.0 [7.1; 20.7] | 14.3 [6.8; 21.6] | – | 13.2 [6.1; 19.4] |
| normal_tolerance | 8.3 [3.6; 12.6] | 8.6 [3.7; 13.7] | 9.5 [3.9; 15.4] | – | 9.2 [3.6; 14.6] |
| k_const | 13.2 [5.7; 20.6] | 11.8 [4.9; 19.2] | 11.0 [3.8; 18.7] | – | 10.0 [2.6; 17.3] |
| adaptive_n_only | 11.8 [5.5; 17.8] | 10.6 [4.6; 16.7] | 9.8 [3.3; 16.5] | – | 8.7 [2.3; 14.7] |
| adaptive_shape_only | 11.0 [5.2; 16.3] | 8.8 [4.1; 13.5] | 8.9 [3.9; 14.1] | – | 8.4 [3.1; 13.5] |
| adaptive_ridge | 10.3 [4.5; 15.5] | 9.0 [3.8; 14.1] | 10.0 [4.1; 16.2] | – | 9.5 [3.1; 15.4] |
| adaptive_ridge_clip | 11.3 [5.2; 16.9] | 9.7 [4.2; 15.2] | 10.2 [4.1; 16.7] | – | 9.2 [2.9; 15.1] |
| adaptive_huber | 11.9 [5.6; 17.7] | 10.3 [4.5; 16.3] | 10.3 [4.1; 16.9] | – | 9.5 [3.3; 15.4] |
| adaptive_gbr | 9.0 [3.3; 14.4] | 6.7 [2.6; 10.7] | 6.0 [1.7; 11.0] | – | 5.3 [1.3; 9.7] |

## Wilcoxon ghép cặp theo loại trên |FPR − α| (median_diff < 0: a gần mục tiêu hơn)

| a | b | n | p | median_diff | số cặp |
|---|---|---|---|---|---|
| adaptive_ridge | k_const | 10 | 0.1484 | -0.0058 | 8 |
| adaptive_ridge | k_const | 20 | 0.5625 | -0.0050 | 7 |
| adaptive_ridge | k_const | 30 | 0.5625 | +0.0100 | 7 |
| adaptive_ridge_clip | k_const | 10 | 0.6406 | -0.0057 | 8 |
| adaptive_ridge_clip | k_const | 20 | 1.0000 | +0.0000 | 7 |
| adaptive_ridge_clip | k_const | 30 | 0.5625 | +0.0143 | 7 |
| adaptive_huber | k_const | 10 | 0.5469 | -0.0032 | 8 |
| adaptive_huber | k_const | 20 | 0.8438 | +0.0000 | 7 |
| adaptive_huber | k_const | 30 | 0.4375 | +0.0183 | 7 |
| adaptive_gbr | k_const | 10 | 0.7422 | +0.0030 | 8 |
| adaptive_gbr | k_const | 20 | 0.6875 | -0.0010 | 7 |
| adaptive_gbr | k_const | 30 | 1.0000 | +0.0000 | 7 |
| adaptive_n_only | k_const | 10 | 0.1250 | -0.0049 | 8 |
| adaptive_n_only | k_const | 20 | 0.0625 | -0.0032 | 7 |
| adaptive_n_only | k_const | 30 | 0.2500 | +0.0000 | 7 |
| adaptive_shape_only | k_const | 10 | 0.7422 | -0.0052 | 8 |
| adaptive_shape_only | k_const | 20 | 0.8438 | -0.0044 | 7 |
| adaptive_shape_only | k_const | 30 | 0.5625 | +0.0156 | 7 |
| adaptive_ridge_clip | adaptive_n_only | 10 | 0.7422 | +0.0032 | 8 |
| adaptive_ridge_clip | adaptive_n_only | 20 | 0.8438 | +0.0000 | 7 |
| adaptive_ridge_clip | adaptive_n_only | 30 | 0.2188 | +0.0156 | 7 |
| adaptive_n_only | normal_prediction | 10 | 0.0078 | -0.0166 | 8 |
| adaptive_n_only | normal_prediction | 20 | 0.2188 | -0.0317 | 7 |
| adaptive_n_only | normal_prediction | 30 | 0.1562 | -0.0130 | 7 |
| adaptive_ridge_clip | normal_tolerance | 10 | 0.0391 | +0.0242 | 8 |
| adaptive_ridge_clip | normal_tolerance | 20 | 0.3125 | +0.0007 | 7 |
| adaptive_ridge_clip | normal_tolerance | 30 | 0.0625 | +0.0166 | 7 |
| adaptive_ridge | normal_tolerance | 10 | 0.0781 | +0.0132 | 8 |
| adaptive_ridge | normal_tolerance | 20 | 1.0000 | +0.0000 | 7 |
| adaptive_ridge | normal_tolerance | 30 | 0.2188 | +0.0166 | 7 |
| adaptive_ridge | kde | 10 | 0.2500 | -0.0074 | 8 |
| adaptive_ridge | kde | 20 | 0.9375 | +0.0006 | 7 |
| adaptive_ridge | kde | 30 | 0.4375 | +0.0123 | 7 |
| adaptive_ridge | conformal | 20 | 0.9375 | +0.0014 | 7 |
| adaptive_ridge | conformal | 30 | 0.4375 | +0.0103 | 7 |
| normal_prediction | kde | 10 | 0.3125 | +0.0084 | 8 |
| normal_prediction | kde | 20 | 0.4688 | +0.0097 | 7 |
| normal_prediction | kde | 30 | 0.0938 | +0.0080 | 7 |

## F1 (ngưỡng tham chiếu dùng nhãn: F1 TB = 0.819)

| α | Phương pháp | n | F1 TB | chênh F1 | tỉ lệ xác định |
|---|---|---|---|---|---|
| 5% | quantile | 20 | 0.513 | 0.296 | 1.00 |
| 5% | quantile | all | 0.492 | 0.327 | 1.00 |
| 5% | mean_ksigma | 20 | 0.484 | 0.324 | 1.00 |
| 5% | mean_ksigma | all | 0.475 | 0.344 | 1.00 |
| 5% | kde | 20 | 0.440 | 0.368 | 1.00 |
| 5% | kde | all | 0.438 | 0.380 | 1.00 |
| 5% | evt | 20 | nan | nan | 0.00 |
| 5% | evt | all | 0.768 | 0.074 | 0.12 |
| 5% | conformal | 20 | 0.433 | 0.376 | 1.00 |
| 5% | conformal | all | 0.407 | 0.412 | 1.00 |
| 5% | tolerance | 20 | nan | nan | 0.00 |
| 5% | tolerance | all | 0.552 | 0.230 | 0.25 |
| 5% | normal_prediction | 20 | 0.464 | 0.344 | 1.00 |
| 5% | normal_prediction | all | 0.467 | 0.352 | 1.00 |
| 5% | normal_tolerance | 20 | 0.412 | 0.396 | 1.00 |
| 5% | normal_tolerance | all | 0.424 | 0.395 | 1.00 |
| 1% | quantile | 20 | 0.451 | 0.357 | 1.00 |
| 1% | quantile | all | 0.406 | 0.413 | 1.00 |
| 1% | mean_ksigma | 20 | 0.398 | 0.410 | 1.00 |
| 1% | mean_ksigma | all | 0.392 | 0.426 | 1.00 |
| 1% | kde | 20 | 0.338 | 0.471 | 1.00 |
| 1% | kde | all | 0.321 | 0.498 | 1.00 |
| 1% | evt | 20 | nan | nan | 0.00 |
| 1% | evt | all | 0.740 | 0.103 | 0.12 |
| 1% | conformal | 20 | nan | nan | 0.00 |
| 1% | conformal | all | nan | nan | 0.00 |
| 1% | tolerance | 20 | nan | nan | 0.00 |
| 1% | tolerance | all | nan | nan | 0.00 |
| 1% | normal_prediction | 20 | 0.368 | 0.440 | 1.00 |
| 1% | normal_prediction | all | 0.373 | 0.446 | 1.00 |
| 1% | normal_tolerance | 20 | 0.317 | 0.492 | 1.00 |
| 1% | normal_tolerance | all | 0.335 | 0.484 | 1.00 |
