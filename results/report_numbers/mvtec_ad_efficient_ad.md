# Số liệu báo cáo: mvtec_ad × efficient_ad (α = 5%)

AUROC cấp ảnh TB: 95.0% (15 loại)

## Lệch phân phối (Mann–Whitney một phía, Holm)

| Loại | P(test > calib) | p | p Holm |
|---|---|---|---|
| leather | 0.94 | 0.0000 | 0.0000 |
| carpet | 0.87 | 0.0000 | 0.0000 |
| bottle | 0.63 | 0.0364 | 0.4731 |
| grid | 0.59 | 0.0980 | 1.0000 |
| capsule | 0.59 | 0.1037 | 1.0000 |
| transistor | 0.58 | 0.0646 | 0.7748 |
| zipper | 0.56 | 0.1527 | 1.0000 |
| metal_nut | 0.56 | 0.2023 | 1.0000 |
| cable | 0.53 | 0.2567 | 1.0000 |
| hazelnut | 0.44 | 0.8681 | 1.0000 |
| screw | 0.41 | 0.9453 | 1.0000 |
| pill | 0.41 | 0.9168 | 1.0000 |
| toothbrush | 0.41 | 0.8094 | 1.0000 |
| tile | 0.40 | 0.9493 | 1.0000 |
| wood | 0.33 | 0.9869 | 1.0000 |

Lệch có ý nghĩa: carpet, leather; Spearman(lệch, AUROC) ρ = 0.07, p = 0.81

## FPR gộp: mọi phương pháp

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| adaptive_gbr | 9.7 (12.9) /15 | 9.7 (12.0) /15 | 10.1 (12.1) /14 | 9.3 (10.8) /14 | 8.1 (8.1) /15 |
| adaptive_huber | 12.6 (18.9) /15 | 11.4 (20.4) /15 | 14.1 (22.9) /14 | 13.1 (20.3) /14 | 12.2 (12.2) /15 |
| adaptive_n_only | 9.2 (13.3) /15 | 8.6 (10.9) /15 | 9.9 (12.6) /14 | 10.5 (11.9) /14 | 10.1 (10.1) /15 |
| adaptive_ridge | 10.5 (16.4) /15 | 10.8 (20.3) /15 | 14.9 (21.8) /14 | 16.0 (22.7) /14 | 15.4 (15.4) /15 |
| adaptive_ridge_clip | 11.2 (18.0) /15 | 10.7 (19.5) /15 | 14.1 (21.6) /14 | 13.4 (21.4) /14 | 11.8 (11.8) /15 |
| adaptive_shape_only | 12.2 (17.2) /15 | 10.4 (12.2) /15 | 13.4 (22.0) /14 | 12.0 (21.4) /14 | 10.5 (10.5) /15 |
| conformal | – | 8.7 (11.8) /15 | 7.3 (9.2) /14 | 8.7 (9.7) /14 | 9.4 (9.4) /15 |
| evt | – | – | – | 10.7 (13.2) /14 | – |
| k_const | 13.0 (17.2) /15 | 10.9 (13.3) /15 | 11.4 (14.1) /14 | 10.6 (12.1) /14 | 9.9 (9.9) /15 |
| kde | 13.5 (18.8) /15 | 10.8 (13.9) /15 | 11.7 (14.3) /14 | 10.2 (12.4) /14 | 9.2 (9.2) /15 |
| mean_ksigma | 17.6 (21.9) /15 | 15.7 (18.2) /15 | 15.6 (17.8) /14 | 14.1 (15.2) /14 | 13.5 (13.5) /15 |
| normal_prediction | 15.1 (19.5) /15 | 14.5 (16.9) /15 | 14.9 (16.9) /14 | 13.8 (15.2) /14 | 13.5 (13.5) /15 |
| normal_tolerance | 11.2 (15.2) /15 | 11.0 (13.7) /15 | 12.2 (14.5) /14 | 11.6 (13.2) /14 | 11.6 (11.6) /15 |
| quantile | 18.5 (23.6) /15 | 15.6 (18.4) /15 | 14.3 (17.4) /14 | 12.0 (14.1) /14 | 10.9 (10.9) /15 |
| tolerance | – | – | – | 4.7 (6.0) /14 | – |

Ô: FPR gộp TB (phân vị 90% qua lần lặp) /số loại tham gia.

## FPR gộp: nhóm KHÔNG lệch (13 loại)

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| conformal | – | 5.0 (6.6) /13 | 3.7 (4.6) /12 | 4.8 (5.3) /12 | 5.2 (5.2) /13 |
| evt | – | – | – | 5.9 (6.6) /12 | – |
| kde | 8.6 (12.7) /13 | 6.2 (8.1) /13 | 6.2 (7.4) /12 | 5.6 (6.1) /12 | 4.9 (4.9) /13 |
| mean_ksigma | 11.5 (16.0) /13 | 9.0 (11.3) /13 | 8.4 (9.9) /12 | 7.4 (8.4) /12 | 6.9 (6.9) /13 |
| normal_prediction | 9.7 (13.6) /13 | 8.2 (10.3) /13 | 7.9 (9.6) /12 | 7.2 (8.1) /12 | 6.9 (6.9) /13 |
| normal_tolerance | 6.7 (9.4) /13 | 6.1 (7.6) /13 | 6.3 (7.3) /12 | 6.0 (6.6) /12 | 5.9 (5.9) /13 |
| quantile | 12.5 (17.6) /13 | 9.2 (12.3) /13 | 8.0 (9.4) /12 | 6.7 (7.9) /12 | 6.4 (6.4) /13 |
| tolerance | – | – | – | 2.2 (3.3) /12 | – |

Ô: FPR gộp TB (phân vị 90% qua lần lặp) /số loại tham gia.

## FPR gộp: nhóm LỆCH (carpet, leather)

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| conformal | – | 33.8 (52.0) /2 | 31.1 (42.5) /2 | 34.6 (41.7) /2 | 38.3 (38.3) /2 |
| evt | – | – | – | 42.1 (58.7) /2 | 41.7 (41.7) /2 |
| kde | 46.4 (73.7) /2 | 42.3 (63.7) /2 | 47.7 (68.5) /2 | 40.8 (58.7) /2 | 38.3 (38.3) /2 |
| mean_ksigma | 59.0 (81.7) /2 | 61.0 (76.8) /2 | 63.3 (73.5) /2 | 58.3 (63.5) /2 | 58.3 (58.3) /2 |
| normal_prediction | 52.2 (76.7) /2 | 57.0 (71.8) /2 | 61.1 (71.7) /2 | 57.2 (63.3) /2 | 58.3 (58.3) /2 |
| normal_tolerance | 41.8 (68.3) /2 | 44.7 (61.8) /2 | 51.0 (66.8) /2 | 48.8 (58.3) /2 | 50.0 (50.0) /2 |
| quantile | 59.2 (82.0) /2 | 59.2 (81.8) /2 | 56.1 (76.7) /2 | 46.9 (68.3) /2 | 41.7 (41.7) /2 |
| tolerance | – | – | – | 20.8 (31.7) /2 | 26.7 (26.7) /2 |

Ô: FPR gộp TB (phân vị 90% qua lần lặp) /số loại tham gia.

## FNR gộp

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| adaptive_gbr | 27.6 | 25.5 | 25.5 | 26.3 | 26.7 |
| adaptive_huber | 22.0 | 21.7 | 22.2 | 21.2 | 20.7 |
| adaptive_n_only | 25.0 | 25.0 | 25.3 | 23.9 | 23.4 |
| adaptive_ridge | 25.1 | 23.2 | 23.0 | 21.6 | 21.1 |
| adaptive_ridge_clip | 23.6 | 22.7 | 23.0 | 21.9 | 21.7 |
| adaptive_shape_only | 22.0 | 23.1 | 23.5 | 23.3 | 23.5 |
| conformal | – | 24.1 | 27.2 | 23.9 | 21.7 |
| evt | – | – | – | 20.7 | – |
| k_const | 19.8 | 21.7 | 23.3 | 23.6 | 24.2 |
| kde | 19.4 | 21.6 | 21.5 | 21.8 | 21.2 |
| mean_ksigma | 16.0 | 17.7 | 18.5 | 19.8 | 19.9 |
| normal_prediction | 17.8 | 18.7 | 19.2 | 20.2 | 20.4 |
| normal_tolerance | 21.8 | 21.6 | 21.7 | 22.2 | 22.5 |
| quantile | 15.5 | 17.3 | 18.1 | 18.7 | 18.6 |
| tolerance | – | – | – | 31.0 | – |

## Bootstrap 95% theo loại (FPR gộp)

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| quantile | 18.5 [11.6; 27.9] | 15.6 [8.3; 26.1] | 14.3 [7.0; 24.6] | 12.0 [5.7; 20.6] | 10.9 [5.5; 18.5] |
| mean_ksigma | 17.6 [10.7; 27.2] | 15.7 [8.2; 26.6] | 15.6 [7.2; 28.1] | 14.1 [6.1; 25.8] | 13.5 [5.8; 24.7] |
| kde | 13.5 [7.9; 21.1] | 10.8 [5.5; 18.5] | 11.7 [5.2; 20.6] | 10.2 [4.4; 17.8] | 9.2 [4.1; 16.4] |
| evt | – | – | – | 10.7 [4.9; 18.5] | – |
| conformal | – | 8.7 [4.3; 14.9] | 7.3 [2.8; 13.3] | 8.7 [3.6; 15.6] | 9.4 [4.2; 16.7] |
| tolerance | – | – | – | 4.7 [1.6; 8.8] | – |
| normal_prediction | 15.1 [8.8; 23.8] | 14.5 [7.4; 24.8] | 14.9 [6.8; 26.9] | 13.8 [6.0; 25.2] | 13.5 [5.8; 24.7] |
| normal_tolerance | 11.2 [5.9; 18.3] | 11.0 [5.3; 19.2] | 12.2 [5.3; 21.9] | 11.6 [4.9; 20.8] | 11.6 [5.0; 21.0] |
| k_const | 13.0 [7.0; 21.5] | 10.9 [5.1; 19.2] | 11.4 [4.4; 21.3] | 10.6 [4.0; 19.4] | 9.9 [3.7; 18.3] |
| adaptive_n_only | 9.2 [4.3; 15.8] | 8.6 [3.6; 15.3] | 9.9 [3.3; 18.7] | 10.5 [3.9; 19.3] | 10.1 [3.7; 18.8] |
| adaptive_shape_only | 12.2 [6.2; 19.3] | 10.4 [4.8; 17.1] | 13.4 [4.7; 22.2] | 12.0 [4.5; 19.8] | 10.5 [4.4; 18.0] |
| adaptive_ridge | 10.5 [5.1; 17.0] | 10.8 [4.6; 18.2] | 14.9 [4.5; 25.8] | 16.0 [5.2; 27.6] | 15.4 [5.5; 26.4] |
| adaptive_ridge_clip | 11.2 [5.6; 18.0] | 10.7 [4.6; 17.8] | 14.1 [4.6; 24.0] | 13.4 [4.9; 22.0] | 11.8 [5.2; 19.1] |
| adaptive_huber | 12.6 [6.5; 20.1] | 11.4 [5.4; 18.5] | 14.1 [5.2; 23.1] | 13.1 [5.8; 21.0] | 12.2 [5.4; 20.3] |
| adaptive_gbr | 9.7 [4.2; 16.9] | 9.7 [3.8; 17.6] | 10.1 [3.5; 19.0] | 9.3 [3.2; 17.5] | 8.1 [3.0; 15.1] |

## Wilcoxon ghép cặp theo loại trên |FPR − α| (median_diff < 0: a gần mục tiêu hơn)

| a | b | n | p | median_diff | số cặp |
|---|---|---|---|---|---|
| adaptive_ridge | k_const | 10 | 0.8753 | +0.0009 | 15 |
| adaptive_ridge | k_const | 20 | 0.4326 | +0.0057 | 15 |
| adaptive_ridge | k_const | 30 | 0.3910 | +0.0022 | 14 |
| adaptive_ridge | k_const | 50 | 0.2860 | +0.0033 | 14 |
| adaptive_ridge_clip | k_const | 10 | 0.7532 | +0.0000 | 15 |
| adaptive_ridge_clip | k_const | 20 | 0.4326 | +0.0046 | 15 |
| adaptive_ridge_clip | k_const | 30 | 0.3109 | +0.0023 | 14 |
| adaptive_ridge_clip | k_const | 50 | 0.3281 | +0.0031 | 14 |
| adaptive_huber | k_const | 10 | 0.8261 | -0.0021 | 15 |
| adaptive_huber | k_const | 20 | 0.3003 | +0.0036 | 15 |
| adaptive_huber | k_const | 30 | 0.2958 | +0.0035 | 14 |
| adaptive_huber | k_const | 50 | 0.3281 | +0.0013 | 14 |
| adaptive_gbr | k_const | 10 | 0.0736 | -0.0033 | 15 |
| adaptive_gbr | k_const | 20 | 0.9721 | +0.0000 | 15 |
| adaptive_gbr | k_const | 30 | 0.2676 | +0.0028 | 14 |
| adaptive_gbr | k_const | 50 | 0.9292 | +0.0000 | 14 |
| adaptive_n_only | k_const | 10 | 0.0063 | -0.0142 | 15 |
| adaptive_n_only | k_const | 20 | 0.2213 | +0.0000 | 15 |
| adaptive_n_only | k_const | 30 | 0.5067 | +0.0000 | 14 |
| adaptive_n_only | k_const | 50 | 0.3980 | +0.0000 | 14 |
| adaptive_shape_only | k_const | 10 | 0.8261 | -0.0008 | 15 |
| adaptive_shape_only | k_const | 20 | 0.7007 | +0.0000 | 15 |
| adaptive_shape_only | k_const | 30 | 0.3575 | +0.0033 | 14 |
| adaptive_shape_only | k_const | 50 | 0.5076 | +0.0000 | 14 |
| adaptive_ridge_clip | adaptive_n_only | 10 | 0.2209 | +0.0025 | 15 |
| adaptive_ridge_clip | adaptive_n_only | 20 | 0.2489 | +0.0013 | 15 |
| adaptive_ridge_clip | adaptive_n_only | 30 | 0.3824 | +0.0036 | 14 |
| adaptive_ridge_clip | adaptive_n_only | 50 | 0.3863 | +0.0010 | 14 |
| adaptive_n_only | normal_prediction | 10 | 0.0015 | -0.0366 | 15 |
| adaptive_n_only | normal_prediction | 20 | 0.0063 | -0.0147 | 15 |
| adaptive_n_only | normal_prediction | 30 | 0.0107 | -0.0178 | 14 |
| adaptive_n_only | normal_prediction | 50 | 0.0295 | -0.0096 | 14 |
| adaptive_ridge_clip | normal_tolerance | 10 | 0.6387 | +0.0027 | 15 |
| adaptive_ridge_clip | normal_tolerance | 20 | 0.5936 | +0.0038 | 15 |
| adaptive_ridge_clip | normal_tolerance | 30 | 0.5830 | +0.0051 | 14 |
| adaptive_ridge_clip | normal_tolerance | 50 | 0.3824 | +0.0021 | 14 |
| adaptive_ridge | normal_tolerance | 10 | 0.5614 | +0.0018 | 15 |
| adaptive_ridge | normal_tolerance | 20 | 0.4703 | +0.0054 | 15 |
| adaptive_ridge | normal_tolerance | 30 | 0.5830 | +0.0051 | 14 |
| adaptive_ridge | normal_tolerance | 50 | 0.2489 | +0.0022 | 14 |
| adaptive_ridge | kde | 10 | 0.2524 | -0.0013 | 15 |
| adaptive_ridge | kde | 20 | 0.6378 | +0.0016 | 15 |
| adaptive_ridge | kde | 30 | 0.7148 | +0.0029 | 14 |
| adaptive_ridge | kde | 50 | 0.1330 | +0.0034 | 14 |
| adaptive_ridge | conformal | 20 | 0.5509 | +0.0008 | 15 |
| adaptive_ridge | conformal | 30 | 0.1726 | +0.0080 | 14 |
| adaptive_ridge | conformal | 50 | 0.0597 | +0.0111 | 14 |
| normal_prediction | kde | 10 | 0.0479 | +0.0034 | 15 |
| normal_prediction | kde | 20 | 0.0132 | +0.0106 | 15 |
| normal_prediction | kde | 30 | 0.0131 | +0.0080 | 14 |
| normal_prediction | kde | 50 | 0.0785 | +0.0040 | 14 |

## F1 (ngưỡng tham chiếu dùng nhãn: F1 TB = 0.949)

| α | Phương pháp | n | F1 TB | chênh F1 | tỉ lệ xác định |
|---|---|---|---|---|---|
| 5% | quantile | 20 | 0.872 | 0.077 | 1.00 |
| 5% | quantile | 50 | 0.867 | 0.079 | 1.00 |
| 5% | quantile | all | 0.875 | 0.073 | 1.00 |
| 5% | mean_ksigma | 20 | 0.858 | 0.091 | 1.00 |
| 5% | mean_ksigma | 50 | 0.824 | 0.122 | 1.00 |
| 5% | mean_ksigma | all | 0.829 | 0.119 | 1.00 |
| 5% | kde | 20 | 0.839 | 0.109 | 1.00 |
| 5% | kde | 50 | 0.836 | 0.110 | 1.00 |
| 5% | kde | all | 0.852 | 0.097 | 1.00 |
| 5% | evt | 20 | nan | nan | 0.00 |
| 5% | evt | 50 | 0.853 | 0.093 | 1.00 |
| 5% | evt | all | 0.856 | 0.090 | 0.93 |
| 5% | conformal | 20 | 0.821 | 0.127 | 1.00 |
| 5% | conformal | 50 | 0.819 | 0.127 | 1.00 |
| 5% | conformal | all | 0.853 | 0.095 | 1.00 |
| 5% | tolerance | 20 | nan | nan | 0.00 |
| 5% | tolerance | 50 | 0.746 | 0.200 | 1.00 |
| 5% | tolerance | all | 0.777 | 0.169 | 0.93 |
| 5% | normal_prediction | 20 | 0.853 | 0.096 | 1.00 |
| 5% | normal_prediction | 50 | 0.822 | 0.124 | 1.00 |
| 5% | normal_prediction | all | 0.821 | 0.127 | 1.00 |
| 5% | normal_tolerance | 20 | 0.840 | 0.109 | 1.00 |
| 5% | normal_tolerance | 50 | 0.812 | 0.134 | 1.00 |
| 5% | normal_tolerance | all | 0.812 | 0.136 | 1.00 |
| 1% | quantile | 20 | 0.831 | 0.118 | 1.00 |
| 1% | quantile | 50 | 0.765 | 0.181 | 1.00 |
| 1% | quantile | all | 0.762 | 0.187 | 1.00 |
| 1% | mean_ksigma | 20 | 0.836 | 0.113 | 1.00 |
| 1% | mean_ksigma | 50 | 0.794 | 0.152 | 1.00 |
| 1% | mean_ksigma | all | 0.803 | 0.146 | 1.00 |
| 1% | kde | 20 | 0.801 | 0.148 | 1.00 |
| 1% | kde | 50 | 0.740 | 0.206 | 1.00 |
| 1% | kde | all | 0.739 | 0.210 | 1.00 |
| 1% | evt | 20 | nan | nan | 0.00 |
| 1% | evt | 50 | 0.762 | 0.184 | 1.00 |
| 1% | evt | all | 0.756 | 0.191 | 0.93 |
| 1% | conformal | 20 | nan | nan | 0.00 |
| 1% | conformal | 50 | nan | nan | 0.00 |
| 1% | conformal | all | 0.000 | 0.867 | 0.07 |
| 1% | tolerance | 20 | nan | nan | 0.00 |
| 1% | tolerance | 50 | nan | nan | 0.00 |
| 1% | tolerance | all | nan | nan | 0.00 |
| 1% | normal_prediction | 20 | 0.826 | 0.123 | 1.00 |
| 1% | normal_prediction | 50 | 0.788 | 0.158 | 1.00 |
| 1% | normal_prediction | all | 0.800 | 0.148 | 1.00 |
| 1% | normal_tolerance | 20 | 0.810 | 0.139 | 1.00 |
| 1% | normal_tolerance | 50 | 0.774 | 0.172 | 1.00 |
| 1% | normal_tolerance | all | 0.783 | 0.165 | 1.00 |
