# Nhật ký phát hiện thực nghiệm

Mỗi mục ghi: ngày, dữ liệu/mô hình, kết quả, file nguồn, lệnh tái lập. Số liệu α = 5% nếu không ghi khác.

> **NGUỒN SỐ LIỆU CHUẨN:** `results/report_numbers/<dataset>_<model>.md`, sinh bởi `scripts/report_numbers.py`
> (sau `scripts/rerun_threshold_suite.py`). Báo cáo lấy số từ đó.
>
> **Sửa lỗi 2026-11-22 02:45:** loại có kho hiệu chỉnh đúng bằng cỡ n (toothbrush, 20 ảnh) trước đây bị gán nhãn
> "all" thay vì "20", rồi (bản sửa đầu) chỉ góp mặt ở 1/50 lần lặp → các bảng n = 20 bên dưới thiếu toothbrush.
> Số đúng ở n = 20 (PatchCore × MVTec AD): conformal 9,7% (nhóm không lệch 5,6%), KDE 10,5% (không lệch 5,8%),
> TB + kσ 14,2%, phân vị 15,5%, k_const 10,8%, dự đoán chuẩn 12,9%, dung sai chuẩn 9,1%, thích nghi ridge 6,0%,
> ridge chặn nhãn 7,2%, Huber 8,5%, GBR 7,9%, chỉ log_n 8,2%, chỉ hình dạng 7,1%. Kiểm định Wilcoxon không đổi
> (so sánh trung bình theo loại). Các cỡ n khác và mọi kết luận không đổi.

## 2026-11-22 · FastFlow trên VisA và KolektorSDD2 — đối chứng lặp lại với mô hình thứ hai

VisA: AUROC ảnh 88,7%, điểm ảnh 96,9%, AUPRO 80,2%; không lệch. FPR n=10/20/30/50/toàn kho: conformal – / 5,2 / 4,2 /
5,0 / 5,9%; KDE 7,5 / 6,0 / 6,1 / 5,9 / 5,8%; dung sai chuẩn 4,3 / 5,1 / 5,5 / 6,1 / 6,7%; phân vị 12,4 / 9,6 / 8,5 / 7,6 / 6,2%.
KSDD2: AUROC 94,4%, điểm ảnh 97,4%, AUPRO 92,8%; không lệch. Conformal – / 4,8 / 2,8 / 4,0 / 4,9%; KDE 7,2 / 6,0 / 5,1 / 5,4 / 4,9%.
→ cùng kết luận với PatchCore: không lệch → ngưỡng chỉ từ ảnh bình thường đạt ~5% với ~20 ảnh.

## 2026-11-22 · Ba mô hình trên MVTec AD (đủ 15 loại) — so sánh và giữ riêng từng mô hình

Nguồn: `results/report_numbers/mvtec_ad_cross_model.md`, `results/report_numbers/mvtec_ad_efficient_ad.md`,
`results/tables/mvtec_ad_detection.csv`.
- **Phát hiện (AUROC ảnh / điểm ảnh / AUPRO):** PatchCore 98,0 / 97,9 / 92,8; EfficientAD 95,0 / 94,3 / 86,7;
  FastFlow 92,9 / 96,8 / 87,9. EfficientAD kém ở capsule (76,1), hazelnut (89,3), screw (89,6); FastFlow kém ở screw (73,7).
- **Lệch phân phối theo mô hình:** leather (0,94 / 0,77 / 0,84) và carpet (0,87 / 0,83 / 0,77) có ý nghĩa ở CẢ 3 mô hình
  → lệch nằm ở dữ liệu. Các loại khác phụ thuộc mô hình (wood chỉ PatchCore, hazelnut và grid chỉ FastFlow).
  Spearman mức lệch giữa mô hình: EfficientAD–FastFlow 0,52; FastFlow–PatchCore 0,61; EfficientAD–PatchCore 0,28.
- **Thứ hạng ngưỡng giống nhau ở 3 mô hình** (n=20, FPR / FNR): conformal 8,7/24,1 (EAD), 10,8/28,6 (FF), 9,7/10,7 (PC);
  KDE 10,8/21,6, 12,1/24,0, 10,5/8,9; phân vị 15,6/17,3, 17,7/17,9, 15,5/5,7; dung sai chuẩn 11,0/21,6, 10,9/25,2, 9,1/9,7.
  FNR của EfficientAD và FastFlow cao gấp 2–3 lần PatchCore.
- **Giữ riêng từng mô hình (FPR / FNR n=10 → 50):** đặc trưng hình dạng KHÔNG chuyển được giữa mô hình:
  ridge chặn nhãn khi giữ riêng FastFlow 0,8 / 84,1 → 0,2 / 90,4 (quá bảo thủ); giữ riêng EfficientAD 16,5 / 18,0 → 25,4 / 16,5
  (vượt mục tiêu); giữ riêng PatchCore 5,5 / 15,4 → 4,7 / 13,5 (tốt). Chỉ log_n bền hơn: EfficientAD 12,0 → 10,4%,
  FastFlow 8,8 → 10,1%, PatchCore 6,6 → 6,5%. k_const: 14,0 / 13,4 / 10,0% ở n=10.
  → thang điểm và hình dạng phân phối điểm khác nhau giữa mô hình; ngưỡng thích nghi phải học riêng cho từng mô hình
  (khái quát được sang loại sản phẩm và bộ dữ liệu mới, KHÔNG sang mô hình mới).
- **Lặp lại trên VisA** (`results/report_numbers/visa_cross_model.md`): ridge chặn nhãn giữ riêng FastFlow 1,1 → 0,7%
  (FNR > 72%), giữ riêng PatchCore 15,7 → 12,3%; chỉ log_n 6,7–6,9% (FF) và 7,3 → 4,5% (PC). Không loại nào lệch ở cả 2 mô hình.

## 2026-11-22 · PatchCore trên KolektorSDD2 (1 loại, 700/1459 ảnh fit) — ĐỐI CHỨNG TỰ NHIÊN THỨ HAI

AUROC ảnh 96,8%, điểm ảnh 98,8%, AUPRO 94,7%. Không lệch (P = 0,52, p = 0,15). 894 ảnh test bình thường → FPR chính xác.
FPR n=10 / 20 / 30 / 50 / toàn kho: conformal – / 3,6 / 2,9 / 3,4 / 3,8%; KDE 9,3 / 4,4 / 5,0 / 4,5 / 3,6%;
dung sai chuẩn 5,9 / 4,0 / 4,9 / 5,0 / 5,0%; phân vị 14,4 / 7,7 / 7,2 / 5,9 / 3,8%. FNR ≈ 12–19%.
Chỉ 1 loại → không kiểm chứng giữ riêng từng loại được. Nguồn: `results/report_numbers/ksdd2_patchcore.md`.

## 2026-11-22 · PatchCore trên VisA (12 loại, Kaggle) — ĐỐI CHỨNG TỰ NHIÊN

Chi tiết: `results/report_numbers/visa_patchcore.md`. AUROC ảnh 90,1%, điểm ảnh 98,0%, AUPRO 85,8%.
**Không loại nào lệch phân phối có ý nghĩa** (Holm; lớn nhất pipe_fryum 0,59, p Holm 0,31). Và đúng như lý thuyết,
các phương pháp có cơ sở đạt mục tiêu: conformal 4,4% (n=20), 2,9% (n=30), 3,9% (n=50), 3,7% (toàn kho);
KDE 7,2 / 5,0 / 4,8 / 4,6 / 4,1%; dung sai chuẩn 4,6% ngay ở n=10; thích nghi ridge 6,1 / 5,0 / 4,7%;
phân vị và TB+kσ vẫn vượt khi n nhỏ (11,7% và 9,7% ở n=10; độ chệch mẫu nhỏ).
→ Xác nhận luận điểm chính: KHÔNG lệch → chọn ngưỡng chỉ từ ảnh bình thường đạt FPR mục tiêu với ~20 ảnh;
CÓ lệch (MVTec AD, MVTec AD 2) → mọi phương pháp chỉ dựa vào ảnh hiệu chỉnh đều vượt.

## 2026-11-22 · Kiểm chứng chéo bộ dữ liệu, dòng ảnh vận hành, vùng lỗi trên các tổ hợp mới

**Ngưỡng thích nghi chéo bộ dữ liệu** (học trên MVTec AD: PatchCore + FastFlow; áp dụng cho PatchCore × MVTec AD 2,
không loại nào của AD 2 tham gia xây dựng). FPR gộp n=10 / 20 / 30 / toàn kho:
GBR 5,2 / 6,3 / 6,5 / 5,8%; ridge chặn nhãn 8,8 / 8,5 / 8,6 / 8,2%; dung sai chuẩn 8,0 / 9,3 / 9,3 / 9,2%;
k_const 12,6 / 10,9 / 9,8 / 8,7%; KDE 13,1 / 12,2 / 11,2 / 10,6%; conformal – / 14,4 / 11,4 / 11,1%.
FNR GBR 79,2% (n=10) so với KDE 66,5%. Wilcoxon theo loại (8 cặp) ở n=10: GBR thắng KDE và k_const (p = 0,016,
mức nhỏ nhất có thể với 8 cặp); không khác dung sai chuẩn (p = 0,16); n ≥ 20 không đủ lực (7–8 cặp).
→ bộ dự đoán k khái quát được sang bộ dữ liệu mới. Nguồn: `results/adaptive/cross_*.csv`; lệnh `scripts/cross_dataset_adaptive.py`.

**Dòng ảnh vận hành không nhãn** (dời vị trí, m = 20), FPR / FNR gộp:
FastFlow × MVTec AD: conformal 11,4 / 24,8% → 5,2 / 29,3% (ε=0); 4,5 / 31,7% (ε=5%); 3,3 / 36,1% (ε=20%).
PatchCore × MVTec AD 2: 12,2 / 69,8% → 5,3 / 77,2% (ε=0); 5,1 / 77,9% (ε=20%).
→ hiệu quả trên cả 3 tổ hợp; cái giá FNR lớn hơn khi mô hình tách lớp kém. Thêm tỉ lệ (MAD) lại kém hơn ở cả 3.

**Vùng lỗi:** FastFlow × MVTec AD: FPR vùng 5,8%, trúng vùng 64,7%, IoU 0,206.
PatchCore × MVTec AD 2: FPR vùng 11,3%, trúng vùng 21,7%, IoU 0,065 (ảnh thu nhỏ mất lỗi nhỏ).

**Phát hiện trên MVTec AD (AUROC ảnh / điểm ảnh / AUPRO):** PatchCore 98,0 / 97,9 / 92,8; FastFlow 92,9 / 96,8 / 87,9;
EfficientAD (13/15 loại) 94,6 / 93,9 / 85,9. Nguồn `results/tables/mvtec_ad_detection.csv`.

## 2026-11-22 · PatchCore trên MVTec AD 2 (8 loại, Kaggle T4×2)

Chi tiết: `results/report_numbers/mvtec_ad2_patchcore.md`. AUROC ảnh 66,9%, AUROC điểm ảnh 84,8%, AUPRO 45,1%
(ảnh độ phân giải cao thu về 256×256 → mất chi tiết lỗi nhỏ). FNR ≈ 70% ở α = 5%.
Kho hiệu chỉnh = `validation/good` CÓ SẴN của bộ dữ liệu (không do ta tách) mà vẫn lệch có ý nghĩa sau Holm ở 4/8 loại:
can (0,79), fabric (0,75), rice (0,71), walnuts (0,64) → lệch phân phối là hiện tượng chung của dữ liệu thật, không do giao thức chia.
FPR gộp n=10: phân vị 24,8%, TB+kσ 18,9%, KDE 13,6%, dung sai chuẩn 8,3%, thích nghi ridge 10,3%, GBR 9,0%;
n=all: conformal 11,1%, GBR 5,3%. Kho nhỏ: n=20/30 chỉ 7 loại, không loại nào đủ n=50.

## 2026-11-22 · FastFlow trên MVTec AD (15 loại)

Chi tiết: `results/report_numbers/mvtec_ad_fastflow.md`. AUROC cấp ảnh TB 92,9% (PatchCore 98,0%).
Lệch phân phối có ý nghĩa sau Holm: carpet (0,83), leather (0,77), hazelnut (0,73), grid (0,70); wood 0,63 và
zipper 0,63 không còn ý nghĩa. → carpet, leather lệch ở cả hai mô hình (nghiêng về dữ liệu); một phần phụ thuộc mô hình.
FPR gộp n=10: phân vị 21,2%, TB+kσ 18,2%, KDE 14,0%, dung sai chuẩn 9,8%, thích nghi ridge 10,8%;
n=all: conformal 12,2%. Ngưỡng thích nghi ở FastFlow kém hơn ở PatchCore (≈10–11% ở n ≤ 20).

## 2026-11-21 · PatchCore trên MVTec AD (15 loại, seed chia 0)

**Cấu hình:** wide_resnet50_2, layer2+layer3, coreset 10%, ảnh 256×256, T4.
Chia: 70% ảnh train bình thường → `fit`, 30% → kho hiệu chỉnh `calib` (tối thiểu 20, toothbrush = 20).

**Phát hiện:** AUROC cấp ảnh trung bình 0,980 (≥ 0,95 ✔). bottle: AUROC ảnh 1,000, pixel 0,985, AUPRO 0,944.
Thời gian: ~1 phút/loại trên T4; suy luận CPU ~330 ms/ảnh (app). Điểm CPU khớp GPU đến 3 chữ số thập phân.

**Phát hiện chính: ảnh "good" của tập test lệch phân phối so với ảnh "good" của tập train.**
Ngưỡng conformal dùng toàn bộ kho hiệu chỉnh (bảo đảm lý thuyết FPR ≤ 5% nếu hoán đổi được)
cho FPR gộp 10,5%. Theo loại (kiểm định nhị thức một phía, H0: FPR = 5%):

| Loại | FPR | ảnh test bình thường | p |
|---|---|---|---|
| wood | 0,421 | 19 | < 0,001 |
| carpet | 0,357 | 28 | < 0,001 |
| toothbrush | 0,250 | 12 | 0,020 |
| metal_nut | 0,182 | 22 | 0,022 |
| leather | 0,156 | 32 | 0,020 |
| zipper | 0,156 | 32 | 0,020 |
| bottle, capsule, hazelnut | 0 | 20–40 | 1 |

→ Giả định hoán đổi được bị vi phạm, rõ nhất ở bề mặt vân (wood, carpet, leather). Hệ quả: mọi phương
pháp chỉ dựa vào phân phối ảnh train đều báo động nhầm vượt mục tiêu. Đây là động cơ cho ngưỡng thích nghi.

**So sánh ghép cặp (cùng loại, cùng tập hiệu chỉnh, FPR gộp, trung bình 30–50 lần lặp):**

| n/loại | quantile | mean+kσ | KDE | conformal | thích nghi (ridge) | thích nghi (GBR) |
|---|---|---|---|---|---|---|
| 10 | 17,4% | 14,9% | 11,5% | không xác định | **5,2%** | 6,3% |
| 20 | 15,2% | 13,9% | 10,1% | 9,3% | **5,5%** | 7,4% |
| 30 | 13,3% | 12,6% | 9,5% | **6,1%** | 7,1% | 7,1% |
| 50 | 12,9% | 12,1% | 9,6% | 8,4% | 9,7% | **6,8%** |
| toàn bộ kho | 12,9% | 11,6% | 10,1% | 10,5% | 10,1% | **7,3%** |

Giới hạn dung sai (tin cậy 90%): cần n ≥ 45; ở n = 50 cho FPR 3,8% (bảo thủ, đúng thiết kế).
EVT: cần ≥ 10 điểm vượt đuôi (n ≥ 50); n = 50 cho 10,0%.

Thích nghi kiểm chứng giữ riêng từng loại (leave-one-category-out): bộ dự đoán k không thấy loại đang đánh giá.
Wilcoxon ghép cặp theo loại trên |FPR − α|: ridge tốt hơn KDE ở n = 10 (p = 0,022) và n = 20 (p = 0,019);
tốt hơn mean+kσ ở n = 10, 20, 30 (p = 0,008; 0,025; 0,046); tốt hơn conformal ở n = 20 (p = 0,042);
không khác conformal ở n = 30 (p = 0,67). Đổi lại FNR của ridge cao hơn (14,5% so với 9,3% của KDE ở n = 10).

### Kiểm định lệch phân phối (2026-11-22)

Mann–Whitney một phía (điểm test bình thường > điểm hiệu chỉnh), hiệu chỉnh Holm cho 15 loại.
Lệch có ý nghĩa (PatchCore): **leather** (P(test > calib) = 0,84), **carpet** (0,77), **wood** (0,75), **zipper** (0,70).
Độ lệch không tương quan với độ khó phát hiện (Spearman với AUROC ρ = −0,16, p = 0,56).
EfficientAD (3 loại có sẵn): bottle lệch nhẹ (0,63, p = 0,036 chưa hiệu chỉnh), cable/capsule không.
Nguồn: `results/analysis/mvtec_ad_shift.csv`.

### Số ảnh bình thường cần thiết, tách theo nhóm lệch / không lệch (PatchCore, α = 5%)

FPR gộp trung bình (phân vị 90% qua 50 lần lặp):

| Phương pháp | n=10 | n=20 | n=30 | n=50 |
|---|---|---|---|---|
| **Không lệch (11 loại)** | | | | |
| Conformal | – | 4,9% (7,3%) | 3,2% (4,4%) | 4,2% (5,0%) |
| KDE | 6,8% (9,3%) | 5,2% (7,0%) | 4,7% (6,1%) | 4,8% (5,5%) |
| TB + kσ | 9,0% | 7,5% | 6,6% | 6,5% |
| Phân vị | 11,2% | 8,7% | 6,9% | 6,7% |
| Dung sai 90% | – | – | – | 2,3% |
| **Lệch (4 loại)** | | | | |
| Conformal | – | 23,0% | 15,0% | 21,5% |
| KDE | 26,8% | 25,3% | 24,2% | 24,6% |
| Dung sai 90% | – | – | – | 8,7% |

→ Khi không lệch, conformal đạt bảo đảm lý thuyết từ n ≈ 20 và KDE từ n ≈ 20–30; phân vị/TB+kσ vẫn vượt ở n = 50.
Khi lệch, không phương pháp nào chỉ dựa vào ảnh hiệu chỉnh giữ được 5%: **lỗi FPR do lệch phân phối, không do
phương pháp chọn ngưỡng**. Nguồn: `results/analysis/mvtec_ad_patchcore_fpr_by_shift_group.csv`.

### Ngưỡng thích nghi: so với mốc k hằng (leave-one-category-out, PatchCore, α = 5%, 30 lần lặp)

`k_const` = trung vị k* của các loại xây dựng (ngưỡng cố định dùng chung nhưng học từ dữ liệu).

| Phương pháp | FPR n=10 | n=20 | n=30 | n=50 | toàn kho | FNR n=10 |
|---|---|---|---|---|---|---|
| k_const | 11,5% | 10,4% | 9,2% | 8,9% | 7,9% | 8,8% |
| KDE | 11,5% | 10,1% | 9,4% | 9,6% | 10,1% | 9,3% |
| ridge | **5,2%** | **5,5%** | 7,0% | 9,7% | 10,1% | 14,5% |
| ridge, chặn nhãn ở phân vị 95% | 7,5% | 6,8% | 7,2% | 8,5% | 9,0% | 11,2% |
| Huber | 9,2% | 8,0% | 8,2% | 9,1% | 9,2% | 9,7% |
| GBR | 6,3% | 7,4% | 7,1% | 6,8% | 7,3% | 17,9% |

Wilcoxon theo loại trên |FPR − α| so với k_const: ridge thắng ở n = 10 (p = 0,016) và 20 (p = 0,033);
ridge chặn nhãn thắng ở n = 10 (p = 0,003) và 20 (p = 0,011); Huber thắng ở n = 10 (p = 0,010) và 20 (p = 0,012);
từ n ≥ 30 không khác biệt. → Lợi ích của ngưỡng thích nghi là có thật nhưng chỉ khi ít ảnh hiệu chỉnh;
nó được trả giá bằng FNR cao hơn. Chẩn đoán: đặc trưng riêng lẻ tương quan yếu với k* (|ρ| ≤ 0,15);
toothbrush có k* ≈ 13 (20 ảnh hiệu chỉnh, 12 ảnh test bình thường) là ngoại lai kéo lệch hồi quy bình phương.
Hệ số lớn nhất của ridge là log_n → cần tách: phần lợi ích do hiệu chỉnh cỡ mẫu hay do hình dạng phân phối
(đang chạy: `adaptive_n_only` và `adaptive_shape_only`).

### Tách biến: lợi ích của ngưỡng thích nghi đến từ đâu? (LOCO, PatchCore, α = 5%)

| Phương pháp | FPR n=10 | n=20 | n=30 | n=50 |
|---|---|---|---|---|
| k_const (k chung học từ dữ liệu) | 11,5% | 10,4% | 9,2% | 8,9% |
| normal_prediction, k(n) = t_{n−1,1−α}√(1+1/n) | 12,2% | 12,5% | 11,8% | 11,6% |
| normal_tolerance (tham số, tin cậy 90%) | **7,7%** | 8,7% | 8,5% | 8,8% |
| thích nghi chỉ dùng log_n | **7,7%** | 7,7% | 7,7% | 8,4% |
| thích nghi chỉ dùng đặc trưng hình dạng | 8,0% | 6,7% | 6,8% | 7,2% |
| thích nghi đầy đủ (ridge, chặn nhãn) | 7,5% | 6,8% | 7,2% | 8,5% |

Wilcoxon theo loại trên |FPR − α|:
- n_only thắng k_const (n=10: p = 0,005; n=20: p = 0,039); shape_only thắng k_const (p = 0,0009; 0,017).
- Mô hình đầy đủ KHÔNG hơn n_only (n=10: p = 0,65; n=20: p = 0,30) → lợi ích chủ yếu là hiệu chỉnh theo cỡ mẫu.
- n_only thắng normal_prediction ở n = 10…50 (p = 0,007…0,046): hiệu chỉnh cỡ mẫu theo lý thuyết chuẩn
  không đủ vì điểm có đuôi dày và lệch phân phối; mô hình học được mức tăng k "đúng" cho họ dữ liệu này.
- Thích nghi đầy đủ KHÔNG khác normal_tolerance 90% (n=10: p = 0,59; n=30: p = 0,95; chỉ ridge không chặn ở
  n=20: p = 0,039). → **Kết luận thực tiễn: giới hạn dung sai tham số 90% (không cần học) đạt gần như ngang
  ngưỡng thích nghi**; ngưỡng thích nghi chỉ đáng dùng khi có nhiều loại sản phẩm cùng họ để học.

Nguồn: `variants_ablation.csv`, `per_category.csv` (đã thêm normal_prediction, normal_tolerance).

Hiệu năng: Lightning mặc định validation mỗi epoch; với EfficientAD (batch 1, ~130 bước/epoch, 10k bước) đó là
~77 lần validation khởi động lại worker → GPU phần lớn thời gian rỗi. Đã tắt (check_val_every_n_epoch rất lớn),
phân vị chuẩn hoá vẫn tính một lần bằng engine.validate() sau huấn luyện → kết quả không đổi.

### Mô tả vùng lỗi: đánh giá định lượng (PatchCore × MVTec AD, ngưỡng điểm ảnh conformal 5% trên max bản đồ hiệu chỉnh)

Gộp: FPR mức vùng (ảnh bình thường bị vẽ ≥1 vùng) = 8,1%; tỉ lệ ảnh lỗi có vùng chạm mặt nạ = 90,4%.
IoU trung bình theo loại: 0,301 (vùng vượt ngưỡng nguyên) → **0,342** khi cắt mỗi vùng ở nửa chiều cao đỉnh
(θ = 0,5, mức nền = trung vị điểm ảnh hiệu chỉnh). Sai lệch diện tích tương đối (trung vị theo loại): 2,7 → 1,04 (đính chính: bản cũ ghi 1,4).
Độ nhạy theo θ (chỉ để tham khảo, KHÔNG dùng để chọn vì tính trên mặt nạ test): θ=0,3: IoU 0,307; θ=0,7: 0,364.
FPR mức vùng cao ở carpet 32%, wood 32%, toothbrush 25%, grid 19% → trùng nhóm lệch phân phối.
screw (hit 57%) và pill (73%) là hai loại định vị kém nhất (lỗi nhỏ). Nguồn: `results/regions/mvtec_ad_patchcore.csv`.

### Khoảng tin cậy bootstrap 95% cho FPR gộp (lấy mẫu lại theo loại sản phẩm, 2000 lần; PatchCore, α = 5%)

| Phương pháp | n=10 | n=20 | n=30 | toàn kho |
|---|---|---|---|---|
| Phân vị | 17,4 [11,6; 24,4] | 15,2 [9,3; 22,5] | 13,2 [7,6; 20,6] | 12,8 [7,8; 19,3] |
| TB + kσ | 14,9 [9,6; 21,6] | 13,9 [8,2; 21,4] | 12,6 [7,4; 19,7] | 11,6 [6,8; 17,8] |
| KDE | 11,5 [7,1; 17,6] | 10,1 [5,8; 15,7] | 9,4 [5,2; 14,6] | 10,1 [5,2; 16,2] |
| Conformal | – | 9,3 [5,2; 14,3] | 6,1 [3,3; 9,8] | 10,5 [5,8; 16,7] |
| Dung sai chuẩn 90% | 7,7 [4,3; 12,8] | 8,7 [4,6; 13,9] | 8,5 [4,6; 13,7] | 9,2 [5,5; 13,9] |
| k hằng (học) | 11,5 [6,8; 17,4] | 10,4 [5,9; 17,0] | 9,2 [4,9; 14,4] | 7,9 [4,2; 12,7] |
| Thích nghi (ridge chặn nhãn) | 7,5 [3,9; 12,6] | 6,8 [3,3; 11,6] | 7,2 [3,4; 12,5] | 9,0 [4,4; 15,4] |

CI loại trừ 5%: phân vị, TB + kσ (mọi n), KDE n=10/20, conformal toàn kho. Nguồn: `results/analysis/mvtec_ad_patchcore_fpr_bootstrap.csv`.

### Mở rộng: hiệu chỉnh lại bằng dòng ảnh vận hành KHÔNG nhãn (PatchCore × MVTec AD, α = 5%)

t' = t_conformal(toàn kho) + (median(dòng) − median(hiệu chỉnh)). Mô phỏng: dòng m ảnh kiểm thử không nhãn với tỉ lệ
lỗi ε; đo trên phần kiểm thử còn lại (không trùng dòng); 50 lần lặp; FPR/FNR gộp.

| ε (lỗi trong dòng) | conformal FPR / FNR | + dời vị trí | + vị trí và tỉ lệ (MAD) |
|---|---|---|---|
| 0% | 10,4% / 7,3% | **6,4% / 8,3%** | 6,7% / 9,0% |
| 5% | 10,0% / 7,3% | **5,7% / 8,7%** | 5,3% / 10,4% |
| 10% | 10,3% / 7,3% | **5,4% / 9,1%** | 4,1% / 12,5% |
| 20% | 10,5% / 7,3% | **4,5% / 10,1%** | 2,5% / 17,8% |

m = 10 và 40 cho kết quả tương tự (dời vị trí 5,1–6,3%). Dời vị trí bền với ảnh lỗi lẫn vào; thêm tỉ lệ (MAD) thì MAD
bị thổi phồng khi lẫn lỗi → ngưỡng quá cao, FNR tăng mạnh. → Khắc phục được phần lớn lỗi FPR do lệch phân phối
mà không cần nhãn, đổi lại FNR tăng 1–3 điểm. Giới hạn: tập kiểm thử bình thường mỗi loại nhỏ (dòng lấy tối đa
một nửa số ảnh bình thường). Nguồn: `results/analysis/stream_recal_mvtec_ad_patchcore.csv`; lệnh: `scripts/stream_recalibration.py`.

### Kiểm thử ứng dụng đầu–cuối (CPU, 4 luồng, song song với huấn luyện GPU; α = 5%)

| Loại | Ảnh | Trung vị | p95 | Max | FPR | FNR | Độ chính xác | Lệch điểm CPU/GPU |
|---|---|---|---|---|---|---|---|---|
| carpet | 117 | 707 ms | 780 ms | 801 ms | 35,7% | 1,1% | 90,6% | 9e-6 |
| screw | 160 | 725 ms | 791 ms | 946 ms | 4,9% | 29,4% | 76,9% | 2e-5 |
| transistor | 100 | 598 ms | 645 ms | 667 ms | 1,7% | 5,0% | 97,0% | 1e-5 |

Đạt < 2 s/ảnh. Nguồn: `results/app_tests/*.json`; lệnh: `scripts/test_app.py`.

EfficientAD: trọng số teacher khớp 8/8 tensor với bản gốc anomalib và phân vị chuẩn hoá đã được tính →
AUROC thấp ở capsule (0,761; bài báo ~0,98) không do lỗi quy trình; nghi do 10k bước (bài báo 70k) và tập fit nhỏ.

Nguồn: `results/adaptive/mvtec_ad_patchcore/category/variants.csv`.

**Chưa kết luận:** ridge tăng FPR khi n lớn (9,7% ở n = 50); có thể do đặc trưng phụ thuộc n (log_n) và
nhãn k* bị chi phối bởi các loại vân. Cần thêm mô hình (EfficientAD, FastFlow) và bộ dữ liệu khác để kiểm tra
leave-one-model-out.

Nguồn: `results/thresholds/mvtec_ad_patchcore/`, `results/adaptive/mvtec_ad_patchcore/category/`,
`results/tables/mvtec_ad_patchcore_paired.csv`. Tái lập:
```
python scripts/run_thresholds.py --scores "G:/My Drive/DATN/scores/mvtec_ad/patchcore" --out results/thresholds/mvtec_ad_patchcore
python scripts/run_adaptive.py --scores "G:/My Drive/DATN/scores/mvtec_ad/patchcore" --group category --repeats 30 --out results/adaptive/mvtec_ad_patchcore
python scripts/summarize_thresholds.py results/thresholds/mvtec_ad_patchcore results/adaptive/mvtec_ad_patchcore/category
```

### Ít ảnh hiệu chỉnh + dòng ảnh, và phát hiện lệch không nhãn (2026-11-22)

`python scripts/stream_small_n.py` → `results/analysis/stream_small_n_summary.csv`
(n ảnh hiệu chỉnh rút ngẫu nhiên, dòng ≤ 20 ảnh không nhãn, dời t' = t + median(dòng) − median(n ảnh), 50 lần lặp).
FPR gộp %, ε = 0:

| Tổ hợp | DT n=10 | DT+dòng n=10 | DT+dòng n=20 | conformal+dòng n=20 |
|---|---|---|---|---|
| MVTec AD PatchCore | 7,3 | 4,5 | 5,3 | 5,9 |
| MVTec AD FastFlow | 9,4 | 4,8 | 5,5 | 5,5 |
| MVTec AD EfficientAD | 10,7 | 7,0 | 7,3 | 5,7 |
| MVTec AD 2 PatchCore | 8,2 | 3,6 | 4,3 | 6,2 |
| VisA PC / FF | 4,3 / 4,9 | 4,0 / 4,7 | 4,3 / 5,2 | 4,5 / 5,6 |
| KSDD2 PC / FF | 5,2 / 5,4 | 4,6 / 5,2 | 3,4 / 6,0 | 2,9 / 6,3 |

→ Hai nguồn sai số (cỡ mẫu, lệch) sửa được cùng lúc: 10 ảnh hiệu chỉnh + 20 ảnh dòng đạt ~5% ở tổ hợp lệch;
đối chứng không đổi (< 1 điểm). Wilcoxon theo loại trên |FPR − 5%| (DT vs DT+dòng): EA n=10 p=0,018;
PC n=20 p=0,039; FF n=20 p=0,015; các trường hợp khác không có ý nghĩa (cải thiện dồn vào các loại lệch).

`python scripts/shift_monitor.py` → `shift_monitor_detection.csv`, `shift_monitor_performance.csv`.
Mann–Whitney (dòng > hiệu chỉnh, mức 5%), m = 20, ε = 0: báo động ở loại lệch thật 95,0% (PC), 94,5% (FF),
100% (EA), 90,8% (AD2); ở loại không lệch 4–11% (AD2 23%). ε = 20%: báo động nhầm 28–52%.
Kiểm định dấu: báo động nhầm 7–20% ở ε = 20% nhưng nhạy 65–80% (PC, FF MVTec AD).
Chỉ dời khi báo động KHÔNG tốt hơn luôn dời (MVTec PC: 6,8% vs 6,0%) vì dời gần như vô hại khi không lệch.
