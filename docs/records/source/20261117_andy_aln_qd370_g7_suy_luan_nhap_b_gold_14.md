# QĐ 370 — G7: cho máy chạy SUY LUẬN nháp B trên lô Gold `G14V1` (`_14`) để Andy verify thành Gold v1 (Andy Tin #2110, 2026-11-17, phiên 58)

Bối cảnh: TASK v0.2 §6b0 G7 (Gold `_14` máy đề xuất + Andy verify toàn ảnh). Lô `G14V1` = 131 ảnh đại diện `_14` (good 94 · anomaly 37), `vai_tro: GOLD_TG`, `khong_train: true`. `stage1_lo.py nhap` DỪNG ở `experiments/ALN-EXP-019_…/e1.py` (chặn video niêm phong `_09` / `_14`).

Câu hỏi Claude: *"Andy cho phép mở chặn video niêm phong RIÊNG lô G14V1, chỉ để máy chạy nháp B đề xuất box (không train, không chỉnh tham số), rồi Andy verify thành Gold v1?"* → Andy chọn **"Có — chạy"** (Tin #2110).

## Quyết định
1. Chặn `e1.py` giữ nguyên cho mọi lô; **ngoại lệ duy nhất**: lô có `vai_tro: GOLD_TG` + `khong_train: true` + mọi ảnh thuộc `_14` (`stage1_lo.py` kiểm, sai → dừng). `_09` (EF-LV-p09) vẫn chặn.
2. Chỉ suy luận nháp B đang vận hành (đóng băng, QĐ 311) — không train, không chỉnh ngưỡng / cấu hình theo ảnh `_14`.
3. Sau verify: nhãn Gold `TG-LV-v1` đăng ký `bo_nhan` (DATASET_TABLE sheet 9, vai trò gold) + khoá sha; dùng thử quy trình Gold (QĐ 351 B6) — không phải nghiệm thu cuối (TG-LV-v2 = video mới T45).
