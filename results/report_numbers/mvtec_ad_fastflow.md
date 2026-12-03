# Số liệu báo cáo: mvtec_ad × fastflow (α = 5%)

AUROC cấp ảnh TB: 92.9% (15 loại)

## Lệch phân phối (Mann–Whitney một phía, Holm)

| Loại | P(test > calib) | p | p Holm |
|---|---|---|---|
| carpet | 0.83 | 0.0000 | 0.0000 |
| leather | 0.77 | 0.0000 | 0.0001 |
| hazelnut | 0.73 | 0.0000 | 0.0001 |
| grid | 0.70 | 0.0023 | 0.0277 |
| zipper | 0.63 | 0.0154 | 0.1698 |
| wood | 0.63 | 0.0376 | 0.3758 |
| bottle | 0.57 | 0.1730 | 1.0000 |
| screw | 0.55 | 0.1815 | 1.0000 |
| metal_nut | 0.54 | 0.2767 | 1.0000 |
| toothbrush | 0.54 | 0.3558 | 1.0000 |
| transistor | 0.53 | 0.3094 | 1.0000 |
| capsule | 0.52 | 0.4165 | 1.0000 |
| cable | 0.51 | 0.3911 | 1.0000 |
| tile | 0.51 | 0.4318 | 1.0000 |
| pill | 0.48 | 0.6073 | 1.0000 |

Lệch có ý nghĩa: carpet, grid, hazelnut, leather; Spearman(lệch, AUROC) ρ = 0.30, p = 0.28

## FPR gộp: mọi phương pháp

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| adaptive_gbr | 10.5 (13.3) /15 | 10.7 (12.7) /15 | 9.8 (11.2) /14 | 10.0 (10.8) /14 | 9.6 (9.6) /15 |
| adaptive_huber | 12.6 (14.9) /15 | 10.9 (12.7) /15 | 9.6 (11.2) /14 | 9.4 (11.0) /14 | 9.2 (9.2) /15 |
| adaptive_n_only | 11.7 (14.8) /15 | 10.2 (12.7) /15 | 9.0 (10.6) /14 | 8.8 (9.9) /14 | 9.4 (9.4) /15 |
| adaptive_ridge | 10.8 (13.1) /15 | 10.0 (11.8) /15 | 8.9 (10.4) /14 | 9.1 (10.8) /14 | 9.2 (9.2) /15 |
| adaptive_ridge_clip | 11.5 (14.1) /15 | 10.3 (12.4) /15 | 9.0 (10.1) /14 | 9.0 (10.4) /14 | 9.0 (9.0) /15 |
| adaptive_shape_only | 11.8 (14.2) /15 | 10.4 (12.4) /15 | 9.0 (10.1) /14 | 8.8 (9.9) /14 | 9.0 (9.0) /15 |
| conformal | – | 10.8 (13.5) /15 | 7.6 (10.5) /14 | 9.1 (10.8) /14 | 12.2 (12.2) /15 |
| evt | – | – | – | 11.9 (13.4) /14 | – |
| k_const | 13.5 (16.9) /15 | 11.8 (14.4) /15 | 10.7 (12.3) /14 | 10.8 (12.1) /14 | 10.7 (10.7) /15 |
| kde | 14.0 (17.6) /15 | 12.1 (14.8) /15 | 11.8 (13.3) /14 | 11.3 (12.5) /14 | 11.6 (11.6) /15 |
| mean_ksigma | 18.2 (21.2) /15 | 16.3 (18.4) /15 | 15.4 (17.4) /14 | 14.5 (15.8) /14 | 14.6 (14.6) /15 |
| normal_prediction | 14.8 (18.2) /15 | 14.8 (16.9) /15 | 14.3 (16.0) /14 | 13.9 (15.2) /14 | 14.1 (14.1) /15 |
| normal_tolerance | 9.8 (12.4) /15 | 10.9 (12.6) /15 | 11.0 (12.2) /14 | 11.5 (12.5) /14 | 11.8 (11.8) /15 |
| quantile | 21.2 (25.9) /15 | 17.7 (20.2) /15 | 15.6 (17.6) /14 | 13.9 (15.4) /14 | 13.1 (13.1) /15 |
| tolerance | – | – | – | 4.8 (7.1) /14 | – |

Ô: FPR gộp TB (phân vị 90% qua lần lặp) /số loại tham gia.

## FPR gộp: nhóm KHÔNG lệch (11 loại)

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| conformal | – | 5.6 (7.5) /11 | 3.5 (4.5) /10 | 4.2 (4.8) /10 | 5.5 (5.5) /11 |
| evt | – | – | – | 5.1 (6.0) /10 | – |
| kde | 8.3 (11.3) /11 | 6.2 (7.5) /11 | 5.2 (6.3) /10 | 4.8 (5.4) /10 | 5.5 (5.5) /11 |
| mean_ksigma | 11.5 (15.0) /11 | 9.4 (11.3) /11 | 8.1 (9.9) /10 | 7.4 (8.7) /10 | 7.5 (7.5) /11 |
| normal_prediction | 8.9 (11.8) /11 | 8.2 (10.1) /11 | 7.2 (9.0) /10 | 6.9 (7.8) /10 | 7.2 (7.2) /11 |
| normal_tolerance | 5.3 (7.8) /11 | 5.4 (6.6) /11 | 4.9 (6.0) /10 | 5.1 (6.0) /10 | 5.8 (5.8) /11 |
| quantile | 14.1 (18.5) /11 | 10.3 (12.7) /11 | 7.9 (9.9) /10 | 6.5 (7.8) /10 | 6.4 (6.4) /11 |
| tolerance | – | – | – | 2.3 (3.3) /10 | – |

Ô: FPR gộp TB (phân vị 90% qua lần lặp) /số loại tham gia.

## FPR gộp: nhóm LỆCH (carpet, grid, hazelnut, leather)

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| conformal | – | 25.7 (34.7) /4 | 19.0 (28.9) /4 | 22.9 (29.8) /4 | 31.4 (31.4) /4 |
| evt | – | – | – | 30.9 (36.4) /4 | 30.6 (30.6) /4 |
| kde | 30.1 (41.4) /4 | 29.0 (37.3) /4 | 30.0 (36.4) /4 | 29.3 (34.7) /4 | 28.9 (28.9) /4 |
| mean_ksigma | 37.1 (45.5) /4 | 35.9 (42.1) /4 | 35.4 (40.5) /4 | 34.1 (37.2) /4 | 34.7 (34.7) /4 |
| normal_prediction | 31.7 (39.8) /4 | 33.8 (40.5) /4 | 33.9 (38.8) /4 | 33.2 (36.4) /4 | 33.9 (33.9) /4 |
| normal_tolerance | 22.6 (30.7) /4 | 26.6 (33.1) /4 | 28.0 (32.2) /4 | 29.1 (33.1) /4 | 28.9 (28.9) /4 |
| quantile | 41.4 (51.3) /4 | 38.8 (44.7) /4 | 36.9 (42.1) /4 | 34.4 (38.8) /4 | 32.2 (32.2) /4 |
| tolerance | – | – | – | 11.8 (20.7) /4 | 16.5 (16.5) /4 |

Ô: FPR gộp TB (phân vị 90% qua lần lặp) /số loại tham gia.

## FNR gộp

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| adaptive_gbr | 34.3 | 31.9 | 32.4 | 31.9 | 32.5 |
| adaptive_huber | 25.2 | 24.0 | 25.9 | 26.3 | 26.6 |
| adaptive_n_only | 26.7 | 25.9 | 27.0 | 26.4 | 27.0 |
| adaptive_ridge | 29.8 | 26.6 | 28.1 | 27.5 | 27.1 |
| adaptive_ridge_clip | 27.7 | 25.6 | 27.6 | 27.6 | 27.9 |
| adaptive_shape_only | 27.3 | 25.6 | 27.4 | 27.7 | 28.9 |
| conformal | – | 28.6 | 31.5 | 26.6 | 24.8 |
| evt | – | – | – | 22.9 | – |
| k_const | 23.4 | 22.5 | 23.4 | 23.1 | 23.7 |
| kde | 23.7 | 24.0 | 23.2 | 22.8 | 22.3 |
| mean_ksigma | 18.2 | 18.0 | 18.0 | 17.9 | 17.9 |
| normal_prediction | 21.6 | 19.4 | 19.0 | 18.5 | 18.4 |
| normal_tolerance | 31.2 | 25.2 | 23.3 | 21.8 | 21.0 |
| quantile | 16.7 | 17.9 | 19.2 | 19.8 | 19.9 |
| tolerance | – | – | – | 37.7 | – |

## Bootstrap 95% theo loại (FPR gộp)

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| quantile | 21.2 [14.5; 29.6] | 17.7 [10.6; 27.0] | 15.6 [8.2; 25.3] | 13.9 [6.8; 23.4] | 13.1 [6.2; 22.4] |
| mean_ksigma | 18.2 [11.4; 26.8] | 16.3 [9.1; 25.7] | 15.4 [8.3; 25.0] | 14.5 [7.4; 24.0] | 14.6 [7.1; 24.3] |
| kde | 14.0 [8.1; 21.7] | 12.1 [5.8; 20.6] | 11.8 [5.2; 21.2] | 11.3 [4.8; 20.3] | 11.6 [5.1; 20.9] |
| evt | – | – | – | 11.9 [5.1; 21.3] | – |
| conformal | – | 10.8 [5.5; 18.2] | 7.6 [3.4; 13.9] | 9.1 [4.2; 16.2] | 12.2 [5.5; 21.4] |
| tolerance | – | – | – | 4.8 [1.9; 9.3] | – |
| normal_prediction | 14.8 [8.5; 23.0] | 14.8 [7.9; 24.1] | 14.3 [7.2; 23.7] | 13.9 [6.8; 23.3] | 14.1 [6.7; 24.0] |
| normal_tolerance | 9.8 [4.6; 16.8] | 10.9 [4.8; 19.4] | 11.0 [4.8; 20.0] | 11.5 [4.9; 20.5] | 11.8 [5.0; 21.1] |
| k_const | 13.5 [7.2; 21.7] | 11.8 [5.7; 20.4] | 10.7 [4.6; 19.6] | 10.8 [4.3; 20.1] | 10.7 [4.3; 19.7] |
| adaptive_n_only | 11.7 [5.9; 19.6] | 10.2 [4.4; 18.7] | 9.0 [3.3; 17.7] | 8.8 [2.9; 18.1] | 9.4 [3.2; 18.4] |
| adaptive_shape_only | 11.8 [5.5; 20.0] | 10.4 [4.2; 19.2] | 9.0 [2.9; 18.0] | 8.8 [2.3; 18.4] | 9.0 [2.3; 18.7] |
| adaptive_ridge | 10.8 [4.7; 18.7] | 10.0 [3.9; 18.5] | 8.9 [2.8; 17.6] | 9.1 [2.5; 18.7] | 9.2 [2.4; 19.0] |
| adaptive_ridge_clip | 11.5 [5.2; 19.8] | 10.3 [4.2; 19.1] | 9.0 [2.9; 18.0] | 9.0 [2.4; 18.6] | 9.0 [2.3; 18.7] |
| adaptive_huber | 12.6 [6.2; 21.0] | 10.9 [4.5; 20.0] | 9.6 [3.3; 18.8] | 9.4 [2.8; 19.2] | 9.2 [2.4; 19.0] |
| adaptive_gbr | 10.5 [4.9; 17.5] | 10.7 [4.6; 18.9] | 9.8 [3.4; 18.4] | 10.0 [3.1; 19.1] | 9.6 [2.4; 19.1] |

## Wilcoxon ghép cặp theo loại trên |FPR − α| (median_diff < 0: a gần mục tiêu hơn)

| a | b | n | p | median_diff | số cặp |
|---|---|---|---|---|---|
| adaptive_ridge | k_const | 10 | 0.0392 | -0.0075 | 15 |
| adaptive_ridge | k_const | 20 | 0.2489 | +0.0000 | 15 |
| adaptive_ridge | k_const | 30 | 0.4328 | -0.0001 | 14 |
| adaptive_ridge | k_const | 50 | 0.7537 | +0.0009 | 14 |
| adaptive_ridge_clip | k_const | 10 | 0.0277 | -0.0068 | 15 |
| adaptive_ridge_clip | k_const | 20 | 0.1961 | -0.0014 | 15 |
| adaptive_ridge_clip | k_const | 30 | 0.4802 | -0.0006 | 14 |
| adaptive_ridge_clip | k_const | 50 | 0.9375 | +0.0012 | 14 |
| adaptive_huber | k_const | 10 | 0.3109 | -0.0006 | 15 |
| adaptive_huber | k_const | 20 | 0.3109 | -0.0003 | 15 |
| adaptive_huber | k_const | 30 | 0.9375 | +0.0004 | 14 |
| adaptive_huber | k_const | 50 | 0.8753 | +0.0013 | 14 |
| adaptive_gbr | k_const | 10 | 0.0219 | -0.0078 | 15 |
| adaptive_gbr | k_const | 20 | 0.7532 | +0.0000 | 15 |
| adaptive_gbr | k_const | 30 | 0.8753 | +0.0003 | 14 |
| adaptive_gbr | k_const | 50 | 0.7897 | +0.0000 | 14 |
| adaptive_n_only | k_const | 10 | 0.0043 | -0.0052 | 15 |
| adaptive_n_only | k_const | 20 | 0.0071 | -0.0078 | 15 |
| adaptive_n_only | k_const | 30 | 0.0869 | -0.0048 | 14 |
| adaptive_n_only | k_const | 50 | 0.0995 | -0.0037 | 14 |
| adaptive_shape_only | k_const | 10 | 0.0392 | -0.0053 | 15 |
| adaptive_shape_only | k_const | 20 | 0.2213 | -0.0003 | 15 |
| adaptive_shape_only | k_const | 30 | 0.4802 | -0.0003 | 14 |
| adaptive_shape_only | k_const | 50 | 0.8753 | +0.0010 | 14 |
| adaptive_ridge_clip | adaptive_n_only | 10 | 0.5096 | +0.0000 | 15 |
| adaptive_ridge_clip | adaptive_n_only | 20 | 0.7532 | +0.0000 | 15 |
| adaptive_ridge_clip | adaptive_n_only | 30 | 0.6496 | +0.0015 | 14 |
| adaptive_ridge_clip | adaptive_n_only | 50 | 0.9594 | +0.0000 | 14 |
| adaptive_n_only | normal_prediction | 10 | 0.0001 | -0.0098 | 15 |
| adaptive_n_only | normal_prediction | 20 | 0.0019 | -0.0115 | 15 |
| adaptive_n_only | normal_prediction | 30 | 0.0785 | -0.0173 | 14 |
| adaptive_n_only | normal_prediction | 50 | 0.0844 | -0.0145 | 14 |
| adaptive_ridge_clip | normal_tolerance | 10 | 0.3305 | +0.0008 | 15 |
| adaptive_ridge_clip | normal_tolerance | 20 | 0.7532 | +0.0000 | 15 |
| adaptive_ridge_clip | normal_tolerance | 30 | 0.6002 | +0.0005 | 14 |
| adaptive_ridge_clip | normal_tolerance | 50 | 0.7537 | +0.0026 | 14 |
| adaptive_ridge | normal_tolerance | 10 | 0.4703 | +0.0000 | 15 |
| adaptive_ridge | normal_tolerance | 20 | 0.7532 | +0.0003 | 15 |
| adaptive_ridge | normal_tolerance | 30 | 0.4631 | +0.0005 | 14 |
| adaptive_ridge | normal_tolerance | 50 | 0.9375 | +0.0028 | 14 |
| adaptive_ridge | kde | 10 | 0.0215 | -0.0145 | 15 |
| adaptive_ridge | kde | 20 | 0.2719 | -0.0011 | 15 |
| adaptive_ridge | kde | 30 | 0.3454 | -0.0002 | 14 |
| adaptive_ridge | kde | 50 | 0.9375 | +0.0011 | 14 |
| adaptive_ridge | conformal | 20 | 0.6832 | +0.0016 | 15 |
| adaptive_ridge | conformal | 30 | 0.4263 | +0.0034 | 14 |
| adaptive_ridge | conformal | 50 | 0.3465 | +0.0018 | 14 |
| normal_prediction | kde | 10 | 0.1981 | +0.0014 | 15 |
| normal_prediction | kde | 20 | 0.0023 | +0.0080 | 15 |
| normal_prediction | kde | 30 | 0.0494 | +0.0082 | 14 |
| normal_prediction | kde | 50 | 0.0995 | +0.0025 | 14 |

## F1 (ngưỡng tham chiếu dùng nhãn: F1 TB = 0.939)

| α | Phương pháp | n | F1 TB | chênh F1 | tỉ lệ xác định |
|---|---|---|---|---|---|
| 5% | quantile | 20 | 0.869 | 0.070 | 1.00 |
| 5% | quantile | 50 | 0.863 | 0.077 | 1.00 |
| 5% | quantile | all | 0.865 | 0.074 | 1.00 |
| 5% | mean_ksigma | 20 | 0.870 | 0.070 | 1.00 |
| 5% | mean_ksigma | 50 | 0.875 | 0.065 | 1.00 |
| 5% | mean_ksigma | all | 0.876 | 0.064 | 1.00 |
| 5% | kde | 20 | 0.837 | 0.103 | 1.00 |
| 5% | kde | 50 | 0.848 | 0.092 | 1.00 |
| 5% | kde | all | 0.850 | 0.089 | 1.00 |
| 5% | evt | 20 | nan | nan | 0.00 |
| 5% | evt | 50 | 0.846 | 0.094 | 1.00 |
| 5% | evt | all | 0.851 | 0.090 | 0.93 |
| 5% | conformal | 20 | 0.801 | 0.138 | 1.00 |
| 5% | conformal | 50 | 0.826 | 0.114 | 1.00 |
| 5% | conformal | all | 0.824 | 0.115 | 1.00 |
| 5% | tolerance | 20 | nan | nan | 0.00 |
| 5% | tolerance | 50 | 0.747 | 0.193 | 1.00 |
| 5% | tolerance | all | 0.740 | 0.200 | 0.93 |
| 5% | normal_prediction | 20 | 0.863 | 0.076 | 1.00 |
| 5% | normal_prediction | 50 | 0.873 | 0.068 | 1.00 |
| 5% | normal_prediction | all | 0.872 | 0.067 | 1.00 |
| 5% | normal_tolerance | 20 | 0.827 | 0.112 | 1.00 |
| 5% | normal_tolerance | 50 | 0.853 | 0.087 | 1.00 |
| 5% | normal_tolerance | all | 0.856 | 0.083 | 1.00 |
| 1% | quantile | 20 | 0.819 | 0.120 | 1.00 |
| 1% | quantile | 50 | 0.790 | 0.150 | 1.00 |
| 1% | quantile | all | 0.779 | 0.160 | 1.00 |
| 1% | mean_ksigma | 20 | 0.816 | 0.123 | 1.00 |
| 1% | mean_ksigma | 50 | 0.825 | 0.116 | 1.00 |
| 1% | mean_ksigma | all | 0.821 | 0.118 | 1.00 |
| 1% | kde | 20 | 0.728 | 0.211 | 1.00 |
| 1% | kde | 50 | 0.730 | 0.210 | 1.00 |
| 1% | kde | all | 0.724 | 0.215 | 1.00 |
| 1% | evt | 20 | nan | nan | 0.00 |
| 1% | evt | 50 | 0.769 | 0.172 | 1.00 |
| 1% | evt | all | 0.760 | 0.180 | 0.93 |
| 1% | conformal | 20 | nan | nan | 0.00 |
| 1% | conformal | 50 | nan | nan | 0.00 |
| 1% | conformal | all | 0.672 | 0.181 | 0.07 |
| 1% | tolerance | 20 | nan | nan | 0.00 |
| 1% | tolerance | 50 | nan | nan | 0.00 |
| 1% | tolerance | all | nan | nan | 0.00 |
| 1% | normal_prediction | 20 | 0.779 | 0.160 | 1.00 |
| 1% | normal_prediction | 50 | 0.814 | 0.126 | 1.00 |
| 1% | normal_prediction | all | 0.813 | 0.126 | 1.00 |
| 1% | normal_tolerance | 20 | 0.706 | 0.233 | 1.00 |
| 1% | normal_tolerance | 50 | 0.774 | 0.166 | 1.00 |
| 1% | normal_tolerance | all | 0.779 | 0.160 | 1.00 |
