# ALN-CONS-NNN — Phiếu yêu cầu tư vấn: <chủ đề>
ID: ALN-CONS-NNN | Version: v0.1 | Status: DRAFT | Date: YYYY-MM-DD
Loại: PHIẾU YÊU CẦU
Liên quan: SRS-… / ALN-FID-… / ALN-EXP-… / OPN-… (việc nào cần ý kiến)
Nguồn được hỏi: GPT · Grok · Copilot · dev <tên> — nguyên văn ở `ALN-CONS-NNN/` (không sửa)
Dự án: AutoLine (project_id: autoline)

<!-- Mẫu tư vấn kiểm chéo (docs/iso/AIMS_MANUAL.md §12, QĐ 20). Chép thành ALN-CONS-NNN_YYYYMMDD_TEN_NGAN.md, tạo thư mục ALN-CONS-NNN/.
     §1 = PHIẾU GỬI ĐI: dán nguyên §1 cho AI / dev (không dán header, §2–§5). Viết cho NGƯỜI NGOÀI: không đọc được repo,
     không biết mã nội bộ → số liệu + định nghĩa viết thẳng ra, mã EXP / SRS chỉ để trong ngoặc. check_docs chặn nếu thiếu mục. -->

## 1. Phiếu yêu cầu tư vấn (dán nguyên phần này cho AI / dev)
Ai soạn: Claude AutoLine | (hoặc) Andy tự hỏi — câu gốc: "…"

### 1.1 Mục đích — chúng tôi muốn gì
Mục tiêu cuối của dự án / của bước này, viết 2–4 câu. Vd: "Chúng tôi muốn chia dữ liệu Hydro thành phần train và phần chấm sao cho điểm đo không bị cao giả."

### 1.2 Hiện trạng — đã có gì
Cho người tư vấn biết **đang có gì trong tay**:
- Dataset: tên, nguồn, licence công khai hay riêng, số ảnh / khung, cách quay (video, lượt, mặt).
- Nhãn: đơn vị nhãn là gì (box, lớp, mã nhóm như `anomaly_id`…), **định nghĩa** từng thuật ngữ dùng bên dưới.
- Kết quả / số liệu đã đo: bảng ngắn, số kèm mã (EXP-…, mức V0).
- Hình / biểu đồ đính kèm (chỉ ảnh công khai hoặc được phép): tên tệp + một câu "hình này cho thấy gì".
- **Kế hoạch gốc + nguồn chính hiện hành (BẮT BUỘC — CA-020, CA-022):** trích ngắn kế hoạch đang chạy (CONS-028 / `pipeline_map.yaml`: bước hiện tại, nguồn chính — vd model nền detector — và nhánh phụ) + những gì **đã thử và thất bại** (kể cả ở dự án trước). Câu hỏi về một nhánh phụ phải nói rõ đó là nhánh phụ. Không ghi "ngoài phạm vi" cho điều trái đề bài James.
- **Không ghi sẵn phương án đã chọn** khi muốn hỏi chọn phương án / thứ tự — liệt kê các phương án ngang nhau (vòng 2 CONS-035: tư vấn đổi thứ tự theo phiếu).

### 1.3 Vấn đề — đang phân vân gì, cần tư vấn gì
Vd: "Chúng tôi muốn split data nhưng chưa chắc nên chia theo gì và tránh rò thế nào." Ghi rõ:
- Điều chưa chắc / rủi ro thấy được: …
- Cần tư vấn cụ thể: …
- Ngoài phạm vi (không cần góp ý): …

### 1.4 Hướng chúng tôi đề xuất + chỗ cần chi tiết hơn
| Phương án | Mô tả | Ưu | Nhược |
|---|---|---|---|
| A | … | … | … |
| B | … | … | … |
Đang nghiêng về: … vì …
Cần người tư vấn làm rõ / chi tiết hơn: …

### 1.5 Kế hoạch thử nghiệm đề xuất — nhờ tư vấn kế hoạch này
- Mục tiêu thử nghiệm (câu hỏi cần số trả lời): …
- Các phương án đem so: …
- Dữ liệu dùng + mẫu / cỡ mẫu + đơn vị đếm + cách chia: …
- Tiêu chí thắng / ĐẠT / INCONCLUSIVE (chốt trước khi chạy): …
- Test / kiểm tra rò: …
- Chi phí (CPU / GPU, giờ người): …
Không cần thử nghiệm (chỉ cần quyết + viết code) → ghi "không cần, vì …".

### 1.6 Câu hỏi + khuôn trả lời
- Q1 …
- Q2 …
- Qn: Kế hoạch 1.5 còn thiếu / sai gì? Bạn sẽ làm khác thế nào?

**Trả lời theo khuôn, mỗi Q:** Quan điểm · Lý do · Nguồn (link, trang) · Độ tin cậy (cao / vừa / thấp). **Bắt buộc:** chỉ ra chỗ chúng tôi có thể đang sai. Không chắc thì nói không chắc; không bịa nguồn.

## 2. Đã gửi cho ai · trả lời ở đâu
| Gửi cho | Ngày | Báo cáo tổng hợp trả lời (ALN-CONS-…, mẫu CONS_TONG_HOP_TEMPLATE.md) |
|---|---|---|

## 3. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | YYYY-MM-DD | Soạn phiếu |
