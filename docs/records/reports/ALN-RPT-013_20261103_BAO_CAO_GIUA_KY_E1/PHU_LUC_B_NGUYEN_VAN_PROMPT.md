# ALN-RPT-013 — Phụ lục B: Nguyên văn các prompt GPT tìm vết đã chạy (Hydro + LineVue)
ID: ALN-RPT-013-B | Version: v1.0 | Status: DONE | Date: 2026-11-03
Owner: Andy Phan | Author: Claude | Yêu cầu: Andy #803 "GPT và LineVue khó khăn với prompt và xước nhỏ elongated — báo cáo kèm các prompt"
Nguồn: tệp prompt khoá sha trong [ALN-EXP-019](../../../../experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/README.md) · `config.yaml` LVL-EXP-037 · `scripts/bench_gpt6astra_on_cableinspect.py` (Auto_Label). Lịch sử soạn prompt + v2.4 dự thảo (không chạy): [README §3b](README.md).

## Bảng tóm tắt
| # | Prompt | Lần chạy | Đầu vào | Đặc điểm | Kết quả (tìm vết, bỏ lớp) |
|---|---|---|---|---|---|
| P1 | CAL "defect" (Astra / 6.1 Sol) | CAL-EXP-051 / 055 | Hydro ảnh nguyên | ngắn, **nêu 7 tên lớp làm ví dụ** (có spaced strand), có `confidence` | Hydro G-579 IoU 0,5: P 0,73 · R 0,54 · spaced 20 / 131 |
| P2 | LVL-EXP-037 A-box (mở) | LVL-EXP-037 · LVL-EXP-038 S2 · ALN QĐ 98 | Hydro ảnh nguyên · LineVue ảnh nguyên / cắt cáp ×2 · dải ×1 | mở, không tên lớp, không câu cấm, có đặt tên tự do | Hydro H20 IoU 0,5: P 0,83 · R 0,50 · spaced 0 / 4 · LineVue pilot T11 dải ×1: **P 0,32 · R 0,15** |
| P3 | **v2.2** (lượt chính E1) | ALN-EXP-019 | dải ×1 / ×2 | trung tính dài + **danh sách "Do not report"** (xước mảnh, vạch đen, khe giữa sợi…) | LineVue pilot: **P 0,42 · R 0,10** · Hydro 226 khung: P 0,42 · R 0,30, spaced 7 / 122 |
| P4 | **v2.3** (khám phá, QĐ 97) | ALN-EXP-019 | dải ×1 / ×2 | v2.2 + **dặn rõ báo xước dọc sợi kể cả hẹp** | LineVue pilot: **P 0,20 · R 0,26** (long scratch 13 / 39) |

**Đọc:** trên LineVue, đổi prompt đổi mạnh số box và recall (P3 → P2 → P4: R 0,10 → 0,15 → 0,26), nhưng mỗi bước tăng recall là một bước tăng box sai; vết cạnh ngắn < 20 px chỉ P4 bắt được (4 / 18). Trên Hydro, spaced strand thấp ở **mọi** prompt (P1 có nêu tên lớp vẫn 0,15).

## P1 — CAL "defect" (Auto_Label `bench_gpt6astra_on_cableinspect.py`)
```text
You are inspecting a photo of a stranded overhead power line cable for physical surface defects (e.g. broken strand, deposit, long scratch, crushed, welded strand, bent strand, spaced strand). Find every defect region visible in the image. Return STRICT JSON only, no other text, with this schema: {"detections": [{"box_2d": [ymin, xmin, ymax, xmax], "confidence": 0.0}]}. Coordinates are integers normalized to a 0-1000 range (ymin,xmin = top-left; ymax,xmax = bottom-right), following the [ymin, xmin, ymax, xmax] convention. If there is no defect, return {"detections": []}.
```

## P2 — LVL-EXP-037 A-box (mở)
```text
This is an inspection image of an overhead power-line cable (stranded conductor). Only consider the cable itself; ignore the background, clamps, bolts and support hardware. Find every defect on the cable that may need repair. For each defect give one tight bounding box and a short name (1-3 words) describing the defect. Coordinates are integers on a 0-1000 scale relative to the image width and height. Output only a JSON list: [{"bbox_2d": [x1, y1, x2, y2], "label": "<name>"}]. If there is no defect, output [].
```
Bản chạy ở AutoLine (QĐ 98, `prompt_mo.txt` sha `a1f3be07…`): giữ nguyên câu ngữ cảnh + câu tìm lỗi; bỏ "and a short name (1-3 words) describing the defect" và câu JSON có `label` (schema E1 strict không có `label`); thêm câu toạ độ như P3.

## P3 — v2.2 (`prompt.txt`, sha `3ae87cae…`, QĐ 96)
```text
This image is a strip cut along an overhead power-line conductor. The conductor may be built
from round strands or from wide, flat strands, and strand size differs between cables.
Only consider the conductor itself. Ignore everything else, even where it appears inside the
strip: the ground, soil, concrete, grass, trees or forest below, the metal support frame and
the bars or rollers crossing the conductor, brackets, clamps, bolts and any other wires.
Every box must lie on the conductor.
Scan the conductor systematically from one end of the strip to the other.
Report every area of clear, significant physical damage to the conductor: damage that visibly
changes the shape, continuity or surface of the metal over an area, and larger foreign material
built up on the surface.
Do not report: tiny pits or dents, rows of small dots, small or thin scratches, thin dark lines
or black marks, mold spots, stains, dirt, discoloration, shadows, reflections, or the normal
texture and gaps between strands.
Do not name or classify the damage, and do not skip a candidate because its type is unclear.
Use one bounding box for one continuous, visually connected damage area; for a long continuous
scratch or strand defect, use one box covering its full visible extent. Use separate boxes
only for visually separate damage areas with a clear gap between them.
Coordinates are integers on a 0-1000 scale relative to the image width and height:
[x1, y1, x2, y2] with x1 < x2 and y1 < y2. If there is no damage, return an empty list.
```

## P4 — v2.3 (`prompt_v23.txt`, sha `cd98bbdb…`, QĐ 97)
```text
This image is a strip cut along an overhead power-line conductor. The conductor may be built
from round strands or from wide, flat strands, and strand size differs between cables.
Only consider the conductor itself. Ignore everything else, even where it appears inside the
strip: the ground, soil, concrete, grass, trees or forest below, the metal support frame and
the bars or rollers crossing the conductor, brackets, clamps, bolts and any other wires.
Every box must lie on the conductor.
Scan the conductor systematically from one end of the strip to the other.
Report every area of clear physical damage to the conductor, including:
- scratches or abrasion marks running along a strand, even when they are narrow;
- strands that are dented, flattened or crushed;
- strands that are broken, separated, bent or fused;
- larger foreign material built up on the surface.
Do not report: tiny isolated pits or dots, rows of small dots, very short tiny scratch marks,
dark lines or black marks that are only discoloration with no visible damage to the metal,
mold spots, stains, dirt, discoloration, shadows, reflections, or the normal texture and gaps
between strands.
Do not name or classify the damage, and do not skip a candidate because its type is unclear.
Use one bounding box for one continuous, visually connected damage area; for a long continuous
scratch or strand defect, use one box covering its full visible extent. Use separate boxes
only for visually separate damage areas with a clear gap between them.
Coordinates are integers on a 0-1000 scale relative to the image width and height:
[x1, y1, x2, y2] with x1 < x2 and y1 < y2. If there is no damage, return an empty list.
```

## Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 | 2026-11-03 | Andy #803 — bản đầu: 4 prompt đã chạy, nguyên văn + bảng tóm tắt kết quả |
