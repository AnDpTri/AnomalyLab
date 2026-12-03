# So sánh giữa các mô hình: visa

Mô hình: efficient_ad, fastflow, patchcore; loại chung: 12 (candle, capsules, cashew, chewinggum, fryum, macaroni1, macaroni2, pcb1, pcb2, pcb3, pcb4, pipe_fryum)

## Lệch phân phối: P(điểm test bình thường > điểm hiệu chỉnh), * = có ý nghĩa sau Holm

| Loại | efficient_ad | fastflow | patchcore |
|---|---|---|---|
| pcb1 | 0.59 | 0.56 | 0.54 |
| fryum | 0.57 | 0.48 | 0.49 |
| pcb3 | 0.55 | 0.51 | 0.48 |
| pcb2 | 0.55 | 0.51 | 0.56 |
| macaroni2 | 0.50 | 0.51 | 0.58 |
| macaroni1 | 0.50 | 0.49 | 0.53 |
| candle | 0.49 | 0.49 | 0.49 |
| chewinggum | 0.48 | 0.46 | 0.47 |
| pcb4 | 0.48 | 0.52 | 0.44 |
| capsules | 0.47 | 0.46 | 0.48 |
| cashew | 0.42 | 0.53 | 0.46 |
| pipe_fryum | 0.41 | 0.51 | 0.59 |

Tương quan Spearman của mức lệch giữa các mô hình:

| model        |   efficient_ad |   fastflow |   patchcore |
|:-------------|---------------:|-----------:|------------:|
| efficient_ad |           1    |       0.03 |        0.31 |
| fastflow     |           0.03 |       1    |        0.17 |
| patchcore    |           0.31 |       0.17 |        1    |

## FPR / FNR gộp (%) theo mô hình, n = 20, 12 loại chung

| Phương pháp | efficient_ad FPR / FNR | fastflow FPR / FNR | patchcore FPR / FNR |
|---|---|---|---|
| quantile | 8.6 / 35.2 | 9.6 / 32.3 | 8.3 / 29.0 |
| mean_ksigma | 8.2 / 37.6 | 8.9 / 32.1 | 7.5 / 29.3 |
| kde | 5.6 / 43.6 | 6.0 / 40.2 | 5.0 / 34.6 |
| conformal | 4.7 / 48.0 | 5.2 / 45.2 | 4.4 / 38.3 |
| tolerance | – | – | – |
| normal_prediction | 7.5 / 38.8 | 7.9 / 34.4 | 6.6 / 30.7 |
| normal_tolerance | 5.6 / 42.9 | 5.1 / 43.1 | 4.4 / 35.1 |

## FPR / FNR gộp (%) theo mô hình, n = 50, 12 loại chung

| Phương pháp | efficient_ad FPR / FNR | fastflow FPR / FNR | patchcore FPR / FNR |
|---|---|---|---|
| quantile | 6.7 / 36.9 | 7.6 / 34.0 | 6.2 / 30.7 |
| mean_ksigma | 6.7 / 39.9 | 8.5 / 31.6 | 6.1 / 30.0 |
| kde | 5.1 / 41.3 | 5.9 / 37.9 | 4.6 / 33.5 |
| conformal | 3.7 / 45.9 | 5.0 / 42.3 | 3.9 / 37.3 |
| tolerance | 1.8 / 59.1 | 2.9 / 53.9 | 1.8 / 48.0 |
| normal_prediction | 6.5 / 40.4 | 8.0 / 32.4 | 5.8 / 30.5 |
| normal_tolerance | 5.2 / 43.3 | 6.1 / 37.1 | 4.5 / 33.4 |

## FPR / FNR gộp (%) theo mô hình, n = all, 12 loại chung

| Phương pháp | efficient_ad FPR / FNR | fastflow FPR / FNR | patchcore FPR / FNR |
|---|---|---|---|
| quantile | 5.9 / 38.2 | 6.2 / 35.5 | 5.0 / 32.0 |
| mean_ksigma | 4.7 / 43.7 | 7.9 / 31.9 | 5.1 / 30.7 |
| kde | 5.1 / 40.5 | 5.8 / 37.2 | 4.1 / 32.8 |
| conformal | 4.8 / 41.0 | 5.9 / 37.3 | 3.7 / 33.2 |
| tolerance | 2.7 / 46.1 | 4.7 / 41.8 | 3.2 / 37.3 |
| normal_prediction | 4.7 / 43.8 | 7.6 / 32.0 | 5.1 / 30.7 |
| normal_tolerance | 3.7 / 45.3 | 6.7 / 34.1 | 4.4 / 31.7 |

## Ngưỡng thích nghi giữ riêng từng mô hình (FPR / FNR gộp %, mô hình đánh giá không tham gia xây dựng)

| Mô hình | Phương pháp | n=10 | n=20 | n=30 | n=50 |
|---|---|---|---|---|---|
| efficient_ad | adaptive_n_only | 9.2 / 37.0 | 7.0 / 40.6 | 6.2 / 41.3 | 5.5 / 43.4 |
| efficient_ad | adaptive_ridge_clip | 9.8 / 35.0 | 7.8 / 37.5 | 7.2 / 37.9 | 6.6 / 39.4 |
| efficient_ad | k_const | 10.2 / 35.2 | 7.5 / 39.4 | 6.6 / 40.5 | 5.6 / 43.1 |
| fastflow | adaptive_n_only | 5.3 / 45.1 | 6.1 / 39.3 | 6.3 / 37.4 | 6.8 / 34.9 |
| fastflow | adaptive_ridge_clip | 1.9 / 64.4 | 1.7 / 61.8 | 1.7 / 60.5 | 1.6 / 58.9 |
| fastflow | k_const | 8.9 / 34.9 | 8.2 / 33.6 | 7.4 / 34.2 | 7.0 / 34.6 |
| patchcore | adaptive_n_only | 6.1 / 33.4 | 5.0 / 34.1 | 4.7 / 33.7 | 4.8 / 32.7 |
| patchcore | adaptive_ridge_clip | 4.4 / 37.1 | 3.2 / 38.5 | 3.0 / 38.5 | 3.1 / 37.9 |
| patchcore | k_const | 8.2 / 29.8 | 5.9 / 31.9 | 5.1 / 32.6 | 4.7 / 33.0 |
