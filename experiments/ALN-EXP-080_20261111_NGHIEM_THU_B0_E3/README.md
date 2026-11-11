# ALN-EXP-080 — Nghiệm thu B0 trên gold E3: nháp máy hiện hành đã đủ để bàn giao mức L1 chưa
ID: ALN-EXP-080 | Version: v0.1 | Status: DRAFT — chờ Andy duyệt chính README này (QĐ 109) | Date: 2026-11-11
Truy vết: SRS-S1-004 · SRS-CS-009 · SRS-CS-010 · [ALN-FID-002 v0.6 §3.2](../../docs/features/ALN-FID-002_20261101_GOLD_LINEVUE.md) (QĐ 154: thước nghiệm thu E3 + Q4) · QĐ 94 / 119 / 161 (thước) · QĐ 235 (E3 để dành nghiệm thu) · **QĐ 238** (dừng luật pixel → nghiệm thu B0) · QĐ 92 / 192 / 201 | Bước pipeline: 8 (ô 5 "Good enough?") · [RPT-037 K6 / P8](../../docs/records/reports/ALN-RPT-037_20261110_KE_HOACH_DAC_TINH_THEO_LOI_MODEL/README.md)
Owner: Andy Phan | Author: Claude | Phần nặng: `runs/ALN-EXP-080/` | Backlog: **ALN-030**
Loại: chấm offline một lần | Train? KHÔNG · GPT gọi mới? KHÔNG (dùng câu trả lời GPT E3 đã lưu) · 0 USD (QĐ 201) · không đổi `stage1_nhap.yaml`

## 1. Mục đích — nói đơn giản
Theo slide 1 James, ô 5 hỏi **"Nháp máy đã đủ tốt chưa?"**. Thí nghiệm này chấm nháp máy hiện hành (B0) trên ảnh có đáp án của Andy mà máy chưa từng học (gold E3), để trả lời 2 câu:
1. Máy tìm được bao nhiêu vết, và bao nhiêu box của máy là đúng (P / R / F1).
2. Người sửa nháp máy có tốn ít công hơn vẽ tay từ đầu không (thao tác / ảnh).
→ Kết quả quyết định bàn giao mức **L1** (máy điền sẵn box, người xác nhận / sửa — QĐ 119) hay chưa.

## 2. Nghiệm thu cái gì (khoá trước khi chạy)
| Thành phần | Giá trị | sha256 (12 ký tự đầu) |
|---|---|---|
| Cấu hình B0 | [`configs/stage1_nhap.yaml`](../../configs/stage1_nhap.yaml) — GPT v2.3 + RF-DETR `p23_hydro1_s0` + gộp U2 + gộp vết dài | `3527400dd4a2` |
| Câu trả lời GPT trên E3 (đã lưu, không gọi lại) | `runs/ALN-EXP-027/goi_e3_v23.jsonl` | `ef3368322e57` |
| Dự đoán RF trên E3 | `runs/ALN-EXP-027/preds/p23_hydro1_s0.json` (seed 1 / 2 chỉ để xem dao động) | `27f1ded5befc` |
| Đáp án E3 | `runs/ALN-176/cvat/gold_e3_khoa_20261105_qd138.json`: 20 ảnh · 60 vết · 20 vùng bất định (bỏ qua khi chấm) | `7c8fbdf640b8` |

**Không thêm** T2-L1, K6 gộp vùng hay luật pixel nào khác (QĐ 238). Chỉ chấm đúng B0 đang chạy ở Stage 1.

## 3. Dữ liệu
- **Gold E3 = thước chính.** Andy vẽ mù; ảnh chưa bao giờ train; cùng video với ảnh train nhưng khác cụm khung.
- **Q4** (30 ảnh / 55 vết) = tham khảo. Q4 đã được xem nhiều lần khi chỉnh EXP-078 / 079, nên số trên Q4 không dùng để kết luận.
- **Không làm `_09` chấm điểm mù** (FID-002 §3.3), vì việc đó cần Andy đặt điểm, mà QĐ 192 đã bỏ giao Andy chấm / điền phiếu. Mục này ghi là còn mở.

## 4. Thước (FID-000)
- **Số chính LineVue: IoU 0,3** (QĐ 161). Kèm thêm IoU 0,5 và ghép tâm (chỉ để chẩn đoán).
- Các chỉ số: P · R · F1 · box / ảnh · **thao tác người / ảnh** (giữ · kéo sửa · xoá · vẽ thêm — cách đếm như EXP-044 `thao_tac`) · KTC 95 % bootstrap theo ảnh.
- **Không theo lớp:** B0 chưa gán lớp (EXP-078 L6), nên chỉ chấm có / không có vết.
- **Mức vẽ tay (đường cơ sở)** = 60 vết / 20 ảnh = **3,0 thao tác / ảnh**: không có nháp thì người phải vẽ mọi vết.

## 5. Luật kết luận — ghi TRƯỚC khi chạy (đề xuất Claude, Andy chốt khi duyệt)
| Kết luận | Điều kiện (trên E3, seed 0 = cấu hình vận hành) |
|---|---|
| **ĐẠT — bàn giao L1** | R tâm ≥ 0,70 **và** R @0,3 ≥ 0,40 **và** KTC dưới của R tâm ≥ 0,55 (luật cổng EXP-027 §2, đã dùng) **và** thao tác / ảnh **< 3,0** (sửa nháp ít công hơn vẽ tay) |
| **ĐẠT CÓ GIỚI HẠN** | Đủ 3 điều kiện recall nhưng thao tác / ảnh ≥ 3,0, tức máy tìm được vết nhưng xoá rác tốn công bằng vẽ tay → chỉ bàn giao L1 kèm cảnh báo |
| **KHÔNG ĐẠT** | Thiếu bất kỳ điều kiện recall nào |
Số chấm xong **không** được dùng để chỉnh cấu hình rồi chấm lại. Nếu muốn đổi cấu hình thì phải mở EXP mới và gold mới.

## 6. Giới hạn — nói trước
1. **E3 đã được đọc 1 lần trước đây** ở EXP-027 (04/11) với cấu hình cũ (U2, chưa có gộp vết dài): R tâm 0,722. Từ đó cấu hình đã đổi, nên lần này là **lần đọc thứ 2** và gắn cờ `changed_after_read`. Các thay đổi sau đó được chọn trên pilot / Q4, không chọn trên E3.
2. E3 cùng video với ảnh train (`CUNG_VIDEO_KHAC_KHUNG`), nên số đo phản ánh "đoạn khác cùng video", chưa phải video mới.
3. 20 ảnh / 60 vết → KTC rộng. Welded có 3 vết, deposit 7 vết, nên không kết luận theo lớp.
4. Thao tác / ảnh là **ước tính bằng máy**, chưa phải giờ người thật (giờ người do Kinectrics đo — QĐ 119).

## 7. Cách chạy (code viết sau khi Andy duyệt)
`python scripts/run_exp.py ALN-EXP-080 -- python experiments/ALN-EXP-080_20261111_NGHIEM_THU_B0_E3/nghiem_thu.py`
1. Kiểm sha 4 tệp ở §2 — lệch thì DỪNG.
2. Dựng B0 bằng `truy_vet_anh`, cùng đường code đã dùng ở EXP-079.
3. Chấm một lần, ghi sổ đọc gold.
4. Xuất hình: cột P / R / F1 / thao tác so mức vẽ tay, và 6 ảnh thật (vết Andy · box đúng · box sai · vết bỏ sót).
5. Báo cáo nghiệm thu + Word, ghi sổ cái.
Máy ~10 phút (CPU) · 0 USD.

## 8. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-11 | DRAFT theo QĐ 238 — chờ Andy duyệt |
