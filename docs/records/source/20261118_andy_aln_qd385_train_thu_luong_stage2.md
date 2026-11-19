# QĐ 385 — Cho train thử RF-DETR để test luồng Stage 2 khi chưa đủ điều kiện train (Andy Tin #2461, 2026-11-18, phiên 64)

Bối cảnh: sau QĐ 384 (Good enough GE20 PASS hiệu chỉnh), Claude đề xuất (Tin #2460 §2): gom nhãn người đã xác nhận (lô OP04) → train thử RF-DETR (fine-tune `p23`), local RTX 2060, 0 USD → chấm model mới trên GE20 vẽ mù, so model cũ. Claude nói rõ: 10 ảnh quá ít để model tốt lên; test này kiểm luồng Stage 2 chạy đầu-cuối, không chứng minh model tốt hơn. Câu hỏi: *"cho train thử RF-DETR trên nhãn OP04 để test luồng Stage 2 (cổng train, ALN-362)? Andy gõ 'ok train' thì Claude chạy ngay."*

Nguyên văn Andy (Tin #2461):
> *"ok"*

## Quyết định (chỉ đúng phạm vi câu hỏi — CA-034)
1. Cho **train thử luồng** RF-DETR một lần: dữ liệu = nhãn người xác nhận đủ điều kiện hiện có (`runs/STAGE2/ds_cd6bde4e95`, lô OP04), khởi tạo `p23`, cấu hình `CAU_HINH_TRAIN` của `scripts/stage2_train.py` (cờ `--thu-luong`).
2. Model ra `model_thu_luong/` — **chỉ để kiểm luồng Stage 2, không dùng vận hành, không thay `p23` trong nháp B**.
3. Không đổi cổng train chính thức (`san_sang_train` vẫn false; ALN-362 vẫn chờ Andy). Không mở rộng sang train chính thức.

Áp dụng: `scripts/stage2_train.py --thu-luong` · sổ cái SC-20261118-23.
