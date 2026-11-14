# QĐ 277 — Duyệt kế hoạch chuẩn ALN-RPT-046 v1.4 + D1–D11 / E1–E9 theo cột "Claude khuyên" (Andy Tin #1388, 2026-11-13, phiên 45)

Bối cảnh: Claude trình [ALN-RPT-046_KE_HOACH_CHUAN_v1.4](../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/ALN-RPT-046_KE_HOACH_CHUAN_v1.4.md) (khung GPT, nội dung RPT-046 v1.3) và giải thích (Tin #1387): "duyệt" = phê duyệt kế hoạch v1.4 làm kế hoạch điều hành + đồng ý toàn bộ cột "Claude khuyên" ở §11 (D1–D11 · E1–E9); không bao gồm chạy thử nghiệm chưa có README duyệt, đổi pipeline vận hành, train lại RF.

Nguyên văn Andy:
> *"đồng ý duyệt. và chuẩn bị qua phiên mới code. việc ưu tiên trong phiên mới theo trình từ file nào … KE_HOACH_CHUAN_v1.4.docx hay … v1.3.docx"* (Tin #1388)

Quyết định:
1. **ALN-RPT-046 v1.4 (kế hoạch chuẩn) APPROVED** — kế hoạch điều hành cho đặc tính kỹ thuật + quy chuẩn vẽ box; thay ALN-RPT-045 phần tương ứng (RPT-045 giữ lịch sử).
2. **D1–D11 + E1–E9 = theo cột "Claude khuyên"** (§11): kiến trúc B, LineVue trước · đo chung, ngưỡng riêng · Hydro hồ sơ riêng + khởi tạo RF · cây lớp nhiều tầng · scratch vòng đầu, lớp khác khảo sát song song · đặc tính vào train RF chỉ khi FINAL + kiểm chứng (khuyến nghị) · thước cuối = công người / ảnh · D8: bóng / loá / đổi màu = cờ không tính lỗi, chấm đen đo tách deposit / cảnh báo · D9: người thứ 2 độc lập, Andy 2 lần chỉ intra-rater · D10: REF-018 V2 ngừng thêm ngưỡng, dựng V3 3 phần · D11: không gửi Grok vòng 2 · E1–E9 (box cũ không là GT hình học · quy chuẩn = số + ảnh mẫu + mục đích · tách tight_box / review_roi / instance · **0,5 sợi QĐ 164 không còn là luật bắt buộc cho người hay luật nối duy nhất của máy** · kiểm vùng dày trước khi tăng query · Hydro hình học chỉ sau audit · lớp cha / uncertain · VLM chỉ gợi ý · người thứ 2 khi có thể).
3. Thay phần liên quan của QĐ cũ (QĐ 275 cách làm): QĐ 164 (khe 0,5 sợi) → chỉ là một nhánh thử M0 / M1 trong V11; QĐ 262 (BANG_CHINH V2 là bảng chính) → REF-018 V3 (V2); QĐ 259 (thứ tự deposit trước) → D5; QĐ 18 phần "không vẽ / không tính" bóng / đổi màu → cờ / thuộc tính (D8), vẫn không tính lỗi, không train.
4. **Thứ tự phiên mới:** theo **ALN-RPT-046_KE_HOACH_CHUAN_v1.4** §4 — V1 → V2 → V3 (làm ngay, không phải thử nghiệm) → README V4 (EXP-A quy chuẩn vẽ box) trình Andy duyệt (QĐ 109).
5. Ngoài phạm vi: chạy thử nghiệm chưa có README duyệt · đổi pipeline vận hành · train lại RF.
