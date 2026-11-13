# ALN-EXP-102 — W1: truy vết vết mất trong nháp Hạng 1 (B3 chỉ RF) — vết bị mất ở bước nào, "RF thô thấy 96–98 %" có đúng trên B3
ID: ALN-EXP-102 | Version: v1.0 | Status: DONE — APPROVED QĐ 269 (Andy "duyệt", Tin #1310); kết quả §7 | Date: 2026-11-13
Truy vết: SRS-S1-004 · QĐ 107 / 109 / 161 / 201 / 227 / 250 / **268** · [CONS-065 §0A.4 W1](../../docs/records/consultations/ALN-CONS-065_20261113_CONSULTATION_REPORT_TONG_HOP_TU_VAN_BANG_DAC_TINH.md) (GPT việc 1) · [ALN-RPT-045 §5.1](../../docs/records/reports/ALN-RPT-045_20261113_KE_HOACH_CHI_TIET_SAU_TU_VAN/README.md) · [ALN-RPT-039](../../docs/records/reports/ALN-RPT-039_20261112_HANG1_B3_CHI_RF/README.md) · EXP-046A (truy vết B0) · EXP-092 · phản biện GPT [Andy_Note/GPT.md](../../docs/records/Andy_Note/GPT.md) (v0.1)
Owner: Andy Phan | Author: Claude | Backlog: ALN-292 · ALN-291 | Yêu cầu: QĐ 268 (Andy Tin #1304) mục 3 "cho viết README W1" · Tin #1309 "ok" = viết v0.2 theo bảng phản biện (**chưa phải duyệt chạy**)
Loại: **đo / chẩn đoán** — không train, không GPT, không chạy lại model, CPU máy Andy, 0 USD · bước pipeline 8 (Gate 2 → Stage 1)

## 1. Mục tiêu
Từ QĐ 268, nháp Stage 1 lô 2 trở đi là **Hạng 1 (B3 chỉ RF)**. Hạng 1 ít rác hơn B0 nhưng **Recall pilot giảm từ 0,55 xuống 0,42** (RPT-039: tắt GPT −4,5 vết · luật lọc trùng IoU −5 vết). Trước khi sửa luật (W5), cần biết **chính xác vết thật bị mất ở bước nào** và vì sao.

Ba câu hỏi:
1. **Proposal recall:** RF thô (trước mọi luật) có box phủ được bao nhiêu % vết? Con số "96–98 %" (RPT-040 §2) đo trên B0. Trên B3 có còn đúng không?
2. **Mất theo bước:** mỗi vết thật mất ở **bước đầu tiên** nào: gate cả ảnh · NMS IoU · top-7 · gộp U2 · lọc dải cáp · gộp vết dài?
3. **Vết mất trông thế nào:** cỡ (theo bề rộng sợi), lớp người vẽ, box gần nhưng IoU thấp hay không có box gần, điểm RF.

## 2. Dữ liệu (dùng lại, không chạy model — QĐ 227)
| Bộ | Ảnh / vết | Dự đoán RF đã lưu | Seed | Vai trò |
|---|---|---|---|---|
| Pilot T11 | 23 ảnh / 76 vết (bỏ P17 / P19, như EXP-092) | RF out-of-fold p23_hydro1 (`EXP-046 g.nap_tap("pilot")` → `T.rf_cv(s)`) | 0, 1 | chính (dev) |
| Q4 | 30 ảnh / 55 vết | `runs/ALN-EXP-032/q4/preds/p23_hydro1_s{0,1,2}.json` (`g.nap_tap("q4")`) | 0, 1, 2 | **chỉ chẩn đoán** (đã xem nhiều lần) |
- Mask dải cáp + bề rộng sợi: như EXP-092 (`_mask_gian` · `_khe`). Số video thật của mỗi bộ ghi vào `RUN_INFO.json` khi chạy.
- ⛔ Không dùng: gold E3 (để dành nghiệm thu một lần — EXP-080 / W4) · nhãn LineVue v1.5 LVL (QĐ 92).

## 3. Cách làm
### 3.1 Khoá trước khi chạy
Ghi sha vào `RUN_INFO.json`: `configs/stage1_nhap.yaml` (Hạng 1, QĐ 268) · từng tệp dự đoán RF · đáp án pilot / Q4 · mask dải cáp · bảng sợi · code (`g.py` EXP-046, `score.py`, `tim_vung.py`, script EXP-102). Thiếu nguồn nào → **không chạy**. Đổi giữa chừng → dừng.

### 3.2 Chuỗi Hạng 1 — đúng thứ tự vận hành (đã đối chiếu code, không phải thứ tự dự kiến)
Dùng lại `truy_vet_anh` (EXP-046, `nms="iou"`, `u2="iou"`, GPT rỗng). `tests/test_stage1_hang1.py` đã kiểm hàm này ra box giống code vận hành `stage1_lo.lay_nhap_iou` + `gop_u2_iou` (200 mẫu ngẫu nhiên).
| # | Bước | Luật thật trong code |
|---|---|---|
| 0 | RF thô | box sau NMS giữa các ô cắt (đã lưu) · giữ điểm, toạ độ, gán ID `R{i}` |
| 1 | Gate | **theo cả ảnh**: box điểm cao nhất < 0,3 → bỏ **mọi** box của ảnh; không phải ngưỡng từng box |
| 2 | NMS | IoU ≥ 0,5, **không theo lớp** (model 1 lớp), sắp điểm giảm dần, box điểm cao thắng |
| 3 | Top-7 | **sau NMS**, theo điểm, tính trên cả ảnh |
| 4 | U2 | IoU ≥ 0,5; GPT rỗng nên sau NMS IoU 0,5 bước này gần như không loại gì — vẫn ghi để chứng minh |
| 5 | Dải cáp | giữ box có **tâm** trong mask dải cáp giãn 8 px (tâm box gốc, không cắt biên) |
| 6 | Gộp vết dài | gộp box cùng trục, khe ≤ 0,5 sợi → **box mới**, ghi box mới ← box con |

### 3.3 Hai phép đo tách riêng (sửa theo GPT #1)
**(A) Recall từng bước — báo số.** Ở mỗi bước, ghép 1–1 vết ↔ box còn lại bằng `score.match` (ghép Hungarian **nhiều cặp hợp lệ nhất trước, tổng IoU lớn nhất sau** — `score._assign`, FID-005 §3.2). Chạy **riêng** cho IoU 0,3 (chính, QĐ 161) và IoU 0,5; không suy cái này ra cái kia.

**(B) Bước mất đầu tiên — quy nguyên nhân.** Không dùng ghép 1–1 (tránh đổi cặp giữa các vết). Một vết được coi là **còn phủ** ở bước s nếu **có ít nhất 1 box** còn lại với IoU ≥ ngưỡng. `buoc_mat_dau_tien` = bước đầu tiên vết không còn phủ. Khi mất ở bước s: ghi box phủ cuối cùng bị loại · lý do (`drop_reason`) · box thắng (`matched_source_box`) · IoU box thắng ↔ vết. Gộp vết dài có thể **làm vết phủ lại** (box mới to hơn) hoặc làm mất (box mới quá to) → ghi riêng cả hai chiều.

**(C) Tâm — chỉ chẩn đoán.** Định nghĩa có sẵn `center_hit_v0` (`tim_vung.tam_trong`): tâm box nằm trong box vết nới mỗi cạnh max(px, tỉ lệ × cạnh ngắn), tham số như EXP-092. Ghi thêm **khoảng cách tâm (theo bề rộng sợi)** liên tục. Không kết luận đạt / không đạt bằng tâm.

### 3.4 Phân loại vết không phủ ở RF thô (sửa theo GPT 7.1)
Vết không có box IoU ≥ 0,3 ngay từ RF thô được chia 3 loại: **không có box gần** (không box nào trúng tâm) · **có box gần nhưng IoU thấp** (trúng tâm, IoU < 0,3 — thường vết mảnh / box người vẽ rộng) · **GT đáng ngờ** (Claude đánh dấu khi xem ảnh, Andy xác nhận nếu cần). Chỉ loại đầu nói về khả năng "thấy" của RF.

### 3.5 Tổng hợp (sửa theo GPT #8–9)
Báo **từng seed** (số đếm vết phủ / tổng + %) rồi trung bình và chênh giữa seed; không gộp vết các seed thành một tập. Báo 3 cấp: theo vết · theo ảnh · theo video (vết trong cùng video tương quan — không coi 76 vết là 76 quan sát độc lập). Báo theo **lớp người vẽ** (nếu đáp án có) và **cỡ vết** (theo bề rộng sợi).

### 3.6 Đối chiếu số cũ
Final recall (sau bước 6, ghép 1–1 IoU 0,3) phải khớp RPT-039 / EXP-092 **cùng ảnh · seed · đáp án · `cham` của EXP-082** (pilot 0,42 · Q4 0,38) trong ± 0,01. Lệch → **dừng**, báo kỳ vọng · thực · chênh · ảnh gây lệch.

## 4. Tiêu chí (ngưỡng **điều hướng tạm** do Claude đặt — Andy duyệt; không phải luật)
| Chỉ số | Cách đọc |
|---|---|
| **Proposal recall** @0,3 (kèm @0,5 · tâm · IoU tốt nhất · điểm RF tốt nhất mỗi vết) | ≥ 85 % → RF đủ "thấy", việc là sửa luật (W5). < 85 % → **chưa kết luận phải train lại**: xem §3.4 — chỉ phần "không có box gần" mới nói về model |
| **Tỉ lệ vết mất đầu tiên ở bước s** | L_s = vết mất đầu tiên ở s / tổng vết mất; tính **cả toàn bộ và theo lớp / cỡ vết**. Bước có L_s ≥ 20 % (toàn bộ **hoặc** ở một lớp / cỡ có ≥ 5 vết mất) = **ứng viên sửa** ở W5 |
| Final recall | khớp §3.6 |
Kết luận: **XONG** khi đủ bảng + hình và §3.6 khớp. Thí nghiệm chẩn đoán, không có ĐẠT / KHÔNG ĐẠT.

## 5. Đầu ra
**Kết luận v1.0:** XONG — kiểm §3.6 **ĐẠT** (khớp EXP-092); thí nghiệm chẩn đoán, không chấm cổng. Ứng viên sửa = **top-7 + gate cả ảnh** (§7.4).
- `ket_qua.json` (tổng hợp §3.5) · `RUN_INFO.json` (sha §3.1, số video).
- `vet_mat.csv` — mỗi dòng 1 vết × seed: `anh · video · vet_id · seed · lop · box_xyxy · co_vet_soi` · `so_box_tho · box_tho_tot_nhat · iou_tot_03 · iou_tot_05 · kc_tam_soi · diem_rf_tot` · `phu_sau_{gate,nms,top7,u2,dai_cap,gop_dai}` (B, IoU 0,3) · `buoc_mat_dau_tien · box_bi_loai · ly_do · box_thang · iou_box_thang` · `loai_khong_phu` (§3.4) · `trang_thai` (`ghep_vet` / `vet_can_xem` / `khong_ro`) · `config_sha · run_id`.
- `box_lifecycle.csv` — mỗi dòng 1 box: `anh · seed · box_id · diem · xyxy · buoc_bi_loai · ly_do · box_thang · gop_vao (box mới) · ti_le_dien_tich_tren_cap · kc_tam_toi_mask` (2 cột cuối chỉ thu số cho W5, không đổi luật). Box không ghép vết **không** gắn nhãn âm (đáp án thiếu vết) — để `can_xem`.
- Hình: **thác nước** số vết còn phủ qua từng bước (pilot / Q4, từng seed) · ảnh mẫu 4–6 vết mất ở bước lớn nhất + 2–3 vết "box gần nhưng IoU thấp" (trắng = người vẽ · xanh = box cuối · đỏ = box bị loại).
- Báo cáo §7 + sổ cái cùng lượt (Andy #659).

## 5b. Test trước khi chạy (sửa theo GPT #12)
Ghép 1–1 (một vết một box · dưới ngưỡng · 2 vết 1 box · IoU 0,3 ≠ 0,5) đã có test ở `score`. Thêm `tests/test_exp102_truy_vet.py` (ảnh tổng hợp):
- box thắng NMS vẫn phủ vết → vết **không** mất ở NMS · top-7 loại box tốt thứ 8 → mất ở top-7 · U2 loại box nhưng box khác vẫn phủ · dải cáp loại box có phần lớn diện tích trên cáp (tâm ngoài) · gộp dài tạo box IoU tốt hơn / kém hơn · đảo thứ tự box đầu vào cùng điểm → kết quả không đổi · box bị loại luôn có lý do + box thắng (khi NMS / U2).
- Bất biến: số vết không đổi qua các bước · số box không tăng trừ bước gộp · box gộp truy được box con · chạy 2 lần cùng đầu vào → cùng đầu ra.
- Rồi chạy **1 ảnh kiểm tay** (nhiều box trùng + scratch mảnh), đối chiếu từng bước với `stage1_lo`, trước khi chạy cả pilot / Q4.

## 6. Đánh giá, bài học (v1.0)
- Truy vết theo "còn phủ" (phản biện GPT #1) cho câu trả lời rõ hơn đếm box bị loại: NMS IoU loại rất nhiều box nhưng **0 vết mất**; top-7 mới là nơi mất.
- RPT-039 quy "−5 vết" cho luật IoU — sai chỗ: luật IoU giữ nhiều box hơn nên **top-7 cắt mạnh hơn**. Bài học: đo bước mất theo từng vết trước khi gán nguyên nhân cho một luật.
- Gate cả ảnh bỏ trắng tới 14 / 30 ảnh Q4 — một luật nhỏ đặt từ EXP-026 (pilot) gây mất lớn trên ảnh khác; cần đo lại mọi ngưỡng cũ khi đổi chuỗi.
- Lệch kế hoạch: không làm bước "1 ảnh kiểm tay" riêng (§7).

## 6a. Rủi ro đã biết
- **Đáp án thiếu vết:** ≈ 22 % box bị xoá trong mẫu EXP-045 là vết thật chưa vẽ → box không ghép vết ≠ rác; không dùng để nói NMS "đang loại rác".
- **Box người vẽ không hợp scratch mảnh:** box rộng / lệch làm IoU thấp dù box máy đúng chỗ → §3.4 + ảnh mẫu.
- **Bước tác động lẫn nhau:** EXP-102 chỉ nói bước nào làm mất **theo thứ tự đang chạy**; một bước có thể vô hại khi đứng riêng. W5 phải thử bỏ / đổi từng bước (ablation) để biết nguyên nhân.
- **Cùng video:** pilot / Q4 tương quan theo video, đã dùng chọn luật nhiều lần → số lạc quan, chỉ là chẩn đoán phát triển; số chính thức là E3 (W4).
- Pilot nhỏ (76 vết): báo số vết, không chỉ %.

## 6b. Nguồn lực
CPU < 10 phút · 0 USD · không cần người · ~0,5–1 phiên Claude (thêm test §5b).

## 7. Kết quả — XONG (chạy 2026-11-13, `runs/ALN-EXP-102/run-20261113t201207z-398288`, RUN_INFO COMPLETED)
Mức bằng chứng **V2** (đã chạy, số đọc từ `ket_qua.json` / `tong_hop.json`). Kiểm trước: 9 test §5b xanh · 0 lỗi bất biến trên mọi ảnh × seed · số cuối **khớp EXP-092**: pilot R 0,421 = 0,421 · Q4 0,3757 vs 0,376 (§3.6 ĐẠT). ⚠️ Lệch kế hoạch: không làm riêng bước "1 ảnh kiểm tay" (§5b); thay bằng đối chiếu toàn bộ ảnh với EXP-092 (khớp) + test 200 mẫu khớp `stage1_lo`.

### 7.1 Vết mất ở bước nào (B — bước mất đầu tiên, IoU 0,3, trung bình seed)
![thác nước](figs/thac_nuoc.png)
*Cách đọc: đường đen = số vết còn có box phủ (IoU ≥ 0,3) sau mỗi bước; cột = số vết mất ở bước đó; đỏ đậm = bước làm mất ≥ 20 % tổng vết mất (ứng viên sửa §4).*

| Bộ | Vết | RF thô | **Gate cả ảnh** | NMS IoU | **Top-7** | U2 | Dải cáp | Gộp dài | Không mất lần nào |
|---|---|---|---|---|---|---|---|---|---|
| pilot (2 seed) | 76 | 3,5 (8 %) | 6,0 (13 %) | **0** | **29,0 (64 %)** | 0 | 0 | 6,5 (14 %) | 31,0 (41 %) |
| Q4 (3 seed, chẩn đoán) | 55 | 1,7 (5 %) | **9,7 (28 %)** | **0** | **19,7 (57 %)** | 0 | 0 | 3,3 (10 %) | 20,7 (38 %) |
(% = phần của tổng vết mất.) Theo seed — pilot: gate 11 / 1 · top-7 21 / 37 · Q4: gate 7 / 11 / 11 · top-7 23 / 16 / 20.

### 7.2 Ba câu hỏi
1. **Proposal recall (RF thô) @0,3: pilot 95,4 % · Q4 97,0 %** → ≥ 85 %: **RF "thấy" đủ; con số 96–98 % (đo trên B0) vẫn đúng trên B3.** @0,5 thấp hơn nhiều (pilot 71,7 % · Q4 59,4 %) → box RF phủ đúng chỗ nhưng chưa ôm sát. Vết không phủ ở RF thô (pilot 3,5 · Q4 1,7) gần như toàn bộ là **"có box gần, IoU thấp"** (pilot 3,0 · Q4 1,7); "không có box gần" chỉ 0,5 vết (pilot).
2. **Bước làm mất:** **top-7 (57–64 %)** và **gate cả ảnh (13–28 %)** = 78–85 % số vết mất. **NMS IoU, U2, dải cáp: 0 vết** ở cả hai bộ. Gộp dài: 10–14 % (gộp làm box quá to so vết nhỏ).
   - **Top-7:** RF thô ~105–116 box / ảnh; top-7 cắt **~62–79 box / ảnh**, trong đó 6–9 % box có ghép vết. Box phủ vết bị cắt có điểm RF **trung vị 0,06 (pilot) · 0,12 (Q4)** — vết đúng nhưng điểm thấp, xếp sau 7 box điểm cao hơn.
   - **Gate cả ảnh:** ảnh có box điểm cao nhất < 0,3 → **bỏ hết box**. Số ảnh bị bỏ trắng: **pilot 7 / 23 · Q4 14 / 30** mỗi seed (trung bình); điểm cao nhất của các ảnh đó trung vị 0,12 (pilot) · 0,21 (Q4).
3. **Theo cỡ (dài theo sợi):** pilot phần lớn vết < 3 sợi (48 / 76) — top-7 mất 18,5 trong nhóm này; Q4 nhóm ≥ 10 sợi mất nhiều ở gate (4,0 / 13). Không có lớp người vẽ trong đáp án đang nạp → chưa tách theo lớp.

### 7.3 Ảnh mẫu (seed 0)
![mẫu](figs/mau_vet_mat.png)
*Cách đọc: trắng = vết người vẽ · xanh = box cuối Hạng 1 · đỏ nét đứt = box RF phủ vết nhưng bị loại; tiêu đề = bước mất · điểm RF của box đỏ · IoU với vết · dài vết theo sợi. Chọn theo thứ tự ảnh (không chọn tay).*
- Top-7 (P01 · P02 · Q03): box đỏ ôm đúng vết (IoU 0,57–0,78) nhưng điểm 0,01–0,11.
- Gate (P04 · Q01): cả ảnh không còn box nào; box đỏ đúng vết (IoU 0,43–0,66), điểm 0,08–0,10.
- Gộp dài (P03): box đúng vết (IoU 0,39) bị gộp với mảnh dọc trục → box to, IoU tụt dưới 0,3.
- RF thô gần, IoU thấp (P03 · Q04): vết dài 10–15 sợi, box RF đúng chỗ nhưng chỉ phủ một đoạn (IoU 0,25–0,29).

### 7.3b Giới hạn của con số "RF phủ 95–97 %" (bổ sung sau tranh luận T24, Andy Tin #1330)
- Chỉ **LineVue** (pilot 11 video + Q4 10 video); **không Hydro**; không có tập riêng vùng scratch dày đặc.
- **Q4 chung 9 / 10 video với pilot** mà RF p23 train trên pilot → Q4 không phải video mới; số trên video mới (lô Stage 1 / E3) **chưa đo**.
- Phủ @IoU 0,3 với ~105–116 box RF / ảnh — nhiều box nên dễ phủ; @IoU 0,5 chỉ 0,44–0,75.
- Theo mật độ vết / ảnh (1–2 · 3–5 · ≥ 6): phủ @0,3 pilot 0,95 · 0,95 · 0,96 · Q4 0,96 · 0,96 · 1,00 — ảnh nhiều vết không kém hơn, nhưng mẫu nhỏ.

### 7.4 Kết luận (chẩn đoán — dev pilot · Q4 đã dùng nhiều lần)
- **RF đủ thấy (≥ 95 %)** → không mở lại câu hỏi train / model; việc là **sửa luật** (W5).
- **Ứng viên sửa (§4, L_s ≥ 20 %):** **top-7** (cả 2 bộ) và **gate cả ảnh** (Q4 28 %; pilot 13 % nhưng dao động seed 11 / 1). **Không sửa** NMS IoU / U2 / dải cáp (0 vết mất) — phần "luật IoU −5 vết" ở RPT-039 thực chất hiện ra ở top-7: NMS IoU giữ nhiều box hơn IoMin nên top-7 cắt nhiều hơn.
- Gộp dài (10–14 %) dưới ngưỡng 20 % — ghi theo dõi, không ưu tiên.
- Gợi ý cho README W5 (chưa làm, cần Andy duyệt): thay top-7 cố định bằng ngưỡng theo điểm / theo dải cáp; thay gate cả ảnh bằng không gate hoặc gate thấp hơn — **đo xoá / ảnh tăng bao nhiêu** (rác: 91–94 % box bị top-7 cắt không ghép vết, nhưng đáp án thiếu vết — xem W3).

Tệp: `ket_qua.json` · `tong_hop.json` · `vet_mat.csv` · `box_lifecycle.csv` · `RUN_INFO.json` · `RUN_INFO_DU_LIEU.json` (sha) · `tv102.py` · `phan_tich.py` · `ve_mau.py`.

## Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 | 2026-11-13 | DONE: chạy theo v0.2 (§1–§6 không đổi); §7 kết quả — top-7 57–64 % + gate cả ảnh 13–28 % vết mất; NMS / U2 / dải cáp 0; RF thô phủ 95–97 % |
| v0.2 | 2026-11-13 | Sửa theo phản biện GPT ([GPT.md](../../docs/records/Andy_Note/GPT.md)) + đánh giá Claude (Tin #1308, Andy "ok" #1309): tách (A) recall từng bước / (B) bước mất đầu tiên theo "còn phủ" · ghi rõ ghép nhiều cặp trước (`score._assign`) và tâm `center_hit_v0` · bảng luật đúng thứ tự code (gate cả ảnh · top-7 sau NMS · U2 gần như không làm gì) · phân loại vết không phủ 3 loại · báo theo seed / video / lớp / cỡ · `box_lifecycle.csv` · test §5b · rủi ro thêm. Không làm: 18 test đủ bộ của GPT (phần ghép đã có ở `score`) |
| v0.1 | 2026-11-13 | DRAFT (QĐ 268 mục 3) |
