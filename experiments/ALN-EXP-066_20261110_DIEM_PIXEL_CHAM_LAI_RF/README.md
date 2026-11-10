# ALN-EXP-066 — Thử nhỏ: điểm đo pixel (v3) có tách box RF trúng vết / box rác tốt hơn điểm RF không
ID: ALN-EXP-066 | Version: v1.0 | Status: DONE — KHÔNG ĐẠT, CHƯA RÕ (QĐ 216 APPROVED; Δ AUC gộp − RF +0,11 / +0,12, KTC video chạm 0; pixel P1 0,72 > RF 0,60) | Date: 2026-11-10
Truy vết: SRS-CS-004 · SRS-S1-004 · QĐ 92 / 109 / 119 / 201 / 216 · [EXP-062](../ALN-EXP-062_20261109_RESET_DO_LAI_NEN/README.md) (RF thấy vết, xếp hạng kém) · [EXP-054](../ALN-EXP-054_20261109_PRECISION_THEO_NGUON/README.md) / [059](../ALN-EXP-059_20261109_GOP_SUA_AN_TOAN/README.md) / [061](../ALN-EXP-061_20261109_KHOI_PHUC_RF_YEU/README.md) (ngưỡng / luật CHƯA ĐỦ) · [EXP-048](../ALN-EXP-048_20261108_LOC_RAC/README.md) (DINOv2 CHƯA ĐỦ) · [EXP-065 §8.12b](../ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/README.md) (đo pixel v3) | Bước pipeline: 8
Owner: Andy Phan | Author: Claude | Phần nặng: `runs/ALN-EXP-066/`
Loại: **chẩn đoán offline, thử nhỏ** — không đổi `configs/stage1_nhap.yaml`, không thêm rule | Train? **KHÔNG** · GPT? **KHÔNG** · GPU? **KHÔNG** (mask dải cáp đã có) · 0 USD (QĐ 201) · ước tính < 20 phút CPU
Backlog: **ALN-234**
Duyệt: **Andy "duyệt" — QĐ 216** (phiên 33, 10/11)

## 1. Mục tiêu
Lời Andy (phiên 33, 10/11): *"thử test nhỏ chạy ngay có hiệu quả đúng dự đoán"* — sau khi Claude đề xuất chấm lại điểm RF bằng đo pixel.

**Câu hỏi:** trong box RF, "có vết bất thường đo được bằng pixel" có phân biệt box **trúng vết người** với box **rác** tốt hơn — hoặc bổ sung cho — **điểm tin cậy RF** không?
**Dự đoán của Claude:** điểm pixel mang thông tin RF không có → gộp RF + pixel tách tốt hơn RF một mình.
Vì sao thử nhỏ trước: EXP-062 nói nút thắt là xếp hạng RF; 4 hướng trước (ngưỡng, luật, DINOv2, train lại) đều dựa điểm model và chưa đủ. Nếu thử nhỏ không thấy tín hiệu → bỏ hướng này, không tốn một thử nghiệm đầy đủ.

## 2. Kế hoạch + tiêu chí đạt (chốt TRƯỚC khi chạy — không sửa sau)
**Dữ liệu**
- **Pilot T11 25 ảnh** LineVue (nhãn QĐ 138, thước E1), RF `p23_hydro1_s0` **out-of-fold** 2 seed (`T.rf_cv(s)`, như EXP-054 / 062), mask dải cáp SAM 3 có sẵn `runs/ALN-EXP-019/dai_cap/mask/`.
- **Không dùng E3 / Q4** (giữ sạch cho nghiệm thu B0 — ALN-030) · không dùng nhãn / số LineVue v1.5 (QĐ 92).
- Box xét: mọi box RF thô điểm ≥ 0,05 (gồm cả box dưới gate 0,3 để xem pixel có "cứu" box yếu đúng không).

**Cách làm**
1. **Nhãn box (từ thước người):** `trung` = tâm box nằm trong một vết người (cùng hàm `tam_trong` + nới như chấm R tâm) **hoặc** IoU ≥ 0,3 với một vết · box chỉ nằm trong vùng `bat_dinh` → **bỏ khỏi phân tích** · còn lại = `rac`.
2. **Đo pixel v3 một lần mỗi ảnh** (vùng đo = cả mask dải cáp, `nen_theo_soi_v3.do`, tham số giữ nguyên: K 2,5 · dài ≥ 0,15 sợi). Bề rộng sợi: bảng EXP-044 theo video.
3. **Điểm pixel của box** (khoá): **P1** = tỉ lệ tương phản lớn nhất trong các vết (tối hoặc sáng) có tâm nằm trong box; không có vết → 0. Phụ (chỉ báo cáo): **P2** = |z| lớn nhất · **P3** = số vết trong box.
4. **Đo:** AUC tách `trung` / `rac` của (a) điểm RF · (b) P1 · (c) **gộp RF + P1** (hồi quy logistic 2 biến, **out-of-fold theo video**). Δ = AUC(c) − AUC(a), KTC 95 % bootstrap **theo video** (2.000 lần), mỗi seed. Bảng phụ: box RF < 0,3 có P1 ≥ 0,4 (trúng / rác); box RF ≥ 0,3 có P1 = 0.

**Tiêu chí**
| Kết luận | Điều kiện |
|---|---|
| **CÓ TÍN HIỆU** | Δ > 0 **và** cận dưới KTC 95 % > 0 ở **cả 2 seed** → đề xuất thử nghiệm đầy đủ (chấm lại điểm RF trong B0, đo thao tác / ảnh như EXP-054, README riêng chờ Andy) |
| **CHƯA RÕ** | Δ > 0 ở cả 2 seed nhưng KTC chạm 0 → cần thêm ảnh (không phải gold) hoặc ngưỡng pixel từ tấm kiểm Andy (ALN-223) trước |
| **KHÔNG** | Δ ≤ 0 ở ít nhất 1 seed, hoặc AUC(P1) ≤ 0,55 → bỏ hướng "chấm lại RF bằng pixel" ở dạng này |

**Giới hạn biết trước:** 25 ảnh / ~10 video → KTC rộng; **thử nhỏ**, không phải bằng chứng để đổi vận hành · pilot đã dùng chọn ngưỡng nhiều lần (EXP-054 …) — chấp nhận vì chỉ chẩn đoán · ngưỡng pixel K 2,5 **chưa hiệu chỉnh theo mắt Andy** (ALN-223) · lỗi biến dạng hình (crushed / bent / spaced) có thể không có vết tối / sáng rõ.

## 3. Cách chạy (dữ liệu + thẻ ALN-DS, model, config.yaml, seed)
`python scripts/run_exp.py ALN-EXP-066 -- python experiments/ALN-EXP-066_20261110_DIEM_PIXEL_CHAM_LAI_RF/ep.py` → `runs/ALN-EXP-066/ket_qua.json` · `box_s0/1.json` · `pixel/P*.json`; hình `python …/ve.py` → `figs/ket_qua.png`. Ảnh ALN-DS-003 (LineVue); RF `runs/ALN-EXP-027/models/p23_hydro1_s0` OOF seed 0 / 1; bảng sợi `configs/stage1_nhap.yaml` → `gop_vet_dai.bang_soi`; bootstrap seed 20261110 + s. CPU, 0 USD.

## 4. Kết quả (số ghi mức V0–V3; hình chèn tại chỗ)
Lượt chính thức `run-20261110t135814z-0cc11f` (RUN_INFO COMPLETED); lượt thử trước đó cùng ngày (ngoài run_exp) cho **số y hệt**.
Tập thực nạp: **23 ảnh** (`G6.nap_tap("pilot")` không có P17 / P19 — lệch so §2 "25 ảnh", ghi nhận) · 15 video · đo pixel v3 cả dải: 68–390 vết tối / ảnh (độ nhám 4,8–16,2). Mức V1 (đo lại được từ `runs/`).

| Seed | Box RF ≥ 0,05 | Trúng | AUC điểm RF | AUC pixel P1 | AUC \|z\| P2 | AUC gộp RF + P1 (OOF video) | Δ gộp − RF | KTC 95 % video |
|---|---|---|---|---|---|---|---|---|
| 0 | 526 | 277 | 0,609 | **0,725** | 0,598 | 0,714 | **+0,105** | [−0,025; +0,194] |
| 1 | 511 | 278 | 0,595 | **0,719** | 0,601 | 0,712 | **+0,118** | [−0,045; +0,200] |

Bảng phụ (seed 0 / 1):
- Box RF **dưới gate 0,3** (đang bị bỏ): trúng 243 / 235, trong đó P1 ≥ 0,4: **194 / 173** (80 % / 74 %); rác 242 / 218, P1 ≥ 0,4: 108 / 90 (45 % / 41 %).
- Box RF **trên gate**: rác 7 / 15, có P1 = 0 (không vết): 0 / 2 · trúng 34 / 43, P1 = 0: 1 / 1.
- Box có ít nhất 1 vết pixel: trúng 95 % · rác 87–88 % → gần như box nào cũng "có vết"; tách được là nhờ **mức tương phản**, không phải có / không.

![Trái: ROC điểm RF (xám) vs pixel P1 (đỏ), 2 seed. Phải: box RF dưới gate 0,3 theo P1, xanh = trúng vết, xám = rác](figs/ket_qua.png)

## 5. Kết luận: ĐẠT / KHÔNG ĐẠT
**KHÔNG ĐẠT — CHƯA RÕ** (theo tiêu chí khoá §2): Δ > 0 ở **cả 2 seed** (+0,105 / +0,118) nhưng cận dưới KTC 95 % theo video **< 0** (−0,025 / −0,045) → chưa đủ "CÓ TÍN HIỆU"; không thuộc "KHÔNG" (AUC P1 0,72 > 0,55). **Dự đoán đúng chiều, chưa đủ bằng chứng.** Không đổi vận hành.

## 6. Đánh giá, bài học, vì sao không chọn phương án khác
- **Thông tin nằm ở pixel, không ở phép gộp:** P1 một mình 0,72 > RF 0,60 ở cả 2 seed; gộp RF + P1 (0,71) không hơn P1 → điểm RF thêm rất ít khi đã có P1. Khớp EXP-062 (RF thấy vết nhưng xếp hạng kém).
- **|z| (P2) kém hơn hẳn tỉ lệ tương phản (P1):** 0,60 vs 0,72 → ủng hộ nhận xét mắt Andy phiên 33 (vết 5 / 6 cùng z, độ đậm khác) — tương phản tương đối sát cảm nhận hơn chênh tuyệt đối.
- **Ý nghĩa vận hành (V0, chưa đo thao tác):** dưới gate 0,3, P1 ≥ 0,4 giữ ~75–80 % box trúng và ~40–45 % box rác → có thể "cứu" vết RF yếu nhưng kéo theo rác; lời / lỗ chỉ biết khi đo thao tác / ảnh.
- **Vì sao chưa làm thử nghiệm đầy đủ:** KTC rộng do 23 ảnh / 15 video; pilot đã dùng nhiều lần; ngưỡng pixel chưa hiệu chỉnh. Hướng tiếp (Andy quyết): tấm kiểm ngưỡng pixel (ALN-223) và / hoặc thêm ảnh **không phải gold** để thu hẹp KTC → README thử nghiệm đầy đủ đo thao tác / ảnh.
- **Nhãn "trúng" dễ dãi:** gồm tâm-trong-vết có nới (không chỉ IoU 0,3) → AUC tuyệt đối có thể cao hơn khi chấm chặt; so sánh RF vs P1 vẫn cùng thước nên công bằng.
- **Bài học quy trình:** chạy thử ngoài `run_exp.py` trước → check_docs đỏ (thiếu RUN_INFO); chạy lại qua `run_exp.py` cho số y hệt. Lần sau chạy thẳng qua `run_exp.py`.

## 7. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-10 | DRAFT → APPROVED (QĐ 216, Andy "duyệt") |
| v1.0 | 2026-11-10 | Chạy `run-20261110t135814z-0cc11f` → DONE, KHÔNG ĐẠT — CHƯA RÕ; sổ cái SC-20261110-01 |
