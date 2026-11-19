# QĐ 391 — Commit: khi cần, Claude báo Andy; Andy quyết (Andy Tin #2557, 2026-11-19, phiên 65)

Bối cảnh: RPT-056 v0.3 (QĐ 390) quyết định 2 — S2: `~/.claude/settings.json` cho phép sẵn `Bash(git commit*)` · `Bash(git add*)` → Claude commit được mà không bị hỏi; K4 chỉ dựa vào AI tự giác (F2). Claude hỏi Andy "giữ hay bỏ" (Tin #2556).

Nguyên văn Andy:
> *"2. khi nào cần commit claude báo andy"* (Tin #2557)

## Quyết định (đúng phạm vi câu trả lời — CA-034)
1. Claude **không tự commit**. Khi đến lúc nên commit (xong một nhóm việc, test xanh, trước việc rủi ro, cuối phiên), Claude **chủ động báo Andy**: số tệp · nhóm thay đổi · test · đề xuất nội dung commit. Andy gõ lệnh commit thì Claude mới commit.
2. Andy **không yêu cầu sửa** cài đặt toàn cục → **giữ nguyên** `~/.claude/settings.json`. Việc ép bằng máy làm ở RPT-056 GĐ 1 (hook PreToolUse chặn `git commit` / `git push` khi tin Andy chưa có lệnh) — GĐ 1 vẫn chờ Andy (quyết định 4).
