# Andy 2026-10-29 — phiên AutoLine: CVAT riêng cho AutoLine (→ QĐ 13)

Nguồn: chat phiên AutoLine 2026-10-29 (viết tại dự án, không chép), lời Andy nguyên văn.

## Bối cảnh
Claude ALN (tin #25, câu thắc mắc 3): "CVAT: biến đăng nhập hiện tên `LVL_CVAT_*`. Khi chép code, em sẽ cho đọc `ALN_CVAT_*` và dùng `LVL_CVAT_*` nếu chưa có. Andy có muốn tạo tài khoản / project CVAT riêng cho AutoLine không?"

## Lời Andy
- Tin #29: "3. tạo riêng cho autoline cvat"

- Tin #30 (trả lời câu thắc mắc 4 tin #25: "SAM 3 đã chép về (Andy chọn "all"), nên OPN-04 coi như đóng. Em sẽ ghi việc đóng này vào SRS khi sửa lần tới."): "4. ok"

## Cách hiểu của Claude (không phải lời Andy)
- Tin #30 → **đóng OPN-04**: SAM 3 dùng bản chép `models/sam3/` (SRS §6).
- AutoLine dùng **CVAT tách khỏi LVL**: tổ chức (organization) + project riêng trên CVAT của máy (`http://localhost:8080`, đang chạy — V0 2026-10-29), thông tin đăng nhập riêng qua biến môi trường **`ALN_CVAT_HOST / USER / PASS / ORG`** do Andy đặt (Claude không đọc / ghi mật khẩu). Không đụng task LVL 40–47 (nhãn v1.5).
- Code `cvat_client` (đợt 3c, A5) đọc `ALN_CVAT_*`; **bỏ dự phòng `LVL_CVAT_*`** (đề xuất M8 cũ) để không lỡ ghi vào CVAT của LVL. Tag ảnh `aln_checklist`.
- Tạo org / project bằng code chỉ sau FID A5 được duyệt; trước đó Andy tạo tay trong giao diện CVAT nếu cần.
