# QĐ 372 — KHOÁ TẠM chuẩn phân loại lỗi LineVue v0.2 (bản v5) và đi tiếp đường găng (Andy Tin #2155, 2026-11-17, phiên 58)

Bối cảnh: Andy chấm từng hình máy detect lô 2 (Tin #2147–#2154): v3 scratch / deposit tạm chấp nhận (~70 % / ~60 %); abrasion theo vùng v4 nhạy quá → v5 lọc vùng chiếu sáng + mép cáp.

Nguyên văn Andy:
> *"tạm chấp nhận ngưỡng này khoá lại. và đi tiếp D:\AutoLine\docs\records\reports\ALN-RPT-049_20261117_KIEM_TRA_GOOD_ANOMALY_LINEVUE\figs\may_detect_lo2_v5.jpg"* (Tin #2155)

## Quyết định
1. Chuẩn v0.2 = **`configs/chuan_v02_khoa.yaml`** (khoá tạm): box nháp B → là lỗi khi năng lượng cạnh − nền ≥ 88 · lớp = bộ gọi lớp v0.5 + chặn abrasion tối → deposit / không sáng → scratch · **abrasion theo VÙNG** (mật độ pixel sáng 3 × 3 sợi ≥ 0,13, ≥ 2 sợi², bỏ vùng sáng chung > +5 L* và sát mép ≤ 0,15 sợi).
2. Thay mục `spec_v0_2_qd369` (ngưỡng CỠ scratch 0,33 / abrasion 0,43 → không dùng làm luật chính; deposit 0,57 sợi² giữ làm thông tin).
3. Đi tiếp G7: áp chuẩn khoá lên lô Gold `G14V1` (130 ảnh `_14`) → trang verify cho Andy.
