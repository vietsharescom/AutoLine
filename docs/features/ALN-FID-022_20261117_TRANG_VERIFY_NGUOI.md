# ALN-FID-022 — Trang người verify / sửa / vẽ: đề xuất máy → người xác nhận → nhãn + công người (G1–G3)
ID: ALN-FID-022 | Version: v0.1 | Status: DRAFT | Date: 2026-11-17
Hai bảng: dữ liệu = [DATASET_TABLE](../../data/DATASET_TABLE.xlsx) ← `configs/data_sources.yaml` (ảnh đọc qua registry, kiểm sha · mã tập QĐ 352) · đặc tả = [Sổ đặc tính REF-018 V3](../records/references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (định nghĩa lớp hiện trên trang · chuẩn "là lỗi" theo `configs/chuan_v02_khoa.yaml` QĐ 372)
Truy vết: SRS-KT (người xác nhận, ô 25 / 28a / 42) | Bước pipeline: 5 (Gold) · dùng lại ở bước 9 (Stage 1 người xác nhận) · lưu đồ kiến trúc ô 25 · 28a · 42 · TASK v0.2 **T01 · T16 · T35**
Owner: Andy Phan | Author: Claude AutoLine | Làm ở: `scripts/trang_verify_de_xuat.py` · `scripts/trang_duyet_nhanh.py` · `scripts/nhan_verify_de_xuat.py` · `scripts/xuat_bo_nhan_stage0.py` · `experiments/ALN-EXP-139_20261116_DO_BAM_PIXEL_THEO_LOP/trang_verify_1h.py` · `experiments/ALN-EXP-139_20261116_DO_BAM_PIXEL_THEO_LOP/nhan_verify_1h.py` · `tests/test_trang_verify_de_xuat.py` · `tests/test_verify_1h.py`
Căn cứ: QĐ 351 (GT = pixel + đặc tả + người verify) · QĐ 359 (gói GT) · QĐ 360–363 (verify đề xuất máy, bỏ bẫy) · QĐ 370 (G7 nháp B trên `_14`) · QĐ 372 (chuẩn v0.2 khoá tạm) · Andy Tin #2018 (trang duyệt nhanh) · Andy Tin #2189 (viết FID này)

> **Vì sao v0.1 viết SAU khi code (Tin #2187):** phần trang đã code và dùng thật dưới README EXP-113 / EXP-139 (đã duyệt), backlog ghi "T01 / FID-022 phần B" nhưng không ai tạo tệp FID; QĐ 275 không chặn nên không máy nào nhắc. v0.1 = **ghi lại đúng cái đã có** + liệt kê phần còn thiếu, không thêm tính năng. Lỗi hệ thống liên quan: bảng TASK v0.2 §4 sửa tay, không máy đồng bộ với tệp FID (đề xuất máy kiểm — chờ Andy).

## 1. Mục tiêu
Một chỗ để **người xác nhận đề xuất máy** thay vì vẽ từ đầu (QĐ 119: máy điền sẵn, người chỉ xác nhận / sửa), ra **nhãn có người verify** + **công người thật** (`active_seconds`) — dùng cho Gold (T35, ô 28a), Stage 0 / Stage 1 (ô 25) và tập đo công (T37, ô 42).

## 2. Phạm vi
**Làm:** sinh trang HTML mở thẳng trình duyệt từ gói `goi_verify.json` · thao tác giữ / đổi lớp / bỏ / không chắc / sửa box / thêm vết máy sót · đếm công · đọc kết quả → nhãn + công · khoá sha gói.
**Không làm:** sinh đề xuất (nháp B `scripts/stage1_lo.py`, FID-023 Candidate Store) · đo đặc tính (FID-024) · gọi tên (FID-026) · sinh nhãn train (FID-027) · chấm cổng (FID-000).

## 3. Cái ĐÃ CÓ (V0 — kiểm tệp 17/11)

| # | Phần | Tệp | Vào → Ra | Đã dùng thật |
|---|---|---|---|---|
| A | **Trang verify đầy đủ** (mức box + lớp, QĐ 362) | `scripts/trang_verify_de_xuat.py` (147 dòng) · 8 test | `goi_verify.json` → `verify.html` (localStorage + "Tải kết quả" → `verify_ket_qua.json`). Phím: G giữ · 1–8 đổi lớp · Del bỏ · U không chắc · kéo thân / góc sửa box · kéo chỗ trống thêm vết · ← → đổi ROI · ghi `active_seconds` (focus + thao tác ≤ 30 s) + nhật ký | Stage 0 lô 1 `runs/ALN-EXP-113/verify_v1/` (20 ảnh · 136 đề xuất nháp B, QĐ 363) |
| B | **Trang duyệt nhanh** (✓ / ✗, không kéo box) | `scripts/trang_duyet_nhanh.py` (147 dòng) | `goi_verify.json` → `duyet.html` + ô ảnh phóng `o/*.jpg`; mỗi ảnh 1 ô "còn vết máy sót"; cùng định dạng kết quả với A | Stage 0 lô 1 + lô 2 (`verify_v1` · `verify_v2`) · **G7 `_14`: `runs/ALN-EXP-113/gold_g14v1/duyet.html` đã sinh 16/11 (130 ảnh · 893 đề xuất · 96 vượt ngưỡng spec v0.2 TẠM QĐ 369)** — Andy chưa duyệt (Tin #2162 "Gold _14 chưa dùng") |
| C | **Đọc kết quả** → nhãn + công | `scripts/nhan_verify_de_xuat.py` (82 dòng) | `verify_ket_qua.json` (+ `bay.json`) → `nhan.json` · `cong.json` (· `bat_bay.json` — bẫy đã bỏ QĐ 363, `bay.json` rỗng) | Stage 0 lô 1 / 2 |
| D | **Xuất bộ nhãn khoá** vào registry | `scripts/xuat_bo_nhan_stage0.py` (38 dòng) | `verify_ket_qua.json` → `stage0_X113V{1,2}_khoa_20261117.json` (giữ = box / lớp Andy sửa, không thì của máy; bỏ / chưa xét đếm riêng) | bộ nhãn CA-LV-x113 trong DATASET_TABLE sheet 9 |
| E | **Trang verify mask** (Hydro 1H) | EXP-139 `trang_verify_1h.py` (271 dòng) + `nhan_verify_1h.py` (112 dòng) · 10 test | mask chuyên gia + định nghĩa Sổ → Đạt / Sửa (cọ) / Sai chỗ / Không đủ bằng chứng + cờ AMBIGUOUS_BOUNDARY · `active_seconds` + số nét cọ → `rp_hy_v1.json` | 29 vết Hydro, 9,5 phút (SC-20261116-23) |
| F | Khoá gói | `khoa.json` mỗi thư mục (sha danh sách · nháp · gói · spec · số ảnh / đề xuất) | — | `gold_g14v1/khoa.json` (TG-LV-v1) |

Luật chung đã có: ảnh trong gói theo đường dẫn tương đối, gói **không** chứa đáp án / bẫy · kết quả không tự đoán khi thiếu quyết (thoát mã 2, phần E) · lô Gold `khong_train: true`.

## 4. Cái CÒN THIẾU (để làm khi quay lại — Andy Tin #2189 "để đó sẽ quay lại")

| # | Thiếu | Ảnh hưởng | Gắn task |
|---|---|---|---|
| M1 | **Trang G7 sinh theo spec v0.2 TẠM (QĐ 369, ngưỡng cỡ)** — chưa sinh lại theo chuẩn khoá **QĐ 372** (`chuan_v02_khoa.yaml`: cạnh ≥ 88 · abrasion theo vùng) | đánh dấu "vượt ngưỡng" trên trang lệch chuẩn hiện hành | T35 (G7) — sinh lại khi Andy cho dùng `_14` |
| M2 | **Vẽ từ đầu G1–G3** (khi máy không đề xuất / người vẽ vùng) — A chỉ có "kéo chỗ trống thêm box", chưa có mức mask / 3 tầng | Gold theo V4 cần mask đã verify (T50 RPT-038 §9b: chấm định vị bằng mask) | T01 · T35 |
| M3 | A và B **hai trang tách** — chưa có quy tắc khi nào dùng trang nào (B nhanh nhưng không sửa box) | Gold dùng B thì box máy giữ nguyên, chỉ ✓ / ✗ | T35 — Andy chọn |
| M4 | Code nằm rải `scripts/` + `experiments/ALN-EXP-139/` — chưa gom thành mô-đun chung `src/` | khó tái dùng cho Stage 1 / khách mới | T16 |
| M5 | Công người: có `active_seconds`, chưa có báo cáo công / ảnh theo **tập đo công** (T37) | cổng 2 FID-000 cần số này | T16 · T37 |
| M6 | Chưa có test cho `trang_duyet_nhanh.py` (B) và `xuat_bo_nhan_stage0.py` (D) | sửa trang có thể vỡ định dạng kết quả | T01 |

## 5. Tiêu chí nghiệm thu (đề xuất, chờ Andy)
1. Trang G7 sinh lại theo QĐ 372, `khoa.json` ghi `spec_sha256` của `chuan_v02_khoa.yaml` (M1).
2. Kết quả A và B cùng một định dạng, đọc bằng C → `nhan.json` + `cong.json`; test cho B + D (M6).
3. Lô Gold: nhãn ra có `vai_tro: GOLD_TG` · `khong_train: true` · sha khớp `danh_sach.sha256`; đăng ký `bo_nhan` vào DATASET_TABLE (`python scripts/data_table.py`).

## 6. Câu hỏi cho Andy (khi quay lại)
1. Gold `_14` verify bằng trang **B (duyệt nhanh ✓ / ✗)** hay **A (sửa box + thêm vết)**?
2. M2 (vẽ mask G1–G3) làm trước G7 hay sau?

## Lịch sử
| Phiên bản | Ngày | Nội dung |
|---|---|---|
| v0.1 | 2026-11-17 | Phiên 60 (Andy Tin #2189): ghi lại phần đã code (A–F) + phần thiếu M1–M6; DRAFT, để đó — Andy quay lại sau |
