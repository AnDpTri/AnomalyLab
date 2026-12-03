# Ensemble cấp điểm ảnh

Trọng số mặc định: PatchCore 0.6, EfficientAD 0.3, FastFlow 0.1. 30 lần tách kho hiệu chỉnh (1/3 tham chiếu chuẩn hoá, 2/3 đặt ngưỡng conformal α = 5%).
AUROC = trung bình theo loại; báo nhầm/bỏ sót gộp mọi ảnh; bỏ sót @FPR 5% dùng ngưỡng chọn bằng nhãn test, chỉ để so sánh ở cùng mức báo nhầm.

Tái lập: `python scripts/ensemble_eval.py`

## mvtec_ad (15 loại)

| Cách | AUROC ảnh | Báo nhầm | Bỏ sót | Bỏ sót @FPR 5% | Lần lặp thắng PatchCore (@FPR 5%) |
|---|---:|---:|---:|---:|---:|
| PatchCore | 98.00% | 8.86% | 8.71% | 8.90% |  |
| EfficientAD | 94.99% | 8.83% | 21.70% | 20.43% | 0/30 |
| FastFlow | 92.89% | 10.06% | 25.32% | 27.66% | 0/30 |
| Ensemble có trọng số | 98.36% | 10.01% | 7.84% | 7.87% | 27/30 |
| Ensemble trọng số LODO | 98.33% | 10.00% | 8.02% | 8.28% | 23/30 |
| TB đều | 97.96% | 10.87% | 10.61% | 12.43% | 0/30 |
| Max | 97.56% | 10.93% | 13.10% | 11.92% | 4/30 |
| Thứ hạng (TB -log p) | 97.63% | 9.26% | 13.25% | 24.50% | 0/30 |

Ensemble có trọng số so với PatchCore theo loại (bỏ sót @FPR 5%): tốt hơn > 1 điểm % ở 8 loại (carpet, grid, metal_nut, pill, toothbrush, transistor, wood, zipper); kém hơn ở 2 loại (capsule, screw); Wilcoxon ghép cặp: p = 0.11, trung vị chênh lệch -1.08% (n = 15 loại).

Trọng số LODO được chọn (PatchCore, EfficientAD, FastFlow): (0.6, 0.3, 0.1) × 180 lần; (0.5, 0.3, 0.2) × 105 lần

## visa (12 loại)

| Cách | AUROC ảnh | Báo nhầm | Bỏ sót | Bỏ sót @FPR 5% | Lần lặp thắng PatchCore (@FPR 5%) |
|---|---:|---:|---:|---:|---:|
| PatchCore | 90.06% | 4.39% | 33.36% | 30.50% |  |
| EfficientAD | 88.15% | 4.70% | 40.45% | 35.08% | 0/30 |
| FastFlow | 88.72% | 5.92% | 37.24% | 40.25% | 0/30 |
| Ensemble có trọng số | 92.97% | 4.86% | 26.04% | 22.23% | 30/30 |
| Ensemble trọng số LODO | 92.44% | 4.63% | 27.34% | 23.21% | 30/30 |
| TB đều | 93.38% | 5.30% | 25.52% | 21.14% | 30/30 |
| Max | 92.38% | 5.10% | 31.05% | 27.08% | 30/30 |
| Thứ hạng (TB -log p) | 93.24% | 5.21% | 24.70% | 23.20% | 30/30 |

Ensemble có trọng số so với PatchCore theo loại (bỏ sót @FPR 5%): tốt hơn > 1 điểm % ở 10 loại (capsules, cashew, chewinggum, macaroni1, macaroni2, pcb1, pcb2, pcb3, pcb4, pipe_fryum); kém hơn ở 1 loại (candle); Wilcoxon ghép cặp: p = 0.0122, trung vị chênh lệch -2.98% (n = 12 loại).

Trọng số LODO được chọn (PatchCore, EfficientAD, FastFlow): (0.8, 0.2, 0.0) × 204 lần; (0.7, 0.3, 0.0) × 84 lần

## mvtec_ad2 (8 loại)

| Cách | AUROC ảnh | Báo nhầm | Bỏ sót | Bỏ sót @FPR 5% | Lần lặp thắng PatchCore (@FPR 5%) |
|---|---:|---:|---:|---:|---:|
| PatchCore | 66.87% | 11.95% | 68.97% | 68.23% |  |
| EfficientAD | 62.76% | 49.34% | 42.95% | 82.41% | 0/30 |
| FastFlow | 55.86% | 33.77% | 59.49% | 92.62% | 0/30 |
| Ensemble có trọng số | 66.99% | 44.46% | 41.31% | 78.54% | 0/30 |
| Ensemble trọng số LODO | 66.25% | 43.74% | 42.40% | 78.86% | 0/30 |
| TB đều | 65.35% | 46.35% | 41.09% | 78.87% | 0/30 |
| Max | 62.97% | 47.57% | 44.41% | 83.66% | 0/30 |
| Thứ hạng (TB -log p) | 66.05% | 35.92% | 51.04% | 80.35% | 0/30 |

Ensemble có trọng số so với PatchCore theo loại (bỏ sót @FPR 5%): tốt hơn > 1 điểm % ở 3 loại (fruit_jelly, vial, wallplugs); kém hơn ở 5 loại (can, fabric, rice, sheet_metal, walnuts); Wilcoxon ghép cặp: p = 0.25, trung vị chênh lệch +4.31% (n = 8 loại).

Trọng số LODO được chọn (PatchCore, EfficientAD, FastFlow): (0.5, 0.3, 0.2) × 120 lần; (0.5, 0.2, 0.3) × 96 lần

## ksdd2 (1 loại)

| Cách | AUROC ảnh | Báo nhầm | Bỏ sót | Bỏ sót @FPR 5% | Lần lặp thắng PatchCore (@FPR 5%) |
|---|---:|---:|---:|---:|---:|
| PatchCore | 96.85% | 3.59% | 14.52% | 11.82% |  |
| EfficientAD | 94.81% | 3.99% | 17.27% | 17.27% | 0/30 |
| FastFlow | 94.41% | 4.66% | 20.12% | 19.09% | 0/30 |
| Ensemble có trọng số | 97.41% | 4.57% | 11.06% | 10.88% | 22/30 |
| Ensemble trọng số LODO | 97.37% | 4.55% | 11.18% | 11.00% | 19/30 |
| TB đều | 97.17% | 4.28% | 9.06% | 9.09% | 30/30 |
| Max | 96.81% | 4.52% | 12.61% | 11.97% | 2/30 |
| Thứ hạng (TB -log p) | 97.16% | 4.53% | 9.12% | 9.09% | 30/30 |

Trọng số LODO được chọn (PatchCore, EfficientAD, FastFlow): (0.6, 0.3, 0.1) × 12 lần; (0.7, 0.3, 0.0) × 4 lần

## MVTec AD 2: báo nhầm theo điều kiện chụp (ảnh bình thường của tập test)

Kho hiệu chỉnh chỉ có ảnh chụp điều kiện thường; trung vị điểm gộp tính theo thang z.

| Điều kiện | n ảnh | Báo nhầm PatchCore | Báo nhầm EfficientAD | Báo nhầm FastFlow | Báo nhầm Ensemble có trọng số | Trung vị z Ensemble |
|---|---:|---:|---:|---:|---:|---:|
| overexposed | 64 | 2% | 41% | 20% | 32% | 1.5 |
| regular | 64 | 1% | 1% | 5% | 2% | 0.3 |
| shift_1 | 64 | 17% | 74% | 48% | 72% | 6.9 |
| shift_2 | 59 | 26% | 77% | 44% | 74% | 8.2 |
| shift_3 | 59 | 26% | 81% | 50% | 75% | 6.1 |
| shift_4 | 5 | 0% | 7% | 1% | 2% | 1.0 |
| underexposed | 64 | 2% | 29% | 40% | 19% | 1.3 |
