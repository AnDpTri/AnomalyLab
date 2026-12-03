# Số liệu báo cáo: mvtec_ad × patchcore (α = 5%)

AUROC cấp ảnh TB: 98.0% (15 loại)

## Lệch phân phối (Mann–Whitney một phía, Holm)

| Loại | P(test > calib) | p | p Holm |
|---|---|---|---|
| leather | 0.84 | 0.0000 | 0.0000 |
| carpet | 0.77 | 0.0000 | 0.0001 |
| wood | 0.75 | 0.0004 | 0.0054 |
| zipper | 0.70 | 0.0004 | 0.0054 |
| grid | 0.64 | 0.0244 | 0.2682 |
| metal_nut | 0.64 | 0.0255 | 0.2682 |
| toothbrush | 0.57 | 0.2604 | 1.0000 |
| transistor | 0.57 | 0.0889 | 0.8002 |
| screw | 0.55 | 0.1904 | 1.0000 |
| pill | 0.52 | 0.3871 | 1.0000 |
| bottle | 0.51 | 0.4639 | 1.0000 |
| tile | 0.49 | 0.5456 | 1.0000 |
| cable | 0.45 | 0.8128 | 1.0000 |
| hazelnut | 0.39 | 0.9764 | 1.0000 |
| capsule | 0.38 | 0.9606 | 1.0000 |

Lệch có ý nghĩa: carpet, leather, wood, zipper; Spearman(lệch, AUROC) ρ = -0.16, p = 0.56

## FPR gộp: mọi phương pháp

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| adaptive_gbr | 6.3 (7.8) /15 | 7.9 (9.3) /15 | 7.1 (8.2) /14 | 6.8 (7.9) /14 | 7.3 (7.3) /15 |
| adaptive_huber | 9.2 (11.3) /15 | 8.5 (10.5) /15 | 8.2 (9.5) /14 | 9.1 (9.9) /14 | 9.2 (9.2) /15 |
| adaptive_n_only | 7.7 (9.3) /15 | 8.2 (9.5) /15 | 7.7 (9.0) /14 | 8.4 (9.9) /14 | 9.6 (9.6) /15 |
| adaptive_ridge | 5.2 (7.3) /15 | 6.0 (7.1) /15 | 7.0 (8.4) /14 | 9.7 (10.6) /14 | 10.1 (10.1) /15 |
| adaptive_ridge_clip | 7.5 (9.1) /15 | 7.2 (8.4) /15 | 7.2 (8.1) /14 | 8.5 (9.2) /14 | 9.0 (9.0) /15 |
| adaptive_shape_only | 8.0 (10.5) /15 | 7.1 (7.9) /15 | 6.8 (7.7) /14 | 7.2 (7.9) /14 | 7.9 (7.9) /15 |
| conformal | – | 9.7 (13.1) /15 | 6.1 (9.2) /14 | 8.4 (9.7) /14 | 10.5 (10.5) /15 |
| evt | – | – | – | 10.0 (11.9) /14 | – |
| k_const | 11.5 (13.3) /15 | 10.8 (12.9) /15 | 9.2 (10.6) /14 | 8.9 (10.5) /14 | 7.9 (7.9) /15 |
| kde | 11.5 (13.7) /15 | 10.5 (13.8) /15 | 9.4 (11.7) /14 | 9.6 (10.8) /14 | 10.1 (10.1) /15 |
| mean_ksigma | 14.9 (17.7) /15 | 14.2 (17.2) /15 | 12.6 (15.3) /14 | 12.1 (14.1) /14 | 11.6 (11.6) /15 |
| normal_prediction | 12.2 (14.6) /15 | 12.9 (16.1) /15 | 11.8 (14.7) /14 | 11.6 (13.6) /14 | 11.3 (11.3) /15 |
| normal_tolerance | 7.7 (9.7) /15 | 9.1 (12.0) /15 | 8.5 (11.0) /14 | 8.8 (10.4) /14 | 9.2 (9.2) /15 |
| quantile | 17.4 (20.1) /15 | 15.5 (19.1) /15 | 13.2 (15.6) /14 | 12.9 (14.7) /14 | 12.8 (12.8) /15 |
| tolerance | – | – | – | 3.8 (5.1) /14 | – |

Ô: FPR gộp TB (phân vị 90% qua lần lặp) /số loại tham gia.

## FPR gộp: nhóm KHÔNG lệch (11 loại)

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| conformal | – | 5.6 (7.9) /11 | 3.2 (4.4) /10 | 4.2 (5.0) /10 | 5.9 (5.9) /11 |
| evt | – | – | – | 5.0 (6.1) /10 | – |
| kde | 6.8 (9.3) /11 | 5.8 (7.6) /11 | 4.7 (6.1) /10 | 4.8 (5.5) /10 | 5.1 (5.1) /11 |
| mean_ksigma | 9.0 (12.1) /11 | 8.1 (10.1) /11 | 6.6 (7.6) /10 | 6.5 (7.3) /10 | 6.7 (6.7) /11 |
| normal_prediction | 7.0 (9.4) /11 | 7.2 (9.3) /11 | 6.1 (7.3) /10 | 6.2 (7.0) /10 | 6.5 (6.5) /11 |
| normal_tolerance | 4.0 (5.6) /11 | 4.8 (6.2) /11 | 4.1 (5.0) /10 | 4.6 (5.5) /10 | 5.6 (5.6) /11 |
| quantile | 11.2 (14.9) /11 | 9.2 (11.0) /11 | 6.9 (8.8) /10 | 6.7 (7.8) /10 | 7.3 (7.3) /11 |
| tolerance | – | – | – | 2.2 (2.9) /10 | – |

Ô: FPR gộp TB (phân vị 90% qua lần lặp) /số loại tham gia.

## FPR gộp: nhóm LỆCH (carpet, leather, wood, zipper)

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| conformal | – | 23.0 (36.9) /4 | 15.0 (25.4) /4 | 21.5 (26.1) /4 | 25.2 (25.2) /4 |
| evt | – | – | – | 25.4 (30.6) /4 | 27.9 (27.9) /4 |
| kde | 26.8 (37.1) /4 | 25.3 (36.5) /4 | 24.2 (34.2) /4 | 24.6 (28.8) /4 | 26.1 (26.1) /4 |
| mean_ksigma | 34.1 (44.3) /4 | 33.5 (44.2) /4 | 31.0 (41.5) /4 | 29.5 (37.0) /4 | 27.0 (27.0) /4 |
| normal_prediction | 29.1 (38.8) /4 | 31.0 (41.6) /4 | 29.2 (40.6) /4 | 28.2 (36.1) /4 | 27.0 (27.0) /4 |
| normal_tolerance | 19.7 (28.3) /4 | 23.0 (34.3) /4 | 22.1 (31.6) /4 | 22.0 (27.0) /4 | 20.7 (20.7) /4 |
| quantile | 37.1 (48.7) /4 | 35.6 (46.8) /4 | 32.9 (41.4) /4 | 32.3 (37.8) /4 | 30.6 (30.6) /4 |
| tolerance | – | – | – | 8.7 (12.7) /4 | 8.1 (8.1) /4 |

Ô: FPR gộp TB (phân vị 90% qua lần lặp) /số loại tham gia.

## FNR gộp

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| adaptive_gbr | 17.9 | 12.8 | 13.1 | 13.9 | 13.1 |
| adaptive_huber | 9.7 | 8.7 | 9.1 | 8.3 | 8.3 |
| adaptive_n_only | 12.2 | 10.0 | 10.3 | 9.0 | 8.1 |
| adaptive_ridge | 14.5 | 11.2 | 10.1 | 8.1 | 8.7 |
| adaptive_ridge_clip | 11.2 | 9.8 | 9.8 | 8.7 | 8.7 |
| adaptive_shape_only | 10.6 | 9.5 | 10.1 | 9.5 | 9.0 |
| conformal | – | 10.7 | 13.1 | 9.5 | 7.3 |
| evt | – | – | – | 8.3 | – |
| k_const | 8.8 | 7.9 | 8.9 | 8.6 | 8.7 |
| kde | 9.3 | 8.9 | 8.6 | 8.3 | 7.9 |
| mean_ksigma | 6.7 | 6.3 | 6.6 | 6.5 | 6.2 |
| normal_prediction | 8.3 | 7.0 | 7.1 | 6.8 | 6.4 |
| normal_tolerance | 12.4 | 9.7 | 9.2 | 8.6 | 7.8 |
| quantile | 6.0 | 5.7 | 6.5 | 6.4 | 6.2 |
| tolerance | – | – | – | 16.6 | – |

## Bootstrap 95% theo loại (FPR gộp)

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| quantile | 17.4 [11.6; 24.4] | 15.5 [9.7; 22.3] | 13.2 [7.4; 20.4] | 12.9 [7.2; 20.0] | 12.8 [7.6; 19.2] |
| mean_ksigma | 14.9 [9.6; 21.7] | 14.2 [8.6; 21.1] | 12.6 [7.1; 19.1] | 12.1 [6.8; 18.2] | 11.6 [6.7; 17.5] |
| kde | 11.5 [7.0; 17.4] | 10.5 [6.1; 15.7] | 9.4 [5.1; 14.8] | 9.6 [5.1; 15.4] | 10.1 [5.3; 16.0] |
| evt | – | – | – | 10.0 [5.4; 16.1] | – |
| conformal | – | 9.7 [5.9; 14.6] | 6.1 [3.2; 9.6] | 8.4 [4.4; 13.6] | 10.5 [5.7; 16.5] |
| tolerance | – | – | – | 3.8 [2.0; 6.2] | – |
| normal_prediction | 12.2 [7.6; 18.3] | 12.9 [7.8; 19.3] | 11.8 [6.7; 17.8] | 11.6 [6.5; 17.5] | 11.3 [6.4; 17.4] |
| normal_tolerance | 7.7 [4.2; 12.5] | 9.1 [5.1; 14.2] | 8.5 [4.4; 13.4] | 8.8 [4.8; 14.0] | 9.2 [5.4; 13.8] |
| k_const | 11.5 [7.0; 17.4] | 10.8 [6.3; 16.5] | 9.2 [5.0; 14.6] | 8.9 [4.8; 14.1] | 7.9 [4.1; 12.3] |
| adaptive_n_only | 7.7 [4.1; 12.6] | 8.2 [4.4; 13.0] | 7.7 [3.9; 12.7] | 8.4 [4.3; 13.6] | 9.6 [5.1; 15.1] |
| adaptive_shape_only | 8.0 [4.3; 13.0] | 7.1 [3.5; 11.9] | 6.8 [3.1; 11.7] | 7.2 [3.0; 12.8] | 7.9 [3.3; 14.2] |
| adaptive_ridge | 5.2 [2.5; 9.0] | 6.0 [2.7; 10.4] | 7.0 [3.1; 12.3] | 9.7 [4.6; 16.4] | 10.1 [4.6; 17.4] |
| adaptive_ridge_clip | 7.5 [3.9; 12.4] | 7.2 [3.5; 12.2] | 7.2 [3.4; 12.2] | 8.5 [4.1; 14.1] | 9.0 [4.1; 15.2] |
| adaptive_huber | 9.2 [5.1; 14.4] | 8.5 [4.5; 13.7] | 8.2 [4.0; 13.6] | 9.1 [4.4; 15.2] | 9.2 [4.1; 15.7] |
| adaptive_gbr | 6.3 [2.9; 10.9] | 7.9 [3.7; 13.5] | 7.1 [2.9; 12.4] | 6.8 [2.4; 12.5] | 7.3 [2.5; 13.7] |

## Wilcoxon ghép cặp theo loại trên |FPR − α| (median_diff < 0: a gần mục tiêu hơn)

| a | b | n | p | median_diff | số cặp |
|---|---|---|---|---|---|
| adaptive_ridge | k_const | 10 | 0.0157 | -0.0111 | 15 |
| adaptive_ridge | k_const | 20 | 0.0330 | -0.0050 | 15 |
| adaptive_ridge | k_const | 30 | 0.2787 | -0.0000 | 14 |
| adaptive_ridge | k_const | 50 | 0.7537 | +0.0000 | 14 |
| adaptive_ridge_clip | k_const | 10 | 0.0026 | -0.0116 | 15 |
| adaptive_ridge_clip | k_const | 20 | 0.0132 | -0.0079 | 15 |
| adaptive_ridge_clip | k_const | 30 | 0.2958 | -0.0005 | 14 |
| adaptive_ridge_clip | k_const | 50 | 0.2393 | -0.0043 | 14 |
| adaptive_huber | k_const | 10 | 0.0103 | -0.0109 | 15 |
| adaptive_huber | k_const | 20 | 0.0118 | -0.0083 | 15 |
| adaptive_huber | k_const | 30 | 0.5067 | -0.0010 | 14 |
| adaptive_huber | k_const | 50 | 0.8139 | +0.0000 | 14 |
| adaptive_gbr | k_const | 10 | 0.0946 | -0.0093 | 15 |
| adaptive_gbr | k_const | 20 | 0.6832 | +0.0000 | 15 |
| adaptive_gbr | k_const | 30 | 0.7532 | +0.0014 | 14 |
| adaptive_gbr | k_const | 50 | 0.5829 | -0.0002 | 14 |
| adaptive_n_only | k_const | 10 | 0.0054 | -0.0101 | 15 |
| adaptive_n_only | k_const | 20 | 0.0392 | -0.0072 | 15 |
| adaptive_n_only | k_const | 30 | 0.0869 | -0.0045 | 14 |
| adaptive_n_only | k_const | 50 | 0.2076 | +0.0000 | 14 |
| adaptive_shape_only | k_const | 10 | 0.0009 | -0.0106 | 15 |
| adaptive_shape_only | k_const | 20 | 0.0186 | -0.0079 | 15 |
| adaptive_shape_only | k_const | 30 | 0.1189 | -0.0028 | 14 |
| adaptive_shape_only | k_const | 50 | 0.2094 | -0.0035 | 14 |
| adaptive_ridge_clip | adaptive_n_only | 10 | 0.6496 | +0.0000 | 15 |
| adaptive_ridge_clip | adaptive_n_only | 20 | 0.2719 | -0.0008 | 15 |
| adaptive_ridge_clip | adaptive_n_only | 30 | 0.6002 | -0.0002 | 14 |
| adaptive_ridge_clip | adaptive_n_only | 50 | 0.3882 | -0.0038 | 14 |
| adaptive_n_only | normal_prediction | 10 | 0.0067 | -0.0120 | 15 |
| adaptive_n_only | normal_prediction | 20 | 0.0355 | -0.0138 | 15 |
| adaptive_n_only | normal_prediction | 30 | 0.0330 | -0.0187 | 14 |
| adaptive_n_only | normal_prediction | 50 | 0.0464 | -0.0134 | 14 |
| adaptive_ridge_clip | normal_tolerance | 10 | 0.5936 | +0.0000 | 15 |
| adaptive_ridge_clip | normal_tolerance | 20 | 0.0787 | -0.0026 | 15 |
| adaptive_ridge_clip | normal_tolerance | 30 | 0.9515 | +0.0026 | 14 |
| adaptive_ridge_clip | normal_tolerance | 50 | 0.7007 | -0.0010 | 14 |
| adaptive_ridge | normal_tolerance | 10 | 0.1240 | -0.0034 | 15 |
| adaptive_ridge | normal_tolerance | 20 | 0.0392 | -0.0030 | 15 |
| adaptive_ridge | normal_tolerance | 30 | 0.9165 | +0.0025 | 14 |
| adaptive_ridge | normal_tolerance | 50 | 0.8613 | +0.0005 | 14 |
| adaptive_ridge | kde | 10 | 0.0215 | -0.0117 | 15 |
| adaptive_ridge | kde | 20 | 0.0192 | -0.0162 | 15 |
| adaptive_ridge | kde | 30 | 0.6496 | +0.0005 | 14 |
| adaptive_ridge | kde | 50 | 0.8139 | +0.0034 | 14 |
| adaptive_ridge | conformal | 20 | 0.0413 | -0.0057 | 15 |
| adaptive_ridge | conformal | 30 | 0.6698 | +0.0008 | 14 |
| adaptive_ridge | conformal | 50 | 0.7537 | +0.0002 | 14 |
| normal_prediction | kde | 10 | 0.1070 | +0.0032 | 15 |
| normal_prediction | kde | 20 | 0.0555 | +0.0069 | 15 |
| normal_prediction | kde | 30 | 0.0464 | +0.0119 | 14 |
| normal_prediction | kde | 50 | 0.0869 | +0.0060 | 14 |

## F1 (ngưỡng tham chiếu dùng nhãn: F1 TB = 0.976)

| α | Phương pháp | n | F1 TB | chênh F1 | tỉ lệ xác định |
|---|---|---|---|---|---|
| 5% | quantile | 20 | 0.946 | 0.030 | 1.00 |
| 5% | quantile | 50 | 0.948 | 0.029 | 1.00 |
| 5% | quantile | all | 0.949 | 0.027 | 1.00 |
| 5% | mean_ksigma | 20 | 0.946 | 0.029 | 1.00 |
| 5% | mean_ksigma | 50 | 0.949 | 0.028 | 1.00 |
| 5% | mean_ksigma | all | 0.952 | 0.024 | 1.00 |
| 5% | kde | 20 | 0.939 | 0.037 | 1.00 |
| 5% | kde | 50 | 0.945 | 0.032 | 1.00 |
| 5% | kde | all | 0.946 | 0.029 | 1.00 |
| 5% | evt | 20 | nan | nan | 0.00 |
| 5% | evt | 50 | 0.944 | 0.034 | 1.00 |
| 5% | evt | all | 0.945 | 0.032 | 0.93 |
| 5% | conformal | 20 | 0.929 | 0.047 | 1.00 |
| 5% | conformal | 50 | 0.941 | 0.036 | 1.00 |
| 5% | conformal | all | 0.948 | 0.028 | 1.00 |
| 5% | tolerance | 20 | nan | nan | 0.00 |
| 5% | tolerance | 50 | 0.906 | 0.072 | 1.00 |
| 5% | tolerance | all | 0.933 | 0.044 | 0.93 |
| 5% | normal_prediction | 20 | 0.945 | 0.030 | 1.00 |
| 5% | normal_prediction | 50 | 0.949 | 0.029 | 1.00 |
| 5% | normal_prediction | all | 0.951 | 0.024 | 1.00 |
| 5% | normal_tolerance | 20 | 0.938 | 0.038 | 1.00 |
| 5% | normal_tolerance | 50 | 0.945 | 0.032 | 1.00 |
| 5% | normal_tolerance | all | 0.948 | 0.028 | 1.00 |
| 1% | quantile | 20 | 0.934 | 0.042 | 1.00 |
| 1% | quantile | 50 | 0.927 | 0.050 | 1.00 |
| 1% | quantile | all | 0.932 | 0.043 | 1.00 |
| 1% | mean_ksigma | 20 | 0.936 | 0.040 | 1.00 |
| 1% | mean_ksigma | 50 | 0.939 | 0.039 | 1.00 |
| 1% | mean_ksigma | all | 0.939 | 0.037 | 1.00 |
| 1% | kde | 20 | 0.917 | 0.059 | 1.00 |
| 1% | kde | 50 | 0.902 | 0.076 | 1.00 |
| 1% | kde | all | 0.896 | 0.080 | 1.00 |
| 1% | evt | 20 | nan | nan | 0.00 |
| 1% | evt | 50 | 0.917 | 0.060 | 1.00 |
| 1% | evt | all | 0.917 | 0.061 | 0.93 |
| 1% | conformal | 20 | nan | nan | 0.00 |
| 1% | conformal | 50 | nan | nan | 0.00 |
| 1% | conformal | all | 0.993 | 0.007 | 0.07 |
| 1% | tolerance | 20 | nan | nan | 0.00 |
| 1% | tolerance | 50 | nan | nan | 0.00 |
| 1% | tolerance | all | nan | nan | 0.00 |
| 1% | normal_prediction | 20 | 0.929 | 0.046 | 1.00 |
| 1% | normal_prediction | 50 | 0.936 | 0.041 | 1.00 |
| 1% | normal_prediction | all | 0.938 | 0.038 | 1.00 |
| 1% | normal_tolerance | 20 | 0.915 | 0.061 | 1.00 |
| 1% | normal_tolerance | 50 | 0.926 | 0.051 | 1.00 |
| 1% | normal_tolerance | all | 0.932 | 0.044 | 1.00 |
