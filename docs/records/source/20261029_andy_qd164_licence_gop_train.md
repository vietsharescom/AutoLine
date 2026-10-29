# Andy 2026-10-29 — chốt 2 điểm QĐ 164 · văn bản giấy phép Hydro do Kinectrics lưu · được gộp dữ liệu để train

Nguồn: chat phiên LVL 2026-10-29 (hàng đợi LVL #2225–#2228), lời Andy nguyên văn (giữ lỗi gõ) — chép từ `D:\LineVue_Label\docs\records\reports\LVL-RPT-041_20261028_BAN_GIAO_LVL_SANG_AUTOLINE\GOP_Y_SRS_AUTOLINE_20261029.md` §1 (sha256 trong COPY_MANIFEST); đối chiếu khớp dòng hàng đợi #2223–2225, #2226, #2227–2228 trong `D:\LineVue_Label\PROJECT_STATUS.md` (V1, đọc 2026-10-29). Andy giao phiên ALN làm theo góp ý: ALN #4 "đọc góp ý và chỉnh sửa lại".

## #2225 — QĐ 164, 2 điểm còn treo (tên `deposit` hay `overheating` · `other` có tính chỉ số chính không)
- Andy: "không. phải theo chuyên gia hydro định nghiễ"
- Claude (phiên LVL) hỏi lại cách hiểu: "(1) Tên + định nghĩa 7 lớp = đúng như Hydro (deposit giữ tên, nghĩa theo Hydro; không dùng 'overheating' làm lớp). (2) Chỉ số chính tính trên 7 lớp Hydro; `other` không phải lớp của chuyên gia Hydro → không tính chỉ số chính, chỉ báo riêng" → Andy chọn: **"Đúng cả hai"**

## #2226 — Văn bản giấy phép Hydro / Kinectrics
- Andy: "2. Kinectrics (A5 RPT-039) — có bản để kinetric lu7u"

## #2227–#2228 — Gộp dữ liệu để train (slide SL1 "Client data is never pooled")
- Andy (gửi 2 lần): "gộp được ghi vào. đang làm dự án. phải train có model chạy rồi sau này mới có khách mới ít data nhưng model phải làm việc được đã"

Cách hiểu của Claude (không phải lời Andy):
1. (#2225) Lớp = **nhãn gốc chuyên gia Hydro** trong `cable_*.json` (V0 2026-10-29, `categories` của cable_1 / 2 / 3 giống nhau): `broken strand` · `welded strand` · `bent strand` · `long scratch` · `crushed` · `spaced strand` · `deposit`; định nghĩa theo trang dữ liệu mở Hydro. Không có lớp `overheating`. Chỉ số chính = 7 lớp này; `other` báo riêng.
2. (#2226) Văn bản giấy phép **do Kinectrics lưu giữ**; dự án không có bản sao; bằng chứng = lời Andy (V1). Model train trên Hydro được giao Kinectrics (QĐ 161); vẫn ghi nguồn Hydro-Québec.
3. (#2227–#2228) **Được gộp** Hydro + LineVue + dataset ngoài để train **model nền** đủ tốt, dùng cho cả khách mới ít dữ liệu sau này — **lệch có chủ đích** so với slide SL1; nên gửi James câu hỏi để có xác nhận trong hồ sơ (không chờ).
