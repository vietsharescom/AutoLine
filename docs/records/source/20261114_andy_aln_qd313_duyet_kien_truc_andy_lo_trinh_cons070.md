# QĐ 313 — Duyệt có điều kiện kiến trúc Andy + lộ trình triển khai sau V2 (ALN-CONS-070 §6), lưu vào kế hoạch RPT-046 (Andy Tin #1605, 2026-11-14, phiên 48)

Bối cảnh: ALN-CONS-070 báo cáo tổng hợp v1.0 (Copilot + GPT đồng ý kiến trúc; Claude tự phản biện §5; kế hoạch 8 bước §6). Grok thẩm định báo cáo v1.0: **"DUYỆT CÓ ĐIỀU KIỆN"** (`Andy_Note/GROK.md`, sha256 `49c20ad95adefae4…`, lưu `ALN-CONS-070/grok_duyet_20261114.md`).

Nguyên văn Andy:
> *"DUYỆT CÓ ĐIỀU KIỆN VÀ LƯU VÀO KẾ HOẠCH TRIỄN KHAI D:\AutoLine\docs\records\Andy_Note\GROK.md"* (Tin #1605)

Quyết định:
1. **Nguyên lý kiến trúc (chính thức):** *Tiêu chuẩn kỹ thuật là thông số dẫn đường và là thước đo, không phải giới hạn học của model. Tiêu chuẩn sinh nhãn; con người xác nhận (L1); model học thêm đặc trưng để nâng độ chính xác vượt luật cố định. Gold độc lập kiểm chứng tiến bộ.* Model được học vượt luật nhưng **không tự định nghĩa lại lỗi**.
2. **Điểm cấu trúc:** không khoá box RF / GT cũ làm giới hạn tìm kiếm, hình học hay GT mặc định · RF-DETR **1 lớp** trước, **bộ gọi lớp là tầng riêng** · tách `rf_proposal_box` · `pixel_candidate_region` · `tight_box` · `review_roi` · `training_box` · không đưa nhãn máy chưa L1 xác nhận vào train · gold không train.
3. **Lộ trình sau V2** (theo bảng Grok, ghi vào ALN-RPT-046 §4b):
   | Bước | Quyết định | Điều kiện |
   |---|---|---|
   | 1a V4 Bước 0 | **Duyệt** | quy chuẩn box + provenance |
   | 1b ALN-317 đo đặc tính | **Duyệt** | đo toàn bộ box RF, **chưa tự loại** |
   | 1c Đối chứng T34 | **Duyệt thử nghiệm** | chỉ kiểm giả thuyết; kết quả âm không bác bỏ kiến trúc |
   | 2 Kho mẫu âm N1 / N2 / N3 | Duyệt hướng | chấm mù, có lý do âm, loại `_09` / `_14` |
   | 3 Ngưỡng âm theo cáp | Duyệt nghiên cứu | không mặc định đạt R ≥ 0,90 / bớt 50 % |
   | 4 EXP-121 | Duyệt hướng (chuẩn bị song song) | README riêng phải duyệt trước khi chạy |
   | 5 Sinh nhãn + L1 | Duyệt có điều kiện | chỉ khi tiêu chuẩn, provenance, quy trình xác nhận đủ |
   | 6 Train RF-DETR | **Chưa duyệt chạy** | chờ nhãn chuẩn đã xác nhận + thiết kế đối chứng |
   | 7 Vòng cải thiện | Duyệt nguyên lý | mỗi vòng có đánh giá độc lập |
4. **5 điều kiện bắt buộc:** (P0) ngưỡng là giả thuyết — không đạt thì vẫn chạy chế độ giữ ứng viên + REVIEW + L1 · (P0) nhãn sinh không tự xác nhận — lưu nguồn nhãn, phiên bản tiêu chuẩn / code, box gốc, kết quả máy, người xác nhận, mọi chỉnh sửa · (P0) bảo vệ dữ liệu độc lập — **không dùng `_14` kể cả ảnh Shadow đã xem**; `_09` chỉ đánh giá; E3 + Hydro gold không train · (P1) đối chứng train công bằng (cùng checkpoint / seed / cấu hình / đánh giá) · (P1) đo hiệu quả thực tế: vết thật (kể cả GT cũ bỏ sót), box sai phải xoá, vết vẽ thêm, **giờ người / ảnh**, chất lượng nhãn sau xác nhận.
5. **Không làm:** train thêm chỉ bằng box tay cũ · áp thẳng ngưỡng Hydro ↔ LineVue · tự xoá box chưa đủ bằng chứng · Qwen làm GT · dự đoán chưa xác nhận vào train · tuyên bố model tốt hơn chỉ vì khớp tiêu chuẩn pixel.
6. Từng EXP vẫn cần README + Andy duyệt riêng (QĐ 109). Thay thế kiến trúc "detector-first / xếp hạng box" của W1–W9 (CONS-065); bổ sung (không thay) ALN-RPT-046 V1–V19.
