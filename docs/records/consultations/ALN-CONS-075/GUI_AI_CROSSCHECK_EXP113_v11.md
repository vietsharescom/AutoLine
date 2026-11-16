# Phiếu cross-check README ALN-EXP-113 v1.1 (Pixel GT Specification + Bước B2) — gửi Copilot / Grok / GPT
Ngày: 2026-11-16 | Người gửi: Andy Phan | Soạn: Claude AutoLine | Gốc: QĐ 296 (v1.0 APPROVED) · QĐ 351 / 352 / 353 / 354 · CONS-075 v1.0
**Cách gửi:** dán phiếu này + đính kèm tệp `experiments/ALN-EXP-113_20261113_EXP_A_QUY_CHUAN_VE_BOX/README.md` (bản hiện tại, có dòng lịch sử "v1.1 DRAFT (đồng bộ QĐ 353 / 354)"). AI đã tư vấn CONS-075 → không cần REF-013.

## 1. Bối cảnh ngắn
- AutoLine = pipeline tự gán nhãn lỗi cáp điện cao thế; máy điền sẵn box + lớp + mask, người chỉ xác nhận / sửa. Mục tiêu = giảm công người gán nhãn.
- **EXP-113 v1.0 (APPROVED, chưa chạy)** = thử nghiệm quy chuẩn vẽ box: Andy (người 1) và Claude (người 2, vẽ mù) cùng vẽ 30 ROI pilot → phân tích bất đồng → spec v0.2 → xác nhận ~100 ROI ở video khác. Tiêu chí PASS (1)–(4) §3.5. Chi phí 0 USD.
- **v1.1 DRAFT (cần kiểm)** thêm 2 phần theo QĐ 351 (GT = pixel đo + Technical Specification + người verify; máy được đề xuất trước):
  - **§2.13 Pixel GT Specification** (a)–(g): nguyên tắc · máy đề xuất trước · trạng thái pixel engine · bảng "pixel thuộc lỗi" 8 lớp · Gold protocol (làm ở T35, không trong pilot) · mã tập · `nguon_box`.
  - **Bước B2** (§3.1): ≥ 48 giờ sau lượt mù B, Andy làm lại **cùng 30 ROI** ở chế độ verify (thấy đề xuất máy) → đo **neo** (% theo máy khi lượt mù khác máy) · giây / ROI · vết người thêm · `NO_VALID_MASK`. B2 **không** tính vào PASS. Cờ neo cao nếu > 0,30 (TẠM).
- Hợp đồng chỉ số liên quan (đã sửa sau cross-check, chờ duyệt): **FID-000 v1.0 §3.16** — M4 Gold máy đề xuất = `machine_assisted`, provenance đề xuất · M5 tổ hợp cờ + 4 điều kiện B4 · M6 recall theo nguồn box (`may_de_xuat` / `nguoi_them`) · M7 mask coverage trước, chất lượng có điều kiện trên RP, chỉ số skeleton cho SCRATCH (định nghĩa ở README T47). **FID-002 v0.7** — vai tập theo video (TR-LV · CA-LV-old · VA-LV-e3 / q4 là tập con chặn train · TG-LV-v1 hạn chế).
- Dữ liệu thực: chỉ 15 video phát triển; Andy là người vẽ duy nhất; chưa có chuyên gia thứ 3; mask SCRATCH chưa có cách tốt (SAM 3 IoU 0,22).

## 2. Phần cần kiểm
§2.13 · §3.1 Bước B2 · §3.5 "Báo kèm v1.1" · §4 chế độ verify · §5 câu 5–7. Phần v1.0 (§2.1–§2.12, §3 còn lại) chỉ kiểm khi mâu thuẫn với v1.1.

## 3. Câu hỏi
1. **Nhất quán:** §2.13 có chỗ nào trái FID-000 v1.0 §3.16 (M4–M7) hoặc FID-002 v0.7 (vai tập) không? Nêu mục.
2. **Thiết kế B2 — đo neo trên cùng người, cùng ROI:** Andy đã vẽ mù 30 ROI ở B; ≥ 48 giờ sau làm B2 trên chính 30 ROI đó. Trí nhớ lượt B có làm **đánh giá thấp** neo không (Andy nhớ nhãn mình)? 48 giờ có đủ? Có thiết kế tốt hơn trong giới hạn 1 người (vd chia ROI, đảo thứ tự, thêm ROI chưa xem)?
3. **Chỉ số neo:** "trên candidate lượt B khác máy, % lượt B2 theo máy" — định nghĩa đã đủ để code không mơ hồ chưa (ghép candidate B ↔ máy ↔ B2 thế nào; lớp vs vị trí vs biên)? Ngưỡng cờ 0,30 có căn cứ gì tốt hơn?
4. **Nguồn đề xuất B2** = RF 1 lớp `p23_hydro1` (train Hydro) + khối pixel / SAM 3 + bộ gọi lớp EXP-137 / 138 (có học trên ảnh LineVue phát triển). ROI B2 lấy từ cùng video phát triển → nguồn đề xuất **không** model-unseen với ROI. Với mục đích đo neo / tốc độ (không phải Gold), điều này chấp nhận được không? Có làm số neo lệch theo hướng nào?
5. **Bảng (d) "pixel thuộc lỗi" theo lớp:** định nghĩa từng lớp (đơn vị bề rộng sợi · không tính là lỗi · nguồn đề xuất · gọi lớp) có lỗ hổng / chồng lấn nào (đặc biệt LONG_SCRATCH ↔ ABRASION · CRUSHED ↔ vùng tối · BENT ↔ SPACED)? Số trong bảng phần lớn từ Hydro, EXPLORATORY — có nên ghi rõ hơn?
6. **Tiêu chí PASS v1.0 với người 2 = Claude:** positive agreement ≥ 0,80 · instance ≥ 85 % · kappa ≥ 0,70 (lớp ≥ 10 vết) · median IoU ≥ 0,70 (Andy ↔ Andy). Với 30 ROI + ~100 ROI xác nhận, 15 video, bootstrap theo video — tiêu chí có đo được điều cần đo (độ rõ quy chuẩn) không? Có nên đổi theo FID-000 M11 (mức EXPLORATORY / PRELIMINARY)?
7. **Phạm vi:** EXP-113 vốn là quy chuẩn **vẽ box**; v1.1 thêm Pixel GT Spec (mask / vùng pixel). Nên giữ chung một README hay tách Pixel GT Spec sang tài liệu / EXP riêng (T47 / EXP-139)? Rủi ro mỗi cách.
8. **Trang vẽ chế độ verify (§4):** danh sách unit test có thiếu ca quan trọng nào (rò đề xuất sang chế độ mù · ghi đè bản đầu · `NO_VALID_MASK` thành NON_DEFECT · thiếu `nguon_box`)?

## 4. Cách trả lời
Mỗi câu: **Đồng ý / Sửa / Phản đối** + lý do + mục README bị ảnh hưởng. Cuối bài: bảng **P0** (sửa trước khi duyệt) / **P1** (nên sửa) / **P2** (để sau). Ghi rõ chỗ nào là ý kiến (không có số). Nếu tệp đính kèm thiếu mục nào phiếu nhắc → nói rõ, không đoán.
