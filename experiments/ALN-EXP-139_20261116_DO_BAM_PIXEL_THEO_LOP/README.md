# ALN-EXP-139 — T47: Đo độ đúng "bám pixel" theo lớp (Reference Pixel GT nhỏ — Hydro trước, LineVue sau): phủ vết trước, chất lượng mask sau
ID: ALN-EXP-139 | Version: v0.1 | Status: DRAFT — gói GT (QĐ 351 B11 mức 2), chờ Andy duyệt README (QĐ 109; Claude không tự ghi APPROVED) | Date: 2026-11-16
Truy vết: SRS-KT-005 · QĐ 351 B10 / B11 / B13 · QĐ 352 (mã tập RP / LG) · QĐ 222 (chuẩn = máy đo pixel vết) · QĐ 92 · QĐ 201 (máy Andy) · TASK v0.2 **T47** · backlog ALN-336 | Bước pipeline: 8 · lưu đồ ô 14 / 14r (mới, v1.7) · 28a
Yêu cầu: Andy Tin #1890 *"cho tôi giải pháp xây dựng GT theo kiến trúc mới đi từ pixel sau đó người verify"* · Tin #1915 (QĐ 351: mức 2 B11 "đo bám pixel trước khi dùng") · Tin #1927 gói GT
Hai bảng: dữ liệu = [DATASET_TABLE](../../data/DATASET_TABLE.xlsx) (`LG-HY` ALN-DS-002 · `TR-LV` ALN-DS-003 — đọc qua registry, kiểm sha) · đặc tả = [Sổ đặc tính REF-018 V3](../../docs/records/references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (định nghĩa lớp + "pixel thuộc lỗi" EXP-113 v1.1 §2.13 (d))
Owner: Andy Phan | Author: Claude | Phần nặng: `runs/ALN-EXP-139/` | Train: KHÔNG (chỉ chạy pixel engine có sẵn) | Chi phí: **0 USD** · GPU RTX 2060 (SAM 3) · gói GT cùng [FID-002 v0.7](../../docs/features/ALN-FID-002_20261101_GOLD_LINEVUE.md) · [FID-000 §3.16 M7](../../docs/features/ALN-FID-000_20261029_THUOC_DO.md) · [EXP-113 v1.1](../ALN-EXP-113_20261113_EXP_A_QUY_CHUAN_VE_BOX/README.md)

---

## 0. Vì sao
Máy đề xuất trước (QĐ 351 B2) chỉ có ích nếu **vùng / mask máy đề xuất đúng**. Bằng chứng hiện có là **gọi lớp** (EXP-137 / 138), chưa có bằng chứng **bám pixel**: SAM 3 trên Hydro scratch IoU 0,22 · spaced 0,17 · bent 0,31 (EXP-099); khối pixel 42 % scratch không ra khối (EXP-138). Cả 3 AI (CONS-075) đặt việc này trong 3 việc đầu: **đo trước khi tin dùng** cho Gold và PREFILL.

## 1. Câu hỏi
- **Q1 (phủ vết):** với mỗi lớp, bao nhiêu % vết thật máy tạo được mask hợp lệ (`MASK_PROPOSED`) — tính **cả** vết `NO_VALID_MASK` trong mẫu số?
- **Q2 (chất lượng có điều kiện):** trên vết có mask, biên đúng đến đâu (IoU · boundary F / khoảng cách biên · số mảnh; scratch: lệch đường tâm + tỉ lệ bắt mảnh)?
- **Q3 (ổn định):** đổi nhẹ tham số (± 10 % ngưỡng, ± 1 bậc thang đo) thì Q1 / Q2 đổi bao nhiêu?
- **Q4 (công):** người phải sửa mask bao nhiêu (nhận nguyên · sửa nhẹ · sửa nặng · vẽ lại) — thước phụ, gắn với mục tiêu giảm công.
→ Kết quả: bảng **lớp × nguồn** "bám được / tạm / không" → chọn nguồn đề xuất vùng cho EXP-113 v1.1 §2.13 (d) và quyết lớp nào được tự điền mask.

## 1a. Kết quả cũ đã tra (AIMS E0, QĐ 339)
| Đã có | Trả lời được gì | Thiếu gì |
|---|---|---|
| EXP-099 (SAM 3 từ box, Hydro, 7 lớp, so 976 mask chuyên gia) | IoU trung vị theo lớp (0,17–0,59) | chỉ đo trên vùng có mask (không có Q1 phủ vết); mask chuyên gia **chưa xác minh theo Spec mới** |
| EXP-138 (khối `nen_theo_soi_v3`, LineVue 343 box) | % ra khối theo lớp (scratch 58 · deposit 85 · abrasion 86) | không có mask tham chiếu → không đo biên |
| EXP-100 (Mask2Former) | KHÔNG ĐẠT | — |
| EXP-072 / EXP-101 (vùng scratch dày · Gabor DRAFT) | hướng scratch | chưa chạy (101) |
→ **Dùng lại:** mask SAM 3 đã sinh ở EXP-099 + khối EXP-138 (không chạy lại nếu cùng box / cùng phiên bản). **Chạy mới:** chỉ phần thiếu (Q1 phủ vết · Q3 ổn định · xác minh mẫu Reference).

## 2. Dữ liệu (đọc qua registry, kiểm sha — CA-052)
| Phần | Mã tập (QĐ 352) | Nội dung | Vai |
|---|---|---|---|
| **H — Hydro trước** | `LG-HY` → mẫu thành **`RP-HY-v1`** | mẫu đại diện **≤ 15 vết / lớp × 7 lớp** (≈ 100 vết; BENT 15 vết = lấy hết), seed 139, trải 3 cáp, có / không mask chuyên gia | Reference sau khi người xác minh |
| **L — LineVue sau** | `TR-LV` → **`RP-LV-v1`** | **30–50 ROI** (thăm dò — chưa đủ lực thống kê) theo lớp có ở LineVue (SCRATCH · ABRASION · DEPOSIT · CRUSHED nếu có) + âm khó (bóng · loá · khe sợi) | Reference sau khi người xác minh |
| Loại trừ | VA-LV-e3 · VA-LV-q4 · EF-LV-p09 · **TG-LV-v1 / v2** · LG-LV-v15 | không đọc | QĐ 92 / 351 / 352 |

## 3. Cách làm (khoá trước)
**Bước 0 — khoá:** danh sách mẫu (seed 139, sha) · phiên bản pixel engine (SAM 3 `crop_zoom` EXP-099 · khối `nen_theo_soi_v3` EXP-065 / 138 · tham số) ghi hash · Spec = EXP-113 v1.1 §2.13 (d).
**Bước 1 — xác minh Reference (người):** Hydro: mask chuyên gia hiện cùng ảnh gốc; Andy đánh dấu từng mask **Đạt theo Spec / sửa / sai chỗ / không đủ bằng chứng** → chỉ mask "Đạt" + "đã sửa" thành `RP-HY-v1` (`verified`), còn lại `legacy_reference` (không làm mốc). LineVue: Andy **khoanh / sửa mask** trên ROI, **không thấy mask máy** (mù với engine đang đo) → `RP-LV-v1`. Ước công: ~1,5 giờ Hydro + ~1 giờ LineVue.
**Bước 2 — chạy máy:** pixel engine từng lớp (bảng EXP-113 §2.13 (d)) từ box / điểm Reference → trạng thái `MASK_PROPOSED` / `NO_VALID_MASK` / `MULTI_FRAGMENT` / `AMBIGUOUS_BOUNDARY` / `NEEDS_HUMAN_DRAW`. Tái dùng mask EXP-099 / khối EXP-138 khi cùng box + cùng phiên bản (ghi rõ).
**Bước 3 — ổn định (Q3):** chạy lại với tham số ± 10 % / ± 1 bậc → độ lệch Q1 / Q2.
**Bước 4 — chấm** theo FID-000 §3.16 M7 / M8 (phủ vết trước, chất lượng có điều kiện sau; `NO_VALID_MASK` trong mẫu số, không là âm); KTC bootstrap theo **vết** (Hydro theo cụm FID-001; LineVue theo video).
**Bước 5 (thước phụ, Q4):** trên mẫu LineVue, Andy xem mask máy (sau khi đã khoá Reference) và chấm **nhận nguyên / sửa nhẹ / sửa nặng / vẽ lại** — chỉ báo kèm (dễ bị neo, không làm thước chính).

## 4. Đánh giá · tiêu chí (ghi trước)
| Mức theo lớp × nguồn | Điều kiện (TẠM — chốt khi duyệt README) |
|---|---|
| **BÁM ĐƯỢC** (cho phép tự điền mask, kèm người xác nhận) | phủ vết ≥ 0,80 **và** IoU trung vị có điều kiện ≥ 0,50 (scratch: lệch đường tâm trung vị ≤ 0,5 sợi) **và** lệch ổn định ≤ 0,10 |
| **TẠM** (mask làm gợi ý, người sửa) | phủ vết ≥ 0,50 **hoặc** IoU ≥ 0,30 |
| **KHÔNG** (box chặt + `NEEDS_HUMAN_DRAW`) | dưới mức trên |
| **INCONCLUSIVE** | < 10 vết Reference ở lớp đó |
Báo: bảng lớp × nguồn × (phủ vết · IoU · boundary · mảnh · ổn định) + KTC + ảnh minh hoạ đạt / không đạt mỗi lớp. **Không** báo IoU chỉ trên vùng thành công; **không** dùng mask `legacy_reference` làm mốc.

## 5. Đầu ra
`runs/ALN-EXP-139/` · `rp_hy_v1.json` / `rp_lv_v1.json` (Reference + cờ `verified` / `legacy_reference`, sha) · `bam_pixel_theo_lop.csv` · báo cáo + Word · đề xuất cập nhật EXP-113 §2.13 (d) cột "Đề xuất vùng / mask" + Sổ đặc tính (cột trạng thái) · sổ cái · DATASET_TABLE (đăng ký `RP-HY-v1` / `RP-LV-v1`).

## 6. Rủi ro
- Người xác minh = Andy (một người, không chuyên gia) → Reference là **"đồng thuận nội bộ"**; ca khó để UNCERTAIN, không ép.
- Mẫu LineVue 30–50 ROI là **thăm dò**; số chỉ để chọn hướng, không để tuyên bố chất lượng.
- Vết Hydro nhân tạo, 3 cáp → không suy ra LineVue (EXP-095 riêng nguồn 8 / 8).
- Andy đã thấy kết quả EXP-099 / 138 trước đây → bước LineVue mù với mask máy **của lần này**, nhưng không mù với kinh nghiệm cũ (ghi giới hạn).

## 7. Thứ tự
Andy duyệt README (cùng gói GT) → Bước 0 → 1 (Hydro) → 2 → 3 → 4 Hydro → 1 (LineVue) → 2 → 4 LineVue → 5 → báo cáo. Kết quả quyết bước sau: EXP-113 v1.1 §2.13 (d) · T48 (Hydro Pixel GT mẫu) · T34 (pixel full-strip).

## Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 DRAFT | 2026-11-16 | Tạo trong gói GT (Andy Tin #1927; QĐ 351 B11 / QĐ 352). Chờ Andy duyệt (QĐ 109) |
