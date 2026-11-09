# ALN-EXP-046 — Luật gộp nháp: 046A truy vết pipeline (vết bị mất ở bước nào) · 046B U2r · 046C gộp xiên
ID: ALN-EXP-046 | Version: v0.5 | Status: DRAFT | Date: 2026-11-08
Truy vết: SRS-CS-004 · SRS-S1-004 · QĐ 164 / 166 (gộp 0,5 sợi, chuỗi gộp hết) · QĐ 170 · QĐ 171 (REF-016 v1.1 V6b / V6c) · **QĐ 172** (phương án B′ — [ALN-CONS-057](../../docs/records/consultations/ALN-CONS-057_20261108_CONSULTATION_REPORT_TONG_HOP_EXP046_GOP_U2.md) v1.0 §4) · [EXP-045](../ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/README.md) §4.1 F060 · §4.2 việc 8 | Bước pipeline: 8 (Good enough? — hậu xử lý nháp)
Owner: Andy Phan | Author: Claude | Chạy: `python scripts/run_exp.py ALN-EXP-046 -- python experiments/ALN-EXP-046_20261108_GOP_U2_VA_GOP_XIEN/g.py --buoc truy_vet` | Phần nặng: `runs/ALN-EXP-046/` (ngoài git)
Dự án: AutoLine (project_id: autoline) | Train gộp nguồn? KHÔNG — không train (dùng dự đoán đã lưu) | Chỉ số chính theo E10 (§13.1): 046A = **số vết thật bị mất theo từng bước (L_s)** · 046B / C = thao tác người / ảnh + an toàn (P / R @ IoU 0,3 — QĐ 161)
Stage: 0
Backlog: **ALN-212** · 046A: 0 USD · không GPU · không gọi GPT · **không thêm ngưỡng mới**

## 1. Mục tiêu
**Phát hiện cần kiểm (EXP-045, CONS-057):** pipeline có thể **đã thấy vết** (box RF-DETR / GPT thô đúng) nhưng **đầu ra cuối không còn biểu diễn vết đó**. Ca F060 (V0, đọc dự đoán đã lưu): RF-DETR box hạng 1, điểm 0,537, IoU 0,79 với thước → đầu ra cuối chỉ còn 3 mảnh nhỏ (IoU tốt nhất 0,20). Đọc code (`ALN-EXP-027 s0.gop_u2`, V1): GPT điểm 2,0 luôn xếp trước; box RF lớn chứa mảnh GPT có IoMin = 1 ≥ 0,5 → box RF bị bỏ. 3 ô FN `gop_xien`: đoạn vết xiên theo sợi không gộp vì `gop_vet_dai` đòi chồng ngang ≥ 50 %.

Theo QĐ 172, thí nghiệm chia 3 phần, **chỉ 046A chạy bây giờ**:
| Phần | Câu hỏi | Khi nào |
|---|---|---|
| **046A truy vết** | Vết thật mất / biến dạng ở **bước nào** (gate + top 7 · U2 · lọc dải cáp · gộp vết dài)? U2 bỏ bao nhiêu box RF, trong đó bao nhiêu biểu diễn đúng vết? Rác (audit) do nguồn nào? | **ngay** (README này) |
| 046B U2r | Đổi luật "box RF chứa mảnh GPT" có giảm mất vết mà không thêm rác / thao tác? | sau thước mới (ALN-197) — README v0.4 |
| 046C gộp xiên | Gộp đoạn vết xiên theo trục sợi có giảm thao tác mà không gộp nhầm? | sau 046B — README v0.4 / v0.5 |

**Đã biết trước khi chạy (cross-check 08/11, V0 — đếm lại nhãn audit có sẵn, không chạy mới):** 50 / 85 box audit **đã có nguồn** trong `runs/ALN-EXP-045/o.json` (A: RF 24 · GPT 16; B: RF 5 · GPT 5); chỉ C (35, box sau gộp 0,5 sợi) chưa có. Trên A + B: **GPT 21 box → rác thật 10 (N01 4) · thước thiếu 6** · **RF 29 box → rác thật 12 (N01 5) · thước thiếu 7** → rác chia **gần đều 2 nguồn**; đổi ưu tiên G ↔ R không tự giảm rác (căn cứ cho 046B). Mẫu nhỏ, chọn vì bị xoá — không suy rộng.

**Căn cứ từ EXP-045 v1.0 (V0):** 85 box máy bị tính "xoá" (mẫu chọn vì bị xoá, **không** phải mẫu ngẫu nhiên): rác thật 35 · bất định 14 · có vết thật 36 (thước thiếu 19 · hình học 9 · vết đúng 8) · pilot (A) thiếu vết 30 % · `gt_rong` 17 ô · rác lớn nhất N01 bụi / mốc 42,9 % — **chưa biết nguồn G / R** · FN `may_lech` 17 / 25 (thước rộng 9 · dày đặc 4 · gộp xiên 3).

## 2. Kế hoạch 046A + tiêu chí (chốt TRƯỚC khi chạy — không sửa sau)
**Đầu vào (chỉ đọc, đã lưu):** RF-DETR `runs/ALN-EXP-032/q4/preds/p23_hydro1_s{0,1,2}.json` (Q4) + dự đoán pilot out-of-fold như EXP-044 bước `hoc` · GPT v2.3 `goi_q4_v23_3luot.jsonl` (lượt 0 như cấu hình hiện hành) + pilot tương ứng · mask dải cáp · bảng sợi EXP-044 (`soi_px.json`, sha khoá ở `stage1_nhap.yaml`) · thước cũ pilot T11 (23 ảnh) + Q4 (gọi tên **`Q4_legacy_diagnostic`**) · nhãn audit EXP-045 (`f1_andy_v1_20261108_sua1.csv`, sha trong `ket_qua.json`). **Cấu hình chạy = đúng `configs/stage1_nhap.yaml`** (gate 0,3 · top 7 · U2 · k = 8 · gộp 0,5 sợi) — không biến thể, không ngưỡng mới.
**Giới hạn đầu vào (kiểm thật 08/11):** box RF đã lưu là **sau NMS giữa ô cắt** (`nms_keep`, ngưỡng thấp ~0,13), **trước** gate / top 7 / U2 → truy được từ gate trở đi; box trước NMS **không có** (muốn có phải chạy lại model — ngoài 046A).

**Ba nhóm audit đến từ 3 phiên bản pipeline khác nhau (kiểm code `f1.py gom`, 08/11):** A = pilot, `gop_u2(G, R)` **không** lọc dải cáp, **không** gộp dài · C = Q4 seed 0, `ap_gop(gop_u2(G, R), 0,5 sợi)` · B = lô L01 (`stage1_lo` đầy đủ) — **L01 không thuộc đầu vào 046A**. → đối chiếu audit phải theo đúng phiên bản đã sinh box (bước 4).

**Bước `truy_vet`:**
1. **Bảng truy vết từng box** (`runs/ALN-EXP-046/truy_vet_<tap>_s<seed>.jsonl`). Giai đoạn đầu gọi **`raw_input`**: RF = sau NMS giữa ô cắt, trước gate / top 7 / U2 · GPT = đầu ra lượt 0 theo cấu hình hiện hành, trước mọi hậu xử lý · **không có RF trước NMS**. Trường: `source` (GPT / RF) · `source_box_id` · `raw_score` (GPT = null) · `raw_xyxy` · `after_gate_topk` · `after_u2` · **`drop_reason`** (`gate` · `topk` · `u2_rf_bi_gpt_chua` · `u2_gpt_bi_rf_chua` · `u2_giao_khong_chua` · `mask` · `gop_dai`) · `matched_source_box` (box gây loại) · `after_mask` · `after_long_merge` · **`merge_parent_ids`** · `final_xyxy`.
2. **L_s — vết thật bị mất theo từng bước** (chỉ số chính). "Được biểu diễn" ở một bước = vết thước được **ghép 1–1** với một box máy của bước đó. **Hai phép ghép độc lập, báo riêng, không lấy hợp:** (i) IoU ≥ 0,3 — dùng `autoline.score.match(by_class=False)` (1–1, cực đại số cặp rồi tổng IoU, sắp theo id nên không phụ thuộc thứ tự duyệt — cùng hàm EXP-044); (ii) ghép tâm 1–1 — tâm vết thước trong box máy (dung sai `cham.tam_no_*` như EXP-044), mỗi box máy dùng cho **tối đa 1 vết**; nhiều cặp hợp lệ → cực đại số cặp, hoà → khoảng cách tâm nhỏ nhất rồi id. Một box máy **không** được tính cho nhiều vết. 1-nhiều / nhiều-1 ghi **riêng** (số box máy chứa ≥ 2 tâm vết · số vết có ≥ 2 box máy), không cộng thành TP. Bước: `raw_input` · sau gate · sau top 7 · (gate + top 7 gộp) · sau U2 · sau mask · sau gộp dài. Mỗi bảng ghi **mẫu số**: số ảnh có dự đoán hợp lệ · số vết thước · số vết loại / không đánh giá được + lý do; **theo từng tập (pilot · Q4 — không gộp) × từng seed** + tổng theo ảnh / video; seed **không** là mẫu ảnh độc lập. Ô không có dữ liệu để trống.
3. **Box RF bị U2 bỏ:** đếm tách 4 nhóm **loại trừ nhau** (RF bị GPT chứa · GPT bị RF chứa · giao không chứa · khác) · **phân bố điểm RF** theo 6 **thuộc tính có thể chồng lấn** (bị U2 bỏ · được giữ · khớp thước · không khớp · chứa GPT · bị GPT chứa) — hình ghi rõ "thuộc tính chồng lấn, không cộng ra tổng box RF" + 1 bảng **phân hoạch loại trừ** (bị bỏ / giữ × khớp / không khớp) · **không đặt ngưỡng** · tái hiện F060 (Q4 ảnh Q10, seed 0 — **thuộc** tập chạy).
4. **Truy nguồn 85 box audit** EXP-045 — luật khoá: (i) **A, B dùng `nguon` đã lưu** trong `o.json` (không đối chiếu lại); A được **kiểm** thêm: box A phải trùng toạ độ một box ở giai đoạn `after_u2` của bảng pilot (cùng dự đoán, cùng luật → kỳ vọng trùng, sai số ≤ 0,5 px mỗi cạnh) — lệch → ghi `unmatched` + lý do, nguồn vẫn theo `o.json`; (ii) **C** (box sau gộp, Q4 seed 0): khớp toạ độ (≤ 0,5 px mỗi cạnh) với box `final` của bảng Q4 seed 0 dựng theo **đúng phiên bản sinh C** (U2 → gộp 0,5 sợi, không lọc dải cáp — như `f1.py gom`) → lineage qua `merge_parent_ids` → nguồn `G` / `R` / `gộp(G+R)` / `gộp(G)` / `gộp(R)`; (iii) 1 box audit khớp > 1 box truy vết hoặc ngược lại → `mo_ho`, không ép; không khớp → `unmatched` + lý do. Bảng nhãn audit (rác thật · N01 · thước thiếu · hình học · vết đúng · bất định) × nguồn, **A / B / C báo riêng** (3 phiên bản pipeline khác nhau).
5. **Bảng từng FN** — đọc theo 4 loại, **không gọi mọi FN là lỗi detector**: không có box `raw_input` phù hợp (có thể lỗi phát hiện) · có box thô nhưng mất ở hậu xử lý (lỗi pipeline) · có box nhưng hình học không hợp thước (xem cả dự đoán lẫn quy ước vẽ) · thước thiếu / vẽ rộng (không quy cho detector). Bảng (25 ô E của EXP-045 + mọi vết thước mất ở bước 2): raw ids GPT / RF liên quan · final ids · khoảng cách tâm / bề rộng sợi · IoA 2 chiều (giao / diện tích box thước · giao / diện tích box máy) · `pipeline_loss_stage` · ca protocol (V6b / V6c / V8 / V9 / khác).

| ID | Tiêu chí | Cách báo (không ngưỡng chọn — 046A chỉ đo) | Đơn vị |
|---|---|---|---|
| A1 | **Lỗi U2** | ca = box RF bị U2 bỏ mà (i) trước U2 ghép 1–1 được một vết thước (IoU 0,3 **hoặc** ghép tâm — ghi phép nào), **và** (ii) sau U2 vết đó **không còn** được biểu diễn (cùng phép ghép) → liệt kê từng ca (ảnh · seed · điểm). **F060 (Q10, seed 0) là ca kiểm chứng**, báo riêng "đã biết" | box |
| A2 | **Mức vận hành** | L_s từng bước (gate · top 7 · U2 · mask · gộp dài): **tử số / mẫu số**, số ảnh / video có mất vết, theo tập × seed — **không đặt % tuỳ tiện**; nhận định "đáng sửa" để Andy quyết khi xem số | vết |
| A3 | Truy nguồn rác | bảng nhãn audit × nguồn; số box không khớp được (ghi lý do) | box |
| A4 | FN | bảng từng FN đủ cột; số FN theo `pipeline_loss_stage` | vết |
Kết luận 046A — 2 tầng, đo không chọn. **Tầng 1 (lỗi U2 — không để lỗi đã biết biến mất):** **(1) ĐÃ BIẾT + CÓ LỖI MỚI** = F060 tái hiện và ≥ 1 ca A1 mới · **(2) ĐÃ BIẾT, CHƯA THẤY LỖI MỚI** = F060 tái hiện, không ca mới trong phạm vi đã kiểm · **(3) CHƯA TÁI HIỆN ĐƯỢC F060** = điều tra sai khác đầu vào / cấu hình / cách tái hiện — **không** đồng nghĩa U2 không lỗi; dừng diễn giải, báo Andy. **Tầng 2 (mức vận hành, A2):** U2 / gộp dài là bước mất vết **lớn nhất hoặc ngang lớn nhất** → mở 046B / C sau thước mới · **bước khác mất nhiều hơn rõ** → 046B / C xuống sau ALN-199. Andy quyết khi xem số. Giới hạn: thước cũ (thiếu vết, vẽ rộng) → L_s là **mô tả**, tính lại trên thước mới khi ALN-197 xong.

**Kiểm theo bài học LVL (ALN-REF-008 §11c.7 · AIMS E11):**
| Ô | Điền |
|---|---|
| Đơn vị đếm + luật vết nhỏ (BH-M1) | box (bảng truy vết, A1, A3) · vết thước (L_s, A2, A4); không bỏ box / vết nhỏ |
| Cách ghép: tâm 1–1 + chỉ số E10; số phụ nếu có (BH-M2) | "được biểu diễn" = ghép @ IoU 0,3 **hoặc** ghép tâm — báo cả hai; IoA 2 chiều kèm |
| IoU + lý do theo cỡ box chuẩn (BH-M3) | 0,3 — vết LineVue mảnh (QĐ 161) |
| Nguồn gốc thước (BH-M4) | pilot = nhãn Andy T11 (23 ảnh, bỏ P17 / P19) · Q4 = `Q4_legacy_diagnostic` (vẽ trước REF-016 v1.1) · nhãn audit EXP-045 (1 người, T5 chưa xong) |
| Luật kết luận 3 trạng thái + KTC (BH-M5) | §2 trên (2 tầng); đếm thô theo tập × seed + theo ảnh / video, không KTC (không so cấu hình) |
| Chọn cấu hình trên tập nào; test đọc mấy lần (BH-M7 / M8) | **không chọn gì** ở 046A; Q4 cũ đã mở để audit (EXP-045 §2.4) — đọc làm chẩn đoán |
| Giao nhau train ↔ kiểm theo video + vết (BH-D3 / M9) | không train; RF-DETR pilot out-of-fold (EXP-044) |
| GPU dài (BH-P3) | không GPU |
| Số trích từ EXP khác (BH-R8, E14) | EXP-044 dự đoán + `soi_px.json` · EXP-045 `ket_qua.json` / CSV audit · EXP-032 dự đoán Q4 |

## 3. Cách chạy (dữ liệu + thẻ ALN-DS, model, config.yaml, seed)
- **Test trước** `tests/test_truy_vet.py` (đỏ trước khi viết code; **test (1) không đạt → dừng, không chạy 046A**): (1) chạy truy vết với cấu hình `stage1_nhap.yaml` cho **đúng đầu ra cuối** như `stage1_lo` / EXP-044 hiện hành trên 1 ảnh mẫu (không đổi hành vi); (2) ca dựng tay "box RF to chứa mảnh GPT" → `drop_reason = u2_rf_bi_gpt_chua`, `matched_source_box` = mảnh GPT; (3) 2 box gộp → `merge_parent_ids` đủ 2 id; (4) L_s: vết có box ở bước trước, mất ở bước sau → đếm mất đúng 1; (5) **ghép 1–1**: 1 box máy chứa tâm 2 vết → chỉ 1 vết được biểu diễn, ghi 1 ca nhiều-1; kết quả không đổi khi đảo thứ tự box; (6) tái dựng box C (Q4 seed 0) trùng `o.json` ≤ 0,5 px; (7) hàm thuần không đọc tệp.
- **Code:** `g.py --buoc truy_vet` dùng lại `gop_u2` (EXP-027), `gop_vet_dai` + `soi_cho_anh` (`src/autoline/be_rong_soi.py`), nạp pilot / Q4 như EXP-044 `gv.py` / EXP-032 `tp.py`; **không sửa hàm cũ** — bản có ghi vết đặt cạnh, test (1) bảo đảm cùng kết quả.
- Không đổi `configs/stage1_nhap.yaml`. Seed: dự đoán RF 3 seed Q4 (0 / 1 / 2) · pilot seed 0 / 1 như EXP-044.
- Đầu ra: `runs/ALN-EXP-046/` (bảng jsonl) · `experiments/ALN-EXP-046_…/ket_qua_046a.json` · hình `figs/` (L_s theo bước · phân bố điểm RF 6 nhóm · F060).

### 046B / 046C — thiết kế chốt theo tư vấn (CONS-059 v1.0 §4 + QĐ 174) — chạy sau thước mới, README v0.6 riêng khi mở
- **D1 = C (QĐ 174):** chọn luật trên dự đoán model hiện tại **out-of-fold**, **khoá**, xác nhận 1 lần trên model RF-DETR train lại; **tiêu chí dừng:** model mới đổi kết luận (cải thiện → có hại hoặc ngược lại) → lấy model mới, chạy lại out-of-fold; nghiệm thu chỉ trên **video mới có box** (ALN-205); Q4 = xác nhận có kiểm soát.
- **046B:** U2 baseline trên thước mới → **U2r-0.5** (τ cố định — D5); U2r-all mô tả · "chứa" = IoMin theo diện tích box GPT ≥ 0,5 và RF ≥ 0,5 → **giữ RF, bỏ mảnh GPT** · **D3:** ghi **phản thực tế "nếu thêm điều kiện làn"** cho mọi ca giữ RF · **D4:** GPT giữ 2,0 · bảng "RF giữ thêm vô ích".
- **046C:** X0 vs X2 (chiếu 4 góc lên trục sợi, `overlap_t ≥ 0,5`, `gap_s ≤ 0,5 sợi`, chuỗi gộp hết — QĐ 166, không áp vùng `region_box`); đo **bắc cầu** (`overlap_t` 2 đầu chuỗi, chuỗi chứa ≥ 2 vết) · tỉ lệ chuỗi đúng hoàn toàn · bộ cặp D8 = C (tự động từ thước mới + Andy 30–50 cặp biên).
- **Tiêu chí:** an toàn là cổng (R_cand − R_base ≥ −0,02 · box đúng bị loại · L_s · gộp nhầm), thao tác / ảnh là mục tiêu · so cặp theo ảnh · bootstrap theo video · % video cải thiện / % ảnh xấu · 3 trạng thái · báo 3 phần · **MDE ước trước** = 2,8 · s_d / √(số video) từ thao tác từng ảnh EXP-044 (GPT Q12).

*(khung v0.4, giữ để đối chiếu):*
- **Điều kiện mở:** ALN-197 xong pilot + Q4 (`Q4_ref016_v11`) · kết quả 046A · README v0.4 Andy duyệt.
- **046B:** chạy lại **U2 baseline trên thước mới** trước · U2 vs **U2r-0.5** (chính); U2r-all chỉ mô tả · luật "box RF chứa mảnh" theo **làn trục sợi** (`gap_t`) · điểm GPT hiệu chỉnh (precision GPT đo được) chỉ nếu 046A cho thấy cần.
- **046C:** X0 luật hiện hành vs X2 gộp xiên = **chiếu 4 góc box lên trục sợi θ** (`goc_soi`), chồng theo trục ngang sợi ≥ 50 %, khe dọc sợi ≤ 0,5 sợi (QĐ 164 / 166 — chuỗi gộp hết, **không** trần số đoạn) · không áp trong vùng dày đặc (V8) · **không** chặn theo bề rộng / vùng biên · kiểm tham số bằng bộ cặp `same_defect` / `different_defect` trên thước mới.
- **Tiêu chí 046B / C:** 2 nhóm chỉ số (công người: thao tác chia loại · an toàn: P / R / F1 @ 0,3 / 0,5 · box audit đúng bị loại · L_s · gộp nhầm) — **không chọn chỉ vì nhóm công người** · so cặp theo ảnh · bootstrap **theo video** · % video cải thiện · % ảnh xấu đi · 3 trạng thái (cải thiện / chưa đủ / **có hại**) · 0,1 thao tác / ảnh và ΔR ≤ 0,02 ghi rõ "ngưỡng vận hành chọn tay" · báo 3 phần (P / R / F1 chuẩn · audit-corrected · pipeline loss).

### Giới hạn gold E3
`CUNG_VIDEO_KHAC_KHUNG`: gold E3 cùng 14 lượt quay với ảnh pilot, khác cụm khung (gom toàn kho, gap 30) — **không phải "độc lập theo video"**. Ảnh cùng cụm gold đã loại khỏi train (QĐ 114: P17 / P19 · CA-027); kiểm ở `data/DATASET_TABLE.md` mục "Kiểm rò theo cụm khung" + guard `preflight('train', …)`. Thí nghiệm này **không** chấm E3.

## 4. Kết quả (số ghi mức V0–V3; hình chèn tại chỗ)
—
## 5. Kết luận: —
## 6. Đánh giá, bài học, vì sao không chọn phương án khác
—
## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.5 DRAFT | 2026-11-08 | Bản cuối trình duyệt (QĐ 174): **046A không đổi** (sẵn chạy khi Andy duyệt) · 046B / C chốt thiết kế theo CONS-059 v1.0 §4 — D1 = C + tiêu chí dừng · D3 phản thực tế làn · D4 / D5 = A · X2 + bắc cầu · D8 = C · MDE ước trước |
| v0.4 DRAFT | 2026-11-08 | Sửa theo GPT vòng 2 (duyệt có điều kiện 046A — [nguyên văn](../../docs/records/consultations/ALN-CONS-056/gpt_vong2_duyet_exp046_v03_20261108.md), CONS-057 v1.1 §8): **ghép 1–1** cho IoU và ghép tâm, 2 phép độc lập, không hợp · kết luận 2 tầng (F060 = ca đã biết, 3 trạng thái) · **luật đối chiếu 85 box audit** (A / B dùng `nguon` đã lưu; C qua lineage `merge_parent_ids`, ≤ 0,5 px; `mo_ho` / `unmatched`) · `raw_input` (RF sau NMS ≠ GPT lượt 0) · 6 thuộc tính điểm RF ghi **chồng lấn** + bảng phân hoạch · tách gate / top 7 · 4 loại đọc FN · mẫu số theo tập × seed, không gộp pilot + Q4. **Cross-check Claude (V0):** 50 / 85 box audit đã có nguồn — rác chia gần đều GPT 10 / 21 · RF 12 / 29; 3 nhóm audit từ 3 phiên bản pipeline (A U2 · C U2 + gộp · B L01 ngoài đầu vào) · thêm test (5)(6) |
| v0.3 DRAFT | 2026-11-08 | **QĐ 172** (B′, CONS-057 v1.0): tách 046A / B / C · **046A truy vết** chạy được (schema `drop_reason` / `merge_parent_ids` · **L_s** theo bước · phân bố điểm RF 6 nhóm · truy nguồn 85 box audit · bảng từng FN · A1 "tồn tại" tách A2 "mức vận hành") · **bỏ** lưới 4 biến thể · bỏ ± 20° (chiếu 4 góc lên trục sợi) · bỏ chuỗi ≤ 4 (trái QĐ 166) · 046B / C khung, mở sau thước mới · kiểm thật: dự đoán RF lưu sau NMS, trước gate |
| v0.2 DRAFT | 2026-11-08 | Rà theo EXP-045 v1.0 DONE (Andy: "cập nhật rà lại kỹ"): §1 bảng căn cứ (rác thật 41–58 % · pilot thiếu 30 % · `gt_rong` 17 · N01 42,9 % · F118 / F120 / F141 / F147) · `chan_doan` thêm (b) truy nguồn G / R / gộp của 85 box audit, (c) box audit bị bỏ / gộp theo biến thể · G2c không bỏ thêm box "vết thật" · G3b chấm hiệu chỉnh theo audit (khoảng) · giới hạn: hướng thiên lệch, không bảo đảm V3b · gửi tư vấn CONS-056 v0.2 |
| v0.1 DRAFT | 2026-11-08 | Kế hoạch (ALN-212, QĐ 170) — chờ Andy duyệt README (QĐ 109) |
