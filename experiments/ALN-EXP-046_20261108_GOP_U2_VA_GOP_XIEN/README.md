# ALN-EXP-046 — Luật gộp nháp: 046A truy vết pipeline (vết bị mất ở bước nào) · 046B U2r · 046C gộp xiên
ID: ALN-EXP-046 | Version: v0.7 | Status: APPROVED (QĐ 184, [nguồn](../../docs/records/source/20261108_andy_aln_qd184_duyet_exp046_v07_2b.md); v0.6 QĐ 178; 046A DONE; §2B theo QĐ 183 — chạy sau ALN-199 + ALN-197) | Date: 2026-11-08
Truy vết: SRS-CS-004 · SRS-S1-004 · QĐ 164 / 166 (gộp 0,5 sợi, chuỗi gộp hết) · QĐ 170 · QĐ 171 (REF-016 v1.1 V6b / V6c) · **QĐ 172** (phương án B′ — [ALN-CONS-057](../../docs/records/consultations/ALN-CONS-057_20261108_CONSULTATION_REPORT_TONG_HOP_EXP046_GOP_U2.md) v1.0 §4) · [EXP-045](../ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/README.md) §4.1 F060 · §4.2 việc 8 | Bước pipeline: 8 (Good enough? — hậu xử lý nháp)
Owner: Andy Phan | Author: Claude | Chạy: `python scripts/run_exp.py ALN-EXP-046 -- python experiments/ALN-EXP-046_20261108_GOP_U2_VA_GOP_XIEN/g.py --buoc truy_vet` | Phần nặng: `runs/ALN-EXP-046/` (ngoài git)
Dự án: AutoLine (project_id: autoline) | Train gộp nguồn? KHÔNG — không train (dùng dự đoán đã lưu) | Chỉ số chính theo E10 (§13.1): 046A = **số vết thật bị mất theo từng bước (L_s)** · 046B / C = thao tác người / ảnh + an toàn (P / R @ IoU 0,3 — QĐ 161)
Stage: 0
Backlog: **ALN-212** · 046A: 0 USD · không GPU · không gọi GPT · **không thêm ngưỡng mới**

## 1. Mục tiêu
**Phát hiện cần kiểm (EXP-045, CONS-057):** pipeline có thể **đã thấy vết** (box RF-DETR / GPT thô đúng) nhưng **đầu ra cuối không còn biểu diễn vết đó**. Ca F060 (V0, đọc dự đoán đã lưu): RF-DETR box hạng 1, điểm 0,537, IoU 0,79 với thước → đầu ra cuối chỉ còn 3 mảnh nhỏ (IoU tốt nhất 0,20). Đọc code (`ALN-EXP-027 s0.gop_u2`, V1): GPT điểm 2,0 luôn xếp trước; box RF lớn chứa mảnh GPT có IoMin = 1 ≥ 0,5 → box RF bị bỏ. 3 ô FN `gop_xien`: đoạn vết xiên theo sợi không gộp vì `gop_vet_dai` đòi chồng ngang ≥ 50 %.

Theo QĐ 172, thí nghiệm chia 3 phần **chạy theo thứ tự**; từ v0.6 **cả 3 phần có kế hoạch đủ để chạy trong README này** (Andy duyệt 1 lần — phiên 29: "tại sao không gom hết vào cùng 1 lần"). Đổi kế hoạch sau khi duyệt → phiên bản mới + Andy duyệt lại (QĐ 109).
| Phần | Câu hỏi | Khi nào chạy (cổng) | Kế hoạch |
|---|---|---|---|
| **046A truy vết** | Vết thật mất / biến dạng ở **bước nào** (gate + top 7 · U2 · lọc dải cáp · gộp vết dài)? U2 bỏ bao nhiêu box RF, trong đó bao nhiêu biểu diễn đúng vết? Rác (audit) do nguồn nào? | **ngay** khi duyệt | §2 |
| **046B NMS × U2** *(v0.7 — QĐ 183)* | Bỏ luật "bị chứa = trùng" ở NMS và / hoặc U2 có giữ được box ôm sát vết mà không thêm đáng kể rác / thao tác? Bước nào góp bao nhiêu? | **sau ALN-199** (QĐ 183) **và** ALN-197 pilot vẽ lại xong **và** Andy duyệt v0.7 | §2B |
| **046C gộp xiên** | Gộp đoạn vết xiên theo trục sợi có giảm thao tác mà không gộp nhầm? | 046B có kết luận (dùng nhánh thắng ở 046B; không nhánh nào CẢI THIỆN → B0) | §2C |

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

## 2B. Kế hoạch 046B — ma trận NMS × U2 *(v0.7 APPROVED — QĐ 183 / 184; chạy **sau ALN-199 + ALN-197**)*
**Vấn đề (046A §4.1, V0):** hai bước cùng dùng luật **IoMin ≥ 0,5 → bỏ 1 box**: (a) **NMS trong `lay_nhap`** (RF–RF, giữ box điểm cao) mất −10…−20 vết @ IoU 0,3 nhưng gần 0 vết theo tâm → box to giữ, box nhỏ ôm sát vết bị bỏ · (b) **U2** (GPT ưu tiên) mất −6…−10, gồm F060 (RF 0,537 to, khớp vết, bị bỏ vì chứa mảnh GPT). IoMin = giao ÷ diện tích box **nhỏ hơn** → box nằm trong box khác luôn có IoMin ≈ 1, nên luật coi **"bị chứa" = "trùng"**.

**Nguyên tắc chung "chứa ≠ trùng" (QĐ 183):** chỉ bỏ 1 trong 2 box khi chúng **trùng hình** — **IoU ≥ 0,5** (cùng cỡ, cùng chỗ); quan hệ chứa (IoMin cao, IoU thấp) **không** đủ để bỏ. Số **0,5** = cùng con số đang dùng cho IoMin, mức NMS thường dùng — **chọn tay, không chỉnh theo lỗi đã biết** (yêu cầu 7); độ nhạy 0,3 / 0,7 **chỉ mô tả**. Mục tiêu **không** phải giữ mọi box nhỏ, mà không xoá box có giá trị chỉ vì nằm trong box to hơn.

**Ma trận nhánh** (mọi thứ khác **giữ nguyên** giữa nhánh — gate 0,3 · top 7 · mask k = 8 · gộp 0,5 sợi · điểm GPT 2,0 · cùng dự đoán · cùng thước; yêu cầu 3):
| Mã | NMS trong `lay_nhap` | U2 | Vai trò |
|---|---|---|---|
| **B0** | IoMin ≥ 0,5 (hiện hành) | IoMin ≥ 0,5 (hiện hành) | **đường cơ sở** ("X0" trong lời Andy) |
| **B1 NMS-only** | **IoU ≥ 0,5** | hiện hành | ablation — tác dụng riêng NMS |
| **B2 U2-only** | hiện hành | **U2r-0.5** (như 046B cũ: box RF **chứa** mảnh GPT — IoMin theo diện tích GPT ≥ 0,5 — **và** điểm RF ≥ 0,5 → giữ RF, bỏ mảnh GPT) | ablation — hướng 046B đã dự kiến |
| **B3 NMS + U2** | **IoU ≥ 0,5** | **IoU ≥ 0,5** (GPT vẫn ưu tiên khi trùng) | **chính** — cùng nguyên tắc ở cả 2 bước |
| B4 U2-nguyên-tắc | hiện hành | **IoU ≥ 0,5** | ablation phụ — đủ ma trận 2 × 2 (B0 · B1 · B4 · B3) để tách tác dụng NMS / U2 / tương tác |
| B2-all · B3@0,3 · B3@0,7 | — | — | **chỉ mô tả**, không chọn |
**Hệ quả biết trước (ghi, không sửa):** NMS theo IoU giữ nhiều box RF hơn → **top 7 cắt nhiều hơn**; không đổi top_k (yêu cầu 3) — báo riêng số box bị top 7 cắt ở mỗi nhánh. U2 theo IoU giữ **cả** box RF to lẫn mảnh GPT trong ca F060 → có thể thêm thao tác xoá; đó chính là đánh đổi cần đo.

**Ghi box giữ / bỏ + lý do (yêu cầu 3):** dùng `truy_vet_anh` của 046A, thêm luật theo nhánh; `drop_reason` mới: `nms_iou` · `u2_iou_trung` · `u2r_bo_manh_gpt`; mọi nhánh ghi `runs/ALN-EXP-046/b{0..4}_<tap>_s<seed>.jsonl` cùng schema 046A.

**Đầu vào (sau ALN-199, chỉ đọc):** dự đoán RF-DETR **model train lại** (ALN-199) **out-of-fold** trên pilot · GPT v2.3 lượt 0 · **thước mới:** pilot vẽ lại theo **REF-016 v1.4** + Class Card REF-017 v0.2 (ALN-197, `quy_uoc_ve: REF016_v1.4`); Q4 vẽ lại (`Q4_ref016_v14`) nếu có, chưa có → Q4 `Q4_legacy_diagnostic` **chỉ mô tả** · danh sách lỗi 046A khoá (`ket_qua_046a.json`, sha ghi khi chạy). **Số trên thước cũ không dùng làm kết luận** (yêu cầu 6).
**Chia tập (D1 · D9):** chọn trên **pilot** (out-of-fold model mới) · khoá · **Q4 xác nhận 1 lần** · không L01 · không E3 · nghiệm thu = video mới có box (ALN-205), ngoài EXP này. D1 (cũ: chọn trên model hiện tại rồi xác nhận model mới) **thay bằng** chọn thẳng trên model mới — vì QĐ 183 lùi 046B sau ALN-199.

**Đo (mỗi nhánh so B0, theo tập × seed, so cặp theo ảnh; yêu cầu 4–5):**
1. **Số vết giữ @ IoU 0,3** (L_s từng bước + đầu ra cuối) và **@ tâm** — **báo riêng 2 phép, không gộp** (lưu ý Andy: tâm gần như không mất ở NMS → chưa gọi là detector bỏ sót).
2. **P / R / F1 @ 0,3** (kèm @ 0,5).
3. **Box rác giữ thêm** = box đầu ra không ghép vết (cả IoU 0,3 lẫn tâm) mà B0 không có; / ảnh.
4. **"Box lớn giữ — box nhỏ ôm sát bị bỏ"** = cặp (box giữ B, box bị bỏ b) với b nằm trọn trong B **và** IoU(b, vết) > IoU(B, vết) cho một vết thước — đếm ở NMS và ở U2.
5. **Thao tác người / ảnh** (giữ · kéo sửa · xoá · vẽ thêm — REF-016 §3.4; có thước mới → báo).
6. **Theo dõi lỗi đã biết:** F060 + **mọi** ca A1 046A (17 vết pilot · 24 vết Q4) + mọi vết mất ở NMS trong 046A — bảng từng ca × nhánh: còn mất / đã cứu / cứu nhưng sai hình. **Không** kết luận cơ chế đã sửa chỉ từ F060.
7. Tách tác dụng (mô tả): NMS = B1 − B0 · U2 = B4 − B0 · tương tác = B3 − B1 − B4 + B0.
8. Báo 3 phần: P / R / F1 chuẩn · audit-corrected · pipeline loss.

**Tiêu chí kết luận mỗi nhánh so B0 (chốt trước; trên pilot thước mới):**
| Trạng thái | Điều kiện |
|---|---|
| **CẢI THIỆN** | vết giữ @ IoU 0,3 **tăng**, cận dưới KTC 95 % (bootstrap theo video) **> 0** · vết giữ @ tâm **không giảm** (≥ B0 − 0,02 theo tỉ lệ) · thao tác / ảnh: cận trên KTC **≤ +0,1** (không tăng đáng kể) |
| **CHƯA ĐỦ** | an toàn đạt (tâm + thao tác) nhưng KTC vết @ IoU 0,3 chứa 0 |
| **CÓ HẠI** | tâm giảm > 0,02 **hoặc** cận dưới KTC thao tác / ảnh **> +0,1** |
Mức 0,02 · 0,1 = **chọn tay** (cổng thử 046B, **không** dùng cho K / ALN-210 — CONS-061 #11). **Chọn:** trong các nhánh CẢI THIỆN, ít thao tác / ảnh nhất; hoà (< 0,1) → **ưu tiên B3** (một nguyên tắc cho cả hai bước) · không nhánh nào CẢI THIỆN → giữ B0. Đổi `stage1_nhap.yaml` chỉ khi CẢI THIỆN + QĐ mới. **MDE tính trước khi chạy** (như cũ: 2,8 · s_d / √số video). Q4 xác nhận 1 lần, cùng 3 trạng thái, không đổi lựa chọn. Muốn đổi 0,5 hay đổi logic chứa → **biến thể mới + phiên bản README mới** (yêu cầu 7).

**Test trước (`tests/test_nms_u2.py`, đỏ trước khi viết code):** (1) B0 ≡ `truy_vet_anh` 046A ≡ pipeline hiện hành (40 ca ngẫu nhiên) · (2) NMS IoU: box nhỏ nằm trong box to (IoU < 0,5) → giữ cả hai; 2 box gần trùng (IoU ≥ 0,5) → bỏ box điểm thấp, `drop_reason = nms_iou` · (3) U2 IoU: ca F060 dựng tay (RF to chứa mảnh GPT) → giữ cả hai; GPT ≈ RF (IoU ≥ 0,5) → giữ GPT, `u2_iou_trung` · (4) U2r-0.5: RF 0,6 chứa GPT → giữ RF, bỏ GPT; RF 0,4 → như U2 · (5) đếm "box lớn giữ — box nhỏ ôm sát bị bỏ" đúng trên ca dựng tay · (6) gate / top_k / mask / gộp **giống hệt** giữa 5 nhánh (so cấu hình đầu vào) · (7) đảo thứ tự box → cùng kết quả · (8) hàm thuần không đọc tệp.
**Code (khi được chạy):** `g.py --buoc nms_u2` — tham số hoá luật bỏ trong `truy_vet_anh` (mặc định = B0, test (1) giữ nguyên hành vi); **không** sửa `S0.lay_nhap` / `S0.gop_u2` / `stage1_nhap.yaml`. Đầu ra `ket_qua_046b.json` · hình `figs/046b_*` (vết giữ theo nhánh × bước · thao tác / ảnh theo video · bảng lỗi đã biết × nhánh). **Bây giờ:** chỉ README — không chạy, không GPU, không train, không đổi pipeline production (QĐ 183).

## 2C. Kế hoạch 046C — gộp xiên theo trục sợi (chốt TRƯỚC khi chạy)
**Vấn đề (EXP-045 `gop_xien` 3 ô FN, REF-016 V6c):** `gop_vet_dai` chỉ gộp khi chồng ngang ≥ 50 % theo **trục ảnh** → đoạn vết xiên theo sợi không gộp.

**Biến thể:**
| Mã | Luật | Vai trò |
|---|---|---|
| **X0** | luật hiện hành (`gop_vet_dai`: chồng ngang ≥ 50 % trục ảnh, khe dọc ≤ 0,5 sợi) | đường cơ sở |
| **X2** | chiếu 4 góc box lên **trục sợi θ** (`be_rong_soi.goc_soi`): **`overlap_t ≥ 0,5`** (chồng theo hướng ngang sợi) · **`gap_s ≤ 0,5 sợi`** (khe dọc sợi) · **chuỗi gộp hết**, không trần số đoạn (QĐ 166) · không đo được θ → dùng luật X0 (D6 fallback) · **không** gộp box nằm trong `region_box` (REF-016 v1.3 V8) · **không** chặn theo bề rộng / vùng biên | **chính** |
| X3 | X2 + `gap_t ≤ k` (lệch làn) | **không chạy ở v0.6** — chỉ mở bằng phiên bản mới nếu X2 có gộp nhầm do lệch làn |
Chạy sau luật U2 thắng ở 046B (U2r-0.5 nếu CẢI THIỆN, ngược lại U2). Detector hiện 1 lớp → "cùng loại" (V3b) chưa kiểm được bằng máy; ghi giới hạn.

**Bộ cặp đánh giá (D8 = C):** từ thước mới pilot: cặp đoạn máy cùng ghép (tâm hoặc IoU 0,3) **1 vết thước** = `same_defect`; ghép **2 vết thước khác nhau** = `different_defect`; còn lại (không ghép / mơ hồ) = `chua_quyet` → **Andy gán 30–50 cặp biên** trên trang gán (số giờ ước sau 046A, ghi vào §4 trước khi gán) · mẫu kiểm: 10 cặp tự động Andy xem lại mù nguồn.
**Chia tập:** như 046B (chọn trên pilot · Q4 xác nhận 1 lần · không L01 · không E3) — X2 không có tham số chọn (0,5 / 0,5 cố định), pilot dùng để **đo**, Q4 để **xác nhận**.

**Đo (X2 so X0, theo tập × seed, so cặp theo ảnh):**
1. An toàn: **gộp nhầm** = số cặp `different_defect` bị gộp · **bắc cầu** = số chuỗi gộp chứa ≥ 2 vết thước + `overlap_t` ở 2 đầu chuỗi · R @ 0,3 / 0,5 · L_s bước gộp dài.
2. Gộp đúng: số cặp `same_defect` được gộp · **tỉ lệ chuỗi đúng hoàn toàn** (chuỗi = đúng 1 vết thước, đủ đoạn).
3. Công người: thao tác / ảnh · P @ 0,3 / 0,5 · box / ảnh · 3 ô FN `gop_xien` EXP-045 (tái hiện: có được gộp không).
4. Báo 3 phần như 046B.

**Tiêu chí kết luận 046C (chốt trước):**
| Trạng thái | Điều kiện (trên pilot, X2 so X0) |
|---|---|
| **CẢI THIỆN** | cổng an toàn: **R@0,3_cand − R@0,3_base ≥ −0,02** · gộp nhầm **không tăng** · bắc cầu **không tăng** (cả 3 chọn tay) — **và** thao tác / ảnh giảm, KTC 95 % bootstrap theo video toàn dưới 0 |
| **CHƯA ĐỦ** | cổng đạt, KTC chứa 0 |
| **CÓ HẠI** | cổng trượt |
MDE tính trước như 046B. Gộp nhầm tăng do lệch làn → ghi đề xuất X3 (phiên bản mới, Andy duyệt).

**Test trước (`tests/test_gop_xien.py`, đỏ trước khi viết code):** (1) θ = 0 (sợi dọc ảnh) → X2 ≡ X0 trên ảnh mẫu · (2) 2 đoạn xiên 30° cùng làn, khe 0,4 sợi → gộp; khe 0,6 sợi → không · (3) 2 đoạn song song **khác làn** (`overlap_t` < 0,5) → không gộp · (4) chuỗi 3 đoạn khe ≤ 0,5 sợi → 1 box (QĐ 166) · (5) box trong `region_box` → không gộp · (6) không đo được θ → như X0 · (7) đảo thứ tự → cùng kết quả · (8) hàm thuần.
**Code:** `g.py --buoc gop_xien` — hàm `gop_vet_xien` đặt cạnh `gop_vet_dai` (`src/autoline/be_rong_soi.py`), không sửa hàm cũ, không đổi `stage1_nhap.yaml` (đổi chỉ khi CẢI THIỆN + QĐ). Đầu ra `runs/ALN-EXP-046/gop_xien_*.jsonl` · `ket_qua_046c.json` · hình `figs/046c_*` (ví dụ gộp đúng / nhầm / bắc cầu · thao tác theo video).

**Chung 046B / C:** 0 USD · không GPU (dự đoán đã lưu) · không gọi GPT · giờ Andy: chỉ bộ cặp 046C (30–50 cặp + 10 cặp kiểm). Báo cáo + sổ cái **ngay sau mỗi phần** (046A → 046B → 046C), không chờ chạy hết.

### Giới hạn gold E3
`CUNG_VIDEO_KHAC_KHUNG`: gold E3 cùng 14 lượt quay với ảnh pilot, khác cụm khung (gom toàn kho, gap 30) — **không phải "độc lập theo video"**. Ảnh cùng cụm gold đã loại khỏi train (QĐ 114: P17 / P19 · CA-027); kiểm ở `data/DATASET_TABLE.md` mục "Kiểm rò theo cụm khung" + guard `preflight('train', …)`. Thí nghiệm này **không** chấm E3.

## 4. Kết quả (số ghi mức V0–V3; hình chèn tại chỗ)
### 4.1 046A — lượt chạy `run-20261109t020548z-5feac6` (08/11 tối giờ Andy; lượt cha 020441 lỗi nạp pilot sau Q4, 020524 gộp NMS + top 7 thành 1 bước → tách lại)
**Đầu vào (V0):** cấu hình `configs/stage1_nhap.yaml` (gate 0,3 · NMS IoMin 0,5 · top 7 · U2 · mask k = 8 · gộp 0,5 sợi), sha ghi trong `ket_qua_046a.json` · pilot **23 ảnh / 76 vết / 15 video** (RF out-of-fold seed 0, 1) · Q4 `Q4_legacy_diagnostic` **30 ảnh / 55 vết / 13 video** (seed 0, 1, 2) · GPT v2.3 lượt 0 · bề rộng sợi: 53 / 53 ảnh từ bảng video EXP-044 · mask dải cáp: đủ 53 / 53. Code: `g.py --buoc truy_vet` · test `tests/test_truy_vet.py` **46 / 46 xanh** (gồm test (1) 40 ca ngẫu nhiên cho đúng đầu ra pipeline hiện hành, test (6) tái dựng box C khớp `o.json` trên dữ liệu thật).

**A2 — L_s: số vết thước còn được biểu diễn sau mỗi bước** (tử / 76 hoặc / 55; **mất** = so bước liền trước; V0):
| Tập · seed | phép | thô | gate | NMS IoMin | top 7 | U2 | dải cáp | gộp dài |
|---|---|---|---|---|---|---|---|---|
| pilot s0 | IoU 0,3 | 72 | 63 (−9) | 53 (−10) | 49 (−4) | **39 (−10)** | 39 (0) | 42 |
| pilot s1 | IoU 0,3 | 74 | 73 (−1) | **55 (−18)** | 46 (−9) | 39 (−7) | 39 (0) | 41 (−2) |
| Q4 s0 | IoU 0,3 | 54 | 48 (−6) | **28 (−20)** | 24 (−4) | 18 (−6) | 18 (0) | 21 |
| Q4 s1 | IoU 0,3 | 54 | 44 (−10) | 34 (−10) | 32 (−2) | 22 (−10) | 22 (0) | 22 (−2) |
| Q4 s2 | IoU 0,3 | 54 | 45 (−9) | **28 (−17)** | 24 (−4) | 18 (−6) | 18 (0) | 21 |
| pilot s0 | tâm | 76 | 71 (−5) | 68 (−3) | 63 (−5) | 61 (−2) | 61 | 57 (−4) |
| pilot s1 | tâm | 76 | 76 | 75 (−1) | **62 (−13)** | 60 (−2) | 60 | 55 (−5) |
| Q4 s0 | tâm | 55 | 51 (−4) | 51 | 45 (−6) | 43 (−2) | 43 | 42 (−1) |
| Q4 s1 | tâm | 55 | 49 (−6) | 48 (−1) | 46 (−2) | 43 (−3) | 43 | 42 (−1) |
| Q4 s2 | tâm | 55 | 48 (−7) | 48 | 44 (−4) | 43 (−1) | 43 | 43 |
Số ảnh / video có mất vết từng bước: `ket_qua_046a.json` → `L_s`. "Thô" = mọi box RF sau NMS giữa ô cắt (rất nhiều box) → biểu diễn gần đủ là tất yếu, **không** phải mức máy đạt được sau lọc.

![L_s theo bước](figs/046a_ls_theo_buoc.png)
*Cách đọc: mỗi đường là một seed; nét liền = ghép IoU 0,3, nét đứt = ghép tâm. Bước dốc nhất là bước làm mất nhiều vết nhất.*

**Đọc A2 (V0 số / V1 diễn giải):**
- Theo **IoU 0,3**, bước mất nhiều nhất là **NMS IoMin** (trong `lay_nhap`, trước U2) ở 3 / 5 tập × seed (−17 đến −20), **ngang U2** ở 2 / 5 (pilot s0: −10 / −10; Q4 s1: −10 / −10, cùng gate −10). U2 mất −6 đến −10.
- Theo **tâm**, NMS IoMin gần như không mất (0 – −3) → NMS **giữ box gần vết nhưng hình học sai** (box to giữ, box nhỏ ôm sát bị bỏ) — **cùng cơ chế IoMin "box to nuốt box nhỏ"** như U2 / F060.
- **Gate** mất −1 đến −10 (cả ảnh có RF top-1 < 0,3 bị bỏ hết RF). **Lọc dải cáp mất 0** ở mọi tập. **Gộp dài** IoU 0,3 tăng lại +2 / +3 (gộp mảnh thành box khớp vết), tâm mất 0 – −5.

**A1 — lỗi U2 (V0):** pilot **21 ca** (17 vết khác nhau theo seed; IoU 17 · tâm 4) · Q4 **28 ca** (24 vết; IoU 22 · tâm 6). Lý do: `u2_giao_khong_chua` pilot 15 / Q4 18 · `u2_rf_bi_gpt_chua` (RF to chứa mảnh GPT) pilot 6 / Q4 10. **F060 tái hiện:** Q4 ảnh Q10 seed 0, RF `R0` điểm **0,537** bị bỏ ở U2, lý do `u2_rf_bi_gpt_chua`, box GPT gây loại `G2`, vết `Q10:b1` mất (IoU 0,3) — đúng ca đã biết; cùng ảnh còn 2 ca mới (R2 0,430 · R6 0,402).

**Box RF vào U2 (gộp tập × seed, 560 box; V0):** phân hoạch loại trừ — bỏ & khớp vết **89** · bỏ & không khớp 187 · giữ & khớp 91 · giữ & không khớp 193. Thuộc tính chồng lấn (không cộng ra tổng): bị U2 bỏ 276 · giữ 284 · khớp thước 180 · không khớp 380 · chứa GPT 54 · bị GPT chứa 40. Lý do bị bỏ: giao không chứa 193 · RF chứa GPT 43 · GPT chứa RF 40.

![Điểm RF vào U2](figs/046a_diem_rf.png)
*Cách đọc: phân bố điểm RF-DETR của box vào U2, 4 nhóm loại trừ; nhóm "bị U2 bỏ · khớp vết" là box đúng bị bỏ.*

**A3 — truy nguồn box audit EXP-045 (V0):** đối chiếu toạ độ ≤ 0,5 px theo **đúng phiên bản sinh**: A **40 / 40 khớp** · C **35 / 35 khớp** (tái dựng cả 122 box C có sẵn: 122 / 122) · B dùng `nguon` đã lưu. Nhãn audit × nguồn:
| Nhóm · nguồn | rác thật (N01) | thước thiếu | hình học | vết đúng | bất định |
|---|---|---|---|---|---|
| A · GPT | 7 (3) | 5 | 1 | — | 3 |
| A · RF | 10 (4) | 7 | 3 | — | 4 |
| B · GPT | 3 (1) | 1 | — | 1 | — |
| B · RF | 2 (1) | — | — | — | 3 |
| C · GPT | 7 (3) | 3 | — | 4 | 3 |
| C · RF | 5 (3) | 3 | 4 | 2 | 1 |
| C · gộp(GPT) | 1 | — | 1 | — | — |
| C · gộp(GPT+RF) | — | — | — | 1 | — |
→ **rác thật GPT 17 · RF 17** (A + B + C) — chia đều 2 nguồn, khớp cross-check v0.4 trên A + B (V0).

**A4 — FN (vết không biểu diễn ở đầu ra cuối, IoU 0,3; 170 hàng = tập × seed):** **không vết nào thiếu box thô** · mất ở hậu xử lý **164** (bước: NMS IoMin pilot 25 / Q4 42 · gate 10 / 26 · U2 13 / 20 · top 7 14 / 10 · gộp dài 2 / 2) · hình học (tâm còn, IoU không) 6. Bảng từng FN: `runs/ALN-EXP-046/fn_046a.json`.

### 4.2 046B ma trận NMS × U2 — CHỈ HƯỚNG trên thước cũ (QĐ 192) — run `035253z-d7bd3a`
Dự đoán đã lưu (RF out-of-fold pilot s0 / s1 · p23 Q4 s0–s2 · GPT lượt 0), cấu hình `stage1_nhap.yaml`; thước **cũ** và **cũ + 3 / … vết `vet_chua_ve` Andy gán EXP-045** (`thuoc_audit`). Code: `truy_vet_anh(…, nms=, u2=)` (mặc định = B0) + `tests/test_nms_u2.py` (5, đỏ trước) · `--buoc nms_u2`. **Không** phải kết luận §2B (cần thước ALN-197 + model ALN-199).
**Q4 (30 ảnh / 55 vết, trung bình 3 seed, thước cũ; V0 `ket_qua_046b.json`):**
| Nhánh | thao tác / ảnh | Δ so B0 (KTC 95 % theo video, từng seed) | xoá / ảnh | box / ảnh | P@0,3 | R@0,3 | R tâm | vết giữ IoU · tâm |
|---|---|---|---|---|---|---|---|---|
| **B0** hiện hành | 4,19 | — | 3,07 | 4,53 | 0,159 | 0,388 | **0,770** | 21,3 · **42,3** |
| B1 chỉ NMS IoU | 3,89 | −0,4 / −0,37 / −0,13 (đều < 0) | 2,73 | 4,18 | 0,165 | 0,370 | 0,758 | 20,3 · 41,7 |
| B2 U2r-0.5 | 4,14 | −0,1 / −0,03 / 0 (KTC chứa 0) | 3,03 | 4,50 | 0,163 | 0,394 | 0,770 | 21,7 · 42,3 |
| **B3** NMS + U2 IoU | **3,34** | **−0,9 / −1,0 / −0,63** (đều < 0) | **2,33** | 3,66 | **0,229** | **0,449** | 0,685 | **24,7** · 37,7 |
| B4 chỉ U2 IoU | 3,78 | −0,33 / −0,53 / −0,37 (đều < 0) | 2,74 | 4,13 | 0,197 | 0,436 | 0,721 | 24,0 · 39,7 |
Pilot (23 ảnh / 76 vết, 2 seed) cùng chiều: B3 thao tác 4,63 → **4,04** · R@0,3 0,546 → 0,520 · R tâm 0,737 → **0,645**. Thước + audit: cùng chiều, mọi nhánh tăng R (vết Andy bổ sung được máy bắt). **Lỗi đã biết 046A được cứu:** B3 / B4 cứu 9–10 / 12 (pilot s0) và 5 / 8 · 5 / 13 · 5 / 7 (Q4); B0 / B1 0–2.
**Đọc (V0 số / V1 giải thích):** sửa luật "chứa = trùng" (B3) **giảm ~0,85 thao tác / ảnh (≈ 20 %) trên Q4**, chủ yếu bớt **xoá** (3,07 → 2,33), tăng P và R@0,3, cứu phần lớn vết F060-loại — **nhưng mất vết theo tâm** (R tâm 0,770 → 0,685; ≈ 4–5 / 55 vết không còn box nào chạm tâm). Nguyên nhân khả dĩ (V3, chưa kiểm): giữ cả box lồng → bước **gộp vết dài 0,5 sợi** nối chúng thành box bao lớn, 1 box phủ nhiều vết → ghép 1–1 theo tâm mất vết. **B1 một mình gần như vô tác dụng** với box lồng vì U2 IoMin vẫn bỏ RF–RF (test (2)). **Theo tiêu chí §2B viết trước** (tâm không giảm > 0,02): B3 / B4 = **CÓ HẠI** (tâm giảm 0,085 / 0,049), B1 / B2 = **CHƯA ĐỦ** → **chưa đổi `stage1_nhap.yaml`**. Hướng tiếp (V3): B3 **không gộp dài khi box đã lồng nhau** — biến thể mới, cần thử.
**Chẩn đoán nhanh (Q4, 3 seed, thước cũ; script scratchpad, không lưu kết quả vào repo — số chép tay từ stdout, V1):** tắt gộp vết dài —
| | thao tác / ảnh | xoá / ảnh | box / ảnh | P@0,3 | R@0,3 | R tâm |
|---|---|---|---|---|---|---|
| B0 | 4,19 | 3,07 | 4,53 | 0,159 | 0,388 | 0,770 |
| B0 không gộp | 4,91 | 3,72 | 5,22 | 0,125 | 0,352 | 0,782 |
| B3 | 3,34 | 2,33 | 3,66 | 0,229 | 0,448 | 0,685 |
| **B3 không gộp** | 5,81 | 4,91 | 6,50 | 0,146 | **0,509** | **0,800** |
→ **Xác nhận:** mất R tâm ở B3 do bước gộp vết dài nối box lồng thành box bao. B3 không gộp **bắt vết tốt nhất** (R@0,3 0,51 · tâm 0,80) nhưng **nhiều box rác** (xoá 4,91 / ảnh). Đánh đổi gốc: giữ nhiều box → bắt đủ vết nhưng thêm xoá. **Đòn bẩy thật là lọc rác** (ALN-209, học từ nhãn rác Andy EXP-045): B3 không gộp + lọc rác là ứng viên chính tiếp theo.

## 5. Kết luận: 046A — tầng 1 **(1) ĐÃ BIẾT + CÓ LỖI MỚI** · tầng 2 **chờ Andy** (gợi ý dưới)
- **Tầng 1 (V0):** F060 tái hiện đúng (R0 0,537, `u2_rf_bi_gpt_chua`) + **ca mới**: 17 vết (pilot) / 24 vết (Q4) mất ở U2 dù trước U2 đã có box RF ghép được.
- **Tầng 2 (mức vận hành — Andy quyết khi xem số):** U2 là bước mất **ngang lớn nhất** ở 2 / 5 tập × seed; **NMS IoMin mất nhiều hơn rõ** ở 3 / 5 (IoU 0,3). Theo luật §2: "bước khác mất nhiều hơn rõ → 046B / C xuống sau ALN-199". **Claude ghi nhận (V1, chưa đo):** NMS IoMin và U2 cùng **một cơ chế** (IoMin ≥ 0,5 → box to giữ, box nhỏ ôm sát bỏ) → nếu sửa thì nên **sửa cả hai cùng nguyên tắc**; đây là biến thể **ngoài** §2B (046B chỉ sửa U2) → cần phiên bản README mới + Andy duyệt (QĐ 109) nếu muốn thử.
- **Không suy rộng:** thước cũ (pilot thiếu vết ~30 %, Q4 `legacy`) → L_s là **mô tả**; tính lại khi ALN-197 xong. Gate / NMS / top 7 là luật đã khoá (`stage1_nhap.yaml`) — 046A **không** đổi.
## 6. Đánh giá, bài học, vì sao không chọn phương án khác
- **Bài học:** (1) README §2 gộp "gate + top 7" nhưng `lay_nhap` có **NMS IoMin** ở giữa — lượt đầu gộp NMS với top 7 nên che mất bước mất nhiều nhất; tách thành bước riêng mới thấy. (2) Nạp pilot **sau** Q4 lỗi vì `T._va_e1_q4` đổi `E1.CFG` (f1.gom có ghi chú, Claude sót) → dựng A trước Q4.
- **Lệch cấu hình biết được (V0):** đánh giá EXP-044 / 045 dùng `T.DIEM` **top 10, không lọc dải cáp**; `stage1_nhap.yaml` dùng **top 7 + mask k = 8**. 046A dùng `stage1_nhap.yaml` cho L_s và **đúng phiên bản sinh** cho đối chiếu A / C. Lọc dải cáp đo được mất 0 → khác biệt chính là top 7 vs 10.
- **Ghép 1–1:** IoU dùng `score.match`, tâm dùng `tim_vung.ghep_tam` (như R tâm EXP-044: tâm box máy trong box thước nới) — hai phép báo riêng, không lấy hợp.
## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.7 APPROVED | 2026-11-08 | **QĐ 184** Andy "duyệt: §2B v0.7." — nội dung không đổi so với DRAFT |
| v0.7 DRAFT (§2B) | 2026-11-08 | **QĐ 183** (Andy chọn sửa cả NMS và U2 cùng nguyên tắc): §2B thành **ma trận NMS × U2** — B0 đường cơ sở · B1 NMS-only (IoU ≥ 0,5) · B2 U2-only (U2r-0.5) · **B3 NMS + U2 "chứa ≠ trùng"** (chính) · B4 U2-nguyên-tắc (đủ 2 × 2) · mô tả B2-all / B3@0,3 / 0,7 · đo 6 nhóm Andy (vết IoU / tâm riêng · P / R / F1 · rác giữ thêm · "box lớn giữ — box nhỏ ôm sát bỏ" · thao tác) + theo dõi F060 và mọi lỗi 046A · tách tác dụng NMS / U2 / tương tác · tiêu chí 3 trạng thái mới · test `test_nms_u2.py` (8) · **046B / C sau ALN-199**, chọn thẳng trên model train lại · thước REF-016 v1.4 · §2C, 046A không đổi |
| v0.6 APPROVED — 046A DONE | 2026-11-08 | **046A chạy xong** (QĐ 182, run `020548z-5feac6`): §4.1 L_s 5 tập × seed · A1 21 / 28 ca, F060 tái hiện · A3 A 40 / 40, C 35 / 35 khớp; rác GPT 17 = RF 17 · A4 170 FN · §5 tầng 1 = (1), tầng 2 chờ Andy (NMS IoMin mất nhiều hơn U2 ở 3 / 5) · thêm bước "NMS IoMin" tách khỏi top 7 · code `g.py` + `tests/test_truy_vet.py` (46) |
| v0.6 APPROVED (+ chú thích) | 2026-11-08 | **QĐ 179** — Andy "duyệt từ dòng 417 GPT.md": GPT cross-check v0.6 ([CONS-061](../../docs/records/consultations/ALN-CONS-061_20261108_CONSULTATION_REPORT_GPT_CROSSCHECK_EXP046_V06.md)) — kế hoạch 046A / B / C **không đổi**; thêm 1 chú thích §2B (R ≥ −0,02 chỉ là cổng thử U2r, không phải ngưỡng K / ALN-210) |
| v0.6 APPROVED | 2026-11-08 | **QĐ 178** — Andy "lần này gom lại là duyệt. vì đã tư vấn kỹ trước rồi" (CONS-057 / 059): duyệt cả 046A / B / C, nội dung không đổi so với DRAFT |
| v0.6 DRAFT | 2026-11-08 | Andy (phiên 29) "tại sao không gom hết vào cùng 1 lần tôi gửi tư vấn" → "ok": **gom cả 3 phần thành kế hoạch chạy được, duyệt 1 lần** · §1 bảng cổng chạy từng phần · **046A không đổi** · **§2B 046B** (U2 / U2r-0.5 / U2r-all · đầu vào thước REF-016 v1.3 · chọn pilot, Q4 xác nhận 1 lần · D1 tiêu chí dừng · phản thực tế làn · RF giữ vô ích · 3 trạng thái + MDE tính trước · 6 test) · **§2C 046C** (X0 / X2, X3 không chạy · bộ cặp D8 = C · gộp nhầm · bắc cầu · chuỗi đúng · 3 trạng thái · 8 test) · bỏ khung v0.4 / đoạn tóm tắt v0.5 (thay bằng §2B / §2C; bản cũ ở git `cfec126`) · `Q4_ref016_v11` → `Q4_ref016_v13` |
| v0.5 DRAFT | 2026-11-08 | Bản cuối trình duyệt (QĐ 174): **046A không đổi** (sẵn chạy khi Andy duyệt) · 046B / C chốt thiết kế theo CONS-059 v1.0 §4 — D1 = C + tiêu chí dừng · D3 phản thực tế làn · D4 / D5 = A · X2 + bắc cầu · D8 = C · MDE ước trước |
| v0.4 DRAFT | 2026-11-08 | Sửa theo GPT vòng 2 (duyệt có điều kiện 046A — [nguyên văn](../../docs/records/consultations/ALN-CONS-056/gpt_vong2_duyet_exp046_v03_20261108.md), CONS-057 v1.1 §8): **ghép 1–1** cho IoU và ghép tâm, 2 phép độc lập, không hợp · kết luận 2 tầng (F060 = ca đã biết, 3 trạng thái) · **luật đối chiếu 85 box audit** (A / B dùng `nguon` đã lưu; C qua lineage `merge_parent_ids`, ≤ 0,5 px; `mo_ho` / `unmatched`) · `raw_input` (RF sau NMS ≠ GPT lượt 0) · 6 thuộc tính điểm RF ghi **chồng lấn** + bảng phân hoạch · tách gate / top 7 · 4 loại đọc FN · mẫu số theo tập × seed, không gộp pilot + Q4. **Cross-check Claude (V0):** 50 / 85 box audit đã có nguồn — rác chia gần đều GPT 10 / 21 · RF 12 / 29; 3 nhóm audit từ 3 phiên bản pipeline (A U2 · C U2 + gộp · B L01 ngoài đầu vào) · thêm test (5)(6) |
| v0.3 DRAFT | 2026-11-08 | **QĐ 172** (B′, CONS-057 v1.0): tách 046A / B / C · **046A truy vết** chạy được (schema `drop_reason` / `merge_parent_ids` · **L_s** theo bước · phân bố điểm RF 6 nhóm · truy nguồn 85 box audit · bảng từng FN · A1 "tồn tại" tách A2 "mức vận hành") · **bỏ** lưới 4 biến thể · bỏ ± 20° (chiếu 4 góc lên trục sợi) · bỏ chuỗi ≤ 4 (trái QĐ 166) · 046B / C khung, mở sau thước mới · kiểm thật: dự đoán RF lưu sau NMS, trước gate |
| v0.2 DRAFT | 2026-11-08 | Rà theo EXP-045 v1.0 DONE (Andy: "cập nhật rà lại kỹ"): §1 bảng căn cứ (rác thật 41–58 % · pilot thiếu 30 % · `gt_rong` 17 · N01 42,9 % · F118 / F120 / F141 / F147) · `chan_doan` thêm (b) truy nguồn G / R / gộp của 85 box audit, (c) box audit bị bỏ / gộp theo biến thể · G2c không bỏ thêm box "vết thật" · G3b chấm hiệu chỉnh theo audit (khoảng) · giới hạn: hướng thiên lệch, không bảo đảm V3b · gửi tư vấn CONS-056 v0.2 |
| v0.1 DRAFT | 2026-11-08 | Kế hoạch (ALN-212, QĐ 170) — chờ Andy duyệt README (QĐ 109) |
