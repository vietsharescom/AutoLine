# ALN-EXP-142 — Luật "là lỗi" 3 vùng (QĐ 380): chọn đặc tính + 2 ngưỡng theo lớp từ nhãn Andy đã có
ID: ALN-EXP-142 | Version: v0.1 | Status: DRAFT — HOÃN — Andy Tin #2377 "không cần thử nữa, đi tiếp, ghi vào báo cáo" → dùng số tạm ALN-RPT-054 §0c; kiểm thật ở lượt chấm video mới (T45) | Date: 2026-11-18
Truy vết: SRS-KT-004 · SRS-NFR-008 · **QĐ 380** (Andy Tin #2375 / #2376) · TASK v0.2 **T54** · ALN-355 · ALN-RPT-054 §0b / D1 · CA-055 (bài học chấm)
Hai bảng: dữ liệu = [DATASET_TABLE](../../data/DATASET_TABLE.xlsx) (nhãn box `CA-LV-x113` lô 2 + `CA-LV-x141` — đọc qua registry, kiểm sha; CHẶN TRAIN) · đặc tả = [Sổ đặc tính REF-018 V3](../../docs/records/references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (DT20 / DT06 đặc tính đã đo · DT15 ngưỡng "là lỗi")
Owner: Andy Phan | Author: Claude | Chi phí: **0 USD** · CPU · không chạy model mới (dùng số đo đã lưu) · không train model

**Kết quả cũ đã tra:** ALN-RPT-054 §0b (X141 sau hỏi lại: lỗi 26; cạnh AUC 0,61; độ sáng 0,74; thử nhanh 3 vùng theo độ sáng: máy tự quyết 50 % box đúng 43 / 47) · ALN-RPT-049 §7–§8 (lô 2, 118 box chuẩn khách: cạnh AUC 0,85, nhám 0,82) · EXP-140 v0.5 (917 ảnh, mức ảnh không tách) · EXP-138 (17 chỉ tiêu gọi lớp 0,699).

## 1. Câu hỏi
Với luật 3 vùng (QĐ 380), mỗi lớp nên dùng **đặc tính nào** và **2 ngưỡng (dưới / trên)** nào để:
- phần máy **tự quyết** (chắc chấp nhận + chắc lỗi) **đúng ≥ 90 %**, và
- số box **đưa người (cờ)** **ít nhất**?

## 2. Dữ liệu (đã có, không chấm thêm)
| Bộ | Box có nhãn Andy | Nguồn nhãn |
|---|---|---|
| Lô 2 `X113V2` | 118 (giữ 32 · bỏ 86) | chuẩn khách (EXP-113 verify_v2) |
| `X141` | 94 có số đo (lỗi 26 · chấp nhận 67 · sai 3) | B10 + hỏi lại (RPT-054) |
Đặc tính = số đo đã lưu (`vet_X113V2.json` · `vet_X141.json`, cùng code `do_full_v5`), gộp theo box: lớn nhất (cạnh · sáng · tối · rộng …), tổng (diện tích). Lớp = lớp Andy (nếu đổi) / lớp máy.

## 3. Cách làm
1. Mỗi lớp (SCRATCH · ABRASION · DEPOSIT; lớp < 10 box lỗi → gộp TẤT CẢ): thử từng đặc tính **một mình** và **cặp 2 đặc tính** (vd độ sáng + dài).
2. Mỗi lựa chọn: tìm 2 ngưỡng sao cho phần tự quyết đúng ≥ 90 % mà số box cờ ít nhất.
3. **Kiểm bỏ-1-video**: chọn ngưỡng trên các video còn lại → áp lên video bỏ ra → cộng dồn. Đây là số báo cáo chính (không lạc quan như chọn + chấm cùng lô).
4. So với: một ngưỡng cạnh (Ngưỡng 1 / 2) · "không luật" (người xem hết).

## 4. Kết quả báo (bảng + hình, theo lớp)
| Chỉ số | Mức mong đợi |
|---|---|
| Phần máy tự quyết đúng (bỏ-1-video) | ≥ 90 % |
| Box đưa người (cờ) / tổng | ≤ 50 % |
| Lỗi máy cho qua nhầm (vùng "chắc chấp nhận") | báo số + hình từng box |
Kết luận: ĐẠT / KHÔNG ĐẠT / CHƯA RÕ (KTC bootstrap theo video chồng mức → CHƯA RÕ). ĐẠT → **đề xuất** 2 ngưỡng vào `chuan_v02_khoa.yaml` + Sổ DT15 (Andy duyệt bằng QĐ), rồi kiểm trên video mới (T45) với trang "một câu" (CA-055 / D3).

## 5. Giới hạn ghi trước
212 box · 1 người · 2 lô (lô 2 chuẩn khách · X141 có CA-055 đã hỏi lại) · mẫu X141 65 % good · RF-DETR đã thấy các video → số là PILOT; ngưỡng chỉ dùng thật sau kiểm video mới.

## 6. Việc + thời gian
| Bước | Ai | Ước |
|---|---|---|
| Andy duyệt README này | Andy | 5 phút |
| Code `ba_vung.py` + chạy + bảng / hình + báo cáo | Claude | ~0,5 phiên, 0 USD |

## Lịch sử
| Version | Ngày | Nội dung |
|---|---|---|
| v0.1 DRAFT | 2026-11-18 | QĐ 380 (Andy Tin #2376 "làm vậy đi") — chờ Andy duyệt |
