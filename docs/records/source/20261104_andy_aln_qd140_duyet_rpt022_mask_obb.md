# Andy 2026-11-04 — QĐ 140: duyệt ALN-RPT-022 (mask / OBB — kế hoạch cuối để đi tiếp code)

Nguồn: chat phiên AutoLine 2026-11-04 (phiên 22, giờ Andy UTC−5). Claude trình [ALN-RPT-022](../reports/ALN-RPT-022_20261104_MASK_OBB_KE_HOACH_CUOI/README.md) v1.0 với §7 bốn câu: (1) duyệt hướng U1 thăm dò trên pilot + Q4, không đọc gold E3, và cho Claude viết FID-008 · (2) gửi James câu A / B · (3) 4 nhánh A / B / C / D, cấu hình chính D vs B, +0,10 là mức triển vọng, không là cổng · (4) EXP-030 chạy sau EXP-029.
Lời Andy (nguyên văn): **"duyệt docs/records/reports/ALN-RPT-022_20261104_MASK_OBB_KE_HOACH_CUOI/README.md"**.

**Nội dung QĐ 140:**
1. ALN-RPT-022 **v1.0 APPROVED** — hướng mask của AutoLine: **U1** (mask trung gian → OBB / box gọn) trước · **U2** (mask pixel giao khách) chờ James · **U3** (ALN-178) và **vùng bất thường "đổ nước"** (ALN-179) thí nghiệm riêng.
2. Claude **được viết FID-008** (box → mask → OBB: crop / phóng, OBB robust 3 trạng thái, gộp box cùng trục, metadata) + bổ sung FID-000 N12 (IoU đa giác, centerline δ 1 / 2 / 3 px, bootstrap theo lượt quay) — DRAFT, Andy duyệt từng tài liệu trước khi code chạy thật (QĐ 109).
3. EXP-030 v0.4 = **thăm dò** trên pilot (OOF) + Q4, **không đọc gold E3**; 4 nhánh A thô · B gộp hình học · C SAM 3 cả ảnh · D SAM 3 crop / phóng; cấu hình chính **D vs B**; +0,10 R @ 0,5 tuyệt đối = mức "có triển vọng", **không phải cổng**. README v0.4 vẫn phải Andy duyệt riêng (QĐ 109) trước khi chạy. Chạy **sau** EXP-029 (GPU).
4. Câu (2) gửi James câu A / B: Andy duyệt **khuyến nghị gửi**; việc gửi ra ngoài do **Andy** làm (Claude không gửi). Câu tiếng Anh ở RPT-022 §4.
