# QĐ 246 — Claude dùng chính bộ luật (EXP-086) duyệt từng box GPT: giữ / gạch / sửa — đo có giảm box rác, có hiệu chỉnh GPT không
Ngày: 2026-11-12 (giờ Andy UTC−5) | Nguồn: tin nhắn Andy trong phiên Claude Code

## Lời Andy nguyên văn
"Dùng chính rule đã đang áp dụng lên cho gpt đánh giá kết quả có làm giảm box rác hay giúp hiệu chỉnh kết quả của gpt hay không?"

## Quyết định
- Làm ngay EXP-088 (ngoại lệ QĐ 109 như QĐ 237 / 239–245: chạy trước, README sau).
- Claude nhìn ảnh có vẽ box GPT (đánh số), áp 10 luật [EXP-086 luat_ap_dung.md](../../../experiments/ALN-EXP-086_20261112_CLAUDE_NHIN_ANH_AP_DAC_TINH/luat_ap_dung.md) (bản gốc, không phải v2 đã thất bại ở EXP-087), quyết từng box: GIỮ · GẠCH · SỬA toạ độ.
- 5 ảnh Q4 có GPT v2.3 lượt 0, Claude chưa xem nhãn; ảnh chỉ vẽ box GPT. Quyết định khoá sha trước khi chấm. So GPT trước / sau duyệt, B0 trước / sau, chỉ RF. Không API mới, không train, không E3, 0 USD.
- Phần áp luật bằng code (cờ T2-S15 / S16 lên box GPT) đã có ở EXP-083 (KHÔNG ĐẠT) — không làm lại.
