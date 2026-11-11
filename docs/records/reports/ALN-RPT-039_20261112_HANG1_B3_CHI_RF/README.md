# ALN-RPT-039 — Hạng 1 "B3 chỉ RF": chỉ số Accuracy · Precision · Recall · F1, vị trí trong lưu đồ James và luật áp dụng
ID: ALN-RPT-039 | Version: v1.2 | Status: DRAFT — chờ Andy đọc | Date: 2026-11-12
Truy vết: SRS-S1-004 · SRS-CS-004 · QĐ 107 / 161 / 164 / 201 / 250 · [EXP-092](../../../../experiments/ALN-EXP-092_20261112_GO_CHAN_HAU_XU_LY/README.md) · [EXP-082](../../../../experiments/ALN-EXP-082_20261112_LUAT_GOP_GPT_RF/README.md) · [EXP-046](../../../../experiments/ALN-EXP-046_20261108_GOP_U2_VA_GOP_XIEN/README.md) · [ALN-RPT-038 §9](../ALN-RPT-038_20261111_TONG_KET_PHIEN36_VA_KE_HOACH/README.md) · bước pipeline 8 (ô 5 "Good enough?") → Stage 1
Owner: Andy Phan | Author: Claude | Số: [chi_so.json](chi_so.json) · Hình: [ve_chi_so.py](ve_chi_so.py) · [ve_hinh.py](ve_hinh.py) → [figs/](figs/) | Word: `ALN-RPT-039_HANG1_B3_CHI_RF.docx`

## 1. Kết quả chính — Accuracy · Precision · Recall · F1
Dữ liệu: pilot T11 23 ảnh / 76 vết (RF out-of-fold, 2 seed) · Q4 30 ảnh / 55 vết (3 seed) — trung bình seed, [EXP-092](../../../../experiments/ALN-EXP-092_20261112_GO_CHAN_HAU_XU_LY/README.md). Số chính LineVue = IoU 0,3 (QĐ 161), kèm IoU 0,5.
**Accuracy (phát hiện) = TP / (TP + FP + FN)** — bài toán tìm box không có "âm đúng" (TN), nên đây là cách tính accuracy chuẩn cho phát hiện.

**IoU 0,3:**
| Bộ | Cách | TP | FP | FN | **Accuracy** | **Precision** | **Recall** | **F1** | Thao tác / ảnh |
|---|---|---|---|---|---|---|---|---|---|
| pilot | B0 hiện hành | 41,5 | 85,5 | 34,5 | 0,26 | 0,33 | **0,55** | 0,41 | 4,63 |
| pilot | Chỉ RF (IoMin) | 37,0 | 58,5 | 39,0 | 0,28 | 0,39 | 0,49 | 0,43 | 3,80 |
| pilot | B3 GPT + RF | 39,5 | 65,5 | 36,5 | **0,28** | 0,38 | 0,52 | **0,44** | 4,04 |
| pilot | **HẠNG 1: B3 chỉ RF** | 32,0 | **41,0** | 44,0 | 0,27 | **0,44** | 0,42 | 0,43 | **3,39** |
| Q4 | B0 hiện hành | 21,3 | 112,7 | 33,7 | 0,13 | 0,16 | 0,39 | 0,23 | 4,19 |
| Q4 | Chỉ RF (IoMin) | 21,0 | 74,7 | 34,0 | 0,16 | 0,22 | 0,38 | 0,28 | 3,10 |
| Q4 | B3 GPT + RF | 24,7 | 83,0 | 30,3 | 0,18 | 0,23 | **0,45** | 0,30 | 3,34 |
| Q4 | **HẠNG 1: B3 chỉ RF** | 20,7 | **55,7** | 34,3 | **0,19** | **0,27** | 0,38 | **0,32** | **2,59** |

**IoU 0,5:**
| Bộ | Cách | TP | FP | FN | Accuracy | Precision | Recall | F1 |
|---|---|---|---|---|---|---|---|---|
| pilot | B0 hiện hành | 28,0 | 99,0 | 48,0 | 0,16 | 0,22 | **0,37** | 0,28 |
| pilot | **HẠNG 1: B3 chỉ RF** | 21,0 | **52,0** | 55,0 | 0,16 | **0,29** | 0,28 | 0,28 |
| Q4 | B0 hiện hành | 8,0 | 126,0 | 47,0 | 0,04 | 0,06 | 0,15 | 0,09 |
| Q4 | **HẠNG 1: B3 chỉ RF** | 11,0 | **65,3** | 44,0 | **0,09** | **0,14** | **0,20** | **0,17** |
Đủ 4 cách ở IoU 0,5: [chi_so.json](chi_so.json).

![chỉ số](figs/chi_so_acc_p_r_f1.png)
*Cách đọc: mỗi ô là một bộ × một ngưỡng IoU; cột viền đen = Hạng 1. Cao hơn = tốt hơn.*

![P–R](figs/p_r.png)
*Cách đọc: mỗi chấm là một cách; lên trên = ít box rác, sang phải = ít sót vết; đường xám = cùng F1.*

**Đọc số (3 dòng):**
1. Hạng 1 có **Precision cao nhất** ở mọi bộ và mọi ngưỡng; FP còn khoảng một nửa B0.
2. **F1 / Accuracy:** Hạng 1 cao nhất ở Q4 (0,32 / 0,19 @0,3; 0,17 / 0,09 @0,5); ở pilot ngang B3 GPT + RF (0,43 so 0,44).
3. **Recall thấp hơn B0** (pilot 0,42 so 0,55) — cái giá của việc bỏ GPT; nhưng thao tác người / ảnh thấp nhất (−27 % / −38 %).

## 2. Ảnh minh hoạ
![minh hoạ](figs/minh_hoa_b0_hang1.png)
*Cách đọc: cùng ảnh, hàng trên B0 (đỏ), hàng dưới Hạng 1 (xanh), trắng = người vẽ; RF seed 0. "trúng" = ghép 1–1 IoU ≥ 0,3. Chọn 2 ảnh pilot + 2 ảnh Q4 có số box giảm nhiều nhất.*
| Ảnh | B0: box · trúng | Hạng 1: box · trúng | Nhận xét |
|---|---|---|---|
| P03 | 8 · 4 | 3 · 1 | Bớt 5 box nhưng mất 3 vết (vết chỉ GPT thấy) |
| P12 | 8 · 2 | 3 · 3 | Bớt 5 box, **thêm** 1 vết trúng (box ôm sát được giữ nhờ IoU) |
| Q23 | 10 · 2 | 1 · 1 | Bớt 9 box rác, mất 1 vết |
| Q10 | 14 · 3 | 7 · 4 | Bớt 7 box, **thêm** 1 vết trúng |
→ Hạng 1 cắt rất nhiều box rác; có ảnh mất vết GPT thấy (P03, Q23), có ảnh bắt đúng hơn (P12, Q10).

**Màn hình người gán nhãn thấy** (không có đáp án — chỉ box máy cuối cùng, đánh số):
![xuất cho người](figs/xuat_cho_nguoi.png)
*Hàng trên B0 (người nhận 8 / 8 / 10 / 14 box) · hàng dưới Hạng 1 (3 / 3 / 1 / 7 box) — cùng 4 ảnh, RF seed 0.*
Màu: **đỏ = B0** (GPT + RF, bỏ trùng IoMin, GPT ưu tiên) · **xanh = Hạng 1** (chỉ RF, bỏ trùng IoU) · **trắng = ground truth** (người vẽ — chỉ dùng để chấm, người gán nhãn KHÔNG thấy). Đỏ và xanh là 2 cách chạy song song từ cùng box thô (ví dụ Q10: GPT 17 + RF 130 box thô → đỏ 14 box, đều từ GPT vì U2 IoMin bỏ hết RF; chỉ RF 130 → xanh 7 box). Vận hành chọn MỘT trong hai.

| Ảnh | Trắng (người vẽ) | Đỏ: tổng · từ GPT · từ RF · trúng | Xanh: tổng · trúng |
|---|---|---|---|
| P03 | 10 | 8 · 5 · 3 · 4 | 3 · 1 |
| P12 | 4 | 8 · 4 · 3 (+1 gộp cả hai) · 2 | 3 · 3 |
| Q23 | 5 | 10 · 4 · 6 · 2 | 1 · 1 |
| Q10 | 7 | 14 · 14 · 0 · 3 | 7 · 4 |
| **Tổng** | **26** | **40 · 27 · 12 (+1) · 11** | **14 · 9** |

## 2c. Tính công người — kéo sửa · xoá · vẽ thêm
**Đơn vị: số thao tác / ảnh** = số lần người động tay trên một ảnh, trung bình. Một thao tác là: **kéo sửa** một box lệch (box máy có tâm trong vết nhưng IoU < 0,3) · **xoá** một box rác · **vẽ thêm** một box cho vết máy sót. "Giữ" (box đúng, chỉ nhìn qua) không tính. Đếm số lần, **không phải giây** — mỗi lần tính 1. Số: [cong.json](cong.json) (script [tinh_cong.py](tinh_cong.py), cùng cách chấm EXP-078).

![công người](figs/cong_nguoi.png)
*Cách đọc: cột chồng = tổng thao tác / ảnh; vàng = kéo sửa, đỏ = xoá, xanh dương = vẽ thêm. Cột phải = vẽ tay từ đầu (không có nháp: mọi vết đều phải vẽ).*

| Bộ | Cách | Giữ | Kéo sửa | Xoá | Vẽ thêm | **Tổng / ảnh** |
|---|---|---|---|---|---|---|
| pilot | Đỏ: B0 | 1,80 | 0,59 | **3,13** | 0,91 | 4,63 |
| pilot | **Xanh: Hạng 1** | 1,39 | **0,30** | 1,48 | **1,61** | **3,39** |
| pilot | Vẽ tay từ đầu | — | — | — | 3,30 | 3,30 |
| Q4 | Đỏ: B0 | 0,71 | 0,69 | **3,07** | 0,43 | 4,19 |
| Q4 | **Xanh: Hạng 1** | 0,69 | **0,41** | 1,44 | **0,73** | **2,58** |
| Q4 | Vẽ tay từ đầu | — | — | — | 1,83 | 1,83 |

**Đọc số:**
1. Xanh **kéo sửa ít hơn** (box ôm vết đúng hơn) và **xoá ít hơn một nửa**, nhưng **vẽ thêm nhiều hơn** (pilot 1,61 so 0,91) — đúng như nhìn hình: vết máy sót người phải tự vẽ (vd. vùng đen to ở P03).
2. **Tính mỗi thao tác bằng nhau, nháp máy chưa ít công hơn vẽ tay từ đầu:** pilot xanh 3,39 ≈ vẽ tay 3,30; Q4 xanh 2,58 > vẽ tay 1,83. Lý do: xoá box rác vẫn tốn thao tác.
3. **Nhưng vẽ 1 box mới tốn công hơn xoá 1 box.** Gọi *w* = công vẽ 1 box / công xoá 1 box (kéo ≈ xoá). Hoà vốn:
| | pilot | Q4 |
|---|---|---|
| Xanh ít công hơn **vẽ tay** khi w > | **1,05** | **1,68** |
| Đỏ ít công hơn **vẽ tay** khi w > | 1,56 | 2,69 |
| Xanh ít công hơn **đỏ** khi w < | 2,77 | 6,37 |
→ Nếu vẽ 1 box mất khoảng 2 lần thời gian xoá 1 box, **xanh ít công nhất** trong 3 cách ở cả 2 bộ. Số *w* thật cần đo giờ người (Kinectrics, QĐ 119) — đây là số quyết định.

## 3. Hạng 1 nằm ở đâu trong lưu đồ James
![lưu đồ](figs/luu_do_b3_chi_rf.png)
| Giai đoạn (slide James) | Nguồn nháp | Ghi chú |
|---|---|---|
| Cold start (slide 1) — lô đầu | **GPT zero-shot** | Chưa có nhãn → RF chưa train được |
| Good enough? (ô 5) | — | Chấm trên gold; chưa đạt → thêm nhãn, train lại |
| **Stage 1 / 2 (slide 2–3)** — lô 2 trở đi | **RF-DETR + luật B3, GPT tắt** | Vòng lặp: người sửa → nhãn mới → train tiếp RF |
Hạng 2 ("B3 GPT + RF") khác Hạng 1 chỉ ở Stage 1 / 2: GPT vẫn chạy song song RF.

## 4. Luật của Hạng 1 (theo thứ tự chạy)
| # | Bước | Ngưỡng Hạng 1 | B0 | Chỗ đặt |
|---|---|---|---|---|
| 1 | RF-DETR dò theo ô trên dải cáp | như cũ | như cũ | `scripts/stage1_lo.py` `nhap()` |
| 2 | Ngưỡng điểm cả ảnh | 0,3 | 0,3 | `stage1_nhap.yaml` `rf.gate` → `S0.lay_nhap` |
| 3 | **NMS bỏ box trùng** | **IoU ≥ 0,5** | IoMin ≥ 0,5 | `S0.lay_nhap` → `H.nms_iomin` (**cần thêm IoU**) |
| 4 | Top-k | 7 box / ảnh | 7 | `rf.top_k` |
| 5 | **Gộp U2** (vẫn chạy trên RF) | **IoU ≥ 0,5** | IoMin ≥ 0,5 | `S0.gop_u2` (**cần thêm IoU**) |
| 6 | Lọc dải cáp | tâm trong mask giãn 8 px | 8 px | `loc_dai_cap_k_px` |
| 7 | Gộp vết dài (bảng **T2-G2**, QĐ 164) | khe ≤ 0,5 sợi | 0,5 sợi | `stage1_lo._gop_vet_dai` |
| 8 | GPT | **tắt** (`khong_gpt=True` có sẵn) | bật | `stage1_lo.nhap()` |
**IoU vs IoMin:** RF hay ra box to trùm đoạn cáp + box nhỏ ôm sát vết bên trong. IoMin coi là trùng → bỏ box nhỏ đúng vết; IoU coi là khác → giữ (ví dụ P12, Q10 ở §2). Bảng đặc tính kỹ thuật: Hạng 1 chỉ dùng T2-G2 như B0.

## 5. Rủi ro và việc cần làm
| Rủi ro | Xử lý |
|---|---|
| pilot / Q4 đã dùng nhiều lần → số có thể lạc quan | Nghiệm thu **một lần trên gold E3** (EXP-080) |
| Recall thấp hơn B0 (mất vết chỉ GPT thấy) | Theo dõi "vẽ thêm / ảnh" mỗi lô; nếu tăng → cân nhắc Hạng 2 |
| RF train trên pilot → chỉ dùng từ lô 2 | Đúng lưu đồ: lô 1 dùng GPT |
| Thước pilot thiếu ~22 % vết (EXP-045) | Precision thật có thể cao hơn số trên |

| # | Việc | Ai |
|---|---|---|
| 1 | QĐ đổi nháp Stage 1 sang Hạng 1 (đổi thiết kế FINAL — CONS-040) | **Andy** |
| 2 | Thêm IoU cho `S0.lay_nhap` + `S0.gop_u2`, cấu hình `stage1_nhap.yaml`, test ra đúng số EXP-092 | Claude |
| 3 | Nghiệm thu một lần trên gold E3 (README EXP-080, §5 có Accuracy / P / R / F1) | Claude chạy · Andy duyệt README |
| 4 | Lô Stage 1 tiếp dùng Hạng 1, đo giờ người thật | Andy / Kinectrics |

## 6. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v1.2 | 2026-11-12 | Andy: "cập nhật thông tin tính công và hình ảnh vào báo cáo" — §2 hình màn hình người gán nhãn + bảng box theo nguồn · §2c tính công người (kéo / xoá / vẽ thêm, so vẽ tay, hoà vốn w) |
| v1.1 | 2026-11-12 | Andy: "báo cáo chuẩn phải tập trung vào các chỉ số accuracy f1 precision recall có biểu đồ hình ảnh minh hoạ" — đưa chỉ số lên đầu, thêm Accuracy, IoU 0,5, biểu đồ chỉ số + P–R, ảnh minh hoạ B0 ↔ Hạng 1 |
| v1.0 | 2026-11-12 | Andy: "viết báo cáo chi tiết ra file word Hạng 1: B3 chỉ RF phân tích và đính vào lưu đồ thế nào rule gì" |
