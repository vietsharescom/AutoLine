# QĐ 334 — Kiến trúc vận hành pilot (RF-DETR → Feature Engine → Spec → GPT + class card → Andy → Verified Spec Data → RF-DETR training → Gold) + thứ tự sau EXP-134 (Andy Tin #1733–#1735, 2026-11-15, phiên 51)

Bối cảnh: Andy Tin #1733 dán luồng pilot: *Ảnh gốc → RF-DETR → Candidate Box → Python Feature Engine → Technical Specification → GPT Zero-shot + Class Card → Andy / Expert Review → Verified Specification Data → RF-DETR Training* và hỏi *"check lại kiến trúc là gì? có khác gì pilot đề xuất"*. Claude so với lưu đồ v1.5: pilot = bản rút gọn cùng hướng, thiếu ô kiểm độc lập (Gold). Tin #1734: *"xong EXP 134 là đến gì? có quay về kế hoạch chính là gì"*.

Nguyên văn Andy:
> *"OK"* (Tin #1735 — đồng ý đề xuất Claude Tin #1733 / #1734)

Quyết định:
1. **Kiến trúc vận hành pilot** = luồng Andy dán **+ ô cuối "Independent Validation (Gold)"** (Gold không train, QĐ 322). Lưu đồ kiến trúc v1.5 giữ làm **kiến trúc đích**; phần đích chưa có trong pilot (pixel candidate · GPT Discovery · Candidate Store · Decision Policy · DINOv2 · K0) chỉ thêm khi EXP chứng minh giá trị (QĐ 333).
2. Trong pilot GPT **được thấy số đo / đặc tả** (FID-026 "cấu hình B") — chấp nhận: mục tiêu là gọi tên đúng hơn nhờ số đo.
3. **EXP-134** thiết kế theo pilot: pilot 23 ảnh + Q4 30 ảnh (box Andy; nháp B từ dự đoán RF OOF đã lưu; không E3 / `_09` / `_14`) · A0 = ảnh + 7 box nháp B + class card · A1 = A0 + đặc tính pixel / đặc tả từng box.
4. **Thứ tự:** EXP-134 **song song** FID-000 v1.0 (T36) + V4 Bước 0 (EXP-113, T01 / T02). Sau EXP-134: ĐẠT → T20 EXP-112 A/B công người (+ QĐ PREFILL lớp đạt) · ĐẠT nhờ số đo → T04 FID-024 + EXP-110 · KHÔNG ĐẠT → Stage 1 giữ nháp B + người chọn lớp, dồn vào đặc tả / Feature Engine; rồi EXP-133 (Discovery). Đường găng: V4 → Gold `_14` (T35) → FID-000 v1.0 → T20 → T21 FID-027 → T23 EXP-129 → chấm Gold (T27).
