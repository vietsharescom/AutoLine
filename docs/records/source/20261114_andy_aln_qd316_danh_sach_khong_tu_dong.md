# QĐ 316 — Giữ danh sách 7 việc máy KHÔNG tự làm khi chưa có số đo / người xác nhận (ALN-CONS-071 §4 mục 4) (Andy Tin #1621, 2026-11-14, phiên 48)

Bối cảnh: Claude giải thích mục 4 (Tin #1620) — danh sách từ GPT CONS-071 §VII, khớp điều kiện QĐ 313; không phải rào cấm người làm thử nghiệm (QĐ 275), chỉ là máy không tự quyết.

Nguyên văn Andy:
> *"ok"* (Tin #1621, trả lời "Andy trả lời duyệt 4 để ghi danh sách")

Quyết định (chỉ mục 4):
Máy **không tự**: (1) chọn Qwen 2B / 4B làm model chính · (2) chuyển Stage 1 chỉ vì có vài chục mẫu (phải qua cổng good enough trên gold) · (3) dùng gold 20–30 ảnh làm nghiệm thu cuối · (4) áp toàn bộ ngưỡng hồ sơ cũ cho data mới (chỉ phần đã chứng minh chuyển giao) · (5) tự khai báo lớp mới từ vết lạ (báo người) · (6) tự loại box dựa trên hồ sơ (Phần D) · (7) train RF-DETR mới khi chưa có README duyệt (QĐ 313).
Người vẫn được thử / đo / quyết qua README duyệt. Áp cho quy trình cold start (QĐ 315) và Stage 1–2. Mục 3 (vai trò Qwen) chưa trả lời; mục 5 chưa duyệt.
