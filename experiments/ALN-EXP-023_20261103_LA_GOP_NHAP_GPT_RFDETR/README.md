# ALN-EXP-023 — L-a: gộp nháp GPT v2.3 + RF-DETR ô dải (offline) trên 15 ảnh kiểm LineVue chuẩn Hydro
ID: ALN-EXP-023 | Version: v1.1 | Status: DONE | Date: 2026-11-03
Truy vết: SRS-S1-004 · [ALN-EXP-019](../ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/README.md) (nháp GPT + hàm chấm) · [ALN-EXP-021](../ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/README.md) (dự đoán RF-DETR + cách lấy nháp §4c) · QĐ 102 / 104 / 106 · [kế hoạch](../../docs/records/Andy_Note/ke_hoach_thu_nghiem_sau_LVL.md) v0.3 §1c | Bước pipeline: 10 (Stage 2 — nháp song song, QĐ 104 mục 3)
Owner: Andy Phan | Author: Claude | Chạy: `python scripts/run_exp.py ALN-EXP-023 -- python experiments/ALN-EXP-023_20261103_LA_GOP_NHAP_GPT_RFDETR/la.py` | Phần nặng: `runs/ALN-EXP-023/` (ngoài git)
Dự án: AutoLine (project_id: autoline) · Backlog **ALN-154** | Train gộp nguồn? **KHÔNG** (không train, không gọi API) | Chỉ số chính: R @ IoU 0,3 của nháp gộp + số vết chỉ GPT / chỉ RF-DETR / cả hai

<!-- Andy #865 "theo lưu đồ thì sẽ ghép với rf detr phía sau và dự kiến sẽ lên được bao nhiêu kết quả" · #866 "làm L-a" -->

## 1. Mục tiêu
Trên cùng 15 ảnh kiểm (fold 1–3 EXP-021, 43 vết, 9 video không chung train RF-DETR), mỗi nguồn bắt đúng 14 / 43 vết @ IoU 0,3. Câu hỏi:
- **Q1:** GPT và RF-DETR bắt **vết khác nhau** hay **cùng vết**? (chỉ GPT / chỉ RF-DETR / cả hai / không ai)
- **Q2:** gộp hai nguồn thì **recall lên bao nhiêu**, precision và số box / ảnh ra sao? → căn cứ cho QĐ 104 mục 3 (nháp song song) và câu Andy #865.

Khám phá (QĐ 102): 25 ảnh pilot đã xem; số chỉ là xu hướng, chốt lại trên tập nhãn mới.

## 2. Kế hoạch + mức ghi trước (chốt TRƯỚC khi chạy)
**Nguồn (đã lưu, 0 USD):** GPT-6.1 Sol prompt v2.3 dải ×1 (`runs/ALN-EXP-019/goi_lv_v23.jsonl`, lượt 0) · RF-DETR checkpoint cuối fold 1–3 (`runs/ALN-EXP-021/preds/T1_f*_last.json`).

**Biến thể (khai trước, báo cả bảng, không chọn một):**
| Mã | Nháp |
|---|---|
| G | GPT v2.3 (mốc) |
| R | RF-DETR cách lấy mặc định QĐ 104: cổng ảnh 0,3 + IoMin-NMS 0,5 + top 10 |
| R10 | RF-DETR top 10 (cách cũ) |
| U1 | G ∪ R — nối hai danh sách, không lọc |
| U2 | G ∪ R — IoMin-NMS 0,5, **GPT ưu tiên** (box RF-DETR lồng / trùng box GPT bị bỏ) |
| U3 | G ∪ R — IoMin-NMS 0,5, **RF-DETR ưu tiên** |
| U4 | G ∪ R top 5 (cổng + IoMin) — IoMin-NMS 0,5, GPT ưu tiên (ít box hơn) |

**Đo:** P · R @ IoU 0,3 · R @ 0,5 · R ghép tâm · box / ảnh · box trên 4 ảnh sạch · vết < 20 px · theo lớp. **Chồng lấn** (IoU 0,3 và ghép tâm): đếm vết chỉ G / chỉ R / cả hai / không ai.

**Mức ghi trước (mô tả, không cổng):** **BỔ TRỢ** nếu R @ 0,3 của U1 − max(R của G, R) ≥ 0,05 (≥ ~2 vết / 43); còn lại **TRÙNG NHAU**.

**Kiểm theo bài học LVL (E11):** đơn vị = 43 vết b3 (8 `bat_dinh` = ignore) · hàm chấm E1 · thước Andy vẽ mù chuẩn Hydro · không chọn trên tập kiểm (báo cả bảng) · 0 video chung train ↔ kiểm.

## 3. Cách chạy
`la.py` nạp dữ liệu + hàm chấm của EXP-021 (`a.nap`, `a._cham_tap`, `a._tong`) và nháp GPT của E1 (`e1._du_lieu_lv`, `e1._anh_lv`) → tạo 7 biến thể → chấm → `runs/ALN-EXP-023/la.json` (+ bản chép `la.json` ở đây) + hình `figs/la_chong_lan.png`, `figs/la_pr.png`. 0 USD · < 1 phút CPU.

## 4. Kết quả (V0 — [la.json](la.json); lượt `run-20261103t152251z-4c8b55` · lượt vẽ lại hình `…152311z-d82e4a`, số giống hệt)
Mốc khớp lượt trước: G = GPT v2.3 E1 (P 0,23 · R 0,33) · R = EXP-021 §4c cổng + IoMin (P 0,18 · R 0,35) → nạp đúng dữ liệu.

**Q1 — chồng lấn (43 vết):**
![Vết GPT v2.3 và RF-DETR bắt được — trùng hay khác nhau](figs/la_chong_lan.png)

| Thước | cả hai | chỉ GPT | chỉ RF-DETR | không ai |
|---|---|---|---|---|
| IoU 0,3 | 7 | 7 | 8 | 21 |
| ghép tâm | 13 | 10 | 13 | 7 |

Theo lớp (IoU 0,3): chỉ GPT = crushed 3 · deposit 2 · long scratch 2 · chỉ RF-DETR = crushed 2 · deposit 2 · long scratch 4 · **không ai** = crushed 9 · long scratch 11 · deposit 1. Vết < 20 px: mỗi nhóm 2, không ai 3.

**Q2 — nháp gộp:**
![P–R nháp từng nguồn và nháp gộp](figs/la_pr.png)

| Nháp | P | R @ 0,3 | R @ 0,5 | R ghép tâm | box / ảnh | box trên 4 ảnh sạch | vết < 20 px (@ 0,3) |
|---|---|---|---|---|---|---|---|
| G — GPT v2.3 | **0,23** | 0,33 | 0,26 | 0,53 | 4,3 | 11 | 4 / 9 |
| R — RF-DETR cổng + IoMin + top 10 | 0,18 | 0,35 | 0,16 | 0,60 | 6,0 | **0** | 4 / 9 |
| R10 — RF-DETR top 10 (cũ) | 0,10 | 0,33 | 0,16 | 0,58 | 10,0 | 40 | 3 / 9 |
| **U1 — G ∪ R, không lọc** | 0,15 | **0,51** | **0,37** | **0,84** | 10,3 | 11 | **6 / 9** |
| U2 — G ∪ R, IoMin, GPT ưu tiên | 0,17 | 0,44 | 0,30 | 0,79 | 7,6 | 11 | 5 / 9 |
| U3 — G ∪ R, IoMin, RF-DETR ưu tiên | 0,15 | 0,40 | 0,21 | 0,74 | 8,1 | 11 | 5 / 9 |
| U4 — G ∪ R top 5, IoMin, GPT ưu tiên | 0,18 | 0,37 | 0,26 | 0,70 | 6,1 | 11 | 4 / 9 |

**Mức ghi trước:** R @ 0,3 U1 0,51 − max(0,33; 0,35) = **+0,16 ≥ 0,05 → BỔ TRỢ.**

**Đọc (Claude, V1):**
1. **Hai nguồn bắt vết khác nhau:** ở IoU 0,3 chỉ 7 / 22 vết tìm được là trùng; 15 vết chỉ một bên bắt. Ghép tâm còn rõ hơn: 23 vết chỉ một bên.
2. **Gộp nâng recall rõ:** R @ 0,3 0,33–0,35 → **0,51** (+0,16 ≈ 7 vết), R ghép tâm → **0,84** (chỉ 7 / 43 vết không ai chạm tới), vết < 20 px 4 → 6 / 9.
3. **Giá phải trả:** box / ảnh gấp ~2 (10,3) và P giảm còn 0,15. U2 (bỏ box RF-DETR trùng GPT) giữ phần lớn recall (0,44) với 7,6 box / ảnh — cân bằng hơn.
4. **Box trên ảnh sạch đến từ GPT** (11 / 11); RF-DETR có cổng ảnh không thêm box nào → nên áp cổng ảnh cho cả GPT nếu GPT có điểm (hiện GPT không trả điểm).
5. **Còn 21 vết không ai bắt @ IoU 0,3** (crushed 9 · long scratch 11) — phần lớn là vết đã chạm tâm nhưng box lệch hình (ghép tâm chỉ còn 7) → người sửa box nhanh hơn vẽ mới; phần này mới cần thêm nhãn để RF-DETR học.

## 5. Kết luận — ĐẠT mục đích: GPT và RF-DETR **BỔ TRỢ** nhau
**ĐẠT** mục đích (trả lời được Q1 + Q2, mức ghi trước = BỔ TRỢ). Trả lời Andy #865: ghép GPT v2.3 với RF-DETR (~20 ảnh train) nâng recall @ IoU 0,3 từ **~0,34 → 0,51** và recall ghép tâm từ **~0,57 → 0,84**, đổi lại số box / ảnh gấp ~2 và P ~0,15–0,17. Ủng hộ **QĐ 104 mục 3** (nháp song song GPT + RF-DETR) — và cho thấy nên bật **sớm hơn mốc ~50 ảnh** nếu Andy chấp nhận thêm box để xoá. Khám phá trên 15 ảnh đã xem (QĐ 102) → chốt lại trên tập nhãn mới; việc đổi lưu đồ FINAL (CONS-040 A6 cấm union ở cold start) **cần QĐ của Andy**.

## 6. Đánh giá, bài học, vì sao không chọn phương án khác
- **Bài học:** hai nguồn khác cơ chế (VLM zero-shot nhìn vết to rõ / detector học box mảnh dọc sợi) sai ở chỗ khác nhau → gộp có lợi thật; khác với kinh nghiệm union cũ (CAL / LVL: union hai nguồn cùng kiểu làm báo sai tăng mạnh).
- **Vì sao không chọn biến thể khác:** U1 recall cao nhất nhưng gấp đôi box; U3 (RF-DETR ưu tiên) thua U2 vì box RF-DETR mảnh hay lệch IoU 0,5; U4 (top 5) giữ P nhưng mất gần hết lợi recall. **Đề xuất mặc định nếu bật nháp song song: U2** (gộp, IoMin, GPT ưu tiên) — chọn trên chính 15 ảnh → lạc quan.
- **Giới hạn:** 15 ảnh / 43 vết · 1 seed RF-DETR · 25 ảnh đã xem · P / box chưa quy ra giờ người (E3 / F26 mới đo được việc xoá box sai tốn bao nhiêu).

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| ghi chú | 2026-11-03 | **CA-026:** README v1.0 viết và chạy cùng lượt sau Andy #866 "làm L-a" — Andy **chưa xem README trước khi chạy**. Kết quả giữ, chờ Andy duyệt lại hồ sơ |
| v1.1 | 2026-11-03 | **DONE — BỔ TRỢ**: U1 R @ 0,3 0,51 (+0,16) · R tâm 0,84 · P 0,15 · 10,3 box / ảnh; chồng lấn IoU 0,3 cả hai 7 · chỉ GPT 7 · chỉ RF-DETR 8 · không ai 21 · 2 hình. Lượt 2 chỉ sửa vị trí chú giải hình (phần tính không đổi, số giống hệt) |
| v1.0 | 2026-11-03 | **APPROVED — QĐ 106** (Andy #866 "làm L-a") · khoá `config.yaml` + `la.py` |
