# ALN-RPT-015 — Thử nghiệm A: RF-DETR ô dải cáp học nhãn LineVue chuẩn Hydro — kết quả, hình ảnh, và quyết định áp dụng vào AutoLine (QĐ 104)
ID: ALN-RPT-015 | Version: v1.2 | Status: DONE | Date: 2026-11-03
Truy vết: SRS-S1-004, SRS-S1-008 · [ALN-EXP-021](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/README.md) v1.1 DONE · [ALN-RPT-014](../ALN-RPT-014_20261103_BAI_HOC_LVL_AP_DUNG_AUTOLINE/README.md) §6–§7 · [ALN-EXP-020](../../../../experiments/ALN-EXP-020_20261103_G3_RFDETR_HYDRO_LV/README.md) · [ALN-EXP-019](../../../../experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/README.md) · QĐ 102 / 103 / 104
Owner: Andy Phan | Author: Claude AutoLine | Project: AutoLine (`project_id: autoline`)
Yêu cầu: Andy #846 "xu hướng đã rõ sẽ áp dụng vào autoline. ghi nhận và báo cáo có hình ảnh đầy đủ."

## 0. Tóm tắt
| Câu hỏi | Trả lời |
|---|---|
| Thử gì | Công thức LVL-EXP-056 R1-tile (RF-DETR Small, ô 512 độ phân giải gốc dọc dải cáp, COCO, 15 epoch) học **nhãn Andy vẽ lại theo chuẩn Hydro** trên LineVue (pilot T11), chưa dùng dữ liệu Hydro |
| Trên gì | 25 ảnh · 82 vết · 15 video · 5-fold theo video — **chạy fold 1–3** (dừng khi đủ xu hướng, QĐ 102): mỗi fold train ~20 ảnh, kiểm **15 ảnh / 43 vết / 9 video không chung train** |
| Kết quả chính (V0) | top 10 / ảnh: **R ghép tâm 0,58 · R @ IoU 0,3 0,33** · P 0,10 · vết < 20 px 3 / 9 — **ngang prompt GPT tốt nhất (v2.3: 0,53 / 0,33 / P 0,23)**, gấp ~2,8 GPT v2.2 (0,21) |
| Điểm mạnh | học đúng **kiểu box mảnh dọc sợi** của Andy · bắt vết nhỏ GPT v2.2 bỏ sót · chỉ ~20 ảnh |
| Điểm yếu | **tin cậy thấp** (ngưỡng 0,35 gần im lặng) · P thấp ở mức recall cao · **ảnh sạch vẫn bị 10 nháp** khi ép top 10 · dây loại khác (P18) box to |
| Kết luận | **Thuật toán CÓ TÍN HIỆU HỌC trên dataset này** — thiếu nhãn là nút thắt, không phải thuật toán |
| Quyết định | **QĐ 104 (Andy #846): áp dụng vào AutoLine** — §6 |
| Chi phí | 0 USD · ~20 phút GPU (RTX, VRAM đỉnh 3,7 GB) |

## 1. Vì sao thử (bối cảnh)
- LVL đạt kết quả trên xước nhỏ LineVue nhờ **N1 học thẳng nhãn LineVue + N2 ô dải độ phân giải gốc** ([RPT-014 §6](../ALN-RPT-014_20261103_BAI_HOC_LVL_AP_DUNG_AUTOLINE/README.md)); nhãn LVL v1.5 bị khoá (QĐ 92).
- AutoLine đã thử hai đường **không học nhãn LineVue**: GPT zero-shot (E1 — nháp một phần, vết < 20 px ≈ 0) và RF-DETR học Hydro chạy thẳng (EXP-020 — KHÔNG TÍN HIỆU, khoanh cả dải).
- Andy #838: *"nếu áp dụng đúng những gì model và thuật toán đang làm trên linevue thì kết quả thế nào"* → thử nghiệm A.

## 2. Thiết kế
| Mục | Nội dung |
|---|---|
| Dữ liệu | pilot T11 khoá b3 (`91c6fae6…`): crushed 33 · long scratch 39 · deposit 9 · welded 1 · 8 `bat_dinh` (ignore) |
| Chia | 5-fold theo video (seed 20261111) — khung liền kề gần trùng → chia theo ảnh sẽ cho số giả |
| Ô | dải cáp E1 (lề 16) → ô 512 × 512 chồng 10 % (75 ô / 25 ảnh), giữ box ≥ 50 % trong ô; lặp ảnh lớp hiếm × 2 |
| Model | RF-DETR Small · COCO · 15 epoch · batch 2 × 8 · lr 1e-4 · seed 0 · checkpoint **cuối** (best chỉ báo "lạc quan") |
| Suy luận | dò từng ô → quy về ảnh gốc → NMS 0,5 → báo theo ngưỡng score và theo top-K (không cắt — QĐ 102) |
| Thước | hàm chấm E1: ghép tâm + IoU 0,1 / 0,3 / 0,5 + diện tích box / vết + vết theo cạnh ngắn · GPT E1 chấm lại **đúng 15 ảnh kiểm** |

## 3. Kết quả số (V0 — [ket_qua_T1_f123.json](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/ket_qua_T1_f123.json))
| 15 ảnh / 43 vết · IoU 0,3 | P | R @ 0,3 | **R ghép tâm** | vết < 20 px | box / ảnh | diện tích box / vết |
|---|---|---|---|---|---|---|
| GPT v2.2 | 0,42 | 0,12 | 0,21 | 0 / 9 | 0,9 | — |
| GPT mở | 0,39 | 0,16 | 0,23 | 0 / 9 | 1,3 | — |
| GPT v2.3 | 0,23 | 0,33 | 0,53 | 4 / 9 | 4,3 | — |
| RF-DETR · ngưỡng 0,35 | 0,25 | 0,09 | 0,19 | 0 / 9 | 1,1 | × 0,44 |
| RF-DETR · ngưỡng 0,2 | 0,14 | 0,37 | 0,56 | 4 / 9 | 7,5 | × 0,99 |
| RF-DETR · top 5 | 0,11 | 0,19 | 0,35 | 1 / 9 | 5 | × 0,62 |
| **RF-DETR · top 10** | 0,10 | **0,33** | **0,58** | 3 / 9 | 10 | × 0,69 |
| RF-DETR best · top 10 (lạc quan) | 0,16 | 0,53 | 0,74 | 7 / 9 | 10 | — |

![Hình 1 — RF-DETR học ~20 ảnh vs GPT zero-shot trên cùng 15 ảnh kiểm](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/figs/a_so_gpt.png)

![Hình 2 — Recall theo số nháp mỗi ảnh: đường đỏ RF-DETR (kèm P), điểm xanh GPT 3 prompt](figs/r_theo_so_nhap.png)
**Đọc Hình 2:** ở cùng ~4–5 nháp / ảnh GPT v2.3 còn nhỉnh hơn (R tâm 0,53 vs 0,35); RF-DETR cần ~10 nháp để ngang → **xếp hạng điểm** của model chưa tốt (đúng nút thắt LVL RPT-033 §B1) — dấu hiệu ít dữ liệu.

## 3b. Vì sao P thấp — phân tích box sai + điểm tin cậy (Andy #848; offline trên dự đoán đã lưu, 0 USD — [phan_tich_fp.py](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/phan_tich_fp.py) → [phan_tich_fp.json](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/phan_tich_fp.json))
![Box sai đến từ đâu (trái) · điểm tin cậy box đúng vs sai (phải) — 15 ảnh kiểm, IoU 0,3](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/figs/fp_phan_tich.png)

| 15 ảnh kiểm (11 có vết · 4 sạch), IoU 0,3 | RF-DETR top 10 | GPT v2.3 |
|---|---|---|
| Box đúng (TP) | **14** | **14** |
| Box thừa / lệch **trên vết đã có** (tâm rơi vào vết) | 34 + 4 | 18 + 2 |
| Box trên **ảnh sạch** | **40** | 11 |
| Box trên **nền** (không chạm vết) | 48 | 17 |
| Box trong vùng bất định | 10 | 3 |
| Tổng box · P | 150 · **0,09** | 65 · **0,22** |
| P nếu bỏ box ảnh sạch | 0,13 | 0,26 |
| P nếu bỏ thêm box thừa trùng vết | 0,18 | 0,39 |

**Đọc (V1):**
1. **Cùng 14 vết tìm đúng — RF-DETR cần 150 box, GPT cần 65.** Recall ngang là thật; P thấp là do **thừa box**, không phải bắt kém hơn.
2. **~55 % box sai của RF-DETR là lỗi "cách lấy nháp", sửa được không cần train:** 40 box trên ảnh sạch (do **ép đủ 10 nháp / ảnh**) + 34 box thừa trên cùng vết (vết dài mảnh bị cắt thành nhiều box — NMS 0,5 không gộp được box dọc cùng sợi).
3. **~35 % là box trên nền** (48) — đây mới là lỗi "model chưa biết" → cần thêm nhãn / ảnh sạch làm mẫu âm.
4. **Điểm tin cậy tách đúng / sai yếu:** AUROC 0,73; trung vị box đúng 0,26 vs sai 0,22 — model chưa tự tin (ít dữ liệu) → hạ / nâng ngưỡng một mình không cứu được P.
5. **Ở cùng ngân sách box, GPT v2.3 vẫn hơn:** ~4–5 box / ảnh — GPT R @ 0,3 0,33 vs RF-DETR top 5 0,19. RF-DETR chỉ ngang khi lấy gấp đôi số box.

**Hệ quả:** nhận định "Recall tương đương GPT v2.3, Precision quá thấp để làm nháp; ủng hộ detector ở Stage 2, chưa đủ nhãn để thay GPT" **đúng** — và thêm: một nửa P thấp đến từ **cách lấy nháp** (ép top 10, gộp box trùng) → thử **L-b offline** (cổng ảnh sạch theo điểm, gộp box dọc cùng vết, số nháp theo điểm) trước khi kết luận cần bao nhiêu nhãn.

## 3c. L-b offline — đổi cách lấy nháp, không train (Andy #849 "L-b offline"; [lb.py](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/lb.py) → [lb.json](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/lb.json); 0 USD)
Trên dự đoán đã lưu (checkpoint cuối, fold 1–3, 15 ảnh / 43 vết, IoU 0,3). 15 biến thể **khai trước** + 4 biến thể **bổ sung sau khi xem số** (ghi rõ, chỉ để chẩn đoán). Chọn trên chính 15 ảnh kiểm → số tốt nhất là **lạc quan** (QĐ 102 khám phá).

![P–R các cách lấy nháp (cỡ chấm = box / ảnh) vs GPT v2.3](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/figs/lb_luoi.png)

| Cách lấy nháp | P | R @ 0,3 | R ghép tâm | box / ảnh | box trên ảnh sạch | vết < 20 px |
|---|---|---|---|---|---|---|
| V0 top 10 (mốc) | 0,10 | 0,33 | 0,58 | 10 | 40 | 3 / 9 |
| V1 ngưỡng 0,2 | 0,14 | 0,37 | 0,56 | 7,5 | 10 | 4 / 9 |
| V2 cổng ảnh 0,3 + top 10 | 0,16 | 0,30 | 0,51 | 6,0 | **0** | 3 / 9 |
| V3 gộp (IoMin + nối dọc sợi) top 10 | 0,05 | 0,09 | 0,28 | 6,5 | 21 | 0 / 9 |
| V4 cổng + gộp (mọi tổ hợp) | 0,05–0,08 | 0,05–0,07 | 0,19–0,26 | 1,7–4,2 | 0 | 0 / 9 |
| *bổ sung:* chỉ IoMin (không nối) top 10 | 0,11 | 0,37 | **0,67** | 10 | 40 | 4 / 9 |
| *bổ sung:* **cổng 0,3 + IoMin + top 10** | **0,18** | **0,35** | **0,60** | 6,0 | **0** | 4 / 9 |
| *bổ sung:* cổng 0,3 + ngưỡng 0,2 | 0,16 | 0,37 | 0,56 | 6,7 | 0 | 4 / 9 |
| GPT v2.3 (mốc) | 0,23 | 0,33 | 0,53 | 4,3 | 11 | 4 / 9 |

**Đọc (V1):**
1. **Cổng ảnh theo điểm** (ảnh có điểm cao nhất < 0,3 → không nháp) xoá **40 / 40 box trên ảnh sạch**, mất rất ít recall — sửa đúng lỗi "ép top 10".
2. **Bỏ box lồng / trùng (IoMin-NMS) tăng cả recall** (R tâm 0,58 → 0,67): chỗ trống trong top 10 được nhường cho vết khác.
3. **Nối box dọc sợi làm hỏng nặng** (P 0,10 → 0,05): Andy vẽ **từng đoạn vết mảnh riêng**, box nối thành dải dài không còn khớp — **không dùng cách nối**.
4. **Tổ hợp tốt nhất (cổng + IoMin, lạc quan):** P **0,10 → 0,18** (+75 %), R @ 0,3 0,33 → 0,35, 6 box / ảnh, 0 box ảnh sạch — **sát GPT v2.3** (P 0,23 · R 0,33 · 4,3 box) với recall nhỉnh hơn.
5. Phần còn lại của box sai chủ yếu là **box trên nền** → cần thêm nhãn / ảnh sạch làm mẫu âm (không sửa được bằng cách lấy nháp).

**Hệ quả:** cách lấy nháp mặc định cho RF-DETR khi áp dụng (QĐ 104): **cổng ảnh theo điểm + IoMin-NMS + top K**, không nối box; ngưỡng cổng chốt lại trên tập nhãn mới (không dùng 0,3 chọn ở đây làm số cuối).

## 4. Hình ảnh từng ảnh kiểm
![Hình 3 — 4 ảnh kiểm có vết: xanh dương = Andy · đỏ = RF-DETR top 10](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/figs/a_4_anh_top10.jpg)

![Hình 4 — cả 15 ảnh kiểm fold 1–3: xanh dương = Andy · xanh lá = GPT v2.2 · đỏ = RF-DETR top 10 (checkpoint cuối)](figs/luoi_15_anh_kiem.jpg)

**Đọc Hình 3–4 (V1, Claude xem từng ảnh):**
- **Ảnh nhiều vết (P01, P03, P12, P13):** box đỏ **mảnh, dọc sợi**, trùng nhiều box Andy — model học đúng kiểu vết chuẩn Hydro; GPT v2.2 (xanh lá) chỉ khoanh 1–2 vết to.
- **Vết to rõ (P05, P09):** cả GPT lẫn RF-DETR trúng.
- **Ảnh sạch (P07, P18, P20, P25 — Andy 0 vết):** RF-DETR vẫn có 10 box vì **ép top 10** → nguồn báo nhầm chính; ở ngưỡng score điểm của chúng thấp → cần **ngưỡng / số nháp theo điểm**, không cố định 10.
- **P18 (dây khác, nhiều sợi nhỏ):** box to phủ nhiều sợi — model chưa thấy loại dây này khi train (đa dạng dây là việc của dữ liệu).

## 5. Kết luận
**Thuật toán (RF-DETR ô dải độ phân giải gốc, công thức LVL) có hiệu quả trên dataset LineVue chuẩn Hydro:** chỉ ~20 ảnh đã học đúng kiểu vết, recall ngang prompt GPT tốt nhất, bắt vết nhỏ. **Chưa đủ làm nháp:** precision thấp, điểm tin cậy thấp, báo nhầm trên ảnh sạch, chưa quen dây khác — **toàn là triệu chứng thiếu dữ liệu**. So mốc LVL (🔒 v1.5): 45 → 85 ảnh còn tăng.
Giới hạn: 15 ảnh / 43 vết kiểm · 1 seed · 25 ảnh đã xem (khám phá) · pilot đã dùng làm train (QĐ 102).

## 6. Áp dụng vào AutoLine (QĐ 104 — Andy #846 "xu hướng đã rõ sẽ áp dụng vào autoline")
| # | Áp dụng | Ở đâu | Mã | Ghi chú |
|---|---|---|---|---|
| 1 | **RF-DETR ô dải độ phân giải gốc (công thức EXP-021) = detector chính thức của AutoLine** cho LineVue chuẩn Hydro | Stage 2 / Gate 4 — FID-011 cấu hình gốc | ALN-141 | khớp bộ FINAL (Stage 2 = detector học nhãn khách) |
| 2 | **Gom nhãn chuẩn Hydro là ưu tiên** (pilot 25 + E2 10 + E3 20 + lô Stage 1) → train lại cùng công thức ở mốc **~50 / ~100 / ~170 ảnh**, chấm trên tập mới không chung video → **đường học** | Stage 1 → 2 | ALN-152 (mới) | đo cả P / ngưỡng / ảnh sạch / loại dây |
| 3 | Từ mốc ~50 ảnh: **RF-DETR làm nguồn nháp song song GPT** (gộp, bù vết nhỏ GPT sót) — đo bằng giờ công như E3 | Stage 1 | ALN-152 | **đổi bộ FINAL** (cold start = GPT + người; detector ở Stage 2) → ghi chú trong lưu đồ, CONS-040 chưa sửa văn bản — Andy xác nhận khi tới mốc |
| 4 | Cách lấy nháp: **cổng ảnh theo điểm + IoMin-NMS + top K, không nối box** (§3c: P 0,10 → 0,18 lạc quan); thêm ảnh sạch + đa dạng loại dây vào train | Stage 2 | ALN-152 | từ Hình 4 + §3c |
| 5 | Code `a.py` (ô, NMS, coco, chấm) dùng lại cho Gate 4 | — | ALN-141 | đã chạy thật |

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.2 | 2026-11-03 | Andy #849: §3c L-b offline (cổng ảnh + IoMin → P 0,18 sát GPT v2.3; không nối box) · §6 dòng 4 cập nhật |
| v1.1 | 2026-11-03 | Andy #848: §3b vì sao P thấp (box sai theo nhóm + điểm tin cậy) |
| v1.0 | 2026-11-03 | Andy #846: báo cáo thử nghiệm A đầy đủ hình (4 hình: so GPT · recall theo số nháp · 4 ảnh · lưới 15 ảnh kiểm) + QĐ 104 áp dụng |
