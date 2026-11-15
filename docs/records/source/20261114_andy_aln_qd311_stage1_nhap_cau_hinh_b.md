# QĐ 311 — Nháp Stage 1 đổi sang cấu hình B: bỏ luật xoá (Andy Tin #1584, 2026-11-14, phiên 48)

Bối cảnh: EXP-119 (QĐ 310) + tư vấn GPT / Copilot (ALN-CONS-069). Claude giải thích "chọn B" (Tin #1583): gate cả ảnh bỏ · gộp vết dài tắt · top-7 hiện trước, box còn lại lưu kèm điểm, không xoá; R pilot 0,42 → 0,53 · Q4 0,38 → 0,52 · 0 ảnh bỏ trắng; vẽ thêm 1,6 → 1,1 · xoá 1,5 → 4,5 · thao tác 3,4 → 6,0 / ảnh.

Nguyên văn Andy:
> *"OK"* (Tin #1584, trả lời Tin #1583 "chọn B (ALN-314) là gì")

Quyết định:
1. `configs/stage1_nhap.yaml` → `loai: hang1_b_qd311`: `rf.gate: null` · `gop_vet_dai.bat: false` (giữ tham số) · `rf.top_k: 7` = tầng hiện trước · `rf.luu_ngoai_top_k: true`.
2. `scripts/stage1_lo.py`: box ngoài top-k sau NMS IoU + dải cáp lưu `nhap.json` → `box_diem_thap` (điểm + hạng), không đẩy CVAT, không xoá (tầng "xem thêm").
3. B = **chế độ ưu tiên recall**; chưa tuyên bố giảm công — đo giờ người thật ở V4 pilot.
4. sha cấu hình mới `a74619b886c84f38…` → lô mới (không đổi giữa lô). Bản H1 cũ: gate 0,3 · gộp dài bật.
