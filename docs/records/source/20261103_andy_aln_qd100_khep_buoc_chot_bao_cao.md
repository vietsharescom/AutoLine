# Andy 2026-11-03 — QĐ 100: mỗi bước xong phải chốt báo cáo + kết quả cuối; không đạt → đề xuất hướng mới; rồi sang bước sau

Nguồn: chat phiên AutoLine 2026-11-03 (phiên 17, hàng đợi #813–#814). Lời Andy nguyên văn:

> **#813:** "trong lưu đồ thì các bước trên đã cập nhật vào chưa? · C1 Model: GPT-6.1 Sol Bước 6 · VLM tìm vết = E1 đã xong chốt lại? phần này E1 phần Hydro 226 khung + ~40 khung sạch (tách đã xem  và E1 phần LineVue GPT chạy trên 25 ảnh pilot (đã cắt dải cáp) → chấm với 82 box Andy · trần chi phí E1  đã xong chưa"
> **#814:** "từng bước xong phải chốt lại báo cáo và kết quả cuối cùng . không đạt tìm hướng mới đề xuất. và tiếp tục qua bước sau"

Bối cảnh: Claude trả lời #813 — bước 6 đã khép (QĐ 99, EXP-019 DONE, RPT-013 v1.2 DONE) nhưng **lưu đồ FINAL `BO_CHOT/luu_do_stage_0_1_2*.html` chưa cập nhật** (ô bước 6 còn "ĐANG CHUẨN BỊ", C1 "E1 đang chuẩn bị (QĐ 91)"), `pipeline_map.yaml` dòng `thieu` cũ, 10 việc tiếp chưa vào backlog.

Cách hiểu của Claude (không phải lời Andy):
- Luật chung → AIMS_MANUAL §14.0 **L9 Khép bước**: xong bước → cùng lượt chốt báo cáo + kết quả cuối (ĐẠT / KHÔNG ĐẠT / MỘT PHẦN) → không đạt thì mục "hướng mới đề xuất" vào backlog → cập nhật lưu đồ FINAL + pipeline + bảng kết quả + sổ cái → báo bước kế.
- Áp ngay cho bước 6: kết quả cuối = **MỘT PHẦN / không đạt làm nháp đủ** (RPT-013 v1.2); hướng mới = dừng sửa prompt · vết mảnh / spaced → detector học nhãn đã duyệt · chọn nháp bằng giờ công E3 · (đề xuất) thước ghép tâm phụ; bước kế = bước 8 / Gate 2 (E2 / E3).
- "Tiếp tục qua bước sau" không bỏ cổng duyệt: việc tiêu tiền / đổi quyết định / commit vẫn hỏi Andy trước (CLAUDE.md điều 4).
