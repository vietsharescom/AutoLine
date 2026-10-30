# ALN-CONS-006 — Phiếu yêu cầu tư vấn: một thước đo cho hệ thống tự gán nhãn, khi dữ liệu đầu vào khác nhau
ID: ALN-CONS-006 | Version: v0.1 | Status: DRAFT | Date: 2026-10-29
Loại: PHIẾU YÊU CẦU
Liên quan: ALN-FID-000 v0.2 DRAFT · ALN-EXP-010 v1.2 · QĐ 5 / 11 / 15 / 22 · SRS-CS-006, SRS-CS-010
Nguồn được hỏi: GPT · Grok · PILOT (Andy gửi) — trả lời về sẽ lưu nguyên văn ở `ALN-CONS-006/` và tổng hợp trong một tệp CONS loại TỔNG HỢP TƯ VẤN
Dự án: AutoLine (project_id: autoline)

<!-- Andy tin #138: "tôi cần consultation request cho việc này. theo quan điểm tôi hệ thống nào cũng chỉ cần 1 thước đo. vì đầu ra output là 1 cho dù đầu vào có khác nhau. không thể mỗi loại dữ liệu 1 thước đo" -->

## 1. Phiếu yêu cầu tư vấn (dán nguyên phần này cho AI / dev)
Ai soạn: Claude AutoLine (theo yêu cầu Andy, tin #138; quan điểm của Andy là phương án B ở 1.4)

### 1.1 Mục đích
Chúng tôi xây một hệ thống **tự gán nhãn lỗi trên ảnh dây cáp điện cao thế** (robot camera chạy dọc cáp). Đầu ra của hệ thống luôn giống nhau: **box có lớp**, thuộc **7 lớp lỗi theo chuẩn chuyên gia Hydro-Québec** (broken strand, welded strand, bent strand, long scratch, crushed, spaced strand, deposit). Người dùng sửa các box này thay vì vẽ từ đầu.

Chúng tôi muốn chốt **một thước đo (measurement standard)** cho toàn hệ thống, để:
- (a) quyết khi nào model "đủ tốt" để giao cho khách;
- (b) so sánh hai phiên bản model;
- (c) thước không đổi giữa chừng, để số trước và số sau so được với nhau.

### 1.2 Hiện trạng
**Hai bộ dữ liệu, cùng 7 lớp, khác điều kiện quay:**
| | Bộ A — CableInspect-AD (Hydro-Québec, công khai) | Bộ B — dữ liệu khách hàng đầu tiên (riêng) |
|---|---|---|
| Ảnh | 4.798 khung từ 18 video (3 cáp × 2 mặt × 3 lượt quay), nền xanh phòng thí nghiệm | 2.241 ảnh từ 17 video ngoài trời (nền đất / cỏ, có giá kim loại đứng yên trong khung hình) |
| Nhãn | **chuyên gia vẽ sẵn**: 3.864 box | **chưa có box nào**; chỉ có thư mục "anomaly" / "good" do khách đặt (không phải đáp án: ở dự án trước, 103 / 114 ảnh "good" vẫn có lỗi) |
| Đơn vị độc lập | **nhóm vết** = một chỗ hỏng thật, theo dõi qua nhiều khung và nhiều lượt: **193 nhóm**, 236 cặp (nhóm, lớp). Các nhóm có chung khung được gom thành **114 cụm** để chia tập không rò | sẽ có khi người vẽ bộ kiểm, mỗi box mang mã vết xuyên khung |
| Ghi chú | 4 / 7 lớp có < 30 nhóm (bent 15, welded 17, long scratch 24, crushed 29). Cáp 2 mờ hơn cáp 1 / 3 khoảng 10–20 lần | độ nét giữa các video chênh khoảng 16 lần |

**Bằng chứng lệch miền:** ở dự án trước, model train trên bộ A chạy trên bộ B thì 125 / 137 box rơi ra ngoài dây cáp.

**Bản nháp thước đo hiện tại (FID-000 v0.2):**
- **Một bộ luật** áp cho mọi bộ dữ liệu: đơn vị = nhóm vết; ghép 1–1 Hungarian theo IoU 0,5 (ghép theo tâm box báo kèm); chỉ số chính = **recall theo nhóm**, **Coverage Recall** (box được ghép trúng / tổng box, tính theo từng (nhóm, lượt)), **precision theo box**; KTC 95 % bootstrap theo nhóm; lớp < 30 nhóm không làm cổng; kết luận 3 trạng thái YES / NO / INCONCLUSIVE theo cận KTC.
- **Ngưỡng "Good enough"** đề xuất: recall nhóm ≥ 0,50 · Coverage ≥ 0,50 · precision ≥ 0,30.
- **Tập chấm:**
  - Bộ A: chia 5-fold theo cụm để **phát triển**, kèm một holdout khoá, chỉ chấm một lần lúc cuối.
  - Bộ B: một **bộ kiểm** người vẽ mới (video riêng, không bao giờ train).
  - **Cổng "Good enough" chỉ tính trên bộ kiểm B**; bộ A chỉ để theo dõi phát triển. Số của hai bộ **báo riêng, không gộp**.

### 1.3 Vấn đề
- **Cần quyết:** thiết kế thước đo như trên có phải là "một thước" đúng nghĩa không, hay thực chất đã thành "hai thước" (mỗi bộ một kiểu)?
- **Quan điểm của chủ dự án:** *"hệ thống nào cũng chỉ cần 1 thước đo, vì đầu ra là một dù đầu vào khác nhau; không thể mỗi loại dữ liệu một thước đo."*
- **Điều chúng tôi chưa chắc:**
  - (1) "một thước" nên hiểu là **một bộ luật đo** (định nghĩa, cách ghép, ngưỡng) hay là **một con số duy nhất** tính trên dữ liệu gộp;
  - (2) cổng giao hàng nên tính trên dữ liệu khách, trên dữ liệu gộp, hay phải đạt trên **từng** bộ;
  - (3) khi khách mới thứ hai, thứ ba đến (lại một miền ảnh khác), thước có giữ nguyên được không.
- **Mong muốn:** một định nghĩa thước đo duy nhất, dùng được cho mọi khách về sau, không phải viết lại thước cho mỗi bộ dữ liệu mới.
- **Ngoài phạm vi:** chọn model; cách chia tập bộ A (đã chốt: theo cụm, 5-fold); con số ngưỡng cụ thể (có thể góp ý nhưng không phải trọng tâm).

### 1.4 Hướng chúng tôi đề xuất + chỗ cần chi tiết hơn
| Phương án | Mô tả | Ưu | Nhược |
|---|---|---|---|
| **A** (bản nháp hiện tại) | **Một bộ luật đo**, áp cho mọi tập chấm. **Cổng** chỉ tính trên bộ kiểm của **khách đích** (B). Bộ A chỉ theo dõi phát triển. Báo riêng từng bộ | đo đúng nơi model sẽ được dùng; không để bộ lớn, dễ (A) che bộ khó (B) | dễ bị hiểu là "hai thước"; khách mới thì cổng chuyển sang bộ kiểm của khách mới |
| **B** (quan điểm chủ dự án) | **Một bộ luật + một con số cổng** tính trên **tập chấm gộp** (A phần chấm + bộ kiểm B), như một tập đánh giá duy nhất của hệ thống | đơn giản, một con số cho mọi người; đúng ý "đầu ra là một" | bộ A có ~190 nhóm, bộ B chỉ vài chục vết → A lấn át; model tốt trên A, kém trên B vẫn có thể qua cổng; khó so qua thời gian khi thêm khách |
| **C** | Một bộ luật; cổng là **một con số gộp có trọng số cân bằng giữa các bộ** (mỗi bộ / miền đóng góp bằng nhau, như macro-average theo miền) | vẫn một con số; không để bộ lớn lấn bộ nhỏ | trọng số là lựa chọn chủ quan; con số gộp vẫn có thể che một miền kém |
| **D** | Một bộ luật; cổng = **đạt trên mọi bộ kiểm hiện có** (min theo miền: phải ≥ ngưỡng ở từng miền) | an toàn nhất; thêm khách là thêm một điều kiện, luật không đổi | khắt khe; một miền ít dữ liệu, KTC rộng → dễ INCONCLUSIVE |

- **Đang nghiêng về:** **A hoặc D**. Hai phương án này giữ đúng ý "một thước" ở mức **bộ luật**, và tránh để dữ liệu lớn che dữ liệu khách. B gộp số, mà bằng chứng lệch miền (125 / 137 box ngoài cáp) cho thấy gộp có thể che đúng chỗ hỏng.
- **Cần làm rõ hơn:**
  - (1) trong ngành, "một thước đo" thường được định nghĩa ở mức nào;
  - (2) có chuẩn nào (vd đánh giá đa miền / domain generalization, MLOps model acceptance) về cổng nghiệm thu khi có nhiều miền dữ liệu;
  - (3) cách báo cáo để chủ dự án và khách đều thấy "một con số" mà không che miền yếu.

### 1.5 Kế hoạch thử nghiệm đề xuất — nhờ tư vấn kế hoạch này
- **Mục tiêu:** chọn A / B / C / D bằng bằng chứng, không chỉ bằng ý kiến.
- **Hiện chưa chạy được,** vì bộ B chưa có bộ kiểm và chưa có model. Đề xuất:
  1. **Không thử nghiệm riêng cho thước đo.** Viết thước theo phương án được chọn, kèm **test canary** (dữ liệu dựng tay, kết quả tính tay) cho từng luật: ghép, Coverage, bootstrap, 3 trạng thái, chống rò.
  2. Khi có **30–50 ảnh bộ kiểm B** và 3 model ứng viên (zero-shot · model cũ · model chỉ train trên A), **tính cả 4 phương án A / B / C / D trên cùng kết quả** và xem phương án nào cho quyết định khác nhau. Đây là phép thử "phương án nào che lỗi".
  3. **Tiêu chí chọn (chốt trước):** phương án được chọn phải (i) không cho YES khi một miền có KTC trên < ngưỡng; (ii) giữ nguyên bộ luật khi thêm một miền mới; (iii) cho một con số tóm tắt kèm bảng theo miền.
- **Chi phí:** thước = tài liệu + code + test (CPU). Phép thử bước 2 dùng lại kết quả của thí nghiệm lát mỏng (GPU đã có sẵn trong kế hoạch).

### 1.6 Câu hỏi + khuôn trả lời
- **Q1.** "Một thước đo cho cả hệ thống" nên hiểu là một **bộ luật đo** áp cho mọi tập, hay một **con số duy nhất** trên dữ liệu gộp? Thực hành chuẩn trong ngành là gì?
- **Q2.** Với hai miền dữ liệu (phòng thí nghiệm có nhãn chuyên gia / hiện trường của khách), cổng nghiệm thu nên tính theo A, B, C hay D ở 1.4? Vì sao?
- **Q3.** Nếu gộp (B hoặc C), làm sao tránh để miền lớn và dễ che miền nhỏ và khó? Có cách gộp nào được chấp nhận rộng rãi (macro theo miền, worst-group, …)?
- **Q4.** Khi thêm khách thứ hai, thứ ba (miền mới), thước nên tiến hoá thế nào để vẫn là "một thước" và số qua thời gian còn so được?
- **Q5.** Cách trình bày một con số tóm tắt cho chủ dự án và khách mà không che miền yếu?
- **Q6.** Kế hoạch ở 1.5 còn thiếu hoặc sai gì? Bạn sẽ làm khác thế nào?

**Trả lời theo khuôn, mỗi Q:** Quan điểm · Lý do · Nguồn (link, trang) · Độ tin cậy (cao / vừa / thấp). **Bắt buộc:** chỉ ra chỗ chúng tôi có thể đang sai. Không chắc thì nói không chắc; không bịa nguồn.

## 2. Đã gửi cho ai · trả lời ở đâu
| Gửi cho | Ngày | Báo cáo tổng hợp trả lời (ALN-CONS-…, mẫu CONS_TONG_HOP_TEMPLATE.md) |
|---|---|---|
| GPT | 2026-10-29 | [ALN-CONS-007](ALN-CONS-007_20261029_CONSULTATION_REPORT_MOT_THUOC_DO.md) |

## 3. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-29 | Soạn phiếu (Andy tin #138): một thước đo cho nhiều miền dữ liệu; 4 phương án A–D (B = quan điểm Andy); kế hoạch kiểm bằng kết quả EXP-004 lát mỏng |
