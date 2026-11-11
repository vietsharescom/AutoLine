# QĐ 251 — Làm lại thử nghiệm gộp GPT + RF với ĐÚNG bộ luật đã dùng khi GPT một mình (EXP-088) và RF một mình (EXP-089)
Ngày: 2026-11-12 (giờ Andy UTC−5) | Nguồn: tin nhắn Andy trong phiên Claude Code

## Lời Andy nguyên văn
Andy hỏi: "trong thử nghiệm EXP-091 vì sao không dùng luật chung khi áp riêng gpt và riêng rf"
Claude nhận lỗi: tự đổi bộ luật giữa các thử nghiệm (thêm 8* ở EXP-090, bỏ luật 9 ở EXP-091) → không so được.
Andy: "thử nghiệm khi gộp gpt-rf thì dùng giống bộ luật đã thủ nghiệm khi gpt 1 mình và khi rf 1 mình. làm lại"

## Quyết định
- Làm ngay EXP-093 (ngoại lệ QĐ 109 như QĐ 237 / 239–250: chạy trước, README sau).
- Bộ luật = [EXP-086 luat_ap_dung.md](../../../experiments/ALN-EXP-086_20261112_CLAUDE_NHIN_ANH_AP_DAC_TINH/luat_ap_dung.md) bản gốc, áp đúng như EXP-088 / 089: KHÔNG thêm 8*, KHÔNG dùng luật 9 để gạch (088 / 089 không dùng), không sửa luật nào.
- Mỗi box ứng viên xét ĐỘC LẬP một lần (không gạch vì trùng với box nguồn khác). Ứng viên = hợp box cuối 3 nháp B0 hiện hành trên cùng ảnh: chỉ GPT · chỉ RF (seed 0) · GPT ∪ RF.
- Cùng một bộ quyết định → 3 cách + Claude so trực tiếp với 3 nháp không duyệt. 5 ảnh Q4 Claude chưa thấy nhãn (Q16–Q30, chọn 5 đầu có ứng viên). Không API, không train, không E3, 0 USD.
