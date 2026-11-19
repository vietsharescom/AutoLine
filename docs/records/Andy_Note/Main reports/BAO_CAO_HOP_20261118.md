# AutoLine — Báo cáo họp 18/11/2026: kết quả tuần 12–18/11 (LineVue)

## 1. Tóm tắt
![Tóm tắt tuần](figs/meeting_20261118_tom_tat.png)

> **Tuần này AutoLine chuyển từ thử nghiệm sang vận hành.** Chuỗi máy đề xuất → người xác nhận → train lại đã chạy thông trên dữ liệu thật (local, 0 USD). Công người giảm khoảng một nửa (91–121 → 54,7 s / ảnh). Độ tìm vết chưa đạt mục tiêu (0,46 so với 0,65) — cần thêm nhãn và video cáp mới.

## 2. Việc chính tuần qua
- **Chốt hướng:** giai đoạn 1 chỉ LineVue (QĐ 374) · lớp LineVue v1 = LONG_SCRATCH · ABRASION · DEPOSIT + OTHER (QĐ 376) · kế hoạch đến nghiệm thu (QĐ 375) · vòng đời PILOT → BUILD → OPERATE → IMPROVE → RELEASE (QĐ 381 / 382).
- **Bằng chứng kỹ thuật:** máy gọi lớp hơn GPT (LineVue 0,69 vs 0,47 · Hydro 0,744 vs 0,567, 0 USD); nghẽn tìm vết là xếp hạng box (RF thô phủ 95 %, hiện 7 box còn ~0,44–0,53).
- **Stage 0 (EXP-141):** tìm vết 96 %, tên lớp 75 %; cờ "là lỗi" một ngưỡng không đạt → luật 3 vùng (QĐ 380).
- **Stage 1:** tự động hoá trọn lô; lô OP04 Andy chấm: 54,7 s / ảnh, tên lớp đúng 90 %, máy tự quyết đúng 64 %.
- **Good enough:** đo vẽ mù lần đầu, recall 0,46 → PASS hiệu chỉnh (QĐ 384); phát hiện `_14` là ống kim loại.
- **Stage 2:** luồng train chạy thông (QĐ 385 / 386); kết quả lẫn lộn → chưa thay model.

## 3. Kết quả toàn pipeline
![Kết quả toàn pipeline](figs/meeting_20261118.png)

| Khâu | Thử nghiệm | Chỉ số | Kết quả | Mục tiêu | Đạt? |
|---|---|---|---|---|---|
| ① Stage 0 | EXP-141, 20 ảnh, Andy chấm từng box | Tìm vết @IoU 0,3 | 96 % | ≥ 65 % | ✅ (lạc quan) |
| | | Tên lớp người chấp nhận | 75 % | ≥ 70 % | ✅ |
| | | Cờ "là lỗi" ngưỡng 1 / 2 | 54 % / 15 % | ≥ 75 % | ❌ → luật 3 vùng |
| ② Good enough | GE20 vẽ mù, 16 ảnh / 37 vết | Recall @0,3 · Precision · Recall @0,5 | 46 % · 16 % · 14 % | ≥ 65 % | ❌ |
| | Lô OP04 | Công người | 54,7 s / ảnh | ≤ 28 s | ❌ |
| | QĐ 384 | **PASS hiệu chỉnh** để đi tiếp — ngưỡng do James chỉnh sau | | | |
| ③ Stage 1 | Lô OP04, 20 ảnh, 100 box Andy chấm | Công người | 54,7 s / ảnh (Stage 0: 91–121) | ≤ 28 s | ❌ (giảm ~48 %) |
| | | Tên lớp đúng | 90 % | ≥ 70 % | ✅ |
| | | Máy tự quyết đúng | 64 % | ≥ 90 % | ❌ |
| ④ Stage 2 | Train RF-DETR, 168 vết người / 34 ảnh (QĐ 386) | GE20 vẽ mù: Recall @0,3 / @0,5 | 46 → 49 % / 14 → 22 % | ≥ 65 % | ↑ nhẹ |
| | | Tập theo video: Recall / Precision @0,3 | 44 → 54 % / 68 → 41 % | | ↑ / ↓ |
| | | **Q4 tuần trước** (cùng ảnh, cùng thước EXP-119): Recall @0,3 / @0,5 | **44 → 40 % / 29 → 25 %** | | ↓ |

**Kết luận Stage 2:** ba tập cho ba chiều khác nhau → **chưa có bằng chứng model mới tốt hơn p23**; chưa thay p23. Cần thêm nhãn (ảnh anomaly, cáp B / C).

## 4. So sánh với tuần trước — cùng điều kiện
![So sánh cùng điều kiện](figs/meeting_20261118_so_sanh.png)

- Cùng điều kiện (top-7 box / ảnh, GT người vẽ tay độc lập): tuần trước p23 seed 0 trên Q4 = **0,44**; tuần này = **0,46**. Tương đương (trong sai số mẫu).
- Số 0,52–0,53 báo tuần trước là **trung bình 3 seed**; các số cao khác (P 0,90–0,94 · phủ 95 % · 96 %) đo **việc khác** (gọi lớp, xem mọi box, GT từ chính box máy) — không so trực tiếp.
- Khác rõ ở box sát (IoU 0,5) trên video `_14` (ống kim loại).

## 5. Minh hoạ trên ảnh thật
![Minh hoạ](figs/meeting_20261118_anh.png)

① máy đề xuất (màu luật 3 vùng) · ② Andy xác nhận trên cùng ảnh · ③ vẽ mù: máy trúng 2 / sót 3 vết.

## 6. Lớp LineVue Andy định nghĩa — tỉ lệ
![Lớp LineVue](figs/lop_linevue.png)

| Nguồn | LONG_SCRATCH | ABRASION | DEPOSIT | OTHER | Tổng |
|---|---|---|---|---|---|
| Andy xếp lớp (EXP-118) | 57 % | 18 % | 25 % | — | 345 box |
| Andy xác nhận Stage 0 / 1 | 68 % | 19 % | 12 % | 1 % | 317 box |
| Máy gọi lớp · 917 ảnh (đối chiếu) | 69 % | 17 % | 13 % | — | 6.748 vết |

## 7. Combined LineVue + Hydro design — two-tier standard
![Combined design](figs/ket_hop_linevue_hydro_en.png)

- **Hydro (expert labels):** defines *what* a defect is
  - 3,864 boxes · 7 classes · includes rare defects
  - No good images → cannot define acceptance
- **LineVue (client data):** defines *what the client accepts*
  - 590 good / 327 anomaly · every box reviewer-confirmed
  - Few anomalies and rare defects
- **Tier 1 — What defect is it?**
  - Shared class tree: 8 classes + OTHER
  - Done: machine classifier 0.744 vs GPT 0.567
- **Tier 2 — Does the client accept it?**
  - Thresholds per client × class × cable type
  - 3-zone rule: accept / human decides / defect
  - In progress; James to calibrate
- **One shared pipeline:** detect → measure → classify (Tier 1) → accept (Tier 2) → human confirms → retrain
- **Roadmap:**
  1. **Now:** LineVue (finish Tier 2, acceptance test on new videos)
  2. **Next:** Hydro (rare classes, joint training)
  3. **Then:** new clients add only their own Tier 2
- **Key message:** Hydro = *what defect* · LineVue = *what's acceptable* · LineVue first because it is the real client data

*Đề xuất định hướng — QĐ 374 giữ nguyên; giai đoạn 2 (Hydro) do Andy mở.*

## 8. Giới hạn
- Stage 0: model đã thấy các video → 96 % lạc quan; số độc lập đáng tin ~0,44–0,46.
- Good enough trên video `_14` = **ống kim loại** → chỉ thử quy trình, không nghiệm thu.
- Mẫu đánh giá nhỏ (37–55 vết); model mới **chưa thay p23**.

## 9. Bước tiếp
1. Chấm thêm lô Stage 1 (Y143 · OP02 · OP03) — ưu tiên ảnh anomaly, cáp B / C → train lại.
2. James hiệu chỉnh ngưỡng Good enough + luật "là lỗi" theo chuẩn khách.
3. Xin khách **video cáp mới** (T45) → Test Gold vẽ độc lập → nghiệm thu chính thức.

Nguồn số: [ALN-RPT-054](../../reports/ALN-RPT-054_20261118_BAO_CAO_THU_NGHIEM_EXP141_STAGE0_X141/README.md) · `runs/STAGE1/lo_OP04/chi_so.json` · `runs/GOOD_ENOUGH/` · `runs/STAGE2/ds_43ed5c66d8/` · EXP-119 README §3 · sổ cái SC-20261118-19 … 28 · QĐ 374 · 376 · 380 · 384 · 385 · 386. Hình sinh bằng `scripts/fig_meeting_20261118*.py` · `fig_lop_linevue.py` · `fig_ket_hop_linevue_hydro*.py`.
