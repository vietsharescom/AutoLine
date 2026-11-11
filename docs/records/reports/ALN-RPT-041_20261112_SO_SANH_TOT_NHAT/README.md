# ALN-RPT-041 — Best result: last meeting (4 Nov) vs today
ID: ALN-RPT-041 | Version: v1.1 | Status: DRAFT — for Andy | Date: 2026-11-12
Truy vết: SRS-S1-004 · QĐ 161 / 250 · [ALN-RPT-019](../ALN-RPT-019_20261104_MEETING_JAMES/README.md) §6 · [ALN-RPT-040](../ALN-RPT-040_20261112_MEETING_UPDATE/README.md) · [EXP-092](../../../../experiments/ALN-EXP-092_20261112_GO_CHAN_HAU_XU_LY/README.md)
Owner: Andy Phan | Author: Claude AutoLine | Audience: James (Kinectrics) + team — English | Script: [so_sanh.py](so_sanh.py) · numbers: [so_sanh.json](so_sanh.json)

**Batch Q4 — 30 images, 55 defects, labelled blind.** Both drafts re-run and scored the same way (one box per defect, mean of 3 detector seeds).

| | Last meeting best (4 Nov) | **Today best** |
|---|---|---|
| Draft | RF-DETR alone | **RF-DETR + new rules** |
| Boxes / image | 5.3 | **2.6** |
| **Precision** @IoU 0.3 | 0.16 | **0.27** |
| **Recall** @IoU 0.3 | **0.45** | 0.38 |
| **F1** @IoU 0.3 | 0.23 | **0.32** |
| Precision @IoU 0.5 | 0.09 | **0.14** |
| Recall @IoU 0.5 | **0.27** | 0.20 |
| F1 @IoU 0.5 | 0.14 | **0.17** |

![P R F1](figs/chi_so.png)

![Images](figs/anh.png)
*Same 3 images as the 4 Nov report. White = answer key · red = 4 Nov best · green = today best.*

![Images 4–6](figs/anh_2.png)
![Images 7–9](figs/anh_3.png)

## Reviewer effort (actions / image)
| | Adjust | Delete | Draw | **Total** |
|---|---|---|---|---|
| 4 Nov best | 0.59 | 3.86 | 0.42 | 4.87 |
| **Today best** | 0.41 | **1.44** | 0.73 | **2.59** |
| Draw by hand | — | — | 1.83 | 1.83 |
![Effort](figs/cong.png)
*Counted actions (each = 1). Today halves the reviewer's actions; it still needs ≥ 1.7× cost per drawn box vs a deletion to beat drawing by hand (timing in CVAT will decide).*

![Per image](figs/theo_anh.png)
*Per image: boxes sent (top, black dash = defects in answer key) and defects hit (bottom).*

## Hydro data (expert labels)
| | Data | Draft | Precision @0.5 | Recall @0.5 | F1 @0.5 | Boxes / frame |
|---|---|---|---|---|---|---|
| 4 Nov | 226 frames with defects (E1) | GPT zero-shot | **0.42** | **0.30** | **0.35** | 1.2 |
| Today | 5 frames, 6 defects (EXP-091) | GPT + RF + reviewer rules | 0.11 | 0.17 | 0.13 | 1.8 |
![Hydro](../../../../experiments/ALN-EXP-091_20261112_GPT_RF_CLAUDE_HYDRO/figs/so_sanh.png)
*No improvement on Hydro yet: today's detector was fine-tuned on LineVue and gives almost no boxes on Hydro; the 5-frame test is too small. Best Hydro result is still GPT zero-shot (F1 0.35 @IoU 0.5). A Hydro run needs the Hydro-trained detector on held-out frames.*

**In short**
- Same detector; only the rules after it changed (drop overlapping boxes by IoU instead of IoMin · cable-strip filter · top-7 · merge pieces of one long defect).
- Half the boxes, precision +70 %, F1 +38 %.
- Cost: recall lower (0.45 → 0.38) — some defects found on 4 Nov are now filtered out.

## Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v1.1 | 2026-11-12 | Andy: "P / R / F1 và công thao tác và hình ảnh nhiều minh hoạ và biểu đồ" + "bổ sung kết quả trên data hydro": công thao tác + 3 trang ảnh + biểu đồ từng ảnh + mục Hydro |
| v1.0 | 2026-11-12 | Andy: "trích lấy từ báo cáo họp trước và lần này so sánh chỉ tiêu … chỉ đưa vào bộ kết quả cao nhất … ngắn gọn … file mới" + "bỏ accuracy" · 4 Nov chạy lại đúng cấu hình make_combine.py, chấm cùng cách hôm nay |
