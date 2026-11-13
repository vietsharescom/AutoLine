# ALN-EXP-097 — Chữ ký 7 lớp Hydro theo cáp: nhận dạng cáp → so "giống lớp nào nhất" (tách scratch ↔ crushed ↔ broken …)
ID: ALN-EXP-097 | Version: v0.1 | Status: DRAFT — chờ Andy duyệt (QĐ 109) | Date: 2026-11-12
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

## 5. Kết quả
(chưa chạy — chờ Andy duyệt README)

## 6. Đánh giá
(chưa chạy)

## Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-12 | DRAFT theo Andy Tin #1206–#1208 |
