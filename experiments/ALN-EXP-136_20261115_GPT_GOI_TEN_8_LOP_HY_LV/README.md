# ALN-EXP-136 — GPT gọi tên 7 lớp Hydro (lần này chỉ Hydro; LineVue = EXP-134), prompt v2.1 bỏ ngưỡng loại lỗi: có / không Feature Card
ID: ALN-EXP-136 | Version: v0.2 | Status: DRAFT — **NOTE CHỜ / HOÃN** (Andy Tin #1919, theo QĐ 351 B8: gọi tên 8 lớp phần lớn đã có câu trả lời — máy 0,744 > GPT M1 0,579 Hydro; nếu mở lại chỉ thu hẹp còn SCRATCH, GPT tên tự do = phiếu thứ hai) · chưa duyệt README + USD (QĐ 109; Claude không tự ghi APPROVED) | Date: 2026-11-15
Truy vết: SRS-KT-005 · SRS-S1-005 · **SRS-CS-004** (không câu lọc ngầm) · QĐ 89 (Hydro / LineVue / GPT dùng được, gộp ghi nguồn) · QĐ 318 (VLM = GPT) · QĐ 324 (chuẩn = cây lớp + đặc tả; Hydro = mẫu tham chiếu, không là chuẩn / Gold AutoLine) · QĐ 344 (prompt v2) · TASK v0.2 **T32** | Bước pipeline: 9 (Stage 1) · lưu đồ v1.6 **ô 15 → 16** (+ ô 17 4b số phụ; Andy Tin #1832)
Yêu cầu: Andy Tin #1828 *"thử trên tất cả class lên phương án"* · Tin #1829 *"có thể gộp hydro và linvue?"* · nối [EXP-134 v1.1](../ALN-EXP-134_20261115_GPT_GOI_TEN_NHAP_B/README.md) + [báo cáo](../ALN-EXP-134_20261115_GPT_GOI_TEN_NHAP_B/bao_cao/BAO_CAO_THU_NGHIEM.md)
Hai bảng: dữ liệu = [DATASET_TABLE](../../data/DATASET_TABLE.xlsx) (sheet 9 `exp118_cong_lop` · Hydro ALN-DS-002 · sheet 11 `ket_qua_cu`) · đặc tả = [Sổ đặc tính REF-018 V3](../../docs/records/references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (DT03 Class Card · DT14 Feature Card)
Owner: Andy Phan | Author: Claude | Phần nặng: `runs/ALN-EXP-136/` | Train: KHÔNG | Chi phí: **USD (GPT)** — ước ≈ 3–5 USD, **trần đề xuất 7 USD** (§6)

> **v0.2 — Andy Tin #1834:** *"lần này chỉ chạy hydro, vì lần 1 đã chạy linvue"*. Phạm vi chạy = **Hydro 236 vết, 7 lớp**. LineVue **không gọi GPT lại**: số LineVue lấy từ EXP-134 v1.1 (222 box, A / B) để đặt cạnh trong báo cáo 8 lớp, ghi rõ khác prompt (v2 có ngưỡng ↔ v2.1). Hệ quả ghi thật: Q1 cũ ("prompt v2.1 có lấy lại scratch LineVue không") **chưa trả lời ở lượt này**. Trên Hydro chỉ có 24 vết scratch, đủ để thấy dấu hiệu (n ≥ 15), không thay được số LineVue. Mục 2 / 3 / 5 bên dưới giữ phần thiết kế gộp, nhưng **chỉ phần Hydro được chạy**.

---

## 0. Vì sao
EXP-134 v1.1 chỉ có 3 lớp (bộ EXP-118 là bộ "cổng lớp 3 lớp" Andy giao), và prompt v2 có dòng Severity *"no-defect rộng < 0,25 / dài < 1 sợi"*. GPT đọc dòng này thành luật loại lỗi: 93 / 126 lý do NON_DEFECT nhắc ngưỡng này, scratch tụt từ 92 % (A0_cũ) xuống 28 %. Đây là lần thứ 3 một câu loại trừ chặn mất lớp thật (SRS-CS-004 · RPT-013 §6 A / 6b). Hiện chưa biết GPT gọi tên **crushed / welded / spaced / bent / broken** với Class Card cây lớp v1.1 + Feature Card ra sao. LineVue không có đủ mẫu các lớp này, Hydro thì có.

## 1. Câu hỏi
- **Q1 (prompt):** prompt v2.1 (bỏ ngưỡng loại lỗi) có lấy lại scratch LineVue không? So với EXP-134 v2 A trên cùng 222 box.
- **Q2 (đủ lớp):** với cùng một prompt cho cả 8 lớp, GPT gọi đúng **từng lớp** bao nhiêu (8 lớp, 2 nguồn)?
- **Q3 (Feature Card):** B (+ Feature Card) hơn A ở từng nguồn không? Đặc biệt ở các lớp Hydro mà EXP-017 M1 yếu (bent 2 / 15 · crushed 10 / 29).

## 2. Gộp Hydro + LineVue — trả lời Tin #1829
**Gộp ở mức thử nghiệm, tách khi chấm:** 1 EXP · 1 prompt · 1 Class Card cây lớp v1.1 (8 lớp + OTHER + NON_DEFECT + UNCERTAIN) · 1 lượt chạy · 1 báo cáo. GPT không được biết ảnh thuộc nguồn nào (mã mờ, LG-1). **Số chính chấm riêng từng nguồn.** Bảng gộp 8 lớp chỉ là số phụ. Lý do:

| Vì sao không trộn khi chấm | Bằng chứng |
|---|---|
| Đặc tính đo **riêng nguồn 8 / 8 lớp**, ngưỡng nguồn này áp sang nguồn kia sai | EXP-095 v1.0 (QĐ 260): 0 / 8 TỔNG QUÁT |
| Chữ ký Feature Card trộn nguồn kéo lệch lớp | EXP-134 §10.4b: chữ ký Hydro welded "hút" 55 / 170 scratch LineVue |
| Chuẩn nhãn khác nhau: Hydro = chuyên gia, vết nhân tạo · LineVue = Andy, vết tự nhiên; ABRASION chỉ có ở LineVue | QĐ 324 · RPT-031 (tên "abrasion" trên Hydro phần lớn là deposit) |
| Hai nguồn lệch cỡ mẫu (LineVue scratch 170; Hydro spaced 81) → trộn thì macro bị một nguồn chi phối | §3 |

→ **Feature Card dựng chữ ký trong từng nguồn** (LineVue: bỏ-1-video · Hydro: bỏ-1-cụm theo `split_hydro_lock.json`). Không dùng chữ ký nguồn này cho box nguồn kia.

## 3. Dữ liệu (khoá ở Bước 0, đọc qua registry, kiểm sha — CA-052)
| Nguồn | Bộ | Lớp (n) | Đáp án | Kết quả cũ để so (0 USD) |
|---|---|---|---|---|
| **LineVue** | 222 box `exp118_cong_lop` (= EXP-134, 62 ảnh, 16 video) | LONG_SCRATCH 170 · ABRASION 27 · DEPOSIT 25 | Andy v5 | EXP-134 v2 A / B · A0_cũ (218 box) · máy EXP-118 |
| **LineVue phụ** | box CRUSHED / WELDED có nhãn trong pilot T11 · L01 (QĐ 138; **không** gold E3) | CRUSHED ≤ 18 · WELDED ≤ 1 | Andy | chỉ mô tả, < 15 → INCONCLUSIVE |
| **Hydro** | 236 vết chuyên gia ALN-DS-002 (= đơn vị EXP-017 / EXP-095 — kiểm khớp ở Bước 0) | SPACED 81 · DEPOSIT 39 · BROKEN 31 · CRUSHED 29 · LONG_SCRATCH 24 · WELDED 17 · BENT 15 | chuyên gia Hydro | **EXP-017 M1** (cùng `gpt-6.1-sol`, chọn 1 / 7 lớp): spaced 68 · deposit 23 · broken 18 · crushed 10 · scratch 22 · welded 11 · bent 2 — macro 0,579 |

### 3a. Kết quả cũ đã tra (AIMS E0, QĐ 339)
| Đã có | Trả lời được gì | Thiếu gì → vì sao vẫn cần gọi GPT |
|---|---|---|
| EXP-017 M1 (Hydro 236 vết, thẻ 7 lớp Hydro cũ) | GPT chọn lớp trên Hydro: macro 0,579 | chưa có Class Card cây lớp v1.1, chưa có Feature Card |
| EXP-134 v1.1 (LineVue 222 box, prompt v2) | A 0,362 · B 0,446 | prompt dính ngưỡng loại lỗi; chỉ 3 lớp |
| RPT-030 / DATASET_TABLE sheet 11 (702 box tên GPT tự do) | A0_cũ LineVue · tên tự do Hydro (EXP-039) | không phải lớp đóng; không Feature Card |
| EXP-095 `do.json` · DATASET_TABLE sheet 9 | số đo 17 chỉ tiêu cả 2 nguồn · bộ nhãn | dùng lại, không đo mới |
| EXP-121 (Qwen + class card) · EXP-123 (RAG) | — | DRAFT, chưa chạy |
| **Kiểm trùng ID (Andy Tin #1833)** | Hydro: 236 / 236 vết EXP-095 = đúng 236 đơn vị EXP-017 (`runs/ALN-EXP-017/chinh/don_vi.jsonl`) · LineVue: 222 / 222 box đã qua EXP-134 v1.1, 218 có tên GPT cũ (RPT-030) | cả hai bộ đã từng được GPT đọc; chưa lần nào có Class Card v1.1 + không ngưỡng + Feature Card |
→ Chưa có lượt nào hỏi GPT bằng **prompt không ngưỡng loại lỗi + Feature Card trên đủ 8 lớp**. Đây là phần duy nhất phải gọi GPT; mọi phần khác dùng lại.

### 3b. Bảng tổng hợp GPT cũ theo lớp × kiểu prompt (Andy Tin #1840 — 0 USD, chỉ đọc tệp đã lưu)
| Lớp | Tên tự do (LVL-037/038/053/054 · EXP-039) | **Chọn lớp đóng + class card** (EXP-017 M1 Hydro · LVL-053 N1-P1 LV) | Thuộc tính → luật (EXP-017 M2) | Prompt v2 có ngưỡng (EXP-134 A / B, LV) |
|---|---|---|---|---|
| LONG_SCRATCH | LV **156 / 169 (92 %)** · HY 12 → 10 gọi "abrasion" | HY **22 / 24 (92 %)** · LV 23 / 23 | HY 5 / 24 | 28 % / 36 % |
| ABRASION (chỉ LV) | LV 11 / 24 (46 %) | thẻ cũ không có lớp này (LV 0 / 6) | — | 41 % / **59 %** |
| DEPOSIT | LV 1 / 25 (4 %) · HY tên rải rác (abrasion 20 / 50) | HY **23 / 39 (59 %)** · LV 0 / 5 | HY 0 / 39 | 12 % / 20 % |
| SPACED (HY) | "hư sợi" chung 17 / 33 — không ra lớp | **68 / 81 (84 %)** | 47 / 81 | — |
| WELDED | LV 30 box → 0 gọi welded · HY "hư sợi" 22 / 27 | HY **11 / 17 (65 %)** | 0 / 17 | — |
| BROKEN (HY) | "hư sợi" 31 / 39 | **18 / 31 (58 %)** | 12 / 31 | — |
| CRUSHED (HY) | "hư sợi" 15 / 29 | 10 / 29 (34 %) | **17 / 29 (59 %)** | — |
| BENT (HY) | "hư sợi" 11 / 16 | **2 / 15 (13 %)** | 0 / 15 | — |
| **macro** | — | **HY 0,579** | HY 0,252 | LV 0,362 / 0,446 |
Nguồn số: RPT-030 `danh_dau_andy_v3_20261107.csv` (cột `nhom` × `chuyen_gia` / `lop_andy`) · EXP-017 README §5 · EXP-134 §10.4e / §11. Nhãn LV: v5 cho cột 1 / 4 (218 / 222 box), v3 cho dòng welded LV.
→ Đã có số GPT cho **cả 8 lớp**. Kiểu "chọn lớp đóng + class card, không ngưỡng" (M1) tốt nhất ở 6 / 8 lớp. Tên tự do chỉ tốt cho scratch, còn các lớp hư sợi gom thành "hư sợi" chung. Lớp yếu với mọi prompt: **BENT · CRUSHED · DEPOSIT trên LineVue**. Chưa có: M1 + cây lớp v1.1 + Feature Card trên Hydro.

- Hydro: mỗi vết lấy **1 khung đại diện** (khung trung vị như EXP-095), gom vết cùng khung ≤ 7 box / request.
- Số đo Feature Card lấy từ `runs/ALN-EXP-095/do.json` (17 chỉ tiêu; Hydro 236 vết · LineVue 222 box). Không đo lại.
- Lớp nào cũng có n ≥ 15 ở ít nhất một nguồn → **chấm được cả 8 lớp** (ABRASION chỉ ở LineVue; SPACED / BENT / BROKEN chỉ ở Hydro).

## 4. Cách làm (khoá trước khi chạy)
- **Prompt v2.1** = `goi_ten_v2` (QĐ 344), chỉ đổi:
  1. **Bỏ** mọi ngưỡng cỡ / tương phản dùng để kết luận "không lỗi" (dòng Severity no-defect). Severity chỉ còn mô tả mức nặng, kèm câu "severity is NOT a reason to choose NON_DEFECT".
  2. Mọi câu loại trừ còn lại phải được **đối chiếu với từng lớp trong 8 lớp** (RPT-013 6b): bảng đối chiếu ghi vào `configs/prompts/goi_ten_v2_1_doi_chieu.md`.
  3. Class Card đủ 8 lớp cây lớp v1.1 (đã có trong DT03).
  4. **Test máy** `tests/test_prompt_khong_loc_ngam.py`: phần gọi lớp không chứa câu ngưỡng loại lỗi ("no-defect … <", "below … threshold"). Đây là SRS-CS-004 kiểm bằng code.
- **A** = ảnh toàn cảnh + ô phóng từng box + Class Card v2.1. **B** = A + Feature Card (chữ ký trong-nguồn, `feature_id` + trạng thái + quyền).
- Model `gpt-6.1-sol`, nhiệt độ 0, schema chặt, qua `vlm_gateway` (T28c), log thô, trần USD, khoá sha prompt / bộ hỏi / thẻ (`khoa.json`).
- Chạy riêng nhánh A trước? **Không** — A / B cùng lượt, cùng box (so ghép cặp).

## 5. Đánh giá (ghi trước)
| Số | Cách tính |
|---|---|
| Theo lớp × nguồn | recall · precision · F1 · ma trận nhầm 8 lớp + NON_DEFECT / UNCERTAIN |
| KTC 95 % | bootstrap 2.000 lần, theo **video** (LineVue) / theo **cụm** (Hydro, 114 cụm) |
| Q1 | recall scratch LineVue: v2.1 A ↔ EXP-134 v2 A (cùng 222 box, McNemar cặp) |
| Q3 | macro-F1 B − A **từng nguồn** |
| Phụ | % lỗi thật bị gọi NON_DEFECT · % UNCERTAIN · cờ 4b (KHỚP / KHÔNG RÕ / CONFLICT) · bị neo · USD / ảnh · bảng gộp 8 lớp |

**Tiêu chí:**
- **Q1 prompt sửa được:** recall scratch LineVue (A) ≥ 0,80 **và** NON_DEFECT trên lỗi thật ≤ 0,15.
- **Lớp X dùng làm gợi ý mạnh** (đề xuất PREFILL thử ở T20): n ≥ 15, recall ≥ 0,80, cận dưới Wilson ≥ 0,65 (như EXP-134 v1.0 §4).
- **Feature Card có ích ở nguồn N:** B − A ≥ +0,05 macro-F1 và cận dưới KTC > 0.
- Lớp < 15 → INCONCLUSIVE. Kết luận gắn nhãn **EXPLORATORY**. Hydro chỉ là mẫu tham chiếu (QĐ 324), không phải nghiệm thu khách.

## 6. Chi phí · rủi ro
- **Ước (v0.2, chỉ Hydro):** 236 vết nằm trên **226 khung** (≤ 3 vết / khung, đếm `runs/ALN-EXP-017/chinh/don_vi.jsonl`) → **226 request × 2 nhánh = 452 request**. Giá / request lấy từ số cũ: EXP-039 Hydro 1,70 USD / 258 khung ≈ 0,0066 · EXP-134 ≈ 0,014 (≤ 7 box, ảnh phóng nhiều hơn) → **≈ 3–5 USD, trần đề xuất 7 USD.** Lượt thử 2 khung × A / B trước → báo USD thật → Andy "chạy hết". LineVue: 0 USD (dùng lại EXP-134).
- **Rẻ hơn nếu cần:** bỏ nhánh A ở Hydro, so B với EXP-017 M1. Tiết kiệm ≈ 1,5–3 USD, nhưng A↔B Hydro không còn so sạch (EXP-017 dùng thẻ 7 lớp Hydro cũ). Claude không chọn cách này.
- Hydro là ảnh công khai, LineVue đã gửi GPT ở T11 / EXP-134 (QĐ 89).
- Rủi ro: Hydro 236 vết đã dùng ở EXP-017 / 095 (đã xem) → số Hydro lạc quan nhẹ. 3 cáp Hydro → KTC theo cụm có thể rộng.

## 7. Thứ tự
Bước 0 (0 USD): prompt v2.1 + bảng đối chiếu + test · khung đại diện Hydro + Feature Card trong-nguồn (kiểm rò = 0) · bộ hỏi + khoá → lượt thử (≈ 0,1 USD) → báo USD → Andy "chạy hết" → chấm → báo cáo Word (như EXP-134) + sổ cái + DATASET_TABLE sheet 11.

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v0.2 DRAFT | 2026-11-15 | Andy Tin #1834: chỉ chạy Hydro (236 vết · 226 khung · 452 request) · LineVue dùng lại EXP-134 · ước 3–5 USD, trần 7 · Q1 LineVue chưa trả lời ở lượt này · Tin #1832 ô 15 → 16 · Tin #1833 kiểm trùng ID |
| v0.1 DRAFT | 2026-11-15 | Tạo (Andy Tin #1828 / #1829): 8 lớp · gộp HY + LV một lượt, chấm tách nguồn · prompt v2.1 bỏ ngưỡng loại lỗi · ước 5–8 USD |
