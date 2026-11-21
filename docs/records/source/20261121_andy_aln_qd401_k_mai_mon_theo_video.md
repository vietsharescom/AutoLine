# QĐ 401 — Ngưỡng MÀI MÒN không đạt: điểm k chuẩn hoá theo good CÙNG VIDEO, 2 mức 4 / 6 (Andy, phiên 69, 2026-11-21)

Nguyên văn Andy (Tin #2736), trả lời đề xuất Tin #2735 ("dùng k theo video 2 mức 4 / 6 thay k ≥ 2,5 cố định"):
> *"sửa và chạy cho tôi xem vài ảnh bắt như thế nào"*

## Quyết định
Thay `ABRASION.nguong_chot_qd399.nang_nghi_khong_dat` (k ≥ 2,5, hằng số cố định từ inspection_04 — KHÔNG chuyển video: `anomaly/Abrasion 3` bắt 3 / 34, SC-20261120-43) bằng:
- k_v = z(vạch tối mảnh) + z(ô vạch sáng dày nhất) − z(coh), z = (giá trị − trung vị good cùng video) ÷ (IQR / 1,349) của good cùng video (≥ 5 ảnh good).
- **k_v ≥ 6 → KHÔNG ĐẠT** (gộp 33 ↔ 159: bắt 42 % · báo nhầm 2 %) · **4 ≤ k_v < 6 → người xem** · **k_v < 4 → cho qua** (chưa tự kết luận "đạt" — sót ~4 / 10).
- Video < 5 ảnh good → không tính k_v, người xem.
TẠM tới kiểm độc lập (ALN-375). Nguồn số: Tin #2735 · `scripts/kiem_k_mai_mon_theo_video.py` · SC-20261121-02.
