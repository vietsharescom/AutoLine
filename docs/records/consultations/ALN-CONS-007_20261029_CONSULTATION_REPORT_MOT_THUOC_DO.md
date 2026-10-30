# ALN-CONS-007 — Tổng hợp tư vấn: một thước đo cho nhiều miền dữ liệu (trả lời phiếu CONS-006)
ID: ALN-CONS-007 | Version: v0.1 | Status: DRAFT | Date: 2026-10-29
Loại: TỔNG HỢP TƯ VẤN
Liên quan: phiếu ALN-CONS-006 · ALN-FID-000 v0.2 DRAFT · ALN-EXP-010 v1.2 · QĐ 5 / 11 / 15 / 22
Nguồn tư vấn: GPT — nguyên văn ở `ALN-CONS-007/goc/` (không sửa)
Dự án: AutoLine (project_id: autoline)

## 1. Nguồn tư vấn
| Nguồn | Tệp nguyên văn (byte, sha256) | Trả lời cho câu hỏi nào | Ngày |
|---|---|---|---|
| GPT | [gpt_tra_loi_cons006_20261029.md](ALN-CONS-007/goc/gpt_tra_loi_cons006_20261029.md) — 33.958 B · `0c950b260fa2…` | phiếu **ALN-CONS-006** (Q1–Q6) | 2026-10-29 |

## 2. Phân tích từng báo cáo
### 2.1 GPT
- **Ý chính:** Andy đúng khi muốn **một thước**. Nhưng "một thước" là **một bộ luật đo bất biến**, không phải một con số gộp. Tách 4 tầng: định nghĩa chỉ số · giao thức đánh giá (tập nào, chia nào) · luật nghiệm thu · báo cáo. **Cổng hiện tại = A** (gold LineVue). **Cổng tương lai = D** (mọi miền triển khai đã cam kết phải đạt). Không dùng B / C làm cổng.
- **Đề xuất cụ thể:**
  - phân tầng đơn vị (ghép theo khung / box · gộp theo nhóm hoặc cặp nhóm–lớp · phân tầng báo cáo · đơn vị bootstrap);
  - **recall theo cặp (nhóm, lớp)**;
  - Coverage macro theo (nhóm, lượt);
  - **báo nhầm trên khung sạch đã xác nhận** (FP / khung, % khung có FP);
  - luật ghép: sai lớp = 1 FP + 1 FN, ưu tiên nhiều cặp hợp lệ rồi mới tới tổng IoU, **khoá ngưỡng confidence trước khi chạy gold**, IoU 0,75 làm kiểm tra phụ, gọi đúng tên là "đánh giá tại điểm vận hành cố định" (không gọi là COCO AP);
  - bootstrap LineVue theo video;
  - "30–50 ảnh ≠ 30–50 mẫu";
  - chia LineVue theo **thành phần liên thông nhóm–video**;
  - **16 test canary C01–C16** + **ví dụ phản chứng tổng hợp** để kiểm luật cổng **ngay**, không chờ model;
  - sổ đăng ký miền (domain registry) + gold có phiên bản;
  - "Worst-domain Gate Margin";
  - "không đổi FID-000 chỉ vì một miền không đạt".
- **Điểm mạnh:** trả lời đúng câu Andy hỏi; tách rõ "thước" với "cổng"; chỉ ra lỗi thật trong FID-000 v0.2 (câu "đơn vị = nhóm" quá gọn, có thể làm code tính sai); kế hoạch kiểm luật cổng bằng canary không cần dữ liệu.
- **Điểm yếu / cần kiểm:**
  - **Bootstrap LineVue theo video không khả thi** với gold hiện dự kiến: chỉ có **2 video holdout** (`ni_09`, `ni_14`), nên lấy mẫu lại 2 video là vô nghĩa (V0: 2 video). Phải bootstrap theo vết, phân tầng theo video, và ghi rõ giới hạn.
  - Nguồn NIST AI RMF, CVPR 2024, AAAI 2024 là nguồn có thật ở mức chung (V2, chưa đọc). Bản dán có ký tự lạc ("AIRC+1"). Không trích số từ các nguồn này.
  - "Group–video connected components" cho LineVue: hiện chưa có mã vết nên chưa kiểm được. Các video LineVue là các lượt kiểm khác nhau (chưa có bằng chứng một vết xuất hiện ở hai video) → kiểm khi Andy vẽ có mã vết.
  - "Worst-domain Gate Margin" chỉ có ý nghĩa khi có ≥ 2 miền triển khai. Hiện chỉ có 1 → chưa cần.

## 3. So sánh các báo cáo
Chỉ có một nguồn, nên §3 so ý GPT với bản nháp FID-000 v0.2 và số liệu đã có.
| Chủ đề | GPT | FID-000 v0.2 | Claude kiểm chứng | Kết luận |
|---|---|---|---|---|
| Một thước = bộ luật, không phải một con số | có, tách 4 tầng | có (§3.0 sửa Tin #139) nhưng chưa tách 4 tầng | V1: đúng ý Andy tin #138 ở mức bộ luật | **Nhận**: v0.3 ghi rõ 4 tầng |
| Cổng = A (LineVue) bây giờ, D khi nhiều miền | có | A | V1 QĐ 5; V0 lệch miền 125 / 137 | **Nhận** cả A (nay) và D (sau, chỉ cho miền đã cam kết) |
| Hydro = miền nguồn, không phải miền triển khai | có | ngầm | V1 | **Nhận**: Hydro holdout = kiểm tụt (regression), không vào cổng |
| Phân tầng đơn vị (khung / box · nhóm · báo cáo · bootstrap) | có | "đơn vị = nhóm" quá gọn | đúng: Hungarian chạy trên box từng khung | **Nhận**: sửa §3.2 |
| Recall theo **cặp (nhóm, lớp)** | có | recall theo nhóm | V0: 37 nhóm nhiều lớp (EXP-010 S1) → recall theo nhóm sẽ "tìm thấy" dù sót lớp | **Nhận**: chỉ số chính = recall (nhóm, lớp); recall nhóm báo kèm |
| Báo nhầm trên khung sạch đã xác nhận | có | báo, không cổng | V1 CT-019 | **Nhận**: thêm FP / khung sạch + % khung sạch có FP (báo, chưa cổng) |
| Sai lớp = FP + FN; ưu tiên số cặp; khoá ngưỡng confidence trước gold; IoU 0,75 phụ | có | một phần | — | **Nhận** |
| Bootstrap LineVue theo video | có | theo vết, phân tầng video | **V0: chỉ 2 video holdout** | **Không nhận nguyên**: bootstrap theo vết phân tầng video + ghi giới hạn |
| 30–50 ảnh ≠ mẫu độc lập; đủ gold đo bằng số nhóm | có | ngầm | V0 EXP-010: ảnh liền nhau gần trùng | **Nhận**: lát mỏng EXP-004 = thăm dò; cổng cần đủ vết, thiếu thì INCONCLUSIVE |
| Canary C01–C16 + phản chứng tổng hợp để kiểm luật cổng ngay | có | 9 nhóm test | — | **Nhận**: kiểm luật cổng ở FID-005, không chờ model |
| Sổ đăng ký miền + gold có phiên bản | có | chưa | — | **Nhận nguyên tắc**; làm khi có khách thứ hai (ghi việc sau) |
| Worst-domain Gate Margin | có | chưa | chỉ 1 miền triển khai | **Hoãn** |
| Không đổi FID-000 vì một miền không đạt | có | có ý (BH-TOP1) | V1 | **Nhận**: ghi thành luật |

## 4. Phương án tốt nhất + kế hoạch thử nghiệm đề xuất
- **Phương án tốt nhất:** **một bộ luật đo (FID-000)** cho mọi miền và mọi khách. **Cổng nghiệm thu hiện tại = A** (gold LineVue); **khi có nhiều miền triển khai đã cam kết = D** (từng miền phải đạt). Số gộp B / C chỉ để tham khảo. Hydro = miền nguồn (phát triển + kiểm tụt), không vào cổng.
- **Cần thử nghiệm?** **Không cần thử nghiệm với dữ liệu thật để chọn phương án cổng.** Luật cổng được kiểm bằng **canary + ví dụ phản chứng tổng hợp** khi code `score` (FID-005). Dữ liệu thật (EXP-004) chỉ để xác nhận thêm. → Viết **FID-000 v0.3**, không mở EXP mới.
- **Andy cần quyết:** duyệt hướng này để em viết FID-000 v0.3 (gồm A nay / D sau · 4 tầng · recall (nhóm, lớp) · FP khung sạch · luật ghép chặt · canary C01–C16).

## 5. Không nhận — vì sao (để lần sau không hỏi lại)
- **Bootstrap LineVue theo video** (nguyên văn GPT): gold dự kiến chỉ có 2 video → lấy mẫu lại theo video không ước được bất định. Thay bằng bootstrap theo vết, phân tầng theo video, và ghi rõ giới hạn.
- **Worst-domain Gate Margin** bây giờ: chỉ có 1 miền triển khai; xét lại khi có khách thứ hai.

## 6. Việc tiếp theo
- Andy duyệt → FID-000 v0.3 (thay v0.2) → Andy duyệt → FID-001.
- Ghi việc sau: sổ đăng ký miền + gold có phiên bản (khi có khách thứ hai); kiểm thành phần liên thông nhóm–video LineVue khi Andy vẽ có mã vết (FID-002).

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-29 | Tạo (Andy tin #141 "phân tích gpt … tập trung vào phần nào vì sao. thước đo ai xây dựng?"): chép nguyên byte trả lời GPT cho phiếu CONS-006 + đối chiếu với FID-000 v0.2 |
