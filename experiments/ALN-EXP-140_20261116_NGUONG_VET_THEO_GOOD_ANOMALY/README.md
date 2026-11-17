# ALN-EXP-140 — Ngưỡng vết theo thông số đo: máy detect + đo từng vết trên toàn bộ mẫu LineVue, so thư mục khách good ↔ anomaly
ID: ALN-EXP-140 | Version: v0.4 | Status: APPROVED — QĐ 365 (Andy Tin #2043) · v0.3 QĐ 364 | Date: 2026-11-16
Truy vết: SRS-KT-005 · QĐ 324 (chuẩn = đặc tả đo) · QĐ 351 B15 · QĐ 339 (dùng lại RF đã lưu) · QĐ 92 · QĐ 201 · TASK v0.2 T09 (ngưỡng nhìn thấy theo số đo) · Stage 0 lượt 1 (EXP-113 SC-20261116-28) | Bước pipeline: 8 · lưu đồ v1.7 ô 14 (đo) → 17 (luật)
Owner: Andy Phan | Author: Claude | Chạy: `python scripts/run_exp.py ALN-EXP-140 -- python experiments/ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY/do_vet.py` | Phần nặng: `runs/ALN-EXP-140/` (ngoài git)
Dự án: AutoLine (project_id: autoline) | Train gộp nguồn? KHÔNG (không train) | Chỉ số chính: phân vị thông số vết trong good · tỉ lệ ảnh vượt ngưỡng
Stage: 0
Hai bảng: dữ liệu = [DATASET_TABLE](../../data/DATASET_TABLE.xlsx) (ALN-DS-003 LineVue — ảnh qua manifest, kiểm sha; thư mục `good` / `anomaly` là nhãn khách) · đặc tả = [Sổ đặc tính REF-018 V3](../../docs/records/references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (LONG_SCRATCH · DEPOSIT · ABRASION: dài / rộng theo sợi)
Yêu cầu: Andy Tin #2033 *"ngưỡng long scratch do tôi đặt ra thấp quá tự làm khó cho claude và andy … so sánh 2 folder của good và anomaly có rút ra được ngưỡng các vết"* · Tin #2034 *"James đã tự phân ra 2 phần good và anomaly theo cảm tính mà không có pixel hay đo lường. theo họ good có nghĩa là đã chấp nhận và có thể một số anomaly bị lẫn vào. vậy claude cho detect phân tích toàn bộ defect từng mẫu lấy ngưỡng bằng thông số."*

## 1. Mục tiêu
Rút **ngưỡng vết bằng thông số đo** (thay ngưỡng scratch hiện quá thấp — Stage 0 lượt 1: Andy giữ 76 box trong 16 ảnh good). Nguyên tắc: thư mục **good = khách đã chấp nhận** (chia bằng mắt, có thể lẫn anomaly) → vết trong good cho biết **cỡ vết khách bỏ qua**; ngưỡng = phân vị cao của vết trong good, không lấy vết lớn nhất (vì có lẫn).
Đã tra (0 USD, `experiments/ALN-EXP-113_…/so_good_anomaly.py`): **đo trên BOX RF** thì good ≈ anomaly (AUC box ≈ 0,50; ảnh, rộng box lớn nhất 0,67) — box RF học kiểu Hydro, rộng hơn vết → phải đo **chính vết** (khối pixel), không đo box.

## 1a. Kết quả cũ đã tra (AIMS E0, QĐ 339)
| Đã có | Trả lời được gì | Thiếu gì |
|---|---|---|
| DATASET_TABLE sheet 9 (bộ nhãn) · sheet 11 (`ket_qua_cu`) — LineVue chỉ có nhãn lớp cho 345 box (exp118_cong_lop), không có nhãn mức độ / ngưỡng | lớp của 345 box | ngưỡng vết khách chấp nhận |
| ALN-282 `rf_nhap.json` (RF trên 1.408 ảnh) · `so_good_anomaly.py` (16/11) | box RF good ≈ anomaly (AUC 0,50) | đo trên vết, không trên box |
| ALN-223 / QĐ 219 ngưỡng "thấy rõ" tương phản 0,30 · EXP-081 cờ T2-S15 / S16 | vết thấy / không thấy | sai trên Stage 0 lượt 1 (19 / 22 Andy Đúng) |
| Stage 0 lượt 1 (SC-20261116-28): Andy giữ 76 box trong 16 ảnh good | ngưỡng Andy < khách | ngưỡng bằng số |
→ Dùng lại RF đã lưu; **chạy mới** chỉ phần đo vết bằng khối pixel.

## 2. Kế hoạch + tiêu chí đạt (chốt TRƯỚC khi chạy — không sửa sau)
**Dữ liệu:** 1.408 ảnh đại diện (đã lọc trùng khung, `chi_muc.csv` ALN-282) của 2.241 ảnh LineVue; **loại** `inspection_14` (TG) · `inspection_09` (EF) · 20 ảnh E3 + 30 ảnh Q4 + cụm khung ± 30 (QĐ 351 / 353) → báo số còn lại theo good / anomaly / video.
**Detect:** dùng lại box RF đã lưu (`rf_nhap.json`, p23_hydro1, ALN-282 — QĐ 339, không chạy lại RF).
**Đo vết (máy, không người):** trong mỗi box, khối pixel `nen_theo_soi_v3` (EXP-065 / 138; xoay về trục dọc theo `huong_cap`) → vết = thành phần khối lớn nhất; đo **dài · rộng · diện tích (sợi, sợi²)** · **tương phản ΔL\*** · nhám; box không ra khối → "không thấy vết" (đếm riêng).
**Mốc mức ảnh (v0.2, Andy Tin #2035 / #2037):** Andy xếp ~20 ảnh / nhóm trên [`trang_chon_muc.py`](trang_chon_muc.py) (120 ảnh ngẫu nhiên seed 140: 60 anomaly + 60 good, đã loại chặn rò + ảnh Stage 0 lượt 1) vào **Lỗi NẶNG · Lỗi NHẸ · Có vết CHẤP NHẬN · SẠCH**. Ngưỡng chính = mức tách **NẶNG** khỏi (CHẤP NHẬN + SẠCH) trên thông số vết lớn nhất ảnh; NHẸ báo riêng (vùng xám). Thư mục khách chỉ dùng kiểm chéo.
**Giả thuyết đặt trước (v0.3, Andy Tin #2040 / #2041 — tranh luận trước khi đo):** 2 trục — **lớp** (là gì, Sổ) ≠ **mức** (cỡ, đo theo sợi; độ sáng chỉ để biết vết có thật). Ví dụ Andy chỉ: ![6 ảnh](figs/vi_du_andy_6_anh.jpg) (trái → phải: A041 NẶNG — một mảng deposit to ~1 sợi · G085 / G107 / G110 CHẤP NHẬN — rất nhiều vạch xước MẢNH phủ rộng · G102 SẠCH — vạch mờ · G114 CHẤP NHẬN — chuỗi chấm sáng dọc sợi). → Claude **rút lại** dự đoán "tổng diện tích vết tách tốt nhất" (G085 / G110 trầy nhiều vẫn chấp nhận). Luật kiểm, xếp theo khả năng: **A** ảnh lỗi = có ≥ 1 vết **dày / mảng** (rộng ≥ T sợi; tiền lệ Hydro S1: scratch 1/3 sợi, deposit / crushed 1 sợi) — vạch mảnh dù nhiều = chấp nhận · **B** tổng diện tích vết · **C** số vết (dự đoán B, C kém). Thông số chính: **bề rộng + diện tích vết lớn nhất (sợi)**, phân theo lớp gợi ý.
**Phân tích:**
1. Phân bố từng thông số **vết trong good** vs **vết trong anomaly** (mức vết + mức ảnh = vết lớn nhất ảnh) · AUC.
2. **Ngưỡng đề xuất** mỗi thông số = **p95 vết trong good** (+ báo p90 / p99): vết dưới ngưỡng = "khách chấp nhận".
3. Kiểm ngưỡng: % ảnh anomaly có ≥ 1 vết vượt ngưỡng (bắt) · % ảnh good có vết vượt (good lẫn anomaly / ngưỡng chặt) · theo video (KTC bootstrap theo video).
4. Áp ngưỡng lên Stage 0 lượt 1 (115 box Andy đã duyệt): bao nhiêu box Andy giữ bị coi là "khách chấp nhận".
**Tiêu chí:** không PASS / FAIL — kết quả = **bảng ngưỡng đề xuất** + 3 số kiểm; Andy quyết ngưỡng bằng QĐ. Cờ: AUC mức ảnh < 0,6 ở mọi thông số → thư mục khách không phản ánh thông số vết → báo, không ép ngưỡng.

## 3. Cách chạy (dữ liệu + thẻ ALN-DS, model, config.yaml, seed)
ALN-DS-003 qua `data/raw/linevue/manifest_sha256.json` (kiểm sha từng ảnh) · RF đã lưu (sha ghi vào kết quả) · khối `nen_theo_soi_v3` + `src/autoline/huong_cap.py` · bề rộng sợi theo video (EXP-044 `soi_px.json`) · CPU / GPU local, **0 USD**, không GPT, không train. Ước ~1–2 giờ máy.

### Giới hạn gold E3
Không chấm trên gold E3: 20 ảnh E3 + cụm khung ± 30 bị **loại** khỏi dữ liệu (QĐ 351 / 353). Ảnh còn lại có thể **CUNG_VIDEO_KHAC_KHUNG** với E3 / Q4 (cùng video phát triển, khác khung) — chỉ dùng để rút ngưỡng, không báo như số nghiệm thu.

## 4. Kết quả
run-20261116t232011z-cf4a67 (0 USD; mask dải cáp bổ sung 67 ảnh bằng `dai_cap_065.chay`) → `runs/ALN-EXP-140/ket_qua.json` · [figs/nguong_theo_muc.png](figs/nguong_theo_muc.png). AUC NẶNG ↔ (CHẤP NHẬN + SẠCH): rộng vết max 0,81 · rộng p90 0,77 · diện tích max 0,71 · dài max 0,71 · tổng diện tích 0,77 · số vết 0,79; NHẸ ↔ chấp nhận 0,58–0,62. **PHÉP ĐO HỎNG — không dùng làm ngưỡng:** (1) bề rộng vết đo được chỉ 0,01–0,2 sợi (1–10 px) — khối `nen_theo_soi_v3` ra **viền / chấm mảnh**, không ra mảng vết (A041: mảng deposit ~1 sợi đo thành 1 vết 0,02 sợi², rộng 0,015 sợi); (2) **36 / 120 ảnh không có box RF** (G085, G107, G102 …) vì RF ALN-282 có cổng cả ảnh 0,3 → không đo được vết nào. Theo luật đặt trước: số rơi vùng 0,70–0,85 nhưng phép đo không phản ánh "vết dày" → **KHÔNG kết luận ngưỡng**. Đề xuất v0.4: box = nháp B không cổng (QĐ 311) chạy lại trên 120 ảnh · vết = mask SAM 3 trong box (4H Hydro: SAM bám hơn khối, IoU 0,50 / 0,09) → đo lại

![nguong](figs/nguong_theo_muc.png)

**v0.4 (QĐ 365) — SAM 3 trong box nháp B không cổng** (lô X140M: 120 ảnh, 804 box, 0 USD; `ket_qua_v4.json`): phép đo **hợp lý** — A041 (deposit NẶNG) vết rộng p90 **0,98 sợi** · diện tích 3,2 sợi²; abrasion good rộng ~0,2 sợi. AUC NẶNG ↔ (CHẤP NHẬN + SẠCH): **tổng diện tích 0,80** (ngưỡng 3,6 sợi²: bắt 22 / 29 NẶNG · nhầm 11 / 66 chấp nhận · NHẸ 5 / 25) · **rộng vết dày nhất p90 0,79** (≥ 0,35 sợi: 24 / 29 · nhầm 23 / 66) · diện tích max 0,75 · dài max 0,70 · tối max 0,62 · sáng max 0,43 · số vết 0,51 (vô nghĩa: top 7 / ảnh). **NHẸ ↔ chấp nhận ≈ 0,40** — NHẸ không khác CHẤP NHẬN theo mọi thông số. Ngoại lệ chấp nhận có số to: G114 (chuỗi chấm sáng) diện tích 5,1 · sáng 17. Nhóm Andy: good / abrasion (13) ↔ anomaly / abrasion giống good (3): như nhau về cỡ (rộng p90 0,28 / 0,33 · tổng 2,5 / 2,0), nhóm anomaly tối / sáng hơn chút (tối 6,3 / 9,1 · sáng 5,5 / 9,2) — n = 3, chỉ tín hiệu. **Theo luật đặt trước: AUC tốt nhất 0,80 ∈ [0,70; 0,85) → XẾP HẠNG, không lọc** (lọc ở 3,6 sợi² sẽ ẩn 7 / 29 NẶNG)

![nguong v4](figs/nguong_theo_muc_v4.png)

## 5. Kết luận
**v0.3: phép đo hỏng (không dùng).** **v0.4: MỘT PHẦN** — mức NẶNG tách được khỏi chấp nhận ở AUC 0,79–0,80 (tổng diện tích vết · bề rộng vết dày nhất, theo sợi) → dùng **xếp hạng** (vết / ảnh vượt ngưỡng hiện trước), **chưa đủ để lọc ẩn**; NHẸ không tách được khỏi CHẤP NHẬN (vùng xám); độ sáng không giúp; số vết bị top 7 chặn. Mẫu nhỏ (29 NẶNG), 1 lô.

## 6. Đánh giá, bài học, vì sao không chọn phương án khác
- Không dùng điểm RF làm ngưỡng: Stage 0 lượt 1 — nâng ngưỡng điểm mất box Đúng nhanh (≥ 0,3 giữ 35 / 95); điểm RF chưa chuẩn trên LineVue (model Hydro).
- Không dùng cỡ box RF: good ≈ anomaly (AUC 0,50).

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.4 — kết quả | 2026-11-16 | **v0.4 (QĐ 365) — SAM 3 trong box nháp B không cổng** (lô X140M: 120 ảnh, 804 box, 0 USD; `ket_qua_v4.json`): phép đo **hợp lý** — A041 (deposit NẶNG) vết rộng p90 **0,98 sợi** · diện tích 3,2 sợi²; abrasion good rộng ~0,2 sợi. AUC NẶNG ↔ (CHẤP NHẬN + SẠCH): **tổng diện tích 0,80** (ngưỡng 3,6 sợi²: bắt 22 / 29 NẶNG · nhầm 11 / 66 chấp nhận · NHẸ 5 / 25) · **rộng vết dày nhất p90 0,79** (≥ 0,35 sợi: 24 / 29 · nhầm 23 / 66) · diện tích max 0,75 · dài max 0,70 · tối max 0,62 · sáng max 0,43 · số vết 0,51 (vô nghĩa: top 7 / ảnh). **NHẸ ↔ chấp nhận ≈ 0,40** — NHẸ không khác CHẤP NHẬN theo mọi thông số. Ngoại lệ chấp nhận có số to: G114 (chuỗi chấm sáng) diện tích 5,1 · sáng 17. Nhóm Andy: good / abrasion (13) ↔ anomaly / abrasion giống good (3): như nhau về cỡ (rộng p90 0,28 / 0,33 · tổng 2,5 / 2,0), nhóm anomaly tối / sáng hơn chút (tối 6,3 / 9,1 · sáng 5,5 / 9,2) — n = 3, chỉ tín hiệu. **Theo luật đặt trước: AUC tốt nhất 0,80 ∈ [0,70; 0,85) → XẾP HẠNG, không lọc** (lọc ở 3,6 sợi² sẽ ẩn 7 / 29 NẶNG) |
| **v0.4 APPROVED** | 2026-11-16 | **QĐ 365** (Andy Tin #2043): box = nháp B không cổng (lô `X140M`, [`do_vet_v4.py`](do_vet_v4.py) lo → `stage1_lo.py nhap`) · vết = mask SAM 3 crop_zoom P1 trong box ∩ dải cáp · luật như v0.3 |
| v0.3 — chạy, phép đo hỏng | 2026-11-16 | run-20261116t232011z-cf4a67 (0 USD; mask dải cáp bổ sung 67 ảnh bằng `dai_cap_065.chay`) → `runs/ALN-EXP-140/ket_qua.json` · hình §4. AUC NẶNG ↔ (CHẤP NHẬN + SẠCH): rộng vết max 0,81 · rộng p90 0,77 · diện tích max 0,71 · dài max 0,71 · tổng diện tích 0,77 · số vết 0,79; NHẸ ↔ chấp nhận 0,58–0,62. **PHÉP ĐO HỎNG — không dùng làm ngưỡng:** (1) bề rộng vết đo được chỉ 0,01–0,2 sợi (1–10 px) — khối `nen_theo_soi_v3` ra **viền / chấm mảnh**, không ra mảng vết (A041: mảng deposit ~1 sợi đo thành 1 vết 0,02 sợi², rộng 0,015 sợi); (2) **36 / 120 ảnh không có box RF** (G085, G107, G102 …) vì RF ALN-282 có cổng cả ảnh 0,3 → không đo được vết nào. Theo luật đặt trước: số rơi vùng 0,70–0,85 nhưng phép đo không phản ánh "vết dày" → **KHÔNG kết luận ngưỡng**. Đề xuất v0.4: box = nháp B không cổng (QĐ 311) chạy lại trên 120 ảnh · vết = mask SAM 3 trong box (4H Hydro: SAM bám hơn khối, IoU 0,50 / 0,09) → đo lại |
| **v0.3 APPROVED** | 2026-11-16 | **QĐ 364** (Andy Tin #2042 "ok"). Mask dải cáp thiếu (67 / 120) → bổ sung bằng `dai_cap_065.chay` (EXP-065) |
| v0.3 DRAFT | 2026-11-16 | Andy Tin #2039–#2041 tranh luận trước khi đo: tách lớp ↔ mức; 6 ảnh ví dụ ([figs/vi_du_andy_6_anh.jpg](figs/vi_du_andy_6_anh.jpg)) bác dự đoán "tổng diện tích" → luật A (vết dày / mảng ≥ T sợi) xếp đầu. Chờ Andy duyệt README |
| v0.2 DRAFT — mốc Andy xong | 2026-11-16 | Andy Tin #2038: `chon_muc_ket_qua.json` (23:05 UTC) → `runs/ALN-EXP-140/chon_muc/` — **xếp đủ 120 / 120**: NẶNG 29 · NHẸ 25 · CHẤP NHẬN 50 · SẠCH 16. So thư mục khách: anomaly → NẶNG 28 · NHẸ 25 · CHẤP NHẬN 6 · SẠCH 1; good → CHẤP NHẬN 44 · SẠCH 15 · NẶNG 1 (thư mục khách khớp mức Andy ≈ 93 %). Chờ Andy duyệt README để chạy đo (QĐ 109) |
| v0.2 DRAFT | 2026-11-16 | Andy Tin #2035 / #2037 "OK": thêm mốc 4 nhóm do Andy xếp (trang chọn mức, 120 ảnh) — ngưỡng = NẶNG ↔ (CHẤP NHẬN + SẠCH). Chờ Andy duyệt README (QĐ 109) |
| v0.1 DRAFT | 2026-11-16 | Andy Tin #2033 / #2034. Chờ Andy duyệt README (QĐ 109) |
