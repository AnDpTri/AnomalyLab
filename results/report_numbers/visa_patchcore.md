# Số liệu báo cáo: visa × patchcore (α = 5%)

AUROC cấp ảnh TB: 90.1% (12 loại)

## Lệch phân phối (Mann–Whitney một phía, Holm)

| Loại | P(test > calib) | p | p Holm |
|---|---|---|---|
| pipe_fryum | 0.59 | 0.0283 | 0.3116 |
| macaroni2 | 0.58 | 0.0084 | 0.1005 |
| pcb2 | 0.56 | 0.0443 | 0.4433 |
| pcb1 | 0.54 | 0.1219 | 1.0000 |
| macaroni1 | 0.53 | 0.2095 | 1.0000 |
| fryum | 0.49 | 0.5498 | 1.0000 |
| candle | 0.49 | 0.6530 | 1.0000 |
| pcb3 | 0.48 | 0.6749 | 1.0000 |
| capsules | 0.48 | 0.6499 | 1.0000 |
| chewinggum | 0.47 | 0.7681 | 1.0000 |
| cashew | 0.46 | 0.7761 | 1.0000 |
| pcb4 | 0.44 | 0.9681 | 1.0000 |

Lệch có ý nghĩa: không; Spearman(lệch, AUROC) ρ = -0.24, p = 0.46

## FPR gộp: mọi phương pháp

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| adaptive_gbr | 6.0 (7.5) /12 | 5.3 (6.5) /12 | 4.7 (5.6) /12 | 4.8 (5.4) /12 | 4.3 (4.3) /12 |
| adaptive_huber | 7.2 (9.5) /12 | 5.6 (6.7) /12 | 5.1 (6.0) /12 | 5.1 (5.9) /12 | 5.0 (5.0) /12 |
| adaptive_n_only | 7.3 (9.9) /12 | 5.7 (7.0) /12 | 5.2 (6.2) /12 | 5.0 (5.9) /12 | 5.5 (5.5) /12 |
| adaptive_ridge | 6.1 (7.9) /12 | 5.0 (5.9) /12 | 4.7 (5.6) /12 | 4.8 (5.7) /12 | 5.2 (5.2) /12 |
| adaptive_ridge_clip | 6.8 (8.9) /12 | 5.4 (6.4) /12 | 4.9 (5.8) /12 | 4.9 (5.7) /12 | 4.6 (4.6) /12 |
| adaptive_shape_only | 7.3 (9.7) /12 | 5.6 (6.6) /12 | 4.9 (5.9) /12 | 4.7 (5.6) /12 | 4.4 (4.4) /12 |
| conformal | – | 4.4 (6.0) /12 | 2.9 (4.4) /12 | 3.9 (4.8) /12 | 3.7 (3.7) /12 |
| evt | – | – | – | 5.0 (6.2) /12 | 4.4 (4.4) /12 |
| k_const | 9.2 (12.6) /12 | 6.5 (7.8) /12 | 5.8 (7.0) /12 | 5.3 (6.2) /12 | 4.5 (4.5) /12 |
| kde | 7.2 (9.7) /12 | 5.0 (6.6) /12 | 4.8 (5.9) /12 | 4.6 (5.5) /12 | 4.1 (4.1) /12 |
| mean_ksigma | 9.7 (13.1) /12 | 7.5 (9.1) /12 | 6.6 (7.9) /12 | 6.1 (7.4) /12 | 5.1 (5.1) /12 |
| normal_prediction | 7.5 (10.1) /12 | 6.6 (8.3) /12 | 6.1 (7.4) /12 | 5.8 (6.9) /12 | 5.1 (5.1) /12 |
| normal_tolerance | 4.6 (6.3) /12 | 4.4 (5.7) /12 | 4.3 (5.6) /12 | 4.5 (5.4) /12 | 4.4 (4.4) /12 |
| quantile | 11.7 (14.9) /12 | 8.3 (10.4) /12 | 7.0 (8.5) /12 | 6.2 (7.4) /12 | 5.0 (5.0) /12 |
| tolerance | – | – | – | 1.8 (2.5) /12 | 3.2 (3.2) /12 |

Ô: FPR gộp TB (phân vị 90% qua lần lặp) /số loại tham gia.

## FNR gộp

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| adaptive_gbr | 32.1 | 32.8 | 33.0 | 32.8 | 32.2 |
| adaptive_huber | 30.5 | 31.8 | 32.1 | 31.6 | 30.7 |
| adaptive_n_only | 31.1 | 32.4 | 32.6 | 32.2 | 30.2 |
| adaptive_ridge | 32.1 | 33.0 | 32.7 | 31.8 | 29.9 |
| adaptive_ridge_clip | 30.9 | 32.3 | 32.4 | 31.8 | 30.4 |
| adaptive_shape_only | 30.4 | 32.0 | 32.4 | 32.3 | 31.7 |
| conformal | – | 38.3 | 42.8 | 37.3 | 33.2 |
| evt | – | – | – | 32.8 | 31.9 |
| k_const | 28.5 | 30.6 | 31.4 | 31.7 | 31.3 |
| kde | 32.6 | 34.6 | 34.2 | 33.5 | 32.8 |
| mean_ksigma | 27.5 | 29.3 | 29.9 | 30.0 | 30.7 |
| normal_prediction | 30.5 | 30.7 | 30.9 | 30.5 | 30.7 |
| normal_tolerance | 37.0 | 35.1 | 34.6 | 33.4 | 31.7 |
| quantile | 26.0 | 29.0 | 30.2 | 30.7 | 32.0 |
| tolerance | – | – | – | 48.0 | 37.3 |

## Bootstrap 95% theo loại (FPR gộp)

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| quantile | 11.7 [10.0; 13.5] | 8.3 [6.5; 10.1] | 7.0 [5.0; 8.8] | 6.2 [4.4; 8.0] | 5.0 [3.1; 6.8] |
| mean_ksigma | 9.7 [7.9; 11.5] | 7.5 [5.7; 9.2] | 6.6 [4.7; 8.3] | 6.1 [4.1; 8.0] | 5.1 [3.2; 7.0] |
| kde | 7.2 [5.6; 8.8] | 5.0 [3.5; 6.5] | 4.8 [3.2; 6.3] | 4.6 [2.9; 6.2] | 4.1 [2.5; 5.5] |
| evt | – | – | – | 5.0 [3.3; 6.7] | 4.4 [2.8; 5.9] |
| conformal | – | 4.4 [3.1; 5.6] | 2.9 [1.8; 3.9] | 3.9 [2.4; 5.2] | 3.7 [2.2; 5.2] |
| tolerance | – | – | – | 1.8 [1.0; 2.6] | 3.2 [1.7; 4.6] |
| normal_prediction | 7.5 [5.8; 9.3] | 6.6 [4.8; 8.3] | 6.1 [4.3; 7.7] | 5.8 [3.9; 7.6] | 5.1 [3.2; 7.0] |
| normal_tolerance | 4.6 [3.0; 6.1] | 4.4 [2.9; 5.9] | 4.3 [2.8; 5.7] | 4.5 [2.8; 6.1] | 4.4 [2.8; 5.9] |
| k_const | 9.2 [7.2; 11.3] | 6.5 [4.7; 8.3] | 5.8 [4.0; 7.5] | 5.3 [3.4; 7.2] | 4.5 [2.8; 6.0] |
| adaptive_n_only | 7.3 [5.3; 9.4] | 5.7 [3.9; 7.4] | 5.2 [3.4; 6.9] | 5.0 [3.2; 6.8] | 5.5 [3.5; 7.5] |
| adaptive_shape_only | 7.3 [5.4; 9.3] | 5.6 [3.8; 7.3] | 4.9 [3.2; 6.6] | 4.7 [3.0; 6.5] | 4.4 [2.8; 5.9] |
| adaptive_ridge | 6.1 [4.4; 7.9] | 5.0 [3.3; 6.6] | 4.7 [3.0; 6.4] | 4.8 [3.1; 6.5] | 5.2 [3.6; 6.8] |
| adaptive_ridge_clip | 6.8 [5.0; 8.7] | 5.4 [3.6; 7.1] | 4.9 [3.2; 6.6] | 4.9 [3.1; 6.6] | 4.6 [3.1; 6.1] |
| adaptive_huber | 7.2 [5.3; 9.2] | 5.6 [3.8; 7.4] | 5.1 [3.3; 6.9] | 5.1 [3.3; 6.8] | 5.0 [3.3; 6.8] |
| adaptive_gbr | 6.0 [4.4; 7.5] | 5.3 [3.7; 6.5] | 4.7 [3.2; 6.1] | 4.8 [3.2; 6.2] | 4.3 [2.9; 5.6] |

## Wilcoxon ghép cặp theo loại trên |FPR − α| (median_diff < 0: a gần mục tiêu hơn)

| a | b | n | p | median_diff | số cặp |
|---|---|---|---|---|---|
| adaptive_ridge | k_const | 10 | 0.0024 | -0.0162 | 12 |
| adaptive_ridge | k_const | 20 | 0.0771 | -0.0049 | 12 |
| adaptive_ridge | k_const | 30 | 0.5186 | -0.0017 | 12 |
| adaptive_ridge | k_const | 50 | 0.4648 | -0.0023 | 12 |
| adaptive_ridge_clip | k_const | 10 | 0.0024 | -0.0095 | 12 |
| adaptive_ridge_clip | k_const | 20 | 0.1055 | -0.0048 | 12 |
| adaptive_ridge_clip | k_const | 30 | 0.3652 | -0.0018 | 12 |
| adaptive_ridge_clip | k_const | 50 | 0.5039 | -0.0015 | 12 |
| adaptive_huber | k_const | 10 | 0.0068 | -0.0093 | 12 |
| adaptive_huber | k_const | 20 | 0.2109 | -0.0033 | 12 |
| adaptive_huber | k_const | 30 | 0.4648 | -0.0017 | 12 |
| adaptive_huber | k_const | 50 | 0.8311 | -0.0007 | 12 |
| adaptive_gbr | k_const | 10 | 0.0024 | -0.0168 | 12 |
| adaptive_gbr | k_const | 20 | 0.0747 | -0.0038 | 12 |
| adaptive_gbr | k_const | 30 | 0.0771 | -0.0057 | 12 |
| adaptive_gbr | k_const | 50 | 0.0879 | -0.0040 | 12 |
| adaptive_n_only | k_const | 10 | 0.0010 | -0.0098 | 12 |
| adaptive_n_only | k_const | 20 | 0.0220 | -0.0027 | 12 |
| adaptive_n_only | k_const | 30 | 0.3394 | -0.0004 | 12 |
| adaptive_n_only | k_const | 50 | 0.4902 | -0.0007 | 12 |
| adaptive_shape_only | k_const | 10 | 0.0093 | -0.0085 | 12 |
| adaptive_shape_only | k_const | 20 | 0.2334 | -0.0029 | 12 |
| adaptive_shape_only | k_const | 30 | 0.4697 | -0.0019 | 12 |
| adaptive_shape_only | k_const | 50 | 0.5771 | -0.0012 | 12 |
| adaptive_ridge_clip | adaptive_n_only | 10 | 0.1455 | -0.0032 | 12 |
| adaptive_ridge_clip | adaptive_n_only | 20 | 0.4131 | -0.0012 | 12 |
| adaptive_ridge_clip | adaptive_n_only | 30 | 0.3013 | -0.0018 | 12 |
| adaptive_ridge_clip | adaptive_n_only | 50 | 0.5771 | -0.0008 | 12 |
| adaptive_n_only | normal_prediction | 10 | 0.8501 | -0.0002 | 12 |
| adaptive_n_only | normal_prediction | 20 | 0.1514 | -0.0038 | 12 |
| adaptive_n_only | normal_prediction | 30 | 0.0122 | -0.0014 | 12 |
| adaptive_n_only | normal_prediction | 50 | 0.5322 | +0.0017 | 12 |
| adaptive_ridge_clip | normal_tolerance | 10 | 0.0049 | +0.0061 | 12 |
| adaptive_ridge_clip | normal_tolerance | 20 | 0.3013 | +0.0009 | 12 |
| adaptive_ridge_clip | normal_tolerance | 30 | 0.6221 | -0.0027 | 12 |
| adaptive_ridge_clip | normal_tolerance | 50 | 0.5771 | +0.0002 | 12 |
| adaptive_ridge | normal_tolerance | 10 | 0.0640 | +0.0037 | 12 |
| adaptive_ridge | normal_tolerance | 20 | 0.4697 | +0.0006 | 12 |
| adaptive_ridge | normal_tolerance | 30 | 0.5186 | -0.0017 | 12 |
| adaptive_ridge | normal_tolerance | 50 | 0.6377 | +0.0002 | 12 |
| adaptive_ridge | kde | 10 | 0.0161 | -0.0081 | 12 |
| adaptive_ridge | kde | 20 | 0.6221 | -0.0016 | 12 |
| adaptive_ridge | kde | 30 | 0.2661 | -0.0011 | 12 |
| adaptive_ridge | kde | 50 | 0.6772 | +0.0013 | 12 |
| adaptive_ridge | conformal | 20 | 0.3804 | -0.0032 | 12 |
| adaptive_ridge | conformal | 30 | 0.3203 | -0.0046 | 12 |
| adaptive_ridge | conformal | 50 | 0.9097 | +0.0011 | 12 |
| normal_prediction | kde | 10 | 0.7812 | +0.0006 | 12 |
| normal_prediction | kde | 20 | 0.1763 | +0.0015 | 12 |
| normal_prediction | kde | 30 | 0.2661 | +0.0006 | 12 |
| normal_prediction | kde | 50 | 0.6221 | -0.0012 | 12 |

## F1 (ngưỡng tham chiếu dùng nhãn: F1 TB = 0.872)

| α | Phương pháp | n | F1 TB | chênh F1 | tỉ lệ xác định |
|---|---|---|---|---|---|
| 5% | quantile | 20 | 0.776 | 0.096 | 1.00 |
| 5% | quantile | 50 | 0.772 | 0.100 | 1.00 |
| 5% | quantile | all | 0.767 | 0.105 | 1.00 |
| 5% | mean_ksigma | 20 | 0.775 | 0.096 | 1.00 |
| 5% | mean_ksigma | 50 | 0.777 | 0.095 | 1.00 |
| 5% | mean_ksigma | all | 0.775 | 0.097 | 1.00 |
| 5% | kde | 20 | 0.741 | 0.131 | 1.00 |
| 5% | kde | 50 | 0.754 | 0.118 | 1.00 |
| 5% | kde | all | 0.762 | 0.110 | 1.00 |
| 5% | evt | 20 | nan | nan | 0.00 |
| 5% | evt | 50 | 0.758 | 0.114 | 1.00 |
| 5% | evt | all | 0.768 | 0.104 | 1.00 |
| 5% | conformal | 20 | 0.710 | 0.162 | 1.00 |
| 5% | conformal | 50 | 0.725 | 0.147 | 1.00 |
| 5% | conformal | all | 0.760 | 0.112 | 1.00 |
| 5% | tolerance | 20 | nan | nan | 0.00 |
| 5% | tolerance | 50 | 0.631 | 0.240 | 1.00 |
| 5% | tolerance | all | 0.728 | 0.144 | 1.00 |
| 5% | normal_prediction | 20 | 0.767 | 0.105 | 1.00 |
| 5% | normal_prediction | 50 | 0.774 | 0.098 | 1.00 |
| 5% | normal_prediction | all | 0.775 | 0.097 | 1.00 |
| 5% | normal_tolerance | 20 | 0.737 | 0.134 | 1.00 |
| 5% | normal_tolerance | 50 | 0.754 | 0.117 | 1.00 |
| 5% | normal_tolerance | all | 0.769 | 0.103 | 1.00 |
| 1% | quantile | 20 | 0.725 | 0.147 | 1.00 |
| 1% | quantile | 50 | 0.675 | 0.196 | 1.00 |
| 1% | quantile | all | 0.638 | 0.234 | 1.00 |
| 1% | mean_ksigma | 20 | 0.728 | 0.144 | 1.00 |
| 1% | mean_ksigma | 50 | 0.724 | 0.148 | 1.00 |
| 1% | mean_ksigma | all | 0.721 | 0.151 | 1.00 |
| 1% | kde | 20 | 0.667 | 0.204 | 1.00 |
| 1% | kde | 50 | 0.621 | 0.251 | 1.00 |
| 1% | kde | all | 0.607 | 0.265 | 1.00 |
| 1% | evt | 20 | nan | nan | 0.00 |
| 1% | evt | 50 | 0.653 | 0.218 | 1.00 |
| 1% | evt | all | 0.628 | 0.244 | 1.00 |
| 1% | conformal | 20 | nan | nan | 0.00 |
| 1% | conformal | 50 | nan | nan | 0.00 |
| 1% | conformal | all | 0.551 | 0.321 | 1.00 |
| 1% | tolerance | 20 | nan | nan | 0.00 |
| 1% | tolerance | 50 | nan | nan | 0.00 |
| 1% | tolerance | all | 0.333 | 0.508 | 0.58 |
| 1% | normal_prediction | 20 | 0.706 | 0.166 | 1.00 |
| 1% | normal_prediction | 50 | 0.714 | 0.157 | 1.00 |
| 1% | normal_prediction | all | 0.717 | 0.155 | 1.00 |
| 1% | normal_tolerance | 20 | 0.669 | 0.203 | 1.00 |
| 1% | normal_tolerance | 50 | 0.687 | 0.185 | 1.00 |
| 1% | normal_tolerance | all | 0.705 | 0.166 | 1.00 |
