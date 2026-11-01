# Andy 2026-11-01 — QĐ 58: duyệt ALN-CONS-028 v0.6 (bảng F01–F32) + D-A + D-B

Nguồn: chat phiên AutoLine 2026-11-01 (phiên 8, hàng đợi #361), lời Andy nguyên văn: **"đồng ý gpt claude trên"**

Ngay trước đó (Tin #360) Claude trình đề xuất giải pháp của GPT (§2.8 CONS-028) và hỏi:
- **D-A** — người duyệt có được **thêm vết mà mọi đề xuất bỏ sót** bằng thao tác tối thiểu (điểm / box-hỗ trợ, không vẽ lại cả ảnh) không? Khuyến nghị: có.
- **D-B** — có cho làm **benchmark vẽ tay ~10 ảnh** (chỉ đo giờ, nhãn không vào train) không? Khuyến nghị: có.
- Kèm: "Andy trả lời ví dụ 'D-A có, D-B có, duyệt CONS-028' → Claude ghi QĐ 58, CONS-028 APPROVED, bắt đầu đợt 0."

Cách hiểu của Claude (không phải lời Andy):
1. "đồng ý gpt claude trên" = đồng ý đề xuất của GPT và khuyến nghị của Claude ở Tin #360: **D-A có** · **D-B có** · **duyệt ALN-CONS-028 v0.6** làm bảng chốt.
2. Từ đây **bảng F §4 của ALN-CONS-028 là nguồn duy nhất để thực hiện**; ALN-CONS-024 / 026 / 027 → DONE (hồ sơ quá trình). Đổi dòng F nào → phải có QĐ mới.
3. D-B là **ngoại lệ có chủ đích** của QĐ 57 ("không vẽ lại"): chỉ ~10 ảnh, chỉ đo giờ, nhãn không vào train, không làm thước.
4. Không bao gồm: duyệt các FID mới (FID-014 v0.2, FID-000 v0.7, FID-007 v1.3, FID-003 v1.3, ALN-FID-002 v0.3, FID-011…) — mỗi FID vẫn qua Andy duyệt khi viết (CONS-028 §4 mục H); không bao gồm commit / push.
