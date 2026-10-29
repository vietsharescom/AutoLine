# Andy 2026-10-29 — phiên AutoLine: nhập dữ liệu "all" · cho sửa tất cả · nhãn LineVue v1.5 chỉ cho dự án LineVue (→ QĐ 12)

Nguồn: chat phiên AutoLine 2026-10-29 (viết tại dự án, không chép), lời Andy nguyên văn (giữ lỗi gõ).

## Lời Andy
- Tin #14 (sau khi Claude đề xuất chép dataset về AutoLine thay vì đọc sang nguồn): "đưa về nhớ kiềm tra đủ không 9dể thiếu"
- Tin #15: "đồng ý làm riêng chủ động all"
- Tin #18 — trả lời câu hỏi Claude (ALN-RPT-002 §9b):
  - "AutoLine: cho Claude sửa tài liệu ngay không? Gồm sửa các lệch đã được LVL xác nhận (L1–L3, L6, M2–M4, M6, ALN-REF-009) và đưa bài học LVL §11b vào hệ thống (AIMS v1.4, SRS v1.2, kiến trúc v0.7, khối BH vào mẫu EXP / FID). Câu #2259 bỏ, không thêm vào nguồn." → **"Cho sửa tất cả (Recommended)"**
  - "Checkpoint RF-DETR của LVL (baseline A) được train trên nhãn v1.5 (QĐ 10 coi là sai). Chọn vai trò cho nó trong AutoLine (Y-01)" → **"nhãn linevue, tôi đã vẽ theo tiêu chuẩn của andy có mold deposit sai...và chỉ áp dụng cho dự án linevue. đó là lý do tôi phải tách autoline riêng và dùng chu6ản hydro only"**
  - Commit đầu AutoLine / cho LVL commit → "xem câu trả lời đâu " (chưa quyết)

## Cách hiểu của Claude (không phải lời Andy)
- #14 / #15: chép (không di chuyển) mọi nguồn có trên máy vào AutoLine + kiểm đủ sha256 từng tệp (ALN-DS-002…006, `models/`).
- #18 Y-01 → **QĐ 12:** mọi thứ dựa trên nhãn LineVue v1.5 (kể cả checkpoint RF-DETR baseline A của LVL-EXP-056) **chỉ thuộc dự án LineVue** — **không** làm nguồn nháp / nhánh dự phòng trong AutoLine; nhánh dự phòng = **người tự gán**; A chỉ còn là **số tham chiếu** ở N3 như QĐ 5 đã ghi (đo lại trên bộ kiểm vẽ mới). AutoLine dùng **chuẩn Hydro duy nhất** (QĐ 10).
- Commit: "xem câu trả lời đâu" = Andy chưa thấy đủ thông tin → **chưa commit**, báo lại danh sách thay đổi để Andy xem.
