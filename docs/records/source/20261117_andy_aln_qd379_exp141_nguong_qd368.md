# QĐ 379 — EXP-141 X141: cờ "là lỗi" hiện theo ngưỡng good / anomaly (QĐ 368, theo lớp) thay vì cạnh ≥ 88 (Andy Tin #2318, 2026-11-17, phiên 62)

Bối cảnh: Andy mở trang B10 (`runs/ALN-EXP-141/review/duyet.html`, cờ theo QĐ 372 cạnh ≥ 88 → 51 / 138 cờ đỏ), thấy máy gắn cờ nhiều scratch nhỏ.

Nguyên văn Andy:
> *"qua link này duyet.html tôi thấy autoline đang dùng ngưỡng khó của lần thử nghiệm trước tối qua. và đã detect nhiều scratch nhỏ. 2. nhưng test tối hôm qua tôi đã thử nghiệm trên bộ data good và anomally thì jame họ không yêu cầu cao. và sau test có 1 ngưỡng yêu cầu thấp hơn ngưỡng đề cầp ý 1. Tôi muốn test theo ngưỡng của ý 2"* (Tin #2318)
> Trả lời câu hỏi chọn A (≥ 150) / B (p90 good theo lớp): *"tôi không nhớ chi tiết loại nào. chỉ biết là thử nghiệm good/ anomaly thì phát hiện jame chấp nhận ngưỡng threshold cao hơn. nhưng họ chỉ xác nhận bằng cảm tính. cladue và andy phải đi tìm ngưỡng đó."*

## Quyết định (Claude tra hồ sơ, theo đúng quy tắc Andy đã chốt ở QĐ 368)
1. Ngưỡng "ý 2" = **QĐ 368** (Andy Tin #2077 "ngưỡng phù hợp đại đa số good"): p90 "vết lớn nhất / ảnh" trong good, theo lớp, EXP-140 v0.5 (917 ảnh) — `d_canh` **SCRATCH 331,55 · ABRASION 150,98 · DEPOSIT 84,03** (`runs/ALN-EXP-140/ket_qua_v5.json`, sha 680c9912c8f2). UNCERTAIN → 84,03 (thấp nhất, để người vẫn xem).
2. Ghi vào `configs/chuan_v02_khoa.yaml` mục **`buoc_2_la_loi_qd368`** — số QĐ 372 (≥ 88) **giữ nguyên**, không xoá. `ap_chuan.la_loi(..., ban="qd368", lop)` đọc từ YAML.
3. EXP-141 X141: trang B10 hiện cờ theo QĐ 368; máy lưu song song cờ ≥ 88 (`may_X141.json` `co_qd372_88`) → sau khi Andy chấm, bảng §4 báo **cả hai ngưỡng** trên cùng nhãn Andy (0 công thêm). Chỉ dựng lại B6–B8 + trang; B1–B5 (box, mask, số đo) không đổi.
3b. **[Andy Tin #2323 "tại sao ngưỡng technical spec mới vẫn không thay đổi"]** — YAML dòng `nguong: 88` vẫn đứng đầu, còn công tắc chọn bản nằm trong code (`BAN_CO`) → nhìn YAML không biết máy dùng bản nào. Sửa: công tắc **`buoc_2_dang_dung: qd368`** đặt ở đầu mục bước 2 trong `chuan_v02_khoa.yaml`; `ap_chuan.ban_dang_dung()` đọc, `chay_x141.py` không còn đặt bản trong code; test `test_ban_dang_dung_doc_tu_yaml_qd379`. Lượt `run-20261118t001842z-fdfb22` (`goi_lai`): kết quả y hệt (12 cờ đỏ), hash B1–B5 không đổi.
4. Chưa đổi chuẩn khoá: chọn ngưỡng nào làm chuẩn chung → QĐ sau, khi có số Andy chấm X141.

Giới hạn: RPT-049 §6 — với SCRATCH / ABRASION ngưỡng này **không tách** ảnh good ↔ anomaly (AUC 0,50 / 0,47); nó chỉ phản ánh "vết cỡ này khách vẫn để ở thư mục good".
