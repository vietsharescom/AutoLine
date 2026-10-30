# Andy 2026-10-29 — phiên AutoLine: đồng ý bổ sung kế hoạch E2 (Tin #128 mục A + B) (→ QĐ 22)

Nguồn: chat phiên AutoLine 2026-10-29 (viết tại dự án, không chép), lời Andy nguyên văn.

## Lời Andy
- Tin #128 (hỏi): "theo kế hoạch ban đầu sau thử nghiệm này theo kế hoạch E2 · Thước đo + gold (đường găng) đã làm đến đâu, cập nhật. và có thữ nghiệm hay việc nào phát sinh cần làm andy đồng ý thì bổ sung vào. nêu chưa cần thì ghi note lại làm sau."
- Tin #135 (trả lời): "Tin #128 đồng ý a, b"

## Nội dung Claude đề xuất ở Tin #128 (Andy đồng ý)
**A — làm sau (ghi VIỆC MỞ):** CT-016 so F0 với F2 bằng train trên Hydro (không làm chỉ số phủ box bổ sung) · CT-017 giữ 1 cáp làm test, mức tổng, sau model đầu tiên · CT-018 xem lại vùng đệm ±15 khung sau FID-001 · CT-019 tập LineVue "sạch đã xác nhận" (FID-002 / EXP-004).

**B — đưa vào kế hoạch ngay:**
- **B1** EXP-001 chỉ thu gọn khung **LineVue** (giảm công Andy vẽ, giữ 100 % clip anomaly); Hydro train đủ khung, cân trọng số theo nhóm.
- **B2** Giữ **holdout Hydro** (khoá trước, chấm một lần cuối dự án, **chỉ báo số tổng**) + **5-fold theo cụm** cho phần phát triển (giữ QĐ 15, làm rõ cách dùng sau EXP-010 R3).
- **B3** **FID-002 đi song song**, không chờ EXP-011 (Andy có thể vẽ hết 2 video holdout nếu EXP-011 chưa xong).
- **B4** EXP-004 thêm **nhánh "model chỉ train Hydro"**; checkpoint: train ngắn sau FID-005 / 006 (nhập checkpoint Hydro LVL chỉ khi Andy cho riêng).

## Cách hiểu của Claude (không phải lời Andy)
- "a, b" = mục A và mục B của Tin #128, B theo đúng phương án Claude đề xuất (B2 = giữ holdout; B4 = train ngắn).
