# Andy 2026-11-03 — QĐ 108: cập nhật kế hoạch + thử từng phần theo ưu tiên (H-a → H-a1 → U5 → L-c)

Nguồn: chat phiên AutoLine 2026-11-03 (phiên 18, hàng đợi #871–#873). Lời Andy nguyên văn:

> **#871:** "vì sao không tận dụng check point từ các thử nghiệm trước đây autoline linevue autolabel"
> **#872:** "hôm qua đã có báo cáo thống kê này"
> **#873:** "trước mắt cập nhật hết vào kế hoạch và thử từng phần ưu tiên D:\AutoLine\docs\records\Andy_Note\ke_hoach_thu_nghiem_sau_LVL.md"

Bối cảnh: Claude trả lời #871 bằng bảng kết quả §C (T1–T11) — checkpoint Hydro / LineVue / CAL chưa dùng làm khởi tạo; đề xuất H-a · H-a1 · H-c (H-c cần nới QĐ 92). Chủ trương QĐ 107 (linh động, mục đích tiết kiệm công người gán nhãn).

Cách hiểu của Claude (không phải lời Andy): kế hoạch [ke_hoach_thu_nghiem_sau_LVL.md](../Andy_Note/ke_hoach_thu_nghiem_sau_LVL.md) → v0.4 §00 (P1–P7); **Andy cho chạy lần lượt** các thử nghiệm 0 USD theo ưu tiên: P1 H-a (EXP-022) → P2 H-a1 → P3 U5 → P4 L-c; mỗi bước README + báo cáo + sổ cái cùng lượt (QĐ 100), khám phá theo luật QĐ 102. **Không** gồm: H-c (QĐ 92 vẫn khoá baseline A — chờ Andy), P5 Stage 0 chính thức (cần Andy vẽ gold + duyệt ~0,2 USD), P7 H-b (GPU dài). Chép checkpoint Auto_Label production `rfdetr-small-hydro` vào AutoLine + ghi SO_KE_THUA (QĐ 170 chép chọn lọc).
