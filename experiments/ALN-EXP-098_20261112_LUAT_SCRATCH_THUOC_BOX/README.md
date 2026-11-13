# ALN-EXP-098 — Luật scratch theo THƯỚC BOX cho cả Hydro + LineVue (thay mask LineVue chưa có)
ID: ALN-EXP-098 | Version: v1.0 | Status: DONE — KHÔNG ĐẠT (README v0.1 APPROVED Andy "ok" Tin #1236, QĐ 264) | Date: 2026-11-12
Truy vết: SRS-DATA-001 / 002 · QĐ 89 / 109 / 201 / 227 / 262 · [EXP-095](../ALN-EXP-095_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_HYDRO/README.md) (thước lõi box + nền) · [EXP-096](../ALN-EXP-096_20261112_KIEM_LUAT_SCRATCH_DU_LIEU_THAT/README.md) (luật mask KHÔNG ĐẠT) · [EXP-097](../ALN-EXP-097_20261112_CHU_KY_7_LOP_THEO_CAP/README.md) · REF-018 V2 `BANG_CHINH` | Bước pipeline: 2 + 8
Owner: Andy Phan | Author: Claude | Backlog: ALN-284 · ALN-282 · ALN-278 | Yêu cầu: Andy Tin #1232 *"có cách nào khác thay cho mask linevue chưa có"* → chọn **A** (Tin #1233) · "both" (Tin #1235, viết README A + B)
Loại: **đo + thống kê luật** — không train, không GPT, CPU, 0 USD

## 1. Mục tiêu
Luật scratch trong BANG_CHINH đặt ngưỡng trên **mask chuyên gia Hydro**, nhưng LineVue chỉ có **box** (mask pixel KHÔNG ĐẠT, QĐ 262). Thí nghiệm này đặt lại luật trên **cùng một thước = box** cho cả hai nguồn: ngưỡng đặt trên box Hydro → áp nguyên cho box LineVue (đúng cách khách mới: chỉ có box). Đổi lại: mất góc trục (cần mask), thay bằng **dài / rộng box** (cổng hình học thô).

## 2. Dữ liệu
| Vai trò | Nguồn | Số |
|---|---|---|
| Đặt ngưỡng | Hydro 7 lớp, **lõi box** (trường `vung`) + 6 cửa sổ nền cùng ảnh — `runs/ALN-278/<lớp>_hydro_day_du.json` (đo đủ mọi khung, đang có từ EXP-097) | ~4.000 box |
| Kiểm Hydro | như trên, **bỏ-1-cáp** (ngưỡng từ 2 cáp, kiểm cáp còn lại) | 3 lần |
| Kiểm LineVue | box **Andy vẽ** (khoá sha QĐ 138): pilot T11 (bỏ P17 / P19) · E2 · L01 · Q4 — scratch 187 box + deposit / crushed / welded + cửa sổ nền cùng video | 4 bộ |
| ⛔ Không dùng | gold E3 (để nghiệm thu ALN-030) · nhãn LineVue v1.5 (QĐ 92) · box GPT | — |

## 3. Cách làm
1. Đo box LineVue Andy vẽ bằng **đúng thước EXP-095** (lõi box 70 % ∩ dải cáp, z so nền cùng video).
2. Đặt ngưỡng trên Hydro box (cùng quy tắc như mask): chỉ tiêu chiều ">" = p95 nền, chiều "<" = p5 nền; **dài / rộng box** = mức giữ ≥ 85 % box scratch Hydro.
3. Luật giữ cấu trúc dòng QUYẾT: **cổng dài / rộng box** + tầng 1 (nhám HOẶC cạnh) + ≥ 1 dấu hiệu tầng 2 (b\* và chỉ tiêu tầng 2 cùng chiều 2 nguồn) → **SCRATCH**; chỉ tầng 1 → **BÁO NGƯỜI**; còn lại → **KHÔNG**.
4. Kiểm: (a) Hydro bỏ-1-cáp · (b) LineVue 4 bộ Andy vẽ (ngưỡng **không** chỉnh theo LineVue).
5. Đo: P (tự nhận) · R (tự nhận + báo) scratch · % lớp khác / nền bị gọi scratch · so luật mask hiện hành trên cùng box.

## 4. Tiêu chí (khoá trước)
| Kết luận | Điều kiện (LineVue, gộp 4 bộ Andy vẽ) |
|---|---|
| **ĐẠT** — ngưỡng box vào BANG_CHINH (cột box, TẠM, chỉ cờ) + dùng cho trang review ALN-282 | scratch P ≥ 0,90 VÀ R (tự nhận + báo) ≥ 0,85 |
| **MỘT PHẦN** — dùng làm gợi ý trên trang review, ghi rõ độ tin | scratch P ≥ 0,75 VÀ R ≥ 0,70 |
| **KHÔNG ĐẠT** — trang review chỉ hiện box RF, không gợi lớp | dưới mức trên |
Hydro bỏ-1-cáp ghi kèm (so EXP-096), không dùng để kết luận. Lưu ý: LineVue ít lớp khác (crushed 18 · deposit 25 box) → P LineVue có thể cao hơn thực tế; ghi kèm số box lớp khác.

## 5. Kết quả (V0 — chạy máy, số đọc từ ket_qua*.json trong thư mục)
Chạy 13/11, CPU 0 USD (`luat_box.py` → [ket_qua.json](ket_qua.json); đo box LineVue `runs/ALN-EXP-098/do_lv.json`: 210 / 218 box Andy vẽ đo được, 55 ảnh; Hydro 7 lớp box đo đủ khung).
**Ngưỡng đặt trên box Hydro:** nhám z ≥ 2,37 · cạnh z ≥ 2,25 · b\* z ≤ −2,11 · cổng dài / rộng box ≥ 3,02 (giữ 85 % box scratch Hydro).

![kết quả](figs/ket_qua.png)
*Cách đọc: trái = 171 box scratch Andy vẽ LineVue, 3 luật trên cùng box: P tự nhận / R tự nhận / R tự nhận + báo (vạch đỏ 0,90 = P ĐẠT · cam 0,85 = R ĐẠT · xám 0,70 = R MỘT PHẦN); phải = theo bộ.*

| Luật trên box LineVue | P tự nhận (n) | R tự nhận | R tự nhận + báo | lớp khác → scratch | nền → scratch |
|---|---|---|---|---|---|
| **Box, cổng dài / rộng (EXP-098)** | **0,84** (25) | 0,12 | **0,38** | crushed 3 / 18 · deposit 1 / 15 | 0,9 % |
| Box, không cổng | 0,79 (34) | 0,16 | 0,54 | crushed 6 / 18 · deposit 1 / 15 | 0,9 % |
| Luật mask hiện hành (CHUNG BANG_CHINH) | 0,83 (24) | 0,12 | 0,50 | crushed 3 / 18 · deposit 1 / 15 | 0,4 % |

Theo bộ (luật box có cổng): pilot P 0,91 · R+báo 0,37 · E2 1,00 · 0,35 · L01 0,50 · 0,51 · Q4 1,00 · 0,29. Hydro bỏ-1-cáp (ghi kèm): P 0,39 / 0,90 / 1,00 · R+báo 0,31 / 0,25 / 0,13 (bỏ C1 / C2 / C3).

**Kết luận (tiêu chí §4):** **KHÔNG ĐẠT** — P 0,84 đủ mức MỘT PHẦN (≥ 0,75) nhưng R (tự nhận + báo) 0,38 < 0,70.

## 6. Đánh giá
- **Luật bề mặt đúng khi nó lên tiếng (P 0,79–0,84, nền gần như không bị gọi nhầm < 1 %), nhưng bỏ sót phần lớn scratch LineVue:** chỉ 12–16 % tự nhận, 38–54 % kể cả báo người. Đổi mask → box **không cứu được recall** (box không cổng 0,54 ≈ luật mask 0,50).
- Nguyên nhân chính: box người vẽ trên LineVue chứa nhiều nền (vết mảnh trong box rộng) → nhám / cạnh trung bình trong lõi box bị pha loãng, ít box vượt p95 nền; cổng dài / rộng còn cắt thêm 16 % (0,54 → 0,38) vì box LineVue nhiều box vùng / box gần vuông.
- **Hệ quả cho trang review ALN-282:** không dùng luật để TỰ NHẬN; chỉ dùng làm **màu gợi ý** (đỏ = luật nói scratch, đúng ~8 / 10) và **không được hiểu "không đỏ" = không phải scratch** (bỏ sót > 50 %). Ngưỡng box KHÔNG ghi vào BANG_CHINH.
- Hướng tiếp (khi Andy cho, README riêng): đo **phần lệch mạnh nhất trong box** (p90 nhám theo cửa sổ con ~1 sợi) thay trung bình lõi box — nhắm đúng vết mảnh trong box rộng; dùng nhãn review ALN-282 làm thước LineVue lớn hơn.

## Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-12 | DRAFT theo Andy Tin #1232–#1235 · APPROVED Andy Tin #1236 (QĐ 264) |
| v1.0 | 2026-11-13 | DONE — KHÔNG ĐẠT: P 0,84 · R+báo 0,38 (luật mask 0,83 · 0,50) |
