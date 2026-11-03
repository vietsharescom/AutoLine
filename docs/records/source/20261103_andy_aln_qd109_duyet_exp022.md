# Andy 2026-11-03 — QĐ 109: kế hoạch thử nghiệm phải được duyệt; duyệt chạy tiếp ALN-EXP-022 (H-a / H-a1)

Nguồn: chat phiên AutoLine 2026-11-03 (phiên 18, hàng đợi #881–#882). Lời Andy nguyên văn:

> **#881:** "tất cả những kế hoạch thử nghiệm phải có kế hoạch và báo cáo. kế hoạch phải được approve. rút kinh nghiệm experiments/ALN-EXP-022_20261103_HA_KHOI_TAO_HYDRO/README.md chưa được approve"
> **#882:** "chạy tiếp" (Andy đang mở README EXP-022 trong IDE)

Bối cảnh: Claude tự ghi README EXP-022 / EXP-024 "APPROVED — QĐ 108" (QĐ 108 = lệnh "cập nhật kế hoạch và thử từng phần ưu tiên", Andy chưa xem README) và đã cho train EXP-022 chạy → CA-026. Claude dừng train (hydro7 fold 1 xong), đưa README EXP-022 / 024 về DRAFT.

Cách hiểu của Claude (không phải lời Andy):
1. **Luật (#881):** mọi thử nghiệm phải có **kế hoạch (README EXP) được Andy approve** trước khi chạy, và **báo cáo** sau khi chạy. Lệnh chung kiểu "thử từng phần", "làm X" **không** thay cho việc Andy duyệt chính README đó. Claude **không tự ghi** `Status: APPROVED`.
2. **#882 "chạy tiếp"** khi đang mở README EXP-022 → **duyệt README EXP-022** (v1.0 APPROVED) → chạy tiếp train `hydro7` fold 2–3 + `hydro1` fold 1–3, rồi chấm + báo cáo. Fold 1 `hydro7` đã train trước khi duyệt — giữ, ghi rõ.
3. **Không** duyệt EXP-024 (U5) — vẫn DRAFT, chờ Andy.
