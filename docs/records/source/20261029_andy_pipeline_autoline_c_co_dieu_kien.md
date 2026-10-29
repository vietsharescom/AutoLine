# Andy 2026-10-29 — QĐ 164 chốt · giấy phép Hydro · gộp train · pipeline AutoLine = "C có điều kiện"

Lời Andy nguyên văn (chat phiên LVL, theo thứ tự):
- #2225 (QĐ 164, 2 điểm treo): "không. phải theo chuyên gia hydro định nghiễ" → Claude hỏi lại cách hiểu "(1) Tên + định nghĩa 7 lớp = đúng như Hydro (deposit giữ tên, nghĩa theo Hydro; không dùng 'overheating' làm lớp). (2) Chỉ số chính tính trên 7 lớp Hydro; `other` không phải lớp của chuyên gia Hydro → không tính chỉ số chính, chỉ báo riêng" → Andy: **"Đúng cả hai"**
- #2226 (văn bản giấy phép Hydro / Kinectrics): "2. Kinectrics (A5 RPT-039) — có bản để kinetric lu7u"
- #2227–#2228 (slide SL1-a "Client data is never pooled"): "gộp được ghi vào. đang làm dự án. phải train có model chạy rồi sau này mới có khách mới ít data nhưng model phải làm việc được đã" (gửi 2 lần)
- #2232: "tôi nhớ hôm qua chọn phương án b của claude cải tiến pipeline. check lại srs" → Claude: hồ sơ không ghi duyệt phương án pipeline; "B" ngày 28/10 = tách nhà AutoLine (RPT-038 §5.3)
- #2237: Claude hỏi "Duyệt pipeline nào cho AutoLine?" → Andy: "`D:\LineVue_Label\docs\records\consultations\LVL-CONS-051\DANH_GIA_PHAN_2.md` hay `D:\LineVue_Label\docs\records\consultations\LVL-CONS-051\pilot_phan2_v08.md`"
- #2238: Claude hỏi lại (tổng hợp 3 AI "C có điều kiện" hay riêng Pilot "C*") → Andy chọn: **"DANH_GIA_PHAN_2 — C có điều kiện (Recommended)"**

Cách hiểu của Claude (không phải lời Andy):
1. Bộ lớp = 7 lớp theo đúng định nghĩa chuyên gia Hydro-Québec; giữ `deposit` nghĩa Hydro, không có lớp `overheating`; chỉ số chính chỉ tính 7 lớp; `other` báo riêng.
2. Văn bản giấy phép Hydro do Kinectrics lưu giữ (dự án không có bản sao); dùng Hydro train model giao Kinectrics theo QĐ 161; vẫn ghi nguồn Hydro-Québec.
3. Được gộp Hydro + LineVue + dataset ngoài để train **model nền** dùng cho cả khách mới ít dữ liệu — lệch có chủ đích so với slide SL1-a.
4. Pipeline AutoLine = "C có điều kiện" theo `LVL-CONS-051/DANH_GIA_PHAN_2.md` §4 + "Tổng hợp Bổ sung 1": giữ khung 3 slide James; zero-shot chạy thật ở cold start; model nền (B2) làm nguồn nháp Stage 0 chỉ khi qua cổng LineVue, có nhánh dự phòng; thứ tự thử B2 → B4 → B3 → B1; thứ tự làm: chấm lại + khoá VALID v2 theo Hydro → đo lại A → zero-shot Qwen / GPT → thí nghiệm phân xử vẽ tay / A / C (giờ người −20 %, không giảm recall lớp trọng yếu) → P7.
