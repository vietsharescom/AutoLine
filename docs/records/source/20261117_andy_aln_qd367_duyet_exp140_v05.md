# QĐ 367 — Duyệt README EXP-140 v0.5: ngưỡng vết chấp nhận THEO LỚP, đo từng vết toàn bộ ảnh (Andy Tin #2065, 2026-11-17, phiên 58)

Bối cảnh: Andy Tin #2060 — *"tiêu chuẩn của jame trong folder good thì họ chấp nhận nhiều defect mà tôi cho là nên nghiên cứu để nâng cao ngưỡng threshold kỹ thuật hiện nay … từng defect tôi sẽ lấy mẫu đại diện trong tập good hay anomaly cho claude tìm phân tích và nâng ngưỡng lên … abrasion … đo đạt số liệu trong ảnh good lấy số đó để nâng ngưỡng"* · Tin #2061 / #2062 mốc abrasion good `_04` + scratch good `_09` · Tin #2063 *"claude đọc toàn bộ anomally dễ hơn là good phải không? đọc tất cả ảnh thống kê defect đo số liệu lấy lại chuẩn ngưỡng defect"* · Tin #2064 "ok" (viết README) · Tin #2065 **"duyệt EXP-140 v0.5"**. Tranh luận: RPT-038 §9b T53.

## Quyết định
1. README **EXP-140 v0.5 APPROVED** (§2b): lô `X140F` (~940 ảnh đại diện còn lại, loại `_09` / `_14` / E3 / Q4 / mốc / lô X113) → nháp B không cổng → SAM 3 trong box → đo **từng vết** (dài · rộng · diện tích · ΔL\*, theo sợi) → `vet_full.xlsx`.
2. Lớp mỗi box = bộ gọi lớp máy EXP-138 fit lại trên đủ 345 box Andy (ALN-DS-010); xác suất < 0,5 → `CHUA_RO`.
3. Ngưỡng mỗi lớp: sàn = p95 vết trong `good` · trần = vết lớn nhất / ảnh `anomaly`. Luật đặt trước: ≥ 30 vết + ≥ 5 video mới ra ngưỡng riêng · AUC ≥ 0,85 ẩn · 0,70–0,85 xếp hạng · < 0,70 không ngưỡng. Andy chốt số bằng QĐ sau; số đo vào Sổ đặc tính V3.
4. Mốc `_09` (EF) chỉ minh hoạ, không dùng chọn số. 0 USD, local, không GPT, không train.
