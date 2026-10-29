# Andy 2026-10-29 — chỉ Hydro làm chuẩn: gold chính = Hydro; LineVue bỏ hết nhãn v1.5 ở bộ kiểm, vẽ mới theo S1 (→ AutoLine QĐ 10)

Nguồn: chat phiên LVL 2026-10-29 (hàng đợi LVL #2272–#2273), lời Andy nguyên văn (giữ lỗi gõ). Bối cảnh: rà soát mục E (Gold / thước đo) — Claude đề xuất 4 câu: (1) bộ kiểm LineVue = VALID + GT3 chấm lại + 20–30 ảnh mới · (2) I-gold chấm lại làm test · (3) `handover50_v2` vẽ mù theo S1 làm holdout · (4) chia lại Hydro theo luật AutoLine.

## Lời Andy (#2273)
- "claude quên rồi sao? linevue làm bị sai do tính mold và shadow...nay build autoline trên hydro chuẩn all"
- Claude hỏi lại (3 lựa chọn: "Hydro chính + LineVue vẽ mới (Recommended)" · "Chỉ gold Hydro" · "Hydro chính + chấm lại bộ LineVue cũ") → Andy chọn **"Hydro chính + LineVue vẽ mới (Recommended)"** — nội dung lựa chọn: "Thước chung = gold chuyên gia Hydro, chia lại theo luật AutoLine (CT-005). LineVue: bỏ HẾT nhãn v1.5 (VALID / GT3 / I-gold / handover — nhiễm mold, shadow); cần 1 bộ kiểm LineVue nhỏ VẼ MỚI theo S1, ảnh chọn lại sau thu gọn khung — vì model Hydro chạy trên LineVue báo nhầm nền 125 / 137 box (V0), chỉ Hydro không đo được điều này."
- (gửi giữa lúc Claude đang làm) "chỉ có hydro làm chuẩn"
- (gửi tiếp, #2274) "chỉ vẽ nhưng theo chuẩn hydro"
- (#2275, xác nhận cách hiểu Claude) "trong kế hoạch có dùng nhãn linevue phải vẽ lại theo chuẩn hydro. vì bản trước andy tự vẽ theo chuẩn andy là sai."

## Cách hiểu của Claude (không phải lời Andy)
- **Chuẩn duy nhất = Hydro** (bảng S1 + nhãn chuyên gia — QĐ 9). Gold chính = gold chuyên gia Hydro chia lại theo luật AutoLine thành validation / test / holdout (CT-005); G-579 / G-bal của LVL chỉ tham chiếu.
- LineVue: **không dùng nhãn v1.5 cho bộ kiểm nào** (VALID / GT3 / I-gold / `handover50_v2`); bộ kiểm LineVue nhỏ **vẽ mới theo S1**, ảnh chọn sau thu gọn khung (N1) — cũng chia validation / test / holdout. Thay câu 1–3 Claude đề xuất ở #2272.
- #2274 "chỉ vẽ nhưng theo chuẩn hydro" → nhãn LineVue **vẽ mới theo chuẩn Hydro** (S1 + bảng mẫu), **không dựa trên nhãn v1.5** — áp cho **mọi nhãn LineVue trong kế hoạch** (bộ kiểm và train, thay cách "v1.5 làm điểm xuất phát / bộ phân loại gợi ý chỗ khác nhãn cũ" của QĐ 168) — **Andy xác nhận #2275**: nhãn v1.5 do Andy vẽ theo chuẩn riêng là sai. Model gợi ý nháp (Stage 1) vẫn được dùng — người vẽ / sửa theo chuẩn Hydro.
