# Số liệu báo cáo: ksdd2 × fastflow (α = 5%)

AUROC cấp ảnh TB: 94.4% (1 loại)

## Lệch phân phối (Mann–Whitney một phía, Holm)

| Loại | P(test > calib) | p | p Holm |
|---|---|---|---|
| ksdd2 | 0.51 | 0.2010 | 0.2010 |

Lệch có ý nghĩa: không; Spearman(lệch, AUROC) ρ = nan, p = nan

## FPR gộp: mọi phương pháp

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| conformal | – | 4.8 (10.3) /1 | 2.8 (5.5) /1 | 4.0 (7.2) /1 | 4.9 (4.9) /1 |
| evt | – | – | – | 6.0 (10.8) /1 | 5.1 (5.1) /1 |
| kde | 7.2 (15.9) /1 | 6.0 (10.6) /1 | 5.1 (8.2) /1 | 5.4 (8.5) /1 | 4.9 (4.9) /1 |
| mean_ksigma | 10.6 (24.5) /1 | 8.8 (15.8) /1 | 8.1 (12.0) /1 | 8.1 (12.0) /1 | 7.2 (7.2) /1 |
| normal_prediction | 8.4 (19.2) /1 | 7.9 (14.5) /1 | 7.4 (10.9) /1 | 7.7 (11.7) /1 | 7.2 (7.2) /1 |
| normal_tolerance | 5.0 (11.8) /1 | 5.3 (9.8) /1 | 5.2 (8.2) /1 | 5.9 (8.9) /1 | 6.8 (6.8) /1 |
| quantile | 11.6 (24.4) /1 | 9.7 (18.2) /1 | 7.2 (12.1) /1 | 6.9 (11.7) /1 | 5.1 (5.1) /1 |
| tolerance | – | – | – | 2.2 (5.3) /1 | 3.6 (3.6) /1 |

Ô: FPR gộp TB (phân vị 90% qua lần lặp) /số loại tham gia.

## FNR gộp

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| conformal | – | 25.4 | 30.5 | 23.6 | 20.0 |
| evt | – | – | – | 19.5 | 19.1 |
| kde | 21.3 | 21.9 | 20.7 | 20.0 | 20.0 |
| mean_ksigma | 16.3 | 16.7 | 16.8 | 16.3 | 16.4 |
| normal_prediction | 18.5 | 17.7 | 17.4 | 16.5 | 16.4 |
| normal_tolerance | 24.3 | 22.3 | 20.4 | 18.9 | 16.4 |
| quantile | 15.6 | 17.3 | 17.7 | 17.8 | 19.1 |
| tolerance | – | – | – | 31.2 | 21.8 |

## Bootstrap 95% theo loại (FPR gộp)

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| quantile | 11.6 [11.6; 11.6] | 9.7 [9.7; 9.7] | 7.2 [7.2; 7.2] | 6.9 [6.9; 6.9] | 5.1 [5.1; 5.1] |
| mean_ksigma | 10.6 [10.6; 10.6] | 8.8 [8.8; 8.8] | 8.1 [8.1; 8.1] | 8.1 [8.1; 8.1] | 7.2 [7.2; 7.2] |
| kde | 7.2 [7.2; 7.2] | 6.0 [6.0; 6.0] | 5.1 [5.1; 5.1] | 5.4 [5.4; 5.4] | 4.9 [4.9; 4.9] |
| evt | – | – | – | 6.0 [6.0; 6.0] | 5.1 [5.1; 5.1] |
| conformal | – | 4.8 [4.8; 4.8] | 2.8 [2.8; 2.8] | 4.0 [4.0; 4.0] | 4.9 [4.9; 4.9] |
| tolerance | – | – | – | 2.2 [2.2; 2.2] | 3.6 [3.6; 3.6] |
| normal_prediction | 8.4 [8.4; 8.4] | 7.9 [7.9; 7.9] | 7.4 [7.4; 7.4] | 7.7 [7.7; 7.7] | 7.2 [7.2; 7.2] |
| normal_tolerance | 5.0 [5.0; 5.0] | 5.3 [5.3; 5.3] | 5.2 [5.2; 5.2] | 5.9 [5.9; 5.9] | 6.8 [6.8; 6.8] |

## Wilcoxon ghép cặp theo loại trên |FPR − α| (median_diff < 0: a gần mục tiêu hơn)

| a | b | n | p | median_diff | số cặp |
|---|---|---|---|---|---|
| normal_prediction | kde | 10 | nan | +nan | 1 |
| normal_prediction | kde | 20 | nan | +nan | 1 |
| normal_prediction | kde | 30 | nan | +nan | 1 |
| normal_prediction | kde | 50 | nan | +nan | 1 |

## F1 (ngưỡng tham chiếu dùng nhãn: F1 TB = 0.798)

| α | Phương pháp | n | F1 TB | chênh F1 | tỉ lệ xác định |
|---|---|---|---|---|---|
| 5% | quantile | 20 | 0.660 | 0.138 | 1.00 |
| 5% | quantile | 50 | 0.696 | 0.102 | 1.00 |
| 5% | quantile | all | 0.727 | 0.071 | 1.00 |
| 5% | mean_ksigma | 20 | 0.671 | 0.127 | 1.00 |
| 5% | mean_ksigma | 50 | 0.678 | 0.120 | 1.00 |
| 5% | mean_ksigma | all | 0.692 | 0.106 | 1.00 |
| 5% | kde | 20 | 0.704 | 0.094 | 1.00 |
| 5% | kde | 50 | 0.720 | 0.078 | 1.00 |
| 5% | kde | all | 0.727 | 0.071 | 1.00 |
| 5% | evt | 20 | nan | nan | 0.00 |
| 5% | evt | 50 | 0.710 | 0.088 | 1.00 |
| 5% | evt | all | 0.727 | 0.071 | 1.00 |
| 5% | conformal | 20 | 0.710 | 0.088 | 1.00 |
| 5% | conformal | 50 | 0.737 | 0.061 | 1.00 |
| 5% | conformal | all | 0.727 | 0.071 | 1.00 |
| 5% | tolerance | 20 | nan | nan | 0.00 |
| 5% | tolerance | 50 | 0.730 | 0.068 | 1.00 |
| 5% | tolerance | all | 0.754 | 0.044 | 1.00 |
| 5% | normal_prediction | 20 | 0.684 | 0.114 | 1.00 |
| 5% | normal_prediction | 50 | 0.684 | 0.114 | 1.00 |
| 5% | normal_prediction | all | 0.692 | 0.106 | 1.00 |
| 5% | normal_tolerance | 20 | 0.716 | 0.082 | 1.00 |
| 5% | normal_tolerance | 50 | 0.712 | 0.086 | 1.00 |
| 5% | normal_tolerance | all | 0.700 | 0.098 | 1.00 |
| 1% | quantile | 20 | 0.705 | 0.093 | 1.00 |
| 1% | quantile | 50 | 0.737 | 0.061 | 1.00 |
| 1% | quantile | all | 0.790 | 0.008 | 1.00 |
| 1% | mean_ksigma | 20 | 0.722 | 0.076 | 1.00 |
| 1% | mean_ksigma | 50 | 0.740 | 0.058 | 1.00 |
| 1% | mean_ksigma | all | 0.766 | 0.032 | 1.00 |
| 1% | kde | 20 | 0.706 | 0.092 | 1.00 |
| 1% | kde | 50 | 0.734 | 0.064 | 1.00 |
| 1% | kde | all | 0.794 | 0.004 | 1.00 |
| 1% | evt | 20 | nan | nan | 0.00 |
| 1% | evt | 50 | 0.727 | 0.071 | 1.00 |
| 1% | evt | all | 0.792 | 0.006 | 1.00 |
| 1% | conformal | 20 | nan | nan | 0.00 |
| 1% | conformal | 50 | nan | nan | 0.00 |
| 1% | conformal | all | 0.794 | 0.004 | 1.00 |
| 1% | tolerance | 20 | nan | nan | 0.00 |
| 1% | tolerance | 50 | nan | nan | 0.00 |
| 1% | tolerance | all | 0.717 | 0.081 | 1.00 |
| 1% | normal_prediction | 20 | 0.729 | 0.069 | 1.00 |
| 1% | normal_prediction | 50 | 0.745 | 0.053 | 1.00 |
| 1% | normal_prediction | all | 0.766 | 0.032 | 1.00 |
| 1% | normal_tolerance | 20 | 0.731 | 0.067 | 1.00 |
| 1% | normal_tolerance | 50 | 0.754 | 0.044 | 1.00 |
| 1% | normal_tolerance | all | 0.761 | 0.036 | 1.00 |
