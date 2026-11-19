# QĐ 392 — Luật phân xử "hỏi ↔ làm" + làm RPT-056 Giai đoạn 1 (Andy Tin #2558, 2026-11-19, phiên 65)

Bối cảnh: RPT-056 v0.3 (QĐ 390) — quyết định 3: căng thẳng CLAUDE.md toàn cục "Hỏi ngay khi không chắc, không tự đoán" ↔ CLAUDE.md dự án §3 "không hỏi 'có muốn làm không'"; quyết định 4: làm GĐ 1 (bảo vệ quyền Andy + nhắc đúng). QĐ 391 đã quyết S2 (Claude báo, Andy quyết commit; giữ settings).

Nguyên văn Andy:
> *"quyết định 3 (luật phân xử "hỏi ↔ làm") và quyết định 4 (làm giai đoạn 1). ok"* (Tin #2558)

## Quyết định
1. **Luật phân xử (quyết định 3):** *không chắc về SỰ THẬT (số, đường dẫn, dữ liệu, ý Andy) → tra cứu, chưa ra thì hỏi; đã rõ VIỆC cần làm (trong quyền Claude) → làm, không xin phép.* Hai câu CLAUDE.md toàn cục / dự án không mâu thuẫn — luật này phân vùng.
2. **Làm GĐ 1 (quyết định 4)** — RPT-056 §F.4: hook PreToolUse chặn K4 (commit · push · xoá · di chuyển · ghi ngoài dự án) khi tin Andy chưa mở quyền + cờ duyệt mỗi tin · git pre-commit (test đỏ → không commit) · sửa AIMS K3 / K4 · sửa dòng nhắc hàng đợi `session_digest.queue()` + test.

Không thuộc QĐ này: commit / push (lệnh riêng của Andy) · GĐ 2–4 (duyệt riêng).
