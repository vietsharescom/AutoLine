# QĐ 295 — Nghiệm thu cuối (V19) trên new_inspection_14; E3 thành tập so sánh có ghi sổ (Andy Tin #1447, 2026-11-13, phiên 46)

Bối cảnh: kiểm kê V3 (ALN-302): E3 gold (20 ảnh) đã chấm số 4 lần (EXP-027 ×2 · EXP-033 · EXP-029) + 10 lần xem / thống kê (`runs/ALN-EXP-027/so_doc_gold.jsonl`) và chung video với pilot (train RF) → không còn "dùng một lần" như V19 kế hoạch chuẩn. `new_inspection_14` (226 ảnh) = video test QĐ 153 "mở một lần lúc bàn giao", chưa vào tập nào (chỉ Andy xếp 225 ảnh vào Andy1011/Shadow). Claude hỏi (Tin #1438 / #1439 / #1446): dùng `new_inspection_14` cho V19, E3 thành tập so sánh có ghi sổ?

Nguyên văn Andy:
> *"ok"* (Tin #1447)

Quyết định:
1. **V19 nghiệm thu cuối = `new_inspection_14`** (thay E3 trong RPT-046 v1.4 V19). Trước V19: người vẽ nhãn **mù** trên `_14` theo quy chuẩn V4 (Annotation Spec); khoá model · code · cấu hình · thước rồi mới chấm, **một lần**. Không dùng `_14` để đánh giá luật bóng / shadow (Andy đã xếp Shadow).
2. **E3 gold** giữ **không train**, đổi vai thành **tập so sánh có ghi sổ** (so model ↔ model, mọi lần đọc ghi `so_doc_gold.jsonl`); không dùng để tuyên bố kết quả cuối; ghi rõ "chung video với tập train".
3. Cách chia giữ QĐ 153 (theo video); ghi chú v2 (bỏ frame 72 `_09` · cờ Shadow `_14` · E3 / Q4 không độc lập) theo [V3_KIEM_KE](../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/V3_KIEM_KE/README.md).
