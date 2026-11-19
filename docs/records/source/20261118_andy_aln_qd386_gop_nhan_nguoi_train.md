# QĐ 386 — Train tập mới = gộp nhãn người đã có (OP04 + X141 + Stage 0 lô 1 / 2), mở chặn train cho X141 và X113 (Andy Tin #2463, 2026-11-18, phiên 64)

Bối cảnh: train thử luồng QĐ 385 (8 ảnh OP04) ra model gần như = p23 (SC-20261118-24). Andy Tin #2463 *"thử train tập mới"* → Claude hỏi tập nào, ba phương án; phương án 1 ghi rõ: *"Gộp nhãn người đã có — 0 phút công Andy: OP04 + X141 (138 box Andy chấm, có 7 ảnh anomaly) + Stage 0 lô 1/2 (X113, 40 ảnh Andy verify). Cần Andy cho X141 + X113 ra khỏi chặn train. Claude nối code gom nhiều nguồn rồi train + chấm GE20."*

Nguyên văn Andy (chọn trong hộp hỏi, Tin #2463):
> *"Gộp nhãn người đã có (Recommended)"*

## Quyết định (đúng phạm vi phương án đã chọn — CA-034)
1. Tập train mới = nhãn người đã xác nhận của **OP04 + X141 + X113 lô 1 + X113 lô 2**, qua đường Stage 1 (`stage1_xu_ly_lo.py`) → `stage2_train.py`.
2. **X141 (`CA-LV-x141`) và X113 (`CA-LV-x113`) ra khỏi chặn train**: registry `vai_tro: train` + `gold_registry.yaml tap_con_khong_chan`.
3. **Không mở** chặn theo video (QĐ 359: video mã CA như `CA-LV-old`) — ảnh từ các video đó **bị loại khỏi train** (10 ảnh), không đổi luật.
4. Vai trò theo video (QĐ 383) giữ nguyên: ảnh video `danh_gia` không vào train; GE20 vẽ mù chỉ đánh giá.
5. Vẫn là train thử (`--thu-luong`, `san_sang_train` = false); model không thay p23 trong vận hành khi Andy chưa quyết.

Áp dụng: `configs/data_sources.yaml` · `configs/gold_registry.yaml` · `scripts/stage2_train.py` (`_video_chan`, tra registry theo danh sách) · `runs/STAGE2/ds_43ed5c66d8` · sổ cái SC-20261118-25.
