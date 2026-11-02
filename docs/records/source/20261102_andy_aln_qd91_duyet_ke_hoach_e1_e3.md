# Andy 2026-11-02 — QĐ 91: duyệt kế hoạch E1–E3 theo đánh giá GPT (duyệt có điều kiện) — chốt D1–D12

Nguồn: chat phiên AutoLine 2026-11-02 (phiên 14, hàng đợi #697). Lời Andy nguyên văn:

> **"TRONG PHẦN NÀY DUYỆT KẾ HOẠCH VÀ GHI LƯU VÀO BÁO CÁO KẾ HOẠCH TỪ DÒNG 1466 D:\AutoLine\docs\records\Andy_Note\gpt_audit.md"**

**"Phần này"** = đánh giá của GPT về kế hoạch E1–E3 v0.1:
- tệp `docs/records/Andy_Note/gpt_audit.md`, dòng 1466–1567;
- sha256 đoạn 1466–1567 (nối bằng `\n`): `d3b28680feabe0c212bb405b6eedfa8230a4c0a3d0fa5bf9fe5eda3b65ebe4fd`;
- sha256 cả tệp lúc đọc (1.567 dòng): `65df3307ef2be82c8df165435c1ee559bccc4b67a2db596c0363f978593dc4a3`.

GPT kết luận: "ĐỒNG Ý DUYỆT CÓ ĐIỀU KIỆN để chuyển sang bước chuẩn bị thực thi … **chưa duyệt chạy E1–E3 ngay**". GPT nêu 6 điểm chỉnh và bảng đề xuất D1–D12, ghi rõ: "Đây là ý kiến kỹ thuật của GPT, không phải phê duyệt chính thức thay Andy".

## Cách hiểu của Claude (không phải lời Andy)

1. **Andy duyệt kế hoạch E1–E3 theo đúng phần đánh giá đó.** Bảng đề xuất D1–D12 của GPT nay thành quyết định của Andy:

| Mã | Chốt |
|---|---|
| D1 | **(i) cho phạm vi E1–E3:** E3 chỉ đánh giá GPT draft; RF-DETR (model nền Hydro) chưa vào E3 khi chưa có bằng chứng LineVue hợp lệ. **Không** loại RF-DETR khỏi kiến trúc AutoLine; việc phối hợp GPT / Qwen / RF-DETR vẫn là hướng nghiên cứu kiến trúc tổng thể. → Trong phạm vi E1–E3, ALN-071 không còn chờ ALN-051 / ALN-121 |
| D2 | E1 tìm vùng là phép đo riêng, **không** phải cải thiện GPT M1 gọi tên lớp (QĐ 88 không chặn E1) |
| D3 | Claude viết README + prompt cụ thể; **Andy duyệt trước khi chạy** |
| D4 | **(b)** tạo dải cáp cho 12 ảnh pilot còn thiếu bằng cùng pipeline Qwen + SAM 3 (cùng phiên bản + cấu hình đã tạo 13 bản đồ LVL), rồi kiểm chất lượng dải |
| D5 | Trần **10 USD** cho E1 + E3. Tính cả token vào / ra, lỗi gọi lại, chi phí thực tế trước khi xác nhận |
| D6 | Ngưỡng dừng **R < 0,2 và P < 0,5** (GPT ×2, LineVue) là cổng dừng pilot, **không** phải tiêu chuẩn chất lượng sản phẩm |
| D7 | **(a)** script bấm giờ từng ảnh, ghi JSON |
| D8 | Nháp E3 **có** lớp gợi ý GPT M1 |
| D9 | Ngưỡng `human_added`, `uncertain` đăng ký **sau E2, trước khi mở E3** |
| D10 | E3 ~20 ảnh, ≥ 8 video (quy mô thực dụng, không bảo đảm KTC hẹp); **loại 50 ảnh Gold LVL** khỏi E2 / E3 |
| D12 | Cho chuẩn hoá hồ sơ (EXP-018, EXP-003, `_09` / `_14`, audit cũ, backlog), **giữ nguyên lịch sử + provenance**; tách khỏi việc chạy thí nghiệm, không chặn thí nghiệm |

2. **Các điểm chỉnh bắt buộc đưa vào kế hoạch v0.2 (GPT mục 2):**
   - quy tắc ignore hình học cho 8 vùng `bat_dinh` (khoá trước);
   - trạng thái đã xem / chưa xem của Hydro **ở cấp khung**, báo riêng khung hỗn hợp; Hydro chỉ là bằng chứng chẩn đoán (không có holdout — QĐ 25);
   - bootstrap R theo **cụm video** trong hai nhóm E2 / E3 (không bootstrap từng ảnh); báo trung vị + phân bố + số video; KTC quá rộng → INCONCLUSIVE;
   - E3 ghi riêng 6 loại thao tác: giữ · sửa hình · xoá · đổi lớp · thêm · đánh dấu bất định.
3. **Vẫn chưa duyệt chạy E1–E3.** Bước kế: Claude viết README E1 + prompt + cấu hình + quy tắc `bat_dinh` + danh sách ảnh có sha, rồi trình Andy duyệt (QĐ này chưa phải là duyệt README).
4. **Còn chờ:**
   - D9 — chờ số E2;
   - D11 — bật / không bật GPT draft, chờ số E1–E3.

## Không gồm
- Duyệt README E1.
- Chạy thí nghiệm.
- Commit / push.
