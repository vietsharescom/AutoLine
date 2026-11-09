# ALN-EXP-052 — Train lại RF-DETR nhánh A: pilot 23 + 12 vết Andy xác nhận — không L01, không âm khó, bỏ ô chứa vùng `bat_dinh`
ID: ALN-EXP-052 | Version: v0.1 | Status: DRAFT (QĐ 203 — chờ Andy duyệt README này trước khi chạy, QĐ 109) | Date: 2026-11-09
Truy vết: SRS-CS-004 · SRS-S1-004 · QĐ 199 / 201 / 202 / 203 ([nguồn](../../docs/records/source/20261109_andy_aln_qd203_nhanh_a_va_sua_may.md)) · [ALN-CONS-063](../../docs/records/consultations/ALN-CONS-063_20261109_CONSULTATION_REPORT_GPT_GROK_SAU_EXP050.md) (GPT A / B / C · GROK ô `bat_dinh`) · [EXP-049](../ALN-EXP-049_20261108_TRAIN_LAI_RFDETR_P33/README.md) · [EXP-050](../ALN-EXP-050_20261109_AM_KHO_RAC_ANDY/README.md) · [EXP-051](../ALN-EXP-051_20261109_TRAIN_KHONG_L01/README.md) | Bước pipeline: 8
Owner: Andy Phan | Author: Claude | Chạy (sau APPROVED): `python scripts/run_exp.py ALN-EXP-052 -- python experiments/ALN-EXP-052_20261109_NHANH_A_PILOT_13VET/nA.py --buoc tat_ca` | Phần nặng: `runs/ALN-199/nhanh_a/`
Dự án: AutoLine (project_id: autoline) | Train gộp nguồn? pilot (Andy vẽ) + 12 box máy Andy xác nhận | Chỉ số chính: **thao tác người / ảnh** (pipeline B0) trên Q4
Stage: 0
Backlog: **ALN-199** · 0 USD · GPU máy Andy ~30 phút (ước; QĐ 201)

## 1. Mục tiêu
Hoàn tất bộ A / B / C (GPT, CONS-063) để tách riêng tác dụng của 3 thứ đã thêm vào model cũ `p23`:
| Nhánh | Dữ liệu | Thử nghiệm |
|---|---|---|
| **A** | pilot 23 + 12 vết, không âm khó, không L01 | **EXP-052 (README này)** |
| B | A + âm khó (17 box rác pilot) | EXP-051 (đang chạy) |
| C | B + L01 (10 ảnh + 1 vết + 5 box rác) | EXP-050 (xong: B0 4,71) |
So sánh: **A ↔ p23** = tác dụng 12 vết · **B ↔ A** = tác dụng âm khó · **C ↔ B** = tác dụng L01.

## 2. Kế hoạch (khoá trước)
- **Dữ liệu:** pilot 23 ảnh (bỏ P17 / P19) + 12 box `vet_chua_ve` thuộc pilot (nguồn `may_andy_xac_nhan`). Không L01, không ô âm khó.
- **Sửa theo GROK (QĐ 203):** bỏ các ô 512 **giao vùng `bat_dinh`** Andy đánh (kiểm 09/11: 7 / 69 ô pilot) — không cho model học vùng chưa chắc là nền. Số ô bỏ thật ghi ở §4.
- **Công thức:** y hệt EXP-049 / 050 / 051 (RF-DETR Small · khởi tạo Hydro 1 lớp · 4 lớp · ô 512 / 10 % · lặp lớp hiếm × 2 · 15 epoch · batch 2 × 8 · lr 1e-4 · checkpoint cuối · seed 0 / 1 / 2 · nhãn pilot bản như `p23`). Code: `ak.py` với `bo_l01=True, am_kho=False, bo_o_bat_dinh=True`.
- **Đánh giá:** y hệt EXP-050 / 051 — Q4 30 ảnh · 3 seed · thước cũ + thước + audit · chỉ detector + pipeline B0 · Δ thao tác / xoá với p23 · p33 · p33ak · p23ak + KTC 95 % bootstrap video. **Thêm (QĐ 203):** recall theo cỡ vết (cạnh ngắn < 16 px vs ≥ 16 px) cho cả 5 model.
- **Kết luận (chọn tay):** **THẮNG p23** = thao tác B0 thấp hơn p23 (KTC < 0 ≥ 2 / 3 seed) và R tâm không giảm > 0,02 · **NGANG p23** = KTC chứa 0 ở ≥ 2 / 3 seed · **KÉM p23** = KTC > 0 ở ≥ 2 / 3 seed. Đọc A / B / C theo bảng §1. Không đổi cấu hình vận hành.
- **Giới hạn (ghi trước):** A khác B ở **2 điểm** (âm khó + bỏ ô `bat_dinh`; B giữ ô `bat_dinh` như p23) → "B ↔ A" lẫn hai tác dụng; 7 ô / 69 nên ảnh hưởng dự kiến nhỏ, ghi rõ khi đọc. Q4 cùng video ảnh train → chỉ hướng. Thước cũ.

### Giới hạn gold E3
`CUNG_VIDEO_KHAC_KHUNG`: gold E3 cùng lượt quay với pilot, khác cụm khung. Thí nghiệm này **không** chấm E3.

## 3. Cách chạy
Test: `tests/test_am_kho.py` (5 — gồm `o_cham_bat_dinh`) · `tests/test_guard_wiring.py` · `tests/test_tam_iou_thap.py` (đúng tâm IoU thấp / lệch tâm — GROK). Chờ EXP-051 xong (GPU tuần tự).

## 4. Kết quả
(chưa chạy)

## 5. Kết luận
(chưa có)

## 6. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 DRAFT | 2026-11-09 | Kế hoạch nhánh A (QĐ 203) — chờ Andy duyệt |
