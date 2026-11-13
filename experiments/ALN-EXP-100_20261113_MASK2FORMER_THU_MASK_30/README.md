# ALN-EXP-100 — Mask2Former học mask Hydro vẽ mask scratch LineVue — so SAM 3 / pixel trên 30 box `thu_mask_30`
ID: ALN-EXP-100 | Version: v1.0 | Status: DONE — KHÔNG ĐẠT (README v0.1 APPROVED Andy "duyet" Tin #1257, QĐ 267) | Date: 2026-11-13
Truy vết: SRS-DATA-001 / 002 · QĐ 89 / 109 / 119 / 201 / 266 · `scripts/mask_scratch_lv.py` (30 box, seed 20261112, SAM 3 + pixel) · `scripts/goc_truc_vet.py` · checkpoint Mask2Former Swin-T 7 lớp `D:\Auto_Label\experiments\exp073\m2f7_s0..s2` (CAL-EXP-073, chỉ đọc) | Bước pipeline: 2 + 8
Owner: Andy Phan | Author: Claude | Backlog: ALN-286 · ALN-278 | Yêu cầu: Andy Tin #1255 *"tại sao khg dùng mask áp lên sam 3 hay rf seg"* → Tin #1256 *"… và thử nghiệm thu_mask_30"*
Loại: **đo** — không train, không GPT, GPU máy Andy (RTX 2060), 0 USD

## 1. Mục tiêu
Scratch LineVue chưa có mask; SAM 3 từ box kém với vết mảnh (EXP-099: Hydro IoU 0,22, mất góc > 10° ở 62 % vết). Trong các lần train trước, **Mask2Former học mask chuyên gia Hydro** cho mask lỗi dài tốt nhất (BỘ FINAL bảng kết quả A9: lỗi dài 0,50 · RF-DETR-Seg 0,29). Hỏi: **trên 30 box scratch LineVue, Mask2Former có cho mask scratch đúng hơn SAM 3 / pixel không** — đủ làm mask nháp L1 và lấy góc trục?

## 2. Dữ liệu
- **30 box scratch LineVue** đã chọn sẵn trong `thu_mask_30` (`scripts/mask_scratch_lv.py`, seed 20261112; ảnh ở `Andy1011/KHAO_SAT_DAC_TINH/01_scratch/LINEVUE/thu_mask_30/`, cột gốc · SAM · PX). Không E3 · không nhãn LineVue v1.5 (QĐ 92).
- Checkpoint: Mask2Former Swin-T 7 lớp, 3 seed (`m2f7_s0 / s1 / s2`), train trên mask chuyên gia Hydro ở Auto_Label — dùng nguyên, không train lại. Đọc từ `D:\Auto_Label` (chỉ đọc).
- **Không có mask đáp án LineVue** → đo bằng thước thay thế (§3) + tấm so sánh cho Andy xem (không bắt buộc).

## 3. Cách làm
1. Cắt vùng quanh box (như SAM crop_zoom), chạy Mask2Former 3 seed → lấy mask có điểm cao nhất **chồng box** (bất kể lớp; ghi kèm lớp Mask2Former gán). Giữ phần mask trong box.
2. Cùng 30 box, đọc lại mask SAM 3 + pixel đã có (`mask_scratch_lv.py`).
3. Đo mỗi mask: **góc trục so hướng sợi** (`goc_truc_vet.py`) · thuôn (dài / rộng) · % diện tích box bị phủ · số mảnh. Đường cơ sở (đã đo 12/11, Tin #1155): SAM 3 góc > 10° **50 %** (28 mask thuôn) · pixel **69 %** (26) · scratch Hydro mask chuyên gia 93 %.
4. Tấm 4 cột (gốc · SAM · PX · Mask2Former) → thư mục `thu_mask_30/m2f/` cho Andy xem khi rảnh.
5. Ghi kèm: Mask2Former tự gán lớp gì cho 30 box (bao nhiêu = long scratch).

## 4. Tiêu chí (khoá trước, neo đường cơ sở SAM 3 / pixel trên cùng 30 box)
| Kết luận | Điều kiện |
|---|---|
| **ĐẠT** — Mask2Former làm mask nháp scratch L1 + lấy góc trục LineVue | ≥ 25 / 30 box có mask thuôn ≥ 2 VÀ % góc > 10° ≥ 80 % (gần Hydro 93 %, hơn pixel 69 %) — ổn định cả 3 seed (chênh ≤ 10 điểm %) |
| **MỘT PHẦN** — chỉ làm cờ / mask nháp, góc chưa dùng | % góc > 10° hơn SAM 3 (> 50 %) nhưng < 80 % |
| **KHÔNG ĐẠT** — giữ pixel / cách C (lọc đường xước theo hướng) | ≤ 50 % (không hơn SAM 3) |
Giới hạn: thước thay thế (góc trục), không phải IoU; 30 box là thử nhỏ — ĐẠT chỉ mở EXP lớn hơn trên box Andy vẽ (pilot · E2 · L01 · Q4).

## 4b. Điều kiện trước khi chạy (hỏi Andy — CLAUDE.md điều 4)
- **Licence:** checkpoint khởi tạo COCO (Mask2Former Swin-T) + train trên Hydro (CC BY-NC-SA, ALN-140 chưa rà) — bảng kết quả BỘ FINAL ghi "licence checkpoint cần kiểm". Thử nghiệm nội bộ, không giao khách.
- Chép code suy luận từ Auto_Label (`scripts/exp073_ai_class_ab.py` …) vào `experiments/ALN-EXP-100…/` — ghi sổ kế thừa (QĐ 170).
- Chi phí: GPU máy Andy, ước < 10 phút (30 box × 3 seed), 0 USD. Chạy một mình (bài học hết RAM phiên 42).

## 5. Kết quả (V0 — chạy máy, số đọc từ [ket_qua.json](ket_qua.json))
Chạy 13/11 ([m2f_thu30.py](m2f_thu30.py) → `runs/ALN-EXP-100/m2f_thu30.json` → [tong_hop.py](tong_hop.py)), GPU RTX 2060 43 s, 0 USD. Cùng 30 box, cùng thước góc (`mask_scratch_lv.lech`), chỉ đếm mask thuôn ≥ 2. Tấm 4 cột (gốc · SAM · PX · M2F seed 0): `Andy1011/KHAO_SAT_DAC_TINH/01_scratch/LINEVUE/thu_mask_30/m2f/`.

![kết quả](figs/ket_qua.png)
*Cách đọc: trái = % mask lệch sợi > 10° (đỏ 80 % = ĐẠT · cam 50 % = SAM 3 · lục 93 % = scratch Hydro mask chuyên gia), n = số mask thuôn; phải = số box có mask dùng được (đỏ 25 / 30). Xám = đường cơ sở; xanh đậm = Mask2Former cắt quanh box (chính); xanh nhạt = cả khung (ghi kèm).*

| Cách | Box có mask thuôn (/ 30) | % lệch sợi > 10° | góc trung vị | Mask2Former gán lớp |
|---|---|---|---|---|
| SAM 3 (đường cơ sở) | 28 | 50 % | 9,8° | — |
| Pixel lệch nền (đường cơ sở) | 26 | **69 %** | 13,7° | — |
| M2F cắt quanh box · seed 0 | 21 | 43 % | 9,6° | broken 13 · spaced 5 · deposit 2 · crushed 1 · không mask 9 |
| M2F cắt quanh box · seed 1 | 24 | 33 % | 8,0° | broken 15 · spaced 7 · crushed 2 · deposit 1 · không 5 |
| M2F cắt quanh box · seed 2 | 22 | 68 % | 11,3° | spaced 13 · broken 8 · crushed 2 · không 7 |
| M2F cả khung (ghi kèm) | 0 / 8 / 2 | — | — | gần như không thấy vết (22–30 / 30 không mask) |

**Kết luận (tiêu chí §4):** **KHÔNG ĐẠT** — trung bình 3 seed 48 % ≤ 50 % (không hơn SAM 3); 21–24 / 30 box có mask (< 25); seed lệch nhau 33–68 % (không ổn định).

## 6. Đánh giá
- **Mask2Former học Hydro không vẽ được scratch LineVue:** **0 / 30 box gán "long scratch"** (cả 3 seed) — gán broken / spaced; mask phủ cả box thành khối (như SAM 3, xem tấm 03) chứ không bám đường xước → góc trục ≈ hướng sợi. Cả khung như lúc train thì hầu như không thấy vết (khớp LVL-EXP-038: Mask2Former Hydro trên LineVue phần lớn ngoài cáp).
- Số "lỗi dài 0,50" của Mask2Former là **trên Hydro**; sang LineVue không giữ — thêm một bằng chứng "riêng nguồn" (EXP-095 / 097).
- **Cách tốt nhất hiện có cho góc trục scratch LineVue vẫn là pixel lệch nền (69 %)** — chưa đạt 80 %, mask chưa Andy duyệt. Hướng tiếp (khi Andy cho, README riêng): cách C lọc đường xước theo hướng (Tin #1232) dựa trên pixel; không đầu tư thêm Mask2Former / SAM cho scratch LineVue.
- QĐ 266 không đổi: mask nháp L1 SAM 3 cho 4 lớp mảng vẫn đứng (EXP-099); scratch vẫn người vẽ / pixel.

## Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-13 | DRAFT theo Andy Tin #1255 / #1256 (QĐ 266 mục 3) · APPROVED Andy Tin #1257 (QĐ 267) |
| v1.0 | 2026-11-13 | DONE — KHÔNG ĐẠT: góc > 10° TB 48 % (33 / 43 / 68 %) vs SAM 3 50 % · pixel 69 %; 0 / 30 gán long scratch |
