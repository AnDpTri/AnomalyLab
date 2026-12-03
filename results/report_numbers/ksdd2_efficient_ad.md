# Số liệu báo cáo: ksdd2 × efficient_ad (α = 5%)

AUROC cấp ảnh TB: 94.8% (1 loại)

## Lệch phân phối (Mann–Whitney một phía, Holm)

| Loại | P(test > calib) | p | p Holm |
|---|---|---|---|
| ksdd2 | 0.48 | 0.8631 | 0.8631 |

Lệch có ý nghĩa: không; Spearman(lệch, AUROC) ρ = nan, p = nan

## FPR gộp: mọi phương pháp

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| conformal | – | 3.8 (7.8) /1 | 2.5 (4.3) /1 | 3.4 (4.7) /1 | 4.0 (4.0) /1 |
| evt | – | – | – | 4.7 (8.1) /1 | 4.3 (4.3) /1 |
| kde | 7.6 (17.2) /1 | 4.9 (9.0) /1 | 4.6 (7.6) /1 | 4.3 (6.6) /1 | 4.0 (4.0) /1 |
| mean_ksigma | 10.0 (20.5) /1 | 7.4 (12.1) /1 | 6.4 (10.4) /1 | 5.8 (8.9) /1 | 4.5 (4.5) /1 |
| normal_prediction | 8.3 (17.4) /1 | 6.7 (10.9) /1 | 5.9 (9.7) /1 | 5.5 (8.5) /1 | 4.5 (4.5) /1 |
| normal_tolerance | 5.5 (11.7) /1 | 4.9 (8.4) /1 | 4.5 (7.1) /1 | 4.5 (7.0) /1 | 4.3 (4.3) /1 |
| quantile | 11.4 (26.2) /1 | 8.2 (17.3) /1 | 6.3 (10.9) /1 | 5.7 (9.4) /1 | 4.3 (4.3) /1 |
| tolerance | – | – | – | 1.7 (3.2) /1 | 3.5 (3.5) /1 |

Ô: FPR gộp TB (phân vị 90% qua lần lặp) /số loại tham gia.

## FNR gộp

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| conformal | – | 19.9 | 22.5 | 18.6 | 17.3 |
| evt | – | – | – | 17.1 | 17.3 |
| kde | 16.0 | 17.6 | 17.5 | 17.3 | 17.3 |
| mean_ksigma | 13.9 | 15.4 | 16.1 | 16.7 | 17.3 |
| normal_prediction | 14.9 | 15.9 | 16.4 | 16.9 | 17.3 |
| normal_tolerance | 17.4 | 17.4 | 18.1 | 17.8 | 17.3 |
| quantile | 13.5 | 14.8 | 15.9 | 16.3 | 17.3 |
| tolerance | – | – | – | 24.8 | 17.3 |

## Bootstrap 95% theo loại (FPR gộp)

| Phương pháp | n=10 | n=20 | n=30 | n=50 | n=all |
|---|---|---|---|---|---|
| quantile | 11.4 [11.4; 11.4] | 8.2 [8.2; 8.2] | 6.3 [6.3; 6.3] | 5.7 [5.7; 5.7] | 4.3 [4.3; 4.3] |
| mean_ksigma | 10.0 [10.0; 10.0] | 7.4 [7.4; 7.4] | 6.4 [6.4; 6.4] | 5.8 [5.8; 5.8] | 4.5 [4.5; 4.5] |
| kde | 7.6 [7.6; 7.6] | 4.9 [4.9; 4.9] | 4.6 [4.6; 4.6] | 4.3 [4.3; 4.3] | 4.0 [4.0; 4.0] |
| evt | – | – | – | 4.7 [4.7; 4.7] | 4.3 [4.3; 4.3] |
| conformal | – | 3.8 [3.8; 3.8] | 2.5 [2.5; 2.5] | 3.4 [3.4; 3.4] | 4.0 [4.0; 4.0] |
| tolerance | – | – | – | 1.7 [1.7; 1.7] | 3.5 [3.5; 3.5] |
| normal_prediction | 8.3 [8.3; 8.3] | 6.7 [6.7; 6.7] | 5.9 [5.9; 5.9] | 5.5 [5.5; 5.5] | 4.5 [4.5; 4.5] |
| normal_tolerance | 5.5 [5.5; 5.5] | 4.9 [4.9; 4.9] | 4.5 [4.5; 4.5] | 4.5 [4.5; 4.5] | 4.3 [4.3; 4.3] |

## Wilcoxon ghép cặp theo loại trên |FPR − α| (median_diff < 0: a gần mục tiêu hơn)

| a | b | n | p | median_diff | số cặp |
|---|---|---|---|---|---|
| normal_prediction | kde | 10 | nan | +nan | 1 |
| normal_prediction | kde | 20 | nan | +nan | 1 |
| normal_prediction | kde | 30 | nan | +nan | 1 |
| normal_prediction | kde | 50 | nan | +nan | 1 |

## F1 (ngưỡng tham chiếu dùng nhãn: F1 TB = 0.829)

| α | Phương pháp | n | F1 TB | chênh F1 | tỉ lệ xác định |
|---|---|---|---|---|---|
| 5% | quantile | 20 | 0.693 | 0.137 | 1.00 |
| 5% | quantile | 50 | 0.731 | 0.098 | 1.00 |
| 5% | quantile | all | 0.762 | 0.068 | 1.00 |
| 5% | mean_ksigma | 20 | 0.700 | 0.129 | 1.00 |
| 5% | mean_ksigma | 50 | 0.730 | 0.099 | 1.00 |
| 5% | mean_ksigma | all | 0.755 | 0.074 | 1.00 |
| 5% | kde | 20 | 0.750 | 0.079 | 1.00 |
| 5% | kde | 50 | 0.762 | 0.068 | 1.00 |
| 5% | kde | all | 0.768 | 0.061 | 1.00 |
| 5% | evt | 20 | nan | nan | 0.00 |
| 5% | evt | 50 | 0.754 | 0.076 | 1.00 |
| 5% | evt | all | 0.762 | 0.068 | 1.00 |
| 5% | conformal | 20 | 0.768 | 0.061 | 1.00 |
| 5% | conformal | 50 | 0.780 | 0.049 | 1.00 |
| 5% | conformal | all | 0.768 | 0.061 | 1.00 |
| 5% | tolerance | 20 | nan | nan | 0.00 |
| 5% | tolerance | 50 | 0.794 | 0.035 | 1.00 |
| 5% | tolerance | all | 0.784 | 0.045 | 1.00 |
| 5% | normal_prediction | 20 | 0.714 | 0.115 | 1.00 |
| 5% | normal_prediction | 50 | 0.735 | 0.095 | 1.00 |
| 5% | normal_prediction | all | 0.755 | 0.074 | 1.00 |
| 5% | normal_tolerance | 20 | 0.749 | 0.081 | 1.00 |
| 5% | normal_tolerance | 50 | 0.756 | 0.073 | 1.00 |
| 5% | normal_tolerance | all | 0.762 | 0.068 | 1.00 |
| 1% | quantile | 20 | 0.764 | 0.066 | 1.00 |
| 1% | quantile | 50 | 0.798 | 0.031 | 1.00 |
| 1% | quantile | all | 0.813 | 0.016 | 1.00 |
| 1% | mean_ksigma | 20 | 0.757 | 0.073 | 1.00 |
| 1% | mean_ksigma | 50 | 0.782 | 0.048 | 1.00 |
| 1% | mean_ksigma | all | 0.789 | 0.040 | 1.00 |
| 1% | kde | 20 | 0.786 | 0.043 | 1.00 |
| 1% | kde | 50 | 0.797 | 0.032 | 1.00 |
| 1% | kde | all | 0.813 | 0.016 | 1.00 |
| 1% | evt | 20 | nan | nan | 0.00 |
| 1% | evt | 50 | 0.801 | 0.028 | 1.00 |
| 1% | evt | all | 0.821 | 0.008 | 1.00 |
| 1% | conformal | 20 | nan | nan | 0.00 |
| 1% | conformal | 50 | nan | nan | 0.00 |
| 1% | conformal | all | 0.813 | 0.016 | 1.00 |
| 1% | tolerance | 20 | nan | nan | 0.00 |
| 1% | tolerance | 50 | nan | nan | 0.00 |
| 1% | tolerance | all | 0.787 | 0.042 | 1.00 |
| 1% | normal_prediction | 20 | 0.772 | 0.058 | 1.00 |
| 1% | normal_prediction | 50 | 0.786 | 0.043 | 1.00 |
| 1% | normal_prediction | all | 0.800 | 0.029 | 1.00 |
| 1% | normal_tolerance | 20 | 0.789 | 0.040 | 1.00 |
| 1% | normal_tolerance | 50 | 0.797 | 0.032 | 1.00 |
| 1% | normal_tolerance | all | 0.807 | 0.022 | 1.00 |
