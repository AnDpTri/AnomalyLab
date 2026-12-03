# So sánh giữa các mô hình: mvtec_ad

Mô hình: efficient_ad, fastflow, patchcore; loại chung: 15 (bottle, cable, capsule, carpet, grid, hazelnut, leather, metal_nut, pill, screw, tile, toothbrush, transistor, wood, zipper)

## Lệch phân phối: P(điểm test bình thường > điểm hiệu chỉnh), * = có ý nghĩa sau Holm

| Loại | efficient_ad | fastflow | patchcore |
|---|---|---|---|
| leather | 0.94* | 0.77* | 0.84* |
| carpet | 0.87* | 0.83* | 0.77* |
| bottle | 0.63 | 0.57 | 0.51 |
| grid | 0.59 | 0.70* | 0.64 |
| capsule | 0.59 | 0.52 | 0.38 |
| transistor | 0.58 | 0.53 | 0.57 |
| zipper | 0.56 | 0.63 | 0.70* |
| metal_nut | 0.56 | 0.54 | 0.64 |
| cable | 0.53 | 0.51 | 0.45 |
| hazelnut | 0.44 | 0.73* | 0.39 |
| screw | 0.41 | 0.55 | 0.55 |
| pill | 0.41 | 0.48 | 0.52 |
| toothbrush | 0.41 | 0.54 | 0.57 |
| tile | 0.40 | 0.51 | 0.49 |
| wood | 0.33 | 0.63 | 0.75* |

Tương quan Spearman của mức lệch giữa các mô hình:

| model        |   efficient_ad |   fastflow |   patchcore |
|:-------------|---------------:|-----------:|------------:|
| efficient_ad |           1    |       0.52 |        0.28 |
| fastflow     |           0.52 |       1    |        0.61 |
| patchcore    |           0.28 |       0.61 |        1    |

## FPR / FNR gộp (%) theo mô hình, n = 20, 15 loại chung

| Phương pháp | efficient_ad FPR / FNR | fastflow FPR / FNR | patchcore FPR / FNR |
|---|---|---|---|
| quantile | 15.6 / 17.3 | 17.7 / 17.9 | 15.5 / 5.7 |
| mean_ksigma | 15.7 / 17.7 | 16.3 / 18.0 | 14.2 / 6.3 |
| kde | 10.8 / 21.6 | 12.1 / 24.0 | 10.5 / 8.9 |
| conformal | 8.7 / 24.1 | 10.8 / 28.6 | 9.7 / 10.7 |
| tolerance | – | – | – |
| normal_prediction | 14.5 / 18.7 | 14.8 / 19.4 | 12.9 / 7.0 |
| normal_tolerance | 11.0 / 21.6 | 10.9 / 25.2 | 9.1 / 9.7 |

## FPR / FNR gộp (%) theo mô hình, n = 50, 15 loại chung

| Phương pháp | efficient_ad FPR / FNR | fastflow FPR / FNR | patchcore FPR / FNR |
|---|---|---|---|
| quantile | 12.0 / 18.7 | 13.9 / 19.8 | 12.9 / 6.4 |
| mean_ksigma | 14.1 / 19.8 | 14.5 / 17.9 | 12.1 / 6.5 |
| kde | 10.2 / 21.8 | 11.3 / 22.8 | 9.6 / 8.3 |
| conformal | 8.7 / 23.9 | 9.1 / 26.6 | 8.4 / 9.5 |
| tolerance | 4.7 / 31.0 | 4.8 / 37.7 | 3.8 / 16.6 |
| normal_prediction | 13.8 / 20.2 | 13.9 / 18.5 | 11.6 / 6.8 |
| normal_tolerance | 11.6 / 22.2 | 11.5 / 21.8 | 8.8 / 8.6 |

## FPR / FNR gộp (%) theo mô hình, n = all, 15 loại chung

| Phương pháp | efficient_ad FPR / FNR | fastflow FPR / FNR | patchcore FPR / FNR |
|---|---|---|---|
| quantile | 10.9 / 18.6 | 13.1 / 19.9 | 12.8 / 6.2 |
| mean_ksigma | 13.5 / 19.9 | 14.6 / 17.9 | 11.6 / 6.2 |
| kde | 9.2 / 21.2 | 11.6 / 22.3 | 10.1 / 7.9 |
| conformal | 9.4 / 21.7 | 12.2 / 24.8 | 10.5 / 7.3 |
| tolerance | – | – | – |
| normal_prediction | 13.5 / 20.4 | 14.1 / 18.4 | 11.3 / 6.4 |
| normal_tolerance | 11.6 / 22.5 | 11.8 / 21.0 | 9.2 / 7.8 |

## Ngưỡng thích nghi giữ riêng từng mô hình (FPR / FNR gộp %, mô hình đánh giá không tham gia xây dựng)

| Mô hình | Phương pháp | n=10 | n=20 | n=30 | n=50 |
|---|---|---|---|---|---|
| efficient_ad | adaptive_n_only | 12.0 / 20.7 | 10.1 / 22.2 | 11.0 / 23.5 | 10.4 / 23.4 |
| efficient_ad | adaptive_ridge_clip | 16.5 / 18.0 | 15.4 / 18.5 | 15.7 / 19.2 | 25.4 / 16.5 |
| efficient_ad | k_const | 14.0 / 18.8 | 11.8 / 20.6 | 12.2 / 22.2 | 11.4 / 22.5 |
| fastflow | adaptive_n_only | 8.8 / 34.4 | 8.9 / 28.5 | 8.7 / 27.0 | 10.1 / 23.7 |
| fastflow | adaptive_ridge_clip | 0.8 / 84.1 | 0.5 / 87.7 | 0.1 / 90.3 | 0.2 / 90.4 |
| fastflow | k_const | 13.4 / 23.4 | 11.8 / 22.5 | 10.5 / 23.3 | 10.6 / 23.0 |
| patchcore | adaptive_n_only | 6.6 / 13.3 | 6.6 / 11.1 | 6.0 / 11.6 | 6.5 / 10.3 |
| patchcore | adaptive_ridge_clip | 5.5 / 15.4 | 5.1 / 13.7 | 4.6 / 14.4 | 4.7 / 13.5 |
| patchcore | k_const | 10.0 / 9.8 | 9.2 / 8.7 | 7.6 / 9.8 | 7.3 / 9.5 |
