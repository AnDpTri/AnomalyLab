# So sánh giữa các mô hình: mvtec_ad2

Mô hình: efficient_ad, fastflow, patchcore; loại chung: 8 (can, fabric, fruit_jelly, rice, sheet_metal, vial, wallplugs, walnuts)

## Lệch phân phối: P(điểm test bình thường > điểm hiệu chỉnh), * = có ý nghĩa sau Holm

| Loại | efficient_ad | fastflow | patchcore |
|---|---|---|---|
| can | 0.94* | 0.86* | 0.79* |
| rice | 0.89* | 0.78* | 0.71* |
| fabric | 0.87* | 0.60* | 0.75* |
| sheet_metal | 0.84* | 0.81* | 0.56 |
| wallplugs | 0.79* | 0.79* | 0.61 |
| walnuts | 0.71* | 0.70* | 0.64* |
| vial | 0.60 | 0.78* | 0.45 |
| fruit_jelly | 0.36 | 0.80* | 0.67 |

Tương quan Spearman của mức lệch giữa các mô hình:

| model        |   efficient_ad |   fastflow |   patchcore |
|:-------------|---------------:|-----------:|------------:|
| efficient_ad |           1    |       0.1  |        0.64 |
| fastflow     |           0.1  |       1    |       -0.05 |
| patchcore    |           0.64 |      -0.05 |        1    |

## FPR / FNR gộp (%) theo mô hình, n = 20, 8 loại chung

| Phương pháp | efficient_ad FPR / FNR | fastflow FPR / FNR | patchcore FPR / FNR |
|---|---|---|---|
| quantile | 55.0 / 31.4 | 46.8 / 45.5 | 20.3 / 59.1 |
| mean_ksigma | 53.7 / 33.5 | 45.3 / 45.8 | 16.0 / 62.9 |
| kde | 51.2 / 38.5 | 39.8 / 52.8 | 11.5 / 67.3 |
| conformal | 50.0 / 41.6 | 36.1 / 57.9 | 13.7 / 67.3 |
| tolerance | – | – | – |
| normal_prediction | 52.8 / 34.9 | 43.5 / 47.9 | 14.0 / 65.0 |
| normal_tolerance | 50.3 / 38.6 | 37.9 / 54.6 | 8.6 / 70.3 |

## FPR / FNR gộp (%) theo mô hình, n = 50, 8 loại chung

| Phương pháp | efficient_ad FPR / FNR | fastflow FPR / FNR | patchcore FPR / FNR |
|---|---|---|---|

## FPR / FNR gộp (%) theo mô hình, n = all, 8 loại chung

| Phương pháp | efficient_ad FPR / FNR | fastflow FPR / FNR | patchcore FPR / FNR |
|---|---|---|---|
| quantile | 53.6 / 31.5 | 46.2 / 44.8 | 15.8 / 62.4 |
| mean_ksigma | 53.8 / 34.3 | 45.4 / 45.4 | 14.2 / 64.7 |
| kde | 50.9 / 36.3 | 39.6 / 52.2 | 10.6 / 68.1 |
| conformal | 50.1 / 39.6 | 33.2 / 60.4 | 11.1 / 69.8 |
| tolerance | – | – | – |
| normal_prediction | 52.5 / 34.8 | 43.5 / 46.5 | 13.2 / 65.5 |
| normal_tolerance | 50.1 / 37.3 | 39.8 / 51.2 | 9.2 / 69.6 |

## Ngưỡng thích nghi giữ riêng từng mô hình (FPR / FNR gộp %, mô hình đánh giá không tham gia xây dựng)

| Mô hình | Phương pháp | n=10 | n=20 | n=30 | n=50 |
|---|---|---|---|---|---|
| efficient_ad | adaptive_n_only | 47.4 / 42.1 | 46.2 / 44.6 | 46.7 / 44.6 |  |
| efficient_ad | adaptive_ridge_clip | 49.2 / 40.2 | 48.2 / 44.1 | 48.7 / 44.8 |  |
| efficient_ad | k_const | 47.9 / 41.3 | 46.3 / 44.5 | 46.5 / 44.9 |  |
| fastflow | adaptive_n_only | 0.0 / 100.0 | 0.0 / 100.0 | 0.0 / 100.0 |  |
| fastflow | adaptive_ridge_clip | 0.0 / 100.0 | 0.0 / 100.0 | 0.0 / 100.0 |  |
| fastflow | k_const | 29.9 / 64.3 | 29.5 / 66.8 | 28.9 / 67.7 |  |
| patchcore | adaptive_n_only | 0.0 / 100.0 | 0.0 / 100.0 | 0.0 / 100.0 |  |
| patchcore | adaptive_ridge_clip | 0.1 / 99.9 | 0.0 / 100.0 | 0.0 / 100.0 |  |
| patchcore | k_const | 1.3 / 87.7 | 0.3 / 89.6 | 0.2 / 90.7 |  |
