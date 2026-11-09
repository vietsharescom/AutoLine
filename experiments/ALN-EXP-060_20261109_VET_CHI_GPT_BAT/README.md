# ALN-EXP-060 — Vết chỉ GPT bắt (RF bỏ sót): loại gì, cỡ nào, RF có thấy yếu không — offline
ID: ALN-EXP-060 | Version: v1.0 | Status: DONE (QĐ 207 — vết chỉ GPT bắt: 15 / 18 RF thấy nhưng điểm thấp, 11 / 18 crushed) | Date: 2026-11-09
Truy vết: SRS-CS-004 · SRS-S1-004 · QĐ 201 / 207 ([nguồn](../../docs/records/source/20261109_andy_aln_qd207_gop_an_toan_va_vet_gpt.md)) · [EXP-055](../ALN-EXP-055_20261109_LOC_GPT_DOC_QUYEN/README.md) (G1 mất ~6 vết / seed pilot) · [EXP-056](../ALN-EXP-056_20261109_SUA_U2_GIU_RF_DUNG/README.md) (sửa U2 không bù) | Bước pipeline: 8
Owner: Andy Phan | Author: Claude | Chạy: `python scripts/run_exp.py ALN-EXP-060 -- python experiments/ALN-EXP-060_20261109_VET_CHI_GPT_BAT/vg.py --buoc tat_ca` | Phần nặng: không
Dự án: AutoLine (project_id: autoline) | Train? **KHÔNG** · CPU · 0 USD · không gọi GPT | Chỉ số chính: phân bố vết chỉ GPT bắt theo lớp / cỡ / mức RF thấy
Stage: 0
Backlog: **ALN-199** (định hướng tăng recall RF)

## 1. Mục tiêu
Bỏ box GPT độc quyền giảm thao tác mạnh nhưng mất vết mà RF không bắt. Các vết đó là gì → quyết hướng tăng recall RF (ngưỡng / xếp hạng nếu RF thấy yếu; dữ liệu / độ phân giải nếu RF không thấy).

## 2. Kế hoạch (khoá trước)
- **Vết chỉ GPT bắt** = vết (thước + audit) có đại diện theo tâm ở **B0** nhưng **không** ở **G1** (bỏ mọi GPT độc quyền) — OOF pilot 2 seed, Q4 3 seed.
- **Mỗi vết:** lớp · cạnh ngắn / dài theo bề rộng sợi + px · loại ảnh · video · RF **thô** (mọi box ≥ 0,01): điểm cao nhất của box RF có tâm trong vết · IoU lớn nhất. **Mức RF:** `khong_thay` (không box RF nào có tâm trong vết) · `yeu` (< 0,10) · `trung_binh` (0,10–0,30) · `manh` (≥ 0,30 — tức RF có thấy nhưng bị gate / top-7 / U2 loại).
- **Đọc kết quả (định hướng, không có ngưỡng đạt):** đa số `khong_thay` → hướng **dữ liệu / độ phân giải** (RF chưa học được dạng vết) · đa số `yeu` / `trung_binh` → hướng **xếp hạng / top-k** · `manh` → hậu xử lý.
- Không đổi cấu hình, không sửa nhãn.

### Giới hạn gold E3
`CUNG_VIDEO_KHAC_KHUNG`: gold E3 cùng lượt quay với pilot, khác cụm khung. Thí nghiệm này **không** chấm E3.

## 3. Cách chạy
Test: `tests/test_gop_sua_an_toan.py` (`muc_rf`).

## 4. Kết quả — run `123529z-1862ac` (V0, `ket_qua.json` có từng vết); CPU, 0 USD, 0 lượt GPT
| Tập | Vết chỉ GPT bắt (tổng seed) | Theo lớp | Mức RF thấy | Loại ảnh | Cạnh ngắn trung vị |
|---|---|---|---|---|---|
| OOF pilot (2 seed) | 15 (~7,5 / seed) | crushed 8 · long scratch 5 · deposit 2 | **yếu (< 0,10) 11** · không thấy 3 · 0,10–0,30: 1 | lỗi 10 · good 5 | 44 px (0,65 sợi) |
| Q4 (3 seed) | 3 (1 / seed) | crushed 3 | yếu 1 · 0,10–0,30: 2 | lỗi 3 | 42 px (0,61 sợi) |
- Với các vết "RF thấy yếu": box RF thô có **IoU 0,3–0,8 với vết** nhưng **điểm 0,01–0,09** → bị cắt ở bước gate + top-7 (EXP-053). Chỉ **3 / 18** vết là RF không có box nào.
- Vết không quá nhỏ (cạnh ngắn ~0,6 sợi, ~43 px) → không phải vấn đề vết dưới 1 patch.
![vết chỉ GPT bắt](figs/exp060_vet_gpt.png)

## 5. Kết luận: **ĐẠT** (mục tiêu chẩn đoán) — vết chỉ GPT bắt chủ yếu là **crushed mà RF THẤY nhưng chấm điểm thấp**
**ĐẠT** — trả lời được câu hỏi chẩn đoán.
- 15 / 18 vết (83 %) RF có box ôm vết (IoU tới 0,8) nhưng điểm < 0,30 (phần lớn < 0,10) → lỗi **xếp hạng / độ tự tin**, không phải RF "mù". 11 / 18 là **crushed**.
- Hướng tăng recall RF hợp lý nhất (định hướng, cần EXP riêng):
  1. **Giữ box RF điểm thấp khi có box GPT cùng chỗ** (GPT + RF yếu đồng thuận) — đúng nhánh G2a ở EXP-055 (pilot: −0,20 thao tác, mất 0,5 vết) — chưa chấm Q4.
  2. **Ngưỡng / thứ hạng riêng cho lớp crushed** (model cho crushed điểm thấp).
  3. Dài hạn: nhãn crushed nhất quán (QĐ 138 đổi 20 box crushed → long scratch; model `p23` học bản cũ) rồi train lại — vết RF chấm thấp có thể do nhãn lớp lẫn lộn.

## 6. Đánh giá, bài học
- "Detector không thấy" và "detector thấy nhưng chấm thấp" cần tách rõ — ở đây là trường hợp sau, nên còn đường sửa không cần dữ liệu mới.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 DONE | 2026-11-09 | 18 vết (pilot 15 · Q4 3): RF thấy yếu 12, 0,10–0,30: 3, không thấy 3; crushed 11 → hướng giữ RF yếu khi GPT đồng thuận / ngưỡng theo lớp |
| v0.1 APPROVED | 2026-11-09 | QĐ 207 |
