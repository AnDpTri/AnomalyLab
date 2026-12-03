# Hướng dẫn sử dụng AnomalyLab

AnomalyLab chạy trên máy cá nhân. Ứng dụng dùng checkpoint đã huấn luyện để kiểm định ảnh sản phẩm, đối chiếu mô hình và phát lại các thí nghiệm hiệu chỉnh ngưỡng.

## Cài đặt và mở ứng dụng

Dùng Python 3.10 trở lên. Từ thư mục gốc dự án, chạy trong PowerShell:

```powershell
python -m venv .venv
$venvPython = ".\.venv\Scripts\python.exe"
& $venvPython -m pip install --upgrade pip
& $venvPython -m pip install -e ".[web]"
& $venvPython -m pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
& $venvPython -m pip install "anomalib==2.7.1"
& $venvPython app/app.py
```

Mở [AnomalyLab trên máy](http://127.0.0.1:7860). Trên Linux, dùng `.venv/bin/python` thay cho `.venvScriptspython.exe`. Cài thư viện cần mạng. Suy luận, phông chữ và giao diện chạy cục bộ.

Dùng `--port 7861` để đổi cổng hoặc `--bundles <thư mục>` để dùng gói đặt ở chỗ khác.

## Gói mô hình

Mỗi thư mục con trong `bundles/` gồm `model.pt` và `calib.json`. Để tự đóng gói, cần checkpoint .pt và điểm hiệu chỉnh .npz từ cùng lần chạy, cùng bộ dữ liệu, mô hình, loại sản phẩm và seed. Với checkpoint huấn luyện lại, hãy chấm lại tập hiệu chỉnh bằng chính checkpoint đó trước khi tạo gói.

```powershell
& $venvPython scripts/make_bundles.py --source "G:/My Drive/DATN" --dataset mvtec_ad --model patchcore --categories bottle --seed 0
```

Bỏ `--categories` để đóng gói các loại có checkpoint cho seed đã chọn. Khởi động lại app sau khi thêm gói. Dùng checkpoint từ nguồn tin cậy.

Checkpoint PatchCore của VisA và MVTec AD 2 được huấn luyện lại ngày 01/12, nên điểm trong `scores/` không khớp với chúng. Chấm lại bằng chính checkpoint (ghi vào `scores_ckpt/`, không đè số liệu báo cáo) rồi đóng gói:

```powershell
& $venvPython scripts/rescore_checkpoint.py --dataset visa --model patchcore --categories pcb1 pcb2
& $venvPython -c "import sys; sys.path.insert(0,'src'); from datn.inference import make_bundle; make_bundle('checkpoints/visa/patchcore/pcb1_seed0.pt', 'scores_ckpt/visa/patchcore/pcb1_seed0.npz', 'bundles/visa_patchcore_pcb1')"
```

## Ensemble

Khi một loại sản phẩm có đủ gói PatchCore, EfficientAD và FastFlow dùng chung kho hiệu chỉnh (cùng digest), app tự thêm gói **Ensemble** và chọn nó làm mặc định cho lô mẫu. Điểm gộp = 0,6·z(PatchCore) + 0,3·z(EfficientAD) + 0,1·z(FastFlow), với z chuẩn hoá median/MAD trên 1/3 ảnh hiệu chỉnh; ngưỡng đặt bằng phương pháp đã chọn trên 2/3 còn lại (xem `src/datn/ensemble.py`, số liệu trong `results/report_numbers/ensemble.md`). Khung **Kết quả** hiển thị đóng góp z × trọng số và kết luận riêng của từng mô hình. Bản đồ nhiệt gộp chia bản đồ mỗi mô hình cho ngưỡng điểm ảnh của chính nó nên ngưỡng vùng là 1; phần gộp bản đồ chỉ để khoanh vùng trong app, chưa được đánh giá P-AUROC.

### Tính sẵn ảnh mẫu

App chạy thật toàn bộ ảnh mẫu với mọi gói của lô (75 ảnh × 4 mô hình = 300 kết quả, α = 5%, conformal) trong một luồng nền, từng lô một, rồi **lưu kết quả ra `bundles/_cache/samples.pkl`** (khoảng 38 MB, ngoài git). Lần chạy đầu mất khoảng 5,5 phút và tối đa khoảng 2,8 GB RAM trên máy thử; các lần mở sau nạp lại từ đĩa trong chưa tới 1 giây. Để người xem theo kịp, giao diện hiện mỗi kết quả lấy từ bộ đệm sau 0,5 giây (hằng `CACHED_DISPLAY_DELAY_MS` trong `app/web/studio.mjs`), nên quét cả lô 7 ảnh mất khoảng 3 giây; nhịp này chỉ làm chậm phần hiển thị, số “Suy luận trên CPU” vẫn là độ trễ đo thật. Bộ đệm gắn với kích thước và thời điểm sửa của `model.pt`/`calib.json` từng gói, nên thay checkpoint hoặc hiệu chỉnh thì kết quả cũ tự bị bỏ và tính lại. Kết quả lặp lại giống hệt giữa các lần chạy (checkpoint và cách tách kho hiệu chỉnh cố định); khung kết quả ghi rõ “Kết quả đã tính trước bằng mô hình thật (lưu sẵn)” và độ trễ hiển thị là số đo thật của lần tính đó, không phải số giả lập. Trong lúc đang tính sẵn, lượt quét của người dùng được ưu tiên. Ảnh tự nạp và cấu hình ngưỡng khác vẫn chạy trực tiếp. Tắt bằng `--no-warmup`.

Nút **Cài đặt** ở góc phải thanh tiêu đề mở hộp cài đặt suy luận:
- **Dùng kết quả tính sẵn cho ảnh mẫu** (bật mặc định, trình duyệt ghi nhớ lựa chọn). Tắt để mỗi lần bấm **Quét ảnh**, **Quét cả lô** hoặc **Chạy đối chiếu** đều chạy lại mô hình thật; kết quả mới thay bản trong bộ đệm.
- **Chạy lại toàn bộ ảnh mẫu bằng mô hình thật**: xoá bộ đệm (cả bản lưu trên đĩa) và tính lại 300 kết quả trong nền (khoảng 5,5 phút), tiến độ hiển thị trong hộp và ở chân trang. Không chạy được khi phần tính sẵn đang chạy.

Ensemble chạy cả ba mô hình nên chậm hơn: khoảng 1,0–1,5 s/ảnh với MVTec AD và 1,6–2,0 s/ảnh với VisA trên CPU của máy thử. Với ảnh chụp ở điều kiện khác hẳn ảnh hiệu chỉnh (đổi sáng, dịch vị trí như MVTec AD 2), EfficientAD và FastFlow báo nhầm nhiều; khi đó nên chọn gói PatchCore.

## Trình diễn

1. **Kiểm định.** Chọn một lô mẫu để xem ảnh bình thường, ảnh lỗi gốc và kết quả mô hình cạnh nhau. Demo tự quét ảnh đang chọn trong lô mẫu. Với ảnh tự nạp, chọn gói khớp với sản phẩm rồi bấm **Quét ảnh** hoặc **Quét cả lô**. Lọc theo kết luận và tải CSV. Lô mẫu có nhãn hiển thị cả số báo nhầm và bỏ sót.
2. **Soi lỗi.** Bấm một dòng trong **Vùng nghi lỗi** để phóng cùng vùng trên ảnh gốc và bản đồ nhiệt. Dùng **Nhãn chuẩn** để xem mặt nạ có sẵn của ảnh mẫu. Vùng được mô tả theo hình dạng, vị trí và phần trăm diện tích ảnh.
3. **Đối chiếu.** Chọn cùng một ảnh và bấm **Chạy đối chiếu**. Cả 12 lô mẫu đều có đủ Ensemble và ba mô hình đơn để so sánh. Dùng điểm và ngưỡng của từng mô hình để đọc kết luận. Trạng thái **Cần xem lại** xuất hiện khi các mô hình cho kết luận khác nhau.
4. **Hiệu chỉnh.** Mở ca mẫu PatchCore trên thảm để xem phân phối điểm, cảnh báo Mann–Whitney và FPR/FNR trước, sau khi thử dời ngưỡng. Ảnh đạt dùng để ước lượng độ dời được tách khỏi tập dùng để tính FPR. Đây là phát lại từ điểm kiểm thử đã lưu và ngưỡng thử chỉ có hiệu lực trong màn phát lại.
5. **Thực nghiệm.** Lọc các kết quả theo MVTec AD, MVTec AD 2, VisA hoặc KolektorSDD2. AUROC và AUPRO là trung bình đều theo loại sản phẩm. Số liệu tốc độ trong bảng thực nghiệm đo trên GPU, còn màn kiểm định đo suy luận trên CPU.

Ảnh được báo nghi lỗi khi điểm vượt ngưỡng cấp ảnh. Có thể có kết luận nghi lỗi mà chưa có vùng vượt ngưỡng điểm ảnh. FPR trên thanh trượt là mục tiêu. Bảo đảm kỳ vọng của conformal cần điều kiện hoán đổi được giữa ảnh bình thường mới và ảnh hiệu chỉnh. Khi thiếu dữ liệu để tính ngưỡng đã chọn, giao diện báo đang dùng phân vị thực nghiệm.

Các lô mẫu dùng ảnh MVTec AD có sẵn trong `data/mvtec_ad/`. Với bản cài chỉ có ảnh chai trong `data/samples/`, app vẫn mở được lô chai và nhận ảnh do người dùng nạp. Màn **Hiệu chỉnh** cần kết quả `.npz` tương ứng ở `scores/`.

Danh mục mẫu gồm **PCB1–PCB4**, **Lô viên nang**, **Chai**, **Dây điện**, **Viên nang đơn**, **Transistor**, **Da**, **Thảm** và **Lưới**. Mỗi lô có một ảnh bình thường dành riêng để đối chiếu và sáu ảnh kiểm định gồm bốn ảnh lỗi, hai ảnh đạt; lô PCB2, Transistor và Thảm có thêm một ảnh đạt mà Ensemble báo nhầm, để demo có cả ca dự đoán sai (cùng với hai ca bỏ sót PCB1 chảy nhựa 025 và viên nang vết thủng 010). Tên ảnh lỗi ghi loại lỗi theo nhãn của bộ dữ liệu. Với ảnh mẫu có nhãn, hàng kiểm định và khung kết quả ghi **Mô hình chấm đúng** hoặc **Mô hình chấm sai** (thay cho Đạt/Nghi lỗi trong hàng kiểm định). Khi mô hình kết luận lỗi mà bản đồ chưa có điểm ảnh nào vượt ngưỡng điểm ảnh, app vẫn khoanh vùng quanh đỉnh bản đồ và ghi rõ “vùng điểm cao nhất, chưa vượt ngưỡng điểm ảnh”. Ảnh lỗi được chọn bằng cách chạy mô hình mặc định của lô rồi so khung dự đoán với nhãn chuẩn. Các lô VisA đọc ảnh kiểm định từ `data/samples/visa/`. Màn **Thực nghiệm** đọc số liệu nghiên cứu đã lưu trong `results/tables/`.

## Đồng kiểm và biên bản

- Trong **Cách quét**, chọn **Đồng kiểm nhiều mô hình** để dùng mọi gói đang có cho cùng bộ dữ liệu và sản phẩm. Ca bất đồng hoặc có lỗi suy luận vào **Cần xem lại**. Ca chuyển duyệt được ghi riêng trong FPR/FNR.
- Dùng **Nạp thư mục** để nạp cả lô và giữ đường dẫn tương đối. **Dừng sau ảnh này** hoàn thành các lượt suy luận của ảnh đang chạy. Bấm **Quét cả lô** để tiếp tục.
- Dùng **Soi trượt** để kéo ranh giới giữa ảnh gốc và bản đồ nhiệt. Hai nút cạnh **Quét ảnh** chuyển qua các ảnh trong bộ lọc hiện tại.
- **Duyệt ca** cho phép ghi chú và xác nhận đạt hoặc lỗi. Kết luận duyệt tay và kết luận tự động xuất ở hai cột riêng. Kết quả phiên và ghi chú giữ trong tab đang mở. Xuất biên bản trước khi tải lại trang.
- Tab **Báo cáo** hiển thị kết quả từng mô hình, FPR/FNR khi có nhãn, và độ trễ CPU p95 cho ảnh có kết luận tự động. CSV ghi một dòng cho mỗi cặp ảnh–mô hình. Báo cáo HTML mở được ngoại tuyến và nhúng tối đa 12 ca bằng chứng có ảnh.
