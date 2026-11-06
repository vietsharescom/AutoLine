# Andy 2026-11-05 — QĐ 142: số chính so box thẳng (AABB) theo chuẩn Hydro + quy ước chung; OBB chỉ số phụ

Nguồn: chat phiên AutoLine 2026-11-05 (phiên 23, giờ Andy UTC−5).
Andy hỏi (nguyên văn): *"về box xoay tôi vẽ thường bó sát defect. tuy nhiên hydro họ xoay cũng ít vài độ. không biết là họ đã có kinh nghiệm việc này nên cồ tình không xoay. và model khi detect xoay box và vuông box cái nào chính xác và thông dụng hơn"*.
Claude trả lời bằng số đo (V0): Hydro 173 / 3.864 box xoay (4,5 %; trung vị góc 2,8°, p90 16,5°; long scratch 17 %, crushed 8 %, lớp khác 0–3 %) — pilot Andy 19 / 82 (23 %; trung vị 12,3°, p90 17,4°); box thẳng là chuẩn thông dụng (COCO / YOLO / DETR / RF-DETR chỉ ra box thẳng; SAM 3 nhận box thẳng); OBB khó học (góc, tuần hoàn) và so box thẳng của model với box xoay của người làm thiệt model. Đề xuất: số chính so box thẳng ↔ AABB của box người vẽ, OBB chỉ số phụ.
Ghi thêm sau khi vẽ hình (cùng lượt, V0): theo lớp hai bên gần nhau hơn — long scratch Hydro 17,5 % / Andy 20 %; chênh tổng chủ yếu do cơ cấu lớp + deposit Andy 5 / 9.
Lời Andy (nguyên văn): **"đồng ý theo chuẩn hydro và quy ước chung"**.

**Nội dung QĐ 142:**
1. **Số chính** mọi phép chấm box (R / P @ IoU 0,5 …) = **box thẳng ↔ box thẳng**: box xoay người vẽ quy về hộp thẳng bao ngoài (AABB — trường `bbox` hiện có); dự đoán OBB (nếu có) cũng quy về AABB. `score.py` hiện làm đúng như vậy — không đổi số cũ.
2. **OBB / IoU đa giác = số phụ** (mô tả); không là điều kiện chạy EXP-030 v0.4 (§9.3 câu 1 chuyển thành tuỳ chọn).
3. Quy ước vẽ giữ **FID-014 §3.14 Q2 (QĐ 133)**: mặc định box thẳng như Hydro, chỉ xoay khi vết xiên rõ — không đổi.
