# Số liệu báo cáo: ksdd2 × patchcore (α = 5%)

AUROC cấp ảnh TB: 96.8% (1 loại)

## Lệch phân phối (Mann–Whitney một phía, Holm)

| Loại | P(test > calib) | p | p Holm |
|---|---|---|---|
| ksdd2 | 0.52 | 0.1535 | 0.1535 |

Lệch có ý nghĩa: không; Spearman(lệch, AUROC) ρ = nan, p = nan

## FPR gộp: mọi phương pháp

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| conformal | – | 3.6 (8.7) /1 | 2.9 (6.7) /1 | 3.4 (6.6) /1 | 3.8 (3.8) /1 |
| evt | – | – | – | 4.7 (8.0) /1 | 3.8 (3.8) /1 |
| kde | 9.3 (21.2) /1 | 4.4 (9.7) /1 | 5.0 (9.6) /1 | 4.5 (8.3) /1 | 3.6 (3.6) /1 |
| mean_ksigma | 11.8 (24.0) /1 | 7.1 (13.1) /1 | 7.7 (13.2) /1 | 7.3 (12.1) /1 | 5.9 (5.9) /1 |
| normal_prediction | 9.5 (21.4) /1 | 6.2 (11.5) /1 | 7.0 (12.2) /1 | 6.9 (11.5) /1 | 5.9 (5.9) /1 |
| normal_tolerance | 5.9 (15.4) /1 | 4.0 (7.0) /1 | 4.9 (8.7) /1 | 5.0 (8.4) /1 | 5.0 (5.0) /1 |
| quantile | 14.4 (31.4) /1 | 7.7 (16.3) /1 | 7.2 (14.6) /1 | 5.9 (11.1) /1 | 3.8 (3.8) /1 |
| tolerance | – | – | – | 1.8 (3.0) /1 | 2.8 (2.8) /1 |

Ô: FPR gộp TB (phân vị 90% qua lần lặp) /số loại tham gia.

## FNR gộp

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| conformal | – | 18.2 | 19.4 | 16.5 | 14.5 |
| evt | – | – | – | 13.8 | 14.5 |
| kde | 12.3 | 15.9 | 14.3 | 14.1 | 14.5 |
| mean_ksigma | 9.5 | 11.6 | 10.5 | 10.3 | 11.8 |
| normal_prediction | 11.3 | 12.6 | 11.1 | 10.6 | 11.8 |
| normal_tolerance | 15.3 | 16.1 | 14.0 | 13.0 | 11.8 |
| quantile | 8.6 | 12.1 | 11.9 | 12.0 | 14.5 |
| tolerance | – | – | – | 22.1 | 15.5 |

## Bootstrap 95% theo loại (FPR gộp)

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| quantile | 14.4 [14.4; 14.4] | 7.7 [7.7; 7.7] | 7.2 [7.2; 7.2] | 5.9 [5.9; 5.9] | 3.8 [3.8; 3.8] |
| mean_ksigma | 11.8 [11.8; 11.8] | 7.1 [7.1; 7.1] | 7.7 [7.7; 7.7] | 7.3 [7.3; 7.3] | 5.9 [5.9; 5.9] |
| kde | 9.3 [9.3; 9.3] | 4.4 [4.4; 4.4] | 5.0 [5.0; 5.0] | 4.5 [4.5; 4.5] | 3.6 [3.6; 3.6] |
| evt | – | – | – | 4.7 [4.7; 4.7] | 3.8 [3.8; 3.8] |
| conformal | – | 3.6 [3.6; 3.6] | 2.9 [2.9; 2.9] | 3.4 [3.4; 3.4] | 3.8 [3.8; 3.8] |
| tolerance | – | – | – | 1.8 [1.8; 1.8] | 2.8 [2.8; 2.8] |
| normal_prediction | 9.5 [9.5; 9.5] | 6.2 [6.2; 6.2] | 7.0 [7.0; 7.0] | 6.9 [6.9; 6.9] | 5.9 [5.9; 5.9] |
| normal_tolerance | 5.9 [5.9; 5.9] | 4.0 [4.0; 4.0] | 4.9 [4.9; 4.9] | 5.0 [5.0; 5.0] | 5.0 [5.0; 5.0] |

## Wilcoxon ghép cặp theo loại trên |FPR − α| (median_diff < 0: a gần mục tiêu hơn)

| a | b | n | p | median_diff | số cặp |
|---|---|---|---|---|---|
| normal_prediction | kde | 10 | nan | +nan | 1 |
| normal_prediction | kde | 20 | nan | +nan | 1 |
| normal_prediction | kde | 30 | nan | +nan | 1 |
| normal_prediction | kde | 50 | nan | +nan | 1 |

## F1 (ngưỡng tham chiếu dùng nhãn: F1 TB = 0.837)

| α | Phương pháp | n | F1 TB | chênh F1 | tỉ lệ xác định |
|---|---|---|---|---|---|
| 5% | quantile | 20 | 0.725 | 0.113 | 1.00 |
| 5% | quantile | 50 | 0.752 | 0.085 | 1.00 |
| 5% | quantile | all | 0.790 | 0.048 | 1.00 |
| 5% | mean_ksigma | 20 | 0.733 | 0.104 | 1.00 |
| 5% | mean_ksigma | 50 | 0.727 | 0.111 | 1.00 |
| 5% | mean_ksigma | all | 0.746 | 0.091 | 1.00 |
| 5% | kde | 20 | 0.776 | 0.061 | 1.00 |
| 5% | kde | 50 | 0.777 | 0.061 | 1.00 |
| 5% | kde | all | 0.797 | 0.041 | 1.00 |
| 5% | evt | 20 | nan | nan | 0.00 |
| 5% | evt | 50 | 0.773 | 0.065 | 1.00 |
| 5% | evt | all | 0.790 | 0.048 | 1.00 |
| 5% | conformal | 20 | 0.783 | 0.055 | 1.00 |
| 5% | conformal | 50 | 0.793 | 0.044 | 1.00 |
| 5% | conformal | all | 0.790 | 0.048 | 1.00 |
| 5% | tolerance | 20 | nan | nan | 0.00 |
| 5% | tolerance | 50 | 0.811 | 0.026 | 1.00 |
| 5% | tolerance | all | 0.816 | 0.022 | 1.00 |
| 5% | normal_prediction | 20 | 0.748 | 0.090 | 1.00 |
| 5% | normal_prediction | 50 | 0.734 | 0.103 | 1.00 |
| 5% | normal_prediction | all | 0.746 | 0.091 | 1.00 |
| 5% | normal_tolerance | 20 | 0.782 | 0.055 | 1.00 |
| 5% | normal_tolerance | 50 | 0.768 | 0.070 | 1.00 |
| 5% | normal_tolerance | all | 0.770 | 0.068 | 1.00 |
| 1% | quantile | 20 | 0.780 | 0.057 | 1.00 |
| 1% | quantile | 50 | 0.807 | 0.031 | 1.00 |
| 1% | quantile | all | 0.832 | 0.006 | 1.00 |
| 1% | mean_ksigma | 20 | 0.787 | 0.051 | 1.00 |
| 1% | mean_ksigma | 50 | 0.795 | 0.043 | 1.00 |
| 1% | mean_ksigma | all | 0.811 | 0.027 | 1.00 |
| 1% | kde | 20 | 0.799 | 0.038 | 1.00 |
| 1% | kde | 50 | 0.813 | 0.025 | 1.00 |
| 1% | kde | all | 0.820 | 0.017 | 1.00 |
| 1% | evt | 20 | nan | nan | 0.00 |
| 1% | evt | 50 | 0.810 | 0.027 | 1.00 |
| 1% | evt | all | 0.821 | 0.016 | 1.00 |
| 1% | conformal | 20 | nan | nan | 0.00 |
| 1% | conformal | 50 | nan | nan | 0.00 |
| 1% | conformal | all | 0.814 | 0.023 | 1.00 |
| 1% | tolerance | 20 | nan | nan | 0.00 |
| 1% | tolerance | 50 | nan | nan | 0.00 |
| 1% | tolerance | all | 0.814 | 0.023 | 1.00 |
| 1% | normal_prediction | 20 | 0.798 | 0.040 | 1.00 |
| 1% | normal_prediction | 50 | 0.799 | 0.038 | 1.00 |
| 1% | normal_prediction | all | 0.811 | 0.027 | 1.00 |
| 1% | normal_tolerance | 20 | 0.807 | 0.030 | 1.00 |
| 1% | normal_tolerance | 50 | 0.809 | 0.028 | 1.00 |
| 1% | normal_tolerance | all | 0.809 | 0.029 | 1.00 |
