# Báo cáo thử nghiệm ALN-EXP-120 — Xếp 7 box hiện trước trên cấu hình B bằng điểm A thay điểm RF: có bớt box rác không?
ID: ALN-EXP-120 | Version: v1.0 báo cáo | Date: 2026-11-14 | QĐ 312 (Andy Tin #1590) | Người viết: Claude · Người đọc: Andy
Dữ liệu: pilot T11 **23 ảnh / 76 vết / 15 video** (RF out-of-fold 2 seed) — học + đánh giá **bỏ-1-video** · Q4 **30 ảnh / 55 vết / 10 video** (3 seed) — **chỉ chẩn đoán** (chung video với pilot) · cấu hình nháp **B** (QĐ 311: không gate, không gộp dài, top-7 hiện trước) · thước IoU 0,3 (QĐ 161) · không E3 / `_09` / `_14` · CPU, 0 USD. README (kế hoạch đã duyệt): [README.md](README.md) · số liệu: [ket_qua.json](ket_qua.json) · code: [tv120.py](tv120.py), [ve_bao_cao.py](ve_bao_cao.py) · test: `tests/test_exp120.py`.

## 1. Kết luận
**KHÔNG ĐẠT.** Xếp 7 box hiện trước bằng điểm A (logistic: điểm RF + hình học + pixel) hoặc A₁ (cùng đặc trưng, nhãn ghép 1–1) **không bớt box người phải xoá**: pilot bỏ-1-video xoá / ảnh **4,48 → 4,70 (A) · 4,57 (A₁)**, tiêu chí cần **giảm ≥ 25 %**. Recall 7 box đầu giữ nguyên hoặc giảm nhẹ (0,53 → 0,51 · 0,53).
→ **Giữ điểm RF** trong `configs/stage1_nhap.yaml`. Muốn bớt công xoá: đi bằng **giao diện** (V4 Bước 0) và đo giờ người thật.

## 2. Vì sao thử
- Cấu hình B (QĐ 311) không làm mất vết nhưng người phải xoá **~4,5 box rác / ảnh** (EXP-119).
- Nguyên nhân: điểm RF xếp rác **trên** vết thật — vết bị cắt khỏi top-7 có điểm RF trung vị chỉ 0,06–0,12 (EXP-102).
- Đường cơ sở (EXP-119 §7, Hình 1): **18–22 % vết có box đúng nằm ngay sau ngưỡng cắt (hạng 8–15)** → nếu xếp hạng lại kéo hết nhóm này lên, R@7 tối đa ≈ 0,70–0,75.
- EXP-106 đã thấy điểm A có ích khi tắt gộp dài, nhưng **chưa ai đo A trên cấu hình B**. GPT · Copilot · Grok cùng đề nghị đo (ALN-CONS-069 §7–§10).

![Hình 1](../ALN-EXP-119_20261114_BO_LUAT_XOA_NHAP/figs/hang_vet_dung.png)
**Hình 1 — Đường cơ sở: hạng của box đúng tốt nhất mỗi vết (cấu hình B, xếp theo điểm RF).** *Cách đọc: mỗi cột = tỉ lệ vết có box đúng nằm ở nhóm hạng đó; "1–7" = người thấy ngay; "8–15" = ngay sau ngưỡng cắt — phần EXP-120 nhắm tới; "không có box" = RF không đề xuất box nào khớp (chỉ train lại detector mới cứu).*

## 3. Cách làm (tóm tắt — đúng README v1.0)
| Mục | Làm |
|---|---|
| Kho box | Box RF sau lọc trùng IoU 0,5 theo điểm RF — **giống hệt B**, chỉ đổi **thứ tự** để chọn 7 box hiện trước; box còn lại giữ, không xoá |
| 7 đặc trưng (nhóm A) | điểm RF · dài / sợi · rộng / sợi · tỉ lệ cạnh · P1 tương phản vết pixel lớn nhất · mật độ vết pixel · tỉ lệ diện tích có vết pixel (vết pixel = thuật toán EXP-066, **không dùng đáp án**) |
| Nhãn học | **A**: box IoU ≥ 0,3 với một vết = đúng · **A₁**: ghép 1–1 toàn ảnh (mỗi vết ≤ 1 box đúng), box trùng / mảnh = không chắc, bỏ khỏi học · **A-clean**: như trên nhưng đáp án có thêm vết Andy đã đánh dấu ở EXP-045 |
| Học | Logistic (chuẩn hoá + C = 1), **bỏ-1-video**: 15 lượt, mỗi lượt học 14 video, chấm video còn lại |
| Kiểm đầu vào | Xếp theo RF ra **đúng** EXP-119 B: R@7 0,5263 · thao tác 6,043 ✅ |
| Tiêu chí ĐẠT (ghi trước) | Pilot: xoá / ảnh **giảm ≥ 25 %** · R@7 giảm ≤ 0,02 · vẽ thêm không tăng |

## 4. Kết quả
### 4.1 Bảng chính (7 box hiện trước)
| Tập · thước | Cách xếp | R@7 | P@7 | Xoá / ảnh | Vẽ thêm / ảnh | Thao tác / ảnh | R@15 |
|---|---|---|---|---|---|---|---|
| **Pilot · gốc** (quyết) | RF | **0,526** | 0,261 | **4,48** | 1,11 | 6,04 | 0,74 |
| | A | 0,507 | 0,248 | 4,70 | 1,24 | 6,33 | 0,67 |
| | A₁ | 0,526 | 0,257 | 4,57 | 1,11 | 6,13 | 0,71 |
| Pilot · + audit | RF | 0,511 | 0,293 | 4,24 | 1,39 | 6,11 | — |
| | A-clean | 0,477 | 0,271 | 4,52 | 1,61 | 6,52 | — |
| | A₁-clean | 0,511 | 0,292 | 4,20 | 1,33 | 6,07 | — |
| Q4 · gốc (chẩn đoán) | RF | 0,515 | 0,146 | 4,97 | 0,32 | 5,86 | 0,68 |
| | A | **0,594** | 0,166 | 5,07 | 0,34 | 5,81 | **0,80** |
| | A₁ | 0,564 | 0,156 | 5,11 | 0,33 | 5,91 | 0,80 |

So tiêu chí (pilot · gốc): A xoá **+4,9 %** · R@7 −0,020 → KHÔNG ĐẠT · A₁ xoá **+1,9 %** · R@7 ±0 → KHÔNG ĐẠT. KTC 95 % (lấy mẫu lại theo video) của chênh xoá / ảnh so RF: A [−0,02; +0,42] · A₁ [−0,07; +0,25] — **không bộ nào bớt xoá chắc chắn**.

![Hình 2](figs/ket_qua_120.png)
**Hình 2 — Phân bố hạng box đúng và công xoá theo cách xếp.** *Cách đọc: trái (pilot) / giữa (Q4) — tỉ lệ vết theo nhóm hạng box đúng tốt nhất: xám = điểm RF, cam = A, xanh = A₁ (cột "1–7" cao hơn = người thấy được nhiều vết hơn ngay). Phải — mỗi chấm 1 cách xếp (tròn = pilot, vuông = Q4): trục ngang = box xoá / ảnh trong 7 box đầu, trục dọc = R@7. ĐẠT phải dịch sang **trái ≥ 25 %** mà **không đi xuống** — không chấm nào làm được.*

### 4.2 Theo video (pilot)
![Hình 3](figs/xoa_theo_video.png)
**Hình 3 — Chênh box xoá / ảnh so điểm RF, từng video pilot.** *Cách đọc: cột dưới 0 = video đó bớt xoá khi xếp bằng A (cam) / A₁ (xanh); trên 0 = xoá nhiều hơn. Với A: chỉ 2 / 15 video bớt xoá (inspection_29, old_video_1), 8 video xoá nhiều hơn, 5 video không đổi — không phải do 1 video kéo lệch.*

### 4.3 Điểm A học được gì
![Hình 4](figs/he_so.png)
**Hình 4 — Hệ số logistic trung bình 15 lượt (đã chuẩn hoá).** *Cách đọc: cột cao = đặc trưng đó đẩy box lên đầu mạnh; vạch = dao động giữa các lượt. A dựa vào **điểm RF (0,58) + dài / sợi (0,46) + P1 tương phản (0,32)**; A₁ dựa vào điểm RF nhiều hơn (0,74). Các đặc trưng pixel mật độ / diện tích gần 0.*

7 box đầu của A trùng với RF chỉ **59 % (pilot) / 53 % (Q4)** → A **có xáo thứ tự thật**, không chỉ là RF đổi thang — nhưng chỗ đổi chủ yếu là **vết ↔ vết** hoặc **rác ↔ rác to hơn**, không đẩy rác ra ngoài.

### 4.4 Ảnh mẫu
![Hình 5](figs/anh_mau_top7.png)
**Hình 5 — Hai ảnh pilot (seed 0): 7 box hiện trước khi xếp theo RF (trái) và theo A (phải).** *Cách đọc: khung xanh lá = vết người vẽ; khung xanh dương liền = box đúng (IoU ≥ 0,3); khung đỏ đứt = box rác người phải xoá; số vàng = hạng. **Trên — P22 (A tốt hơn):** A đưa box ôm vết dài lên (5 / 7 đúng so 3 / 7). **Dưới — P21 (A kém hơn):** A đưa nhiều **box to, dài** phủ vùng rộng lên đầu (0 / 7 đúng so 2 / 7) — hệ số dương của "dài / sợi" làm điểm A thiên box to, cùng lỗi EXP-108 đã gặp.*

## 5. Phân tích — vì sao không bớt xoá
1. **Đặc trưng nhóm A không phân biệt được rác với vết ở đầu bảng xếp hạng.** Rác điểm RF cao thường cũng dài / tương phản (mép sợi, bóng, phản xạ) → A vẫn giữ chúng.
2. **"Dài / sợi" vừa giúp vừa hại:** kéo được box ôm vết dài lên (P22) nhưng cũng kéo box to phủ vùng rộng (P21) — chính lỗi "thiên box to" EXP-108 đã ghi.
3. **Pilot ↔ Q4 khác chiều về R:** pilot bỏ-1-video (mỗi lượt học 14 video) R giảm nhẹ; Q4 (mô hình học đủ 15 video) R@7 +0,08, R@15 +0,12, box đúng hạng > 50 giảm 6,1 % → 0,6 %. Gợi ý điểm A **có ích cho tìm thêm vết khi đủ dữ liệu học**, nhưng Q4 chung video với pilot → theo README **không dùng để quyết**.
4. **Nhãn 1–1 làm tập học hẹp:** box đúng 456 → 145 (A₁ bỏ 68 % box đúng của A vì trùng / mảnh) → A₁ dựa vào điểm RF nhiều hơn, kết quả sát RF.
5. Chấm theo đáp án có bổ sung vết Andy đánh dấu (A-clean) **không đổi kết luận** → không phải do đáp án thiếu vết.

## 6. Đề xuất
| # | Đề xuất | Căn cứ | Cần Andy |
|---|---|---|---|
| 1 | **Giữ điểm RF** trong `stage1_nhap.yaml` (cấu hình B, QĐ 311) | §4.1 KHÔNG ĐẠT | — |
| 2 | **Bớt công xoá bằng giao diện — V4 Bước 0:** trang vẽ có nút "xác nhận box đúng → xoá mọi box chưa xác nhận một lần" + 3 tầng (7 box · "xem thêm" tới 15 · kho đầy đủ) | Xếp hạng không bớt xoá (EXP-106 / 108 / 120); R@15 0,74 (EXP-119) | "làm V4" |
| 3 | **Đo giờ người thật** ở V4 pilot: RF-top7 ↔ RF-top7 + xem thêm 15, xen ngẫu nhiên theo ảnh, video chưa dùng | Thước cuối = công người / ảnh (QĐ 119) | README V4 |
| 4 | **Không làm thêm xếp hạng bằng nhóm A.** Chỉ thử lại khi có **tín hiệu mới** (đặc tính REF-018 đạt THRESHOLD_VALIDATED, cổng lớp) hoặc **thêm dữ liệu học** (lô Stage 1 mới — gợi ý từ Q4) | §5.3 | sau V4 |
| 5 | Nếu thử lại xếp hạng: bỏ / phạt **"dài / sợi" khi box rộng > 1 sợi** (chặn thiên box to) | Hình 5 dưới · Hình 4 | README mới |
| 6 | **EXP-121** (Qwen + class card gọi lớp) — độc lập với EXP-120, vẫn chờ duyệt | ALN-316 | "duyệt EXP-121" |

## 7. Giới hạn
- Pilot 23 ảnh / 15 video → khoảng tin cậy rộng; vài vết đổi kết quả một video.
- Thước chấm vẫn là box Andy vẽ chưa chuẩn (CA-048); kết luận chính thức theo quy chuẩn vẽ V4.
- Không đo thời gian người thật — thao tác / ảnh là số đếm mô phỏng.
- Q4 chung video với pilot → chỉ chẩn đoán.

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v1.0 | 2026-11-14 | Tạo (Andy Tin #1591 "viết báo cáo thử nghiệm 120 và đề xuất, ghi rõ biểu đồ hình ảnh") — 5 hình có chú thích + cách đọc |
