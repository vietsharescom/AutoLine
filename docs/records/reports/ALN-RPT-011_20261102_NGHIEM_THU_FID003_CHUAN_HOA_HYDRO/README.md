# ALN-RPT-011 — Nghiệm thu FID-003 v1.2: chuẩn hoá ảnh Hydro (tách vùng cáp, tô nền, không mất lỗi)
ID: ALN-RPT-011 | Version: v0.2 | Status: DRAFT | Date: 2026-11-02
Truy vết: SRS-DATA-006, SRS-DATA-007 · [ALN-FID-003](../../../features/ALN-FID-003_20261030_CHUAN_HOA_ANH.md) v1.2 §4 T1–T9 · ALN-036 · bước 3 pipeline
Owner: Andy Phan | Author: Claude AutoLine | Project: AutoLine (`project_id: autoline`)
Backlog: **ALN-036** · Andy #659 "thử nghiệm xong phải báo cáo ngay. rồi báo cáo vào sổ cái"

## 1. Tóm tắt
- **Lượt chuẩn hoá** (2026-11-01, `data/derived/cableinspect_ad_nen_v1_xam128`, `hydro_nen_v1_xam128`): **4.798 / 4.798 ảnh PASS**, 1.790 giây, 5,45 GB (RUN_INFO, V0).
- **Máy kiểm toàn bộ 4.798 ảnh** ([nghiem_thu.py](nghiem_thu.py) → [ket_qua.json](ket_qua.json), 459 giây, V0): **T3a · T3b · T7 · T8 · T9 ĐẠT**, T1 phần máy đạt, T4 kiểm nhanh đạt.
- **Xem tận mắt T2c (62 box giữ < 50 %, Claude):** thân lỗi nhìn thấy **được giữ ở cả 62** — giữ thấp vì box chuyên gia (sợi đứt lòi ra) phủ nhiều nền xanh; 2 ô (#44, #45) có đường mảnh mờ trong nền bị tô → **Andy xác nhận**.
- **Chưa xong:** T2d xem hết 1.367 box giao nền · T6 audit 60 ảnh · T5 (RAW vs tô nền — cần train, làm cùng S1 / EXP-004) · T4 bản `--deep`.
- **Không ảnh hưởng S1:** chạy thử Stage 0 train trên ảnh **gốc** (cách A, Andy #661).

## 2. Kết quả theo tiêu chí FID-003 §4
| # | Tiêu chí | Kết quả (V0) | Mức |
|---|---|---|---|
| T1 | hết thước trong vùng giữ | máy: 0 / 4.798 ảnh thước chạm cáp (luật: thước xa cáp → BG; chạm cáp → REVIEW — không có ảnh REVIEW). Mắt: chưa (mẫu 12 ảnh C03_B01 / B02 trong T6) | máy ĐẠT · mắt CHƯA |
| T2a | tâm box trong vùng giữ | 6 / 7 lớp **100 %**; **broken strand 92,4 %** (580 box) | chỉ báo |
| T2b | diện tích box được giữ | trung vị 1,00 ở 6 lớp; broken 0,83 (p5 0,42) — bảng §3 | chỉ báo |
| T2c | xem mọi box giữ < 50 % + mẫu 50–90 % | **62 box (đều broken strand)**: thân lỗi giữ ở 62 / 62; #44, #45 (C03_B01 khung 138, 141, nhóm C3:084_00): **Andy #672: "chỉ là bóng mờ của broken"** → tô đúng · mẫu 20 box 50–90 %: chưa xem | **ĐẠT (Andy xác nhận)** — phần < 50 % |
| T2d | mọi box giao `BG`: xem hết | **1.367 / 3.864 box** giao nền (broken 395 · spaced 385 · long scratch 186 · deposit 174 · welded 103 · crushed 64 · bent 60) — chưa xem | **CHƯA** |
| T3a | không còn nền xanh ngoài vùng giữ | vùng BG đúng màu (128, 128, 128) ở **4.798 / 4.798** | **ĐẠT** |
| T3b | điểm ảnh vùng giữ khớp 100 % gốc | **4.798 / 4.798** khớp | **ĐẠT** |
| T4 | không đụng gốc | `data_table --check` 0 biến động · `git status data/raw` 0 · bản `--deep` (sha 15 GB) chưa chạy | ĐẠT nhanh · deep CHƯA |
| T5 | chọn cách xử lý nền (§3.6) | cần train (RAW vs tô nền) → S1 cho số đầu tiên, EXP so chính thức sau | **CHƯA — cần train** |
| T6 | audit 60 ảnh phân tầng | danh sách 60 ảnh đã chọn ([mau_xem.json](mau_xem.json): cáp phình · U nhiều · sợi chìa · video có thước · ảnh thường, seed 20261102) — chưa xem | **CHƯA** |
| T7 | dựng lại tất định | **4.798 / 4.798** khớp `output_sha256` + `output_image_content_id`, **2 tiến trình độc lập** | **ĐẠT** |
| T8 | không lọt REVIEW / FAIL vào train | `require_pass_records` đạt | **ĐẠT** |
| T9 | báo cáo loại trừ | 0 ảnh loại · 0 box trên ảnh loại · 0 cặp (nhóm, lớp) mất hết | **ĐẠT** |

## 3. Hình
![T2c: 62 box giữ < 50 % — trái ảnh gốc (khung vàng = box chuyên gia), phải ảnh đã tô nền](figs/t2c_box_giu_duoi_50.jpg)
*Hình 1 (V0, [figs/ve_t2c.py](figs/ve_t2c.py)):* cả 62 box là **broken strand** dạng sợi đứt lòi ra nằm trên nền xanh; thân sợi được giữ (phải). Box rộng phủ nhiều nền nên tỉ lệ giữ thấp — không phải mất lỗi. Ô #44, #45: đường mảnh mờ trong nền = **bóng mờ của sợi đứt** (Andy #672) → tô đúng.

Giữ theo lớp (T2b, V0): bent 163 box trung vị 1,00 · broken 580 / 0,83 · crushed 399 / 1,00 · deposit 610 / 1,00 · long scratch 515 / 1,00 · spaced 1.309 / 1,00 · welded 288 / 1,00. Box giữ 50–90 %: broken 287 · long scratch 46 · spaced 43 · deposit 39 · bent 20 · welded 12 · crushed 9. Chi tiết từng box: [box_keep.csv](box_keep.csv).

## 4. Kết luận (tạm)
- Phần **máy kiểm được: đạt hết** (T3a, T3b, T7, T8, T9, T1 máy, T4 nhanh).
- **Rủi ro duy nhất thấy được: broken strand** — sợi lòi ra khỏi thân cáp nằm sát / trên nền; thân sợi giữ được (T2c), nhưng 7,6 % tâm box rơi vào nền → nếu sau này dùng ảnh tô nền, cần xem kỹ broken (T2d ưu tiên broken).
- **FID-003 chưa DONE:** còn T2c (Andy xác nhận) · T2d · T6 · T5 · T4 deep. Đề xuất: Andy xem hình 1 → nếu đồng ý, Claude làm T6 (60 ảnh) + T2d ưu tiên broken (395 box) rồi trình FID-003 DONE với **T5 = làm cùng S1 / EXP-004**.

## 5. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.2 | 2026-11-02 | Andy #672: #44 / #45 là bóng → T2c (< 50 %) ĐẠT |
| v0.1 | 2026-11-02 | Tạo (Andy #659): máy kiểm 4.798 ảnh + T2c xem 62 box |
