# Andy 2026-11-10 — QĐ 221: đưa bước PHÁT HIỆN + CHUẨN HOÁ BÓNG vào tiêu chuẩn kỹ thuật (T1-15)

Nguồn: chat phiên AutoLine 33 (giờ Andy UTC−5, 10/11), hàng đợi phiên 33 #69–#72. Chuỗi:
- Andy: *"shadow chừng đó ảnh đã đủ báo cáo sơ bộ. thực tế trong good folder họ đã để shadow hình trong này, cả luôn image discoloration"* → Claude kiểm: Shadow Small cable 73 / 73, Small strand 60 / 60, Big strand 105 / 256 trong `good`; Discoloration 40 / 40 trong `good`.
- Báo cáo sơ bộ: quy tắc deposit T2-S16 trên cả ảnh báo 100 % ảnh shadow; ranh giới bóng sinh vết giả.
- Andy: *"trong cùng image có shadow và defect thì có ngưỡng tách shadow ra khỏi làm confuse được không"* → Claude đề xuất phát hiện bóng + trừ nền theo vùng; Andy: *"làm luôn"* → `bong.py` thử 10 ảnh inspection_14 (chẩn đoán): bóng phát hiện 9 / 9, vết giả ranh giới loại, deposit trong bóng vẫn bắt.
- Andy: **"đưa vào chuẩn kỹ thuật"**.

**Nội dung QĐ 221** (dòng **T1-15**, `configs/tieu_chuan_ky_thuat.yaml`, trạng thái TẠM):
- Trước khi đo vết: bản đồ chiếu sáng (phân vị 80 % L* cửa sổ 2 sợi trong mask) → vùng bóng = chiếu sáng < 0,75 × nắng, Δb* < 0, phủ ≥ 60 % bề rộng cáp theo hàng → chuẩn hoá ảnh × (nắng / chiếu sáng) → bỏ vết chạm ranh giới bóng ±0,3 sợi.
- Vùng bóng gắn nhãn cảnh báo "bóng" — không phải lỗi (khách xếp shadow vào `good`).
- Tham số do Claude đặt, mới thử 1 video (_14, để dành) → kiểm trên video khác trước khi khoá. Không đổi nháp B0.
