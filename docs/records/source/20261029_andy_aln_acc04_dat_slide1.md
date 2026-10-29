# Andy 2026-10-29 — phiên AutoLine: duyệt sửa SRS ACC-04 "Đạt slide 1" (PA-011)

Nguồn: chat phiên AutoLine 2026-10-29 (viết tại dự án, không chép).

## Đề xuất Andy dán vào phiên AutoLine (tin #41, nguyên văn)
"Đề xuất sửa ACC-04 trong docs/iso/SRS.md (chờ Andy duyệt, sửa cùng đợt PA-001):
câu hiện tại có thể bị đọc là hạ chuẩn (cổng chạy là "đạt" dù luôn NO, người vẫn vẽ tay hết). Đổi thành:
ACC-04: "Đạt slide 1" = (a) cổng "Good enough?" chấm nháp trên gold theo ngưỡng ghi trước và đi đúng nhánh,
VÀ (b) báo riêng chất lượng nháp theo lớp (R@10, P, giờ người). (a) đạt mà (b) không đạt → ghi
"quy trình đạt, nguồn nháp chưa đạt", KHÔNG gọi là đạt mục tiêu dự án; mục tiêu dự án đo ở SRS-S1-004
(giờ người −20 %, không giảm recall). Ghi nguồn: lời Andy LVL #2302 + CONS-051 Phần 1."

## Lời Andy
- Tin #42 (sau khi Claude ALN nêu: nguồn "#2302" chưa có tệp ở LVL — đề nghị Andy duyệt ngay trong phiên AutoLine): **"ok"**

## Cách hiểu của Claude (không phải lời Andy)
- Duyệt câu ACC-04 mới; lời duyệt này là nguồn (thay "#2302" chưa có tệp ở LVL — grep V0 0 kết quả). "Ngưỡng ghi trước" = OPN-07, chốt trong FID.
