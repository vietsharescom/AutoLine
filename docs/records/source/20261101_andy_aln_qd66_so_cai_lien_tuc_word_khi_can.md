# Andy 2026-11-01 — QĐ 66: sổ cái cập nhật liên tục; bản Word chỉ sinh khi Andy yêu cầu

Nguồn: chat phiên AutoLine 2026-11-01 (phiên 9, hàng đợi #414, #416), lời Andy nguyên văn:
- #414: **"docs/records/Andy_Note/Main%20reports/SO_CAI_AUTOLINE.md claude phải setup code trong claude.md quy định phải cập nhật khi có thay đổi ngay."**
- #416: **"\"D:\AutoLine\docs\records\Andy_Note\Main reports\Daily Reports.docx\" chỉ khi nào andy cần thì sẽ bảo làm theo yêu cầu. nhưng file này docs/records/Andy_Note/Main%20reports/SO_CAI_AUTOLINE.md là bắt buộc phải cập nhật liên tục khi có thay đổi biến động"**

Cách hiểu của Claude (không phải lời Andy):
1. **`SO_CAI_AUTOLINE.md` bắt buộc cập nhật liên tục, cùng lượt** khi có thay đổi / biến động (QĐ · FID duyệt · EXP xong · tư vấn · CA · đổi kế hoạch / dữ liệu) — không chờ cuối phiên, không chờ Andy. Máy chặn: `check_docs.so_cai_thieu` + dòng nhắc "[Sổ cái THIẾU …]" + khối tự sinh Phần A (`progress.py`).
2. **`Daily Reports.docx` chỉ sinh khi Andy yêu cầu** — bỏ luật sinh lại Word cuối phiên (AIMS §11d L7, `end` 4d) và mọi lần cập nhật sổ.
3. Sửa: CLAUDE.md điều 6 · AIMS §11d (Nơi lưu, L7) + §14.2 R6 + v2.17 · `.claude/commands/end.md` 4d · dòng đầu sổ cái.
