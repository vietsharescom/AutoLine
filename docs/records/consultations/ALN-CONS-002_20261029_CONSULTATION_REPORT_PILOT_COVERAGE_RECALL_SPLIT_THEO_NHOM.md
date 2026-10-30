# ALN-CONS-002 — Góp ý PILOT về ALN-FID-000: split theo nhóm · Coverage Recall · LineVue chưa có vết theo khung
ID: ALN-CONS-002 | Version: v0.1 | Status: DRAFT | Date: 2026-10-29
Liên quan: ALN-FID-000 v0.1 · ALN-EXP-000 v1.0 · FID-001 / FID-002 / FID-003 · SRS-CS-002, SRS-CS-010, SRS-S1-004, SRS-DATA-005, SRS-DATA-014
Nguồn được hỏi: PILOT (Andy dán vào `Andy_Note/PILOT.md`, note tạm) — nguyên văn ở `ALN-CONS-002/goc/` (không sửa)
Dự án: AutoLine (project_id: autoline)

**Nguyên văn:** [pilot_dia_20261029.md](ALN-CONS-002/goc/pilot_dia_20261029.md) — 2.722 B · sha256 `c0af29f375cb…`. Andy kèm lời (tin #89): "bản chất dataset này đều từ video và có nhiều frame liên tục giống nhau. khác là hydro có chuyên gia xem đánh số từng khung hình. linevue thì như cluster và các chỉ số vết trên frame của linevue cũng chưa có… báo cáo cho tôi phương án tốt nhất".

## 1. Câu hỏi (dán nguyên phần này cho AI / dev)
Không do Claude soạn — PILOT tự rà FID-000 v0.1 + kết quả EXP-000. Câu Andy hỏi Claude: phương án tốt nhất cho split + chỉ số khi Hydro có vết theo từng khung, còn LineVue chỉ có cụm.

## 2. Bảng đối chiếu (Claude điền — mỗi ý một dòng)
| Q | Ai nói | Ý kiến (tóm tắt) | Claude kiểm chứng (V0 đo lại / V1 đọc nguồn / SAI / chưa kiểm — V3) | Nhận? | Đưa vào |
|---|---|---|---|---|---|
| N1 | PILOT | Hydro và LineVue cùng bản chất: 1 sự kiện vật lý → nhiều khung; khác ở chỗ nhóm Hydro do chuyên gia xác nhận (`anomaly_id`), nhóm LineVue do thuật toán suy ra (cụm) → **không split theo khung, split theo nhóm** | V0: Hydro 193 vết → **3.290 lượt vết–khung** (3.864 box); LineVue 107 cụm @ 30 trên 2.241 ảnh (EXP-000) | **Nhận, chỉnh một chỗ** | FID-001 / FID-002 (§3 dưới) |
| N1b | Claude | Cụm LineVue suy từ **thư mục `anomaly` / `good` của khách**, mà thư mục này không phải đáp án (SRS-DATA-014; LVL V0: 103 / 114 ảnh `good` đã vẽ có vết). Hai cụm cạnh nhau trong một video cùng nền, cùng camera → split theo cụm vẫn rò (BH-M9: GT3 LVL rò 9 / 13 video) | V1 SRS-DATA-014 · BH-M9 | — | LineVue split theo **video**, cụm chỉ để đếm / KTC |
| N2 | PILOT | "≥ 1 khung trúng → vết tìm thấy" hợp với **phát hiện vết**, chưa đủ cho **gán nhãn có AI hỗ trợ**: vết 15 khung, bắt 1 khung → recall vết 100 % nhưng phủ 6,7 % | Đúng về logic; FID-000 v0.1 đã có box recall nhưng chỉ là "số phụ" | **Nhận** | FID-000 v0.2: Coverage Recall thành KPI thứ hai |
| N3 | PILOT | Coverage = khung được tìm thấy / khung chứa vết, hoặc annotation match / tổng annotation của vết | Hai định nghĩa khác nhau khi một vết có nhiều box / khung (3.864 box / 3.290 vết–khung, V0) | **Nhận, chọn rõ** | xem §3 |
| N4 | PILOT | Histogram Hydro: mode ≈ 12–13, trung vị ≈ 15 khung / vết → split ngẫu nhiên theo khung gây rò | V0: **mode 12 (16 vết)**, trung vị 15, max 71 | Nhận | FID-001 |
| N5 | Andy | "Claude mix LineVue và Hydro lại và đo" | EXP-000 đo **riêng từng bộ** (hai bảng T1–T7); FID-000 dùng **chung thước** cho cả hai, nhưng chưa ghi rõ luật "báo riêng, không gộp" | Nhận — ghi rõ | FID-000 v0.2: mọi chỉ số báo riêng Hydro / LineVue, không gộp số |

## 3. Kết luận + việc
**Phương án khuyến nghị (Claude, V3 — chờ Andy duyệt):**
1. **Split theo nhóm, mỗi bộ đúng loại nhóm của nó**
   - Hydro: nhóm = vết (cáp, `anomaly_id`) gộp 2 mặt, cộng vùng đệm theo khung (CT-005).
   - LineVue: nhóm = **video**, không phải cụm. Holdout / phần chấm lấy **trọn video**. Cụm @ 30 chỉ dùng để đếm cỡ mẫu và tính KTC tạm.
2. **Hai KPI song song, báo riêng từng bộ, không gộp số Hydro + LineVue:**
   - **KPI 1 — Recall vết** (≥ 1 khung trúng): cổng an toàn "có bỏ sót vết không".
   - **KPI 2 — Coverage Recall** = **box gold được ghép trúng / tổng box gold** trên **các khung sẽ đưa người sửa** (sau thu gọn khung FID-003 / EXP-001). Tính **trung bình theo vết** (mỗi vết một phiếu, để vết 71 khung không lấn vết 1 khung), báo thêm bản gộp theo box. Chọn "box" chứ không "khung" vì người sửa làm việc theo box. Đây là chỉ số gần nhất với công sửa nháp, nên đo được tương quan với giờ người (S1-004).
   - **Good enough đề xuất:** Coverage (trung bình theo vết) ≥ 0,50 **và** precision ≥ 0,30, theo cận KTC 95 %. Recall vết báo kèm, lớp đủ vết thì không được thấp hơn Coverage (vết bị bỏ hẳn nặng hơn khung bị sót).
3. **LineVue phải có cùng cấu trúc với Hydro trước khi đo được KPI nào** — đây là điều kiện then chốt:
   - FID-002: Andy vẽ **mọi khung giữ lại sau thu gọn** của các video trong bộ kiểm, và mỗi box mang **mã vết xuyên khung** (CVAT track hoặc thuộc tính `vet_id`), giống `anomaly_id` của Hydro.
   - Thứ tự hợp lý: EXP-001 thu gọn khung trước (giảm số khung Andy phải vẽ), rồi mới vẽ.
   - Chưa có bước này thì LineVue chỉ có cụm (cờ khách): chỉ dùng để chia và ước cỡ mẫu, **không chấm được**.
- **Việc:** FID-000 → v0.2 (thêm Coverage Recall + luật báo riêng từng bộ + LineVue split theo video) khi Andy duyệt · FID-002 thêm yêu cầu vẽ đủ khung + mã vết · FID-001 giữ split theo vết + vùng đệm.

## 4. Không nhận — vì sao (để lần sau không hỏi lại)
- **Split LineVue theo cụm** (PILOT N1 áp nguyên cho LineVue): không nhận. Cụm suy từ cờ khách không phải đáp án, và cụm cạnh nhau cùng video vẫn rò → split theo **video**.
- **Coverage theo khung** (định nghĩa 1 của N3): không làm chính, chỉ báo kèm. Một khung có thể chứa nhiều box của cùng vết; người sửa làm việc theo box.

## 5. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-29 | Tạo (Andy tin #89) — chép nguyên byte PILOT.md + đối chiếu V0 (mode 12 / trung vị 15 / 3.290 vết–khung) + phương án khuyến nghị; chờ Andy duyệt rồi sửa FID-000 v0.2 |
