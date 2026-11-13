# ALN-EXP-097 — Chữ ký 7 lớp Hydro theo cáp: nhận dạng cáp → so "giống lớp nào nhất" (tách scratch ↔ crushed ↔ broken …)
ID: ALN-EXP-097 | Version: v1.0 | Status: DONE — KHÔNG ĐẠT (README v0.1 APPROVED Andy "duyet" Tin #1213, QĐ 263) | Date: 2026-11-12
Truy vết: SRS-DATA-001 / 002 · QĐ 89 / 109 / 201 / 227 / 262 · [EXP-096](../ALN-EXP-096_20261112_KIEM_LUAT_SCRATCH_DU_LIEU_THAT/README.md) (luật 1 lớp KHÔNG ĐẠT; nhận dạng cáp 9 / 9) · [EXP-095](../ALN-EXP-095_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_HYDRO/README.md) (lop_vs_lop) · REF-018 V2 `BANG_CHINH` | Bước pipeline: 2 + 8
Owner: Andy Phan | Author: Claude | Backlog: ALN-278 · ALN-279 | Yêu cầu: Andy Tin #1206 *"mỗi cáp có size đặc tính vật liệu độ sáng khác nhau … nhận dạng cable 1, 2 hay 3 … bước 2 so sánh thông số của cáp đó"* · Tin #1207 / #1208 *"chữ ký để tách scratch với crushed / broken là gì"* → *"ok"*
Loại: **đo + thống kê luật** — không train, không GPT, CPU, 0 USD

## 1. Mục tiêu
Luật từng lớp đứng riêng không đủ (EXP-096: scratch bị nhầm với crushed 27 % · broken 37 %). Thí nghiệm này dựng **chữ ký mỗi lớp** (nhóm chỉ tiêu + dải theo cáp) và quyết **"vùng giống lớp nào nhất"** cho cả 7 lớp Hydro, sau bước nhận dạng cáp.

## 2. Dữ liệu
Hydro `Andy1011/KHAO_SAT_DAC_TINH/01–07/HYDRO` — **mọi box có mask chuyên gia** của 7 lớp (đo ĐỦ mọi khung như scratch, không lấy mẫu ≤ 4 khung); nền cửa sổ cáp lành cùng video. LineVue chưa dùng (chưa có vùng đúng hình vết).

## 3. Cách làm
1. Đo đủ (scripts/do_lop_day_du.py cho 6 lớp còn lại) + góc trục / độ thuôn mask (goc_truc_vet.py) + thêm: dài box (sợi), lõm viền (mask), C*.
2. **B1 nhận dạng cáp** (đặc tính nền, như EXP-096 v1.1).
3. **B2 chữ ký theo cáp:** mỗi lớp × cáp: trung vị + độ phân tán từng chỉ tiêu (z so nền cùng video). Vùng mới → khoảng cách chuẩn hoá tới chữ ký từng lớp của **cáp đó** (+ nền) → lớp gần nhất; khoảng cách gần nhất ≈ nhì → **báo người**.
4. **Kiểm:** (a) theo vết trong cáp (3 phần, vết kiểm không dùng dựng chữ ký) · (b) bỏ-1-cáp (cáp mới: dùng chữ ký cáp gần nhất theo B1).
5. Đo: ma trận nhầm 7 lớp + nền · P / R từng lớp · % báo người.

## 4. Tiêu chí (khoá trước)
| Kết luận | Điều kiện (kiểm theo vết trong cáp, trung bình 3 cáp) |
|---|---|
| **ĐẠT** — chữ ký vào BANG_CHINH (TẠM, chỉ cờ) | scratch P ≥ 0,90 VÀ R (tự nhận + báo) ≥ 0,85; mọi lớp P ≥ 0,75 |
| **MỘT PHẦN** | scratch P 0,80–0,90 hoặc ≥ 4 / 7 lớp P ≥ 0,75 |
| **KHÔNG ĐẠT** | dưới mức trên |
Kiểm bỏ-1-cáp ghi kèm (mô phỏng cáp mới), không dùng để kết luận.

**§4b. Tiêu chí SỬA SAU KẾT QUẢ (QĐ 265, Andy Tin #1253, 13/11)** — bảng trên giữ nguyên làm mức tự nhận không người (L2 / L3). Lý do sửa: P ≥ 0,90 không neo vào đường cơ sở (baseline); ở mức L1 người xác nhận mọi box, máy chỉ gợi ý lớp (tranh luận T22, ALN-RPT-038 §9b).
| Mức | Điều kiện |
|---|---|
| **ĐẠT mức L1** (máy gợi ý lớp, người xác nhận) | scratch P ≥ 0,60 VÀ R (tự nhận + báo) ≥ 0,60 |
| Tự nhận không người (L2 / L3) | như bảng §4 (scratch P ≥ 0,90 · R ≥ 0,85) |

## 5. Kết quả (V0 — chạy máy, số đọc từ ket_qua*.json trong thư mục)
Chạy 13/11, CPU 0 USD. Đo đủ mọi khung 6 lớp (`scripts/do_lop_day_du.py`, `runs/ALN-278/<lớp>_hydro_day_du.json`) + hình dạng 976 mask (`hinh_mask.py` → `runs/ALN-EXP-097/hinh_mask.json`) → `chu_ky.py` → [ket_qua.json](ket_qua.json). Đơn vị = mask chuyên gia (959 mask có đủ đo · 12.791 cửa sổ nền). Chỉ tiêu: 12 bề mặt (z so nền cùng video) + 5 hình (góc trục · thuôn · lõm viền · dài box / sợi · diện tích). Biên báo người 0,80 (đặt trước), 0,70 / 0,90 ghi kèm. Lần đo spaced đầu hỏng do hết RAM (chạy 3 việc nặng cùng lúc) — đo lại 4 luồng.

![kết quả](figs/ket_qua.png)
*Cách đọc: trái = ma trận nhầm (hàng = lớp chuyên gia, cột = máy gán; cột cuối = báo người), kiểm theo vết trong cáp, 3 cáp gộp; phải = P tự nhận từng lớp: xanh = P tính cả cửa sổ nền (tiêu chí §4) · cam = P chỉ trong các vết (bỏ nền) · lục = bỏ-1-cáp (cáp mới).*

| Lớp | n mask | P (cả nền, TB 3 cáp) | P chỉ trong vết | R tự nhận | R tự nhận + báo | bỏ-1-cáp P · R |
|---|---|---|---|---|---|---|
| **long scratch** | 142 | **0,61** | **0,84** | 0,43 | **0,65** | 0,25 · 0,19 |
| deposit | 181 | 0,13 | 0,60 | 0,44 | 0,65 | 0,34 · 0,43 |
| crushed | 105 | 0,25 | 0,52 | 0,34 | 0,60 | 0,13 · 0,30 |
| welded strand | 69 | 0,75 | 1,00 | 0,09 | 0,37 | — · 0,00 |
| spaced strand | 287 | 0,97 | 0,98 | 0,61 | 0,73 | 1,00 · 0,05 |
| bent strand | 42 | 0,00 | 0,00 | 0,00 | 0,06 | — · 0,00 |
| broken strand | 133 | 0,13 | 0,29 | 0,33 | 0,46 | 0,09 · 0,63 |
| nền (cửa sổ cáp lành) | 3.836 | 0,94 | — | 0,24 | 0,55 | 0,95 · 0,19 |

Báo người 29 % vết · vết bị gán nền 5,6 % · **nền bị gán thành lỗi 29 %** (chủ yếu → deposit 681 · broken 268 · crushed 111). Biên 0,70: scratch P 0,67 · R+báo 0,69 · báo 43 %; biên 0,90: P 0,55 · R+báo 0,61 · báo 14 %.

**Kết luận (tiêu chí §4):** **KHÔNG ĐẠT** — scratch P 0,61 < 0,80; chỉ 2 / 7 lớp P ≥ 0,75 (spaced 0,97 · welded 0,75).

**Kết luận (tiêu chí §4b, QĐ 265):** **scratch ĐẠT mức L1** (P 0,61 ≥ 0,60 · R tự nhận + báo 0,65 ≥ 0,60) — máy gợi ý lớp scratch, người xác nhận mọi box. Không đạt mức tự nhận không người. Giới hạn: chỉ trong cáp đã có nhãn (bỏ-1-cáp P 0,25 · R 0,19); P trên box RF (sau RF, bỏ nền) chưa đo. Chưa đưa vào BANG_CHINH / pipeline (cần quyết riêng).

## 6. Đánh giá
- **Trong các vết thật, chữ ký tách scratch tốt hơn luật 1 lớp:** P scratch chỉ trong vết **0,84** (EXP-096 luật 1 lớp 0,58–0,71); scratch còn nhầm chủ yếu sang broken (17 / 142). Spaced tách gần hoàn hảo (0,98), welded khi đã tự nhận thì đúng (1,00) nhưng hầu hết vào báo người.
- **Điểm hỏng chính = NỀN:** cửa sổ cáp lành chỉ có chỉ tiêu bề mặt (không có hình dạng) → khoảng cách tới chữ ký deposit / broken hay nhỏ hơn tới chữ ký nền → 29 % nền bị gán lỗi, kéo P deposit / crushed / broken xuống 0,13–0,25. Đây là giới hạn thiết kế §3 (nền không cùng bộ chỉ tiêu), không phải kết luận về khả năng tách lớp.
- **Không chuyển cáp:** bỏ-1-cáp scratch P 0,25 · R 0,19 — chữ ký cáp này không dùng cho cáp khác (khớp EXP-095 "8 / 8 riêng nguồn"). Khách mới vẫn cần hiệu chỉnh vài ảnh (ALN-277 / ALN-283).
- **Lớp ít vết hỏng:** bent 15 vết (C1 chỉ 1 vết) → không dựng nổi chữ ký trong cáp → P 0.
- **Hệ quả cho pipeline:** chữ ký chỉ nên dùng **SAU RF** (box RF đã là vùng nghi lỗi) để **gợi lớp**, không dùng để phân biệt lỗi ↔ nền. Không ghi vào BANG_CHINH (không ĐẠT). Việc tiếp (khi Andy cho): bỏ lớp nền khỏi chữ ký, chấm lại trên box RF có nhãn (review ALN-282) — cần README riêng.

## Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-12 | DRAFT theo Andy Tin #1206–#1208 · APPROVED Andy Tin #1213 (QĐ 263) |
| v1.0 | 2026-11-13 | DONE — KHÔNG ĐẠT: scratch P 0,61 (chỉ trong vết 0,84) · nền gán lỗi 29 % · bỏ-1-cáp P 0,25 |
| v1.1 | 2026-11-13 | QĐ 265 (Andy Tin #1253): thêm §4b tiêu chí mức L1 (sửa sau kết quả, ghi rõ) → scratch ĐẠT mức L1; số không đổi |
