# ALN-RPT-052 — T09 Chuẩn đo v1.0: luật "là lỗi" có giữ khi sang video khác không? (phân tích lại, 0 USD)
ID: ALN-RPT-052 | Version: v0.2 | Status: DONE — TRÙNG ALN-RPT-049 §6–§7, không đổi chuẩn | Date: 2026-11-17

> **[v0.2, Andy Tin #2227 "tối qua đã thử ngưỡng và chốt lại ngưỡng ở mức độ chấp nhận được. vì sao claude không thấy?"]** Chuẩn đã chốt: **QĐ 372** (`configs/chuan_v02_khoa.yaml`) — Andy chấm hình máy detect lô 2 (Tin #2147–#2155) rồi khoá. Số trong báo cáo này **đã có ở [ALN-RPT-049 §6–§7](../ALN-RPT-049_20261117_KIEM_TRA_GOOD_ANOMALY_LINEVUE/README.md)** (mức ảnh cạnh / nhám AUC 0,53 · deposit 0,74 · box lô 2 cạnh 0,85 / khớp 77 %). Claude không đọc §6–§7 trước khi làm (CA-054). **Kết luận đúng: giữ chuẩn QĐ 372, không mở lại; mục 4 "chuẩn v1.0 có điều kiện" dưới BỎ.** Điểm mới duy nhất: bỏ-1-video mức ảnh ngưỡng ~150 — không dùng (luật áp mức box).
**Kết quả cũ đã tra:** (v0.1 KHÔNG tra — lỗi CA-054) · v0.2: ALN-RPT-049 §6–§7 · QĐ 369 / 372 · EXP-140 v0.5.
Truy vết: TASK v0.2 §8 bước 3 **T09** · QĐ 372 (chuẩn v0.2 khoá tạm "cạnh ≥ 88") · QĐ 374 / 375 / 376 · Andy Tin #2226 "duyệt t09" · QĐ 339 (phân tích lại = RPT)
Hai bảng: dữ liệu = [DATASET_TABLE](../../../../data/DATASET_TABLE.xlsx) (ALN-DS-003; bộ nhãn CA-LV-x113 = Andy verify lô 1 / 2) · đặc tả = [Sổ đặc tính REF-018 V3](../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (cột LineVue, `d_canh` · `dt` · `d_ti_sang`)
Code: [kiem_theo_video.py](kiem_theo_video.py) · [ket_qua.json](ket_qua.json) · không chạy model, không đo mới (số EXP-140 v0.5 `vet_full.json` + `vet_X113V1/V2.json` + Andy verify lô 1 / 2)

## 1. Câu hỏi
Chuẩn v0.2 (QĐ 372) gọi vết là lỗi khi **cạnh vết − vành ≥ 88** — ngưỡng chọn và chấm trên **cùng lô 2** (20 ảnh) → lạc quan. Trước khi chốt v1.0: luật này còn đúng trên **video khác** không?

## 2. Kết quả
### 2a. Mức ẢNH (917 ảnh · 15 video · nhãn = thư mục khách good / anomaly)
![theo video](figs/theo_video.png)

| Điểm ảnh (vết lớn nhất / ảnh) | AUC good ↔ anomaly (gộp) | AUC trong 5 video có cả 2 loại |
|---|---|---|
| cạnh `d_canh` (luật QĐ 372) | **0,54** | 0,42 – 0,61 |
| z cạnh theo nền **video** | 0,42 | 0,42 – 0,61 |
| SCRATCH: cạnh | 0,51 | 0,41 – 0,61 |
| **DEPOSIT: diện tích `dt`** | **0,67** | **0,56 – 0,80** |
| ABRASION: tỉ lệ sáng | 0,47 | 0,25 – 0,63 |

- Luật **cạnh ≥ 88** gọi **91 % ảnh good** và **93 % ảnh anomaly** là "có lỗi" — **mọi video như nhau** (nhầm good 65–99 %). Lý do: mỗi ảnh có 7 box nháp B; ảnh good cũng gần như luôn có ≥ 1 vết cạnh mạnh.
- Bỏ-1-video: ngưỡng tối ưu chọn trên 14 video còn lại **ổn định ~150** (không phải 88), nhưng vẫn nhầm good 39–94 % → **không có ngưỡng cạnh nào tách ảnh good ↔ anomaly**. ![bỏ 1 video](figs/bo_1_video.png)
- **Chỉ DEPOSIT (theo diện tích) tách được, và giữ qua video** (AUC 0,56–0,80) — khớp ALN-RPT-049 (deposit 0,74).

### 2b. Mức BOX (Andy verify lô 1 / lô 2 — nhãn từng box, số có sẵn)
| Lô | Box có quyết định Andy | AUC cạnh (giữ ↔ bỏ) | ≥ 88: bắt / nhầm | Ghi chú |
|---|---|---|---|---|
| lô 2 (X113V2) | 118 (giữ 32 · bỏ 86) | **0,85** | 84 % / 27 % | ngưỡng chọn trên chính lô này → lạc quan |
| lô 1 (X113V1) | 112 (giữ 94 · bỏ 18) | 0,68 | 51 % / 22 % | Andy chấm theo chuẩn khác (T54 RPT-038) |
- Mỗi video chỉ 0–14 box có nhãn → **không đủ để nói luật giữ trên từng video** ở mức box.

## 3. Kết luận (thẩm định)
1. **Chuẩn v0.2 "cạnh ≥ 88" CHƯA chốt được thành v1.0 từ số cũ.** Ở mức box nó tách vết người giữ ↔ bỏ khá (lô 2 AUC 0,85, lạc quan); ở mức ảnh nó **không** phân biệt ảnh good ↔ anomaly trên bất kỳ video nào → nếu dùng để ẩn box / gọi ảnh lỗi, gần như mọi ảnh good sẽ bị gọi lỗi.
2. **DEPOSIT có ranh giới từ thư mục khách** (diện tích, giữ qua video) → dùng được cho v1.0.
3. **SCRATCH / ABRASION: thư mục khách KHÔNG cho ranh giới** (ảnh good có vết to ngang anomaly — RPT-049, nay xác nhận theo video) → ranh giới phải lấy từ **người chấm từng box**, không từ thư mục good / anomaly. Điều này chỉnh một phần QĐ 374 ("ranh giới theo good / anomaly"): đúng cho deposit, chưa đúng cho scratch / abrasion.
4. Thiếu dữ liệu chính: **nhãn từng box theo chuẩn đã thống nhất, trải nhiều video**. Hiện chỉ có lô 2 (20 ảnh).

## 4. Đề xuất (một phương án — Andy quyết)
**Chuẩn v1.0 "có điều kiện":** DEPOSIT = ngưỡng diện tích từ thư mục khách · SCRATCH / ABRASION = giữ luật v0.2 (cạnh ≥ 88 · abrasion theo vùng) nhưng **chỉ để XẾP HẠNG / đưa người xem, không ẩn box, không gọi ảnh lỗi** · rồi **T52** (Stage 0 lượt 3) chọn 20 ảnh **trải ≥ 8 video** để Andy chấm từng box theo chuẩn này → kiểm luật box-level theo video → chốt v1.0 thật. 0 USD.

## Lịch sử
| Version | Ngày | Nội dung |
|---|---|---|
| v0.1 | 2026-11-17 | Phiên 60 (Andy Tin #2226 "duyệt t09"): mức ảnh 917 ảnh / 15 video + bỏ-1-video + mức box lô 1 / 2 · 0 USD |
