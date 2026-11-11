# QĐ 250 — Cập nhật phân tích vào báo cáo, cập nhật luật (gỡ chặn hậu xử lý), chạy lại thử nghiệm ngay
Ngày: 2026-11-12 (giờ Andy UTC−5) | Nguồn: tin nhắn Andy trong phiên Claude Code

## Lời Andy nguyên văn
Andy hỏi: "vì sao kết quả lại không tốt? có phải là claude đã sai ở code hay đã chặn restric đâu đó? hay là dataset vào chọn bị sai. kiềm tra báo cáo"
Claude trả lời: hậu xử lý B0 làm mất 43–60 % vết RF đã thấy (EXP-046A: NMS IoMin · gate cả ảnh · top-7 · U2); thước thiếu 22 % (EXP-045); lô 5 ảnh quá nhỏ; đề xuất chạy bỏ 3 chặn.
Andy: "cập nhật vào báo cáo phân tích và cập nhật rule, chạy thử nghiệm lại ngay"

## Quyết định
- Ghi phân tích vào ALN-RPT-038 (§9) + xuất lại Word.
- Luật hậu xử lý thử nghiệm (KHÔNG sửa `configs/stage1_nhap.yaml` — đổi vận hành cần QĐ riêng khi có số): NMS và U2 dùng IoU ≥ 0,5 thay IoMin ("chứa ≠ trùng") · bỏ gate cả ảnh · bỏ / giữ top-7 · bỏ / giữ gộp vết dài — ghi trong `experiments/ALN-EXP-092_*/luat_hau_xu_ly.yaml`.
- Chạy EXP-092 ngay (ngoại lệ QĐ 109 như QĐ 237 / 239–249: chạy trước, README sau) trên pilot OOF + Q4 (dự đoán đã lưu), so B0 · chỉ RF · các biến thể gỡ chặn (có / không GPT). 0 USD, không gọi GPT, không train, không E3.
