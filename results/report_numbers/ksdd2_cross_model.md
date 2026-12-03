# So sánh giữa các mô hình: ksdd2

Mô hình: efficient_ad, fastflow, patchcore; loại chung: 1 (ksdd2)

## Lệch phân phối: P(điểm test bình thường > điểm hiệu chỉnh), * = có ý nghĩa sau Holm

| Loại | efficient_ad | fastflow | patchcore |
|---|---|---|---|
| ksdd2 | 0.48 | 0.51 | 0.52 |

Tương quan Spearman của mức lệch giữa các mô hình:

| model        |   efficient_ad |   fastflow |   patchcore |
|:-------------|---------------:|-----------:|------------:|
| efficient_ad |            nan |        nan |         nan |
| fastflow     |            nan |        nan |         nan |
| patchcore    |            nan |        nan |         nan |

## FPR / FNR gộp (%) theo mô hình, n = 20, 1 loại chung

| Phương pháp | efficient_ad FPR / FNR | fastflow FPR / FNR | patchcore FPR / FNR |
|---|---|---|---|
| quantile | 8.2 / 14.8 | 9.7 / 17.3 | 7.7 / 12.1 |
| mean_ksigma | 7.4 / 15.4 | 8.8 / 16.7 | 7.1 / 11.6 |
| kde | 4.9 / 17.6 | 6.0 / 21.9 | 4.4 / 15.9 |
| conformal | 3.8 / 19.9 | 4.8 / 25.4 | 3.6 / 18.2 |
| tolerance | – | – | – |
| normal_prediction | 6.7 / 15.9 | 7.9 / 17.7 | 6.2 / 12.6 |
| normal_tolerance | 4.9 / 17.4 | 5.3 / 22.3 | 4.0 / 16.1 |

## FPR / FNR gộp (%) theo mô hình, n = 50, 1 loại chung

| Phương pháp | efficient_ad FPR / FNR | fastflow FPR / FNR | patchcore FPR / FNR |
|---|---|---|---|
| quantile | 5.7 / 16.3 | 6.9 / 17.8 | 5.9 / 12.0 |
| mean_ksigma | 5.8 / 16.7 | 8.1 / 16.3 | 7.3 / 10.3 |
| kde | 4.3 / 17.3 | 5.4 / 20.0 | 4.5 / 14.1 |
| conformal | 3.4 / 18.6 | 4.0 / 23.6 | 3.4 / 16.5 |
| tolerance | 1.7 / 24.8 | 2.2 / 31.2 | 1.8 / 22.1 |
| normal_prediction | 5.5 / 16.9 | 7.7 / 16.5 | 6.9 / 10.6 |
| normal_tolerance | 4.5 / 17.8 | 5.9 / 18.9 | 5.0 / 13.0 |

## FPR / FNR gộp (%) theo mô hình, n = all, 1 loại chung

| Phương pháp | efficient_ad FPR / FNR | fastflow FPR / FNR | patchcore FPR / FNR |
|---|---|---|---|
| quantile | 4.3 / 17.3 | 5.1 / 19.1 | 3.8 / 14.5 |
| mean_ksigma | 4.5 / 17.3 | 7.2 / 16.4 | 5.9 / 11.8 |
| kde | 4.0 / 17.3 | 4.9 / 20.0 | 3.6 / 14.5 |
| conformal | 4.0 / 17.3 | 4.9 / 20.0 | 3.8 / 14.5 |
| tolerance | 3.5 / 17.3 | 3.6 / 21.8 | 2.8 / 15.5 |
| normal_prediction | 4.5 / 17.3 | 7.2 / 16.4 | 5.9 / 11.8 |
| normal_tolerance | 4.3 / 17.3 | 6.8 / 16.4 | 5.0 / 11.8 |

## Ngưỡng thích nghi giữ riêng từng mô hình (FPR / FNR gộp %, mô hình đánh giá không tham gia xây dựng)

| Mô hình | Phương pháp | n=10 | n=20 | n=30 | n=50 |
|---|---|---|---|---|---|
| efficient_ad | adaptive_n_only | 7.7 / 15.3 | 6.0 / 16.9 | 6.0 / 16.4 | 5.2 / 17.0 |
| efficient_ad | adaptive_ridge_clip | 4.5 / 17.9 | 4.0 / 18.7 | 4.3 / 17.6 | 3.8 / 18.0 |
| efficient_ad | k_const | 8.4 / 14.7 | 6.5 / 16.6 | 6.4 / 16.0 | 5.5 / 16.8 |
| fastflow | adaptive_n_only | 7.9 / 19.2 | 6.5 / 18.6 | 6.2 / 18.6 | 5.9 / 18.6 |
| fastflow | adaptive_ridge_clip | 97.5 / 0.2 | 99.2 / 0.1 | 99.9 / 0.0 | 99.9 / 0.0 |
| fastflow | k_const | 8.9 / 18.0 | 7.1 / 17.8 | 6.6 / 18.2 | 6.1 / 18.4 |
| patchcore | adaptive_n_only | 8.3 / 12.1 | 4.9 / 14.7 | 5.9 / 12.8 | 4.6 / 14.1 |
| patchcore | adaptive_ridge_clip | 10.8 / 8.9 | 8.0 / 9.9 | 9.8 / 8.7 | 7.3 / 10.2 |
| patchcore | k_const | 10.3 / 10.5 | 5.8 / 12.9 | 6.7 / 11.9 | 4.9 / 13.6 |
