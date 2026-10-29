# Andy 2026-10-29 — phiên AutoLine: bỏ lớp `other`, chỉ 7 lớp Hydro (→ QĐ 18, thay phần "+ other" của QĐ 164 / QĐ 2)

Nguồn: chat phiên AutoLine 2026-10-29 (viết tại dự án, không chép), lời Andy nguyên văn.

## Lời Andy
- Tin #38: "không đưa mold hay discolation...chỉ chuẩn hydro"
- Tin #52: "commit . Lớp other: (a) bỏ / (b) giữ không tính. kiểm tra lại hydro có 7 clases và có other không? thực tế co nhiều lớp nhò như discloration shawow...nhưng đã theo chuẩn thì bám vào hydro"

## Kiểm (V0, Claude ALN 2026-10-29, bản đã nhập `data/raw/cableinspect_ad/`)
- `categories` của `cable_1.json` / `cable_2.json` / `cable_3.json`: **đúng 7 lớp** — broken strand · welded strand · bent strand · long scratch · crushed · spaced strand · deposit; **không có `other`**; nhãn chỉ dùng `category_id` 1–7.
- `attributes` mỗi box: `anomaly_id` · `gradation` · `rotation`; `gradation` có 7 giá trị: light 2.202 · important 794 · extracted 359 · partial 212 · deep 115 · complete 102 · superficial 80.
- Bảng S1 bài báo (ALN-REF-007): không có discoloration / shadow / corrosion / mold / other.

## Cách hiểu của Claude (không phải lời Andy)
- Chọn **(a) bỏ `other`**: bộ lớp AutoLine = **đúng 7 lớp Hydro**, không thêm lớp nào. Vết ngoài 7 lớp (discoloration, shadow, corrosion, mold…) **không vẽ, không tính, không train**; ảnh chỉ có vết ngoài 7 lớp = **không có lỗi theo chuẩn Hydro**. Nhãn dataset ngoài chỉ giữ phần quy được về 7 lớp (vẽ lại theo S1); phần khác bỏ.
- Đổi nội dung SRS đã duyệt (DATA-001 / 007, S1-005) theo lời Andy → SRS v3.0 APPROVED (lời Andy là duyệt).
