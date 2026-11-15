# QĐ 323 — Lưu đồ kiến trúc v1.3: EDA + chuẩn hoá ảnh · kho tri thức nền K0 (Hydro · LineVue · hồ sơ · REF-018 · checkpoint RF) · đường đặc tả → train (Andy Tin #1682, 2026-11-15, phiên 50)

Bối cảnh: Andy hỏi (Tin #1681) 4 ý: ô 10 ↔ 47 RF dùng khác nhau · EDA / chuẩn hoá / cắt dải cáp ở đâu · đo data mới so ngưỡng là ô 05? · Hydro / LineVue vào ô nào, đặc tính có pretrain RF? Claude rà: cả 4 là chỗ lưu đồ v1.2a thiếu; đề xuất bảng v1.3.

Nguyên văn Andy:
> *"ĐồnG Ý VÀ BỔ SUNG: …"* (Tin #1682 — phần "đồng ý" trả lời câu "Andy duyệt vẽ v1.3 theo bảng này không?"; phần "bổ sung" là cách hiểu của Andy về luồng + câu hỏi RAG, Claude trả lời riêng, **không** ghi thành quyết định)

Quyết định (đúng bảng đề xuất Tin #1681):
1. **02a** EDA: thống kê · lọc trùng khung dHash (QĐ 227).
2. **02b** Chuẩn hoá ảnh: cắt dải cáp (Qwen box cáp → SAM 3 mask) · che thước · tô nền (FID-003).
3. **K0 Tri thức nền**: Hydro (nhãn chuyên gia 7 lớp, định nghĩa QĐ 279) · LineVue nhãn đã người xác nhận · thư viện hồ sơ cáp · REF-018 V3 đặc tả · checkpoint RF 1 lớp (Hydro → pilot p23). Đường: → 08 định nghĩa lớp · → 09 hồ sơ đã biết để so · → 10 checkpoint đang chạy · ⇢ 47 gộp Hydro = nhánh thử, ghi nguồn (CONS-040 A7 / QĐ 89).
4. **05 → 09** "hiệu chỉnh ngưỡng / profile".
5. **15 ⇢ 46** "đặc tả → gắn cờ nhãn lệch · OTHER = vùng âm (QĐ 286)" · ô 47 ghi "RF-DETR 1 lớp + DINOv2 + đặc tính gọi lớp · học vượt luật (QĐ 313)".

Lưu đồ: [KIEN_TRUC_DICH_QD319.png](../Andy_Note/KIEN_TRUC_DICH_QD319.png) **v1.3** (cùng tệp; v1.2 / v1.2a xem QĐ 322).
