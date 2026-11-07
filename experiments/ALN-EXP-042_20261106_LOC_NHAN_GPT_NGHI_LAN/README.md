# ALN-EXP-042 — Lọc nhãn GPT nghi lẫn bằng DINOv2 + số đo (LineVue: scratch · gouge · scrape · abrasion · dent · hư sợi) → danh sách cho Andy chốt
ID: ALN-EXP-042 | Version: v1.0 | Status: DONE | Date: 2026-11-06
Truy vết: SRS-CS-001 (khai báo lớp) · [ALN-RPT-031](../../docs/records/reports/ALN-RPT-031_20261106_BAN_DO_DAC_TRUNG_TEN_GPT/README.md) · [ALN-RPT-030](../../docs/records/reports/ALN-RPT-030_20261106_BANG_QUAN_SAT_TEN_GPT/README.md) · [ALN-EXP-040](../ALN-EXP-040_20261106_BAN_DO_DINH_NGHIA_LOI/README.md) · [ALN-RPT-029](../../docs/records/reports/ALN-RPT-029_20261106_KE_HOACH_BO_TRAIN_CHUAN_V1/README.md) (B1) · QĐ 109 | Bước pipeline: 2 · J01
Owner: Andy Phan | Author: Claude | Chạy (sau APPROVED): `python scripts/run_exp.py ALN-EXP-042 -- python experiments/ALN-EXP-042_20261106_LOC_NHAN_GPT_NGHI_LAN/loc.py` | Phần nặng: `runs/ALN-EXP-042/` (ngoài git)
Dự án: AutoLine (project_id: autoline) · Backlog **ALN-194** | Train? **KHÔNG** | Chỉ số chính: số box nghi lẫn theo nhóm + **khớp mắt Andy** (các ảnh Andy đã gạch ✗)
Stage: 0

## 1. Mục tiêu
Andy phiên 25: *"nhìn hình này là 1 ví dụ: khi nhìn gouge gọi là gouging nhưng nhiều hình không phải gouge mà nghiêng qua crushed hay scratch"* → *"… qua thử nghiệm này sẽ hạn chế được những đặc trưng lỗi. và dino sẽ trích xuất được ra đặc trưng chung của từng class"* → *"ok duyệt"* (cho viết kế hoạch — README này cần Andy duyệt riêng).
- Nhãn GPT trên LineVue lẫn (RPT-031: scratch / gouge / scrape giống hình 0,97–0,99). Lấy tâm đặc trưng từ nhãn thô → tâm bị trộn.
- **Mục tiêu:** máy đánh dấu box **nghi lẫn** + gợi ý "giống nhóm nào" → Andy chỉ xem phần bị đánh dấu → nhãn sạch → tâm đặc trưng sạch cho chuẩn v1 (B1).

## 2. Kết quả trước đây
| Nguồn | Số |
|---|---|
| RPT-031 | LineVue: scratch 19 × 128 (dài / rộng 5,4) · gouge 33 × 131 · scrape 29 × 93 · abrasion 84 × 357; gouge ↔ scrape mọi \|d\| ≤ 0,39 |
| EXP-040 | cây đoán tên GPT LineVue 0,36 (< đoán bừa 0,40) |
| Andy gạch ✗ (ảnh RPT-030, đọc từ hình chụp — V1) | surface gouge: A3-033 · A3-039 · A3-045 · A3-061 · A3-066; surface gouging: A3-072 · A3-074 · A3-075 · A3-076 · A3-080 · A3-084 (11 box — "không phải gouge, nghiêng scratch / crushed") |

## 3. Kế hoạch + mức ghi trước
### 3.1 Dữ liệu (0 USD, chỉ đọc)
Box GPT-LineVue có tên thuộc 6 nhóm: scratch · gouge · scrape · abrasion · dent / crush · hư sợi (RPT-026 / 030, **bỏ video `_09` / `_14`**) — ~398 box. Đặc điểm số đo: `runs/ALN-EXP-040/do.json`. Không dùng gold, không dùng nhãn Andy.

### 3.2 Cách đánh dấu "nghi lẫn"
1. Đặc trưng DINOv2-small mỗi box (crop vuông như RPT-031).
2. Tâm mỗi nhóm tên tính **bỏ chính box đó** (leave-one-out).
3. Box **nghi lẫn** nếu **một trong hai**:
   - (a) cos tới tâm nhóm khác > cos tới tâm nhóm mình (gợi ý = nhóm khác gần nhất);
   - (b) trong 10 box gần nhất (DINOv2), < 30 % cùng tên GPT (gợi ý = tên đông nhất trong 10 láng giềng).
4. **Gợi ý theo số đo** (cột riêng, không quyết): dài > 200 px **hoặc** dài / rộng ≥ 5 → "giống scratch"; dài ≤ 130 px **và** dài / rộng ≤ 3,5 → "giống vết ngắn (gouge / nick / crushed)"; rộng ≥ 60 px → "giống vùng rộng (abrasion)".

### 3.3 Đầu ra
- `kiem_tra_nhan.xlsx`: mọi box, **nghi lẫn xếp trước**; cột: ID · tên GPT · nhóm · nghi lẫn (có / không) · lý do (a / b) · gợi ý DINOv2 · gợi ý số đo · rộng × dài · mã ảnh gốc · crop · **Andy: lớp đúng** (scratch / gouge-nick / crushed / abrasion-vùng rộng / không lỗi / khác).
- Hình: các box nghi lẫn theo nhóm (khung cam, ID, gợi ý).
- Bảng: số box nghi lẫn theo nhóm.

### 3.4 Kỳ vọng (ghi trước)
- Nhóm gouge: **≥ 30 %** box bị đánh dấu nghi lẫn, phần lớn gợi ý "scratch".
- **Khớp mắt Andy:** ≥ 6 / 11 box Andy đã gạch ✗ (§2) nằm trong danh sách nghi lẫn **hoặc** có gợi ý số đo "giống scratch".
- Nhóm scratch: nghi lẫn < 20 % (nhóm đông, tâm ổn định).
- Trái kỳ vọng ghi đúng số ra.

### 3.5 Chi phí · thời gian
0 USD · GPU vài phút · < 1 phiên. Andy chốt Excel ~20–30 phút (bước sau, không thuộc lượt chạy).

## 4. Rủi ro / giới hạn
- Tâm tính từ nhãn GPT thô → nhóm nhỏ (dent 5, hư sợi 14) tâm kém tin → gợi ý cho nhóm nhỏ chỉ tham khảo.
- DINOv2 bị bối cảnh chi phối (kẹp / bu-lông — EXP-040 cụm 8) → box to có thể bị gom theo nền.
- 11 box Andy gạch đọc từ ảnh chụp màn hình (V1) — Andy xác nhận lại ID khi chốt Excel.

### Giới hạn gold E3
Không dùng gold E3 / Q4 / `_09` → cờ `CUNG_VIDEO_KHAC_KHUNG` (FID-013 v1.2 §3.3b-5) **không áp dụng**.

## 5. Kết quả
Chạy 2026-11-06 (V0, `run-loc`, 0 USD): 398 box. Số: [ket_qua.json](ket_qua.json) · Excel [kiem_tra_nhan.xlsx](kiem_tra_nhan.xlsx) · hình [figs/](figs/) (`nghi_lan_<nhóm>.png`).
**Kết luận (§13.1): ĐẠT** về chạy (ra đủ danh sách + Excel) — **nhưng bộ lọc DINOv2 KHÔNG thu hẹp được việc cho Andy** (đánh dấu 72 % box, §6).

| Nhóm GPT | Box | Nghi lẫn | Lý do a / b / a+b | Gợi ý DINOv2 (box nghi) | Gợi ý số đo: giống scratch · vết ngắn · vùng rộng |
|---|---|---|---|---|---|
| scratch | 165 | **120 (73 %)** | 107 / 1 / 12 | scrape 49 · gouge 33 · abrasion 23 | 107 · 20 · 2 |
| gouge | 68 | **59 (87 %)** | 30 / 6 / 23 | scrape 19 · abrasion 17 · scratch 12 · dent 10 | 25 · 26 · 2 |
| scrape | 78 | 53 (68 %) | 10 / 11 / 32 | scratch 24 · gouge 11 · abrasion 11 | 25 · 35 · 3 |
| abrasion | 68 | 37 (54 %) | 2 / 9 / 26 | gouge 17 · scrape 10 · scratch 7 | **52** · 8 · 2 |
| dent / crush | 5 | 5 | 0 / 0 / 5 | scrape 3 | 1 · 3 · 0 |
| hư sợi | 14 | 14 | 0 / 0 / 14 | scratch 4 · scrape 4 | 6 · 5 · 1 |
| **Tổng** | **398** | **288 (72 %)** | | | |

**11 box Andy gạch ✗:** 10 / 11 bị đánh dấu nghi lẫn; **11 / 11** nghi lẫn hoặc số đo "giống scratch" (9 box số đo "giống scratch" — đều dài 162–355 px; A3-061 · A3-072 ngắn → "vết ngắn").

![gouge nghi lẫn](figs/nghi_lan_gouge.png)
Các nhóm khác: [scratch](figs/nghi_lan_scratch.png) · [scrape](figs/nghi_lan_scrape.png) · [abrasion](figs/nghi_lan_abrasion.png) · [dent](figs/nghi_lan_dent.png) · [hư sợi](figs/nghi_lan_hư.png)

## 6. Đánh giá
| Kỳ vọng §3.4 | Kết quả | Đạt? |
|---|---|---|
| gouge ≥ 30 % nghi lẫn | 87 % | ✅ |
| ≥ 6 / 11 box Andy gạch được bắt | 11 / 11 | ✅ — **nhưng không có giá trị phân biệt** vì 72 % mọi box đều bị đánh dấu |
| scratch < 20 % nghi lẫn | **73 %** | ❌ |
**Đọc:**
1. **Tiêu chí (a) "gần tâm nhóm khác hơn" vô dụng ở LineVue:** tâm các nhóm gần trùng nhau (cos 0,97–0,99, RPT-031) → chênh lệch nhỏ hơn nhiễu → box nào cũng dễ "gần nhóm khác" (scratch: 107 box chỉ do a). Đây là xác nhận thêm: **tên GPT không tách được bằng hình**, không phải bộ lọc tốt.
2. **Gợi ý DINOv2 bị bối cảnh kéo:** gợi ý "abrasion" rơi vào box có **kẹp / nền đất** bên cạnh (vd A3-025, A3-066, A3-075 …), không phải vì vết.
3. **Gợi ý theo số đo có ích hơn:** 9 / 11 box Andy gạch rơi vào "giống scratch" (dài > 200 hoặc dài / rộng ≥ 5); các box gouge **ngắn, gọn, lõm** (A3-010 · 016 · 049 · 051 · 056–058) được DINOv2 gợi "dent / crush" — đúng là dạng lõm ngắn nhìn bằng mắt (V1).
4. **Luật số đo ghi trước có lỗi thứ tự:** kiểm "dài > 200" **trước** "rộng ≥ 60" → 52 / 68 box abrasion (to, dài) bị gợi "giống scratch". Không sửa sau khi thấy số; ghi để lần sau đặt "rộng ≥ 60" trước.

**Kết luận:** lọc nhãn GPT **bằng tâm tên GPT** không giảm việc cho Andy. Cách khả thi: **Andy gán một mẫu nhỏ trước** (~60 box, chọn đều theo cỡ) → học **từ nhãn Andy** (số đo + DINOv2 kNN trên nhãn Andy, không trên tên GPT) → máy gợi phần còn lại.

## 7. Việc tiếp
- Excel [kiem_tra_nhan.xlsx](kiem_tra_nhan.xlsx) vẫn dùng được cho Andy chốt (có gợi ý số đo); đề xuất Andy **chỉ chốt ~60 box** (cột "Andy: lớp đúng") — Claude chọn mẫu đều theo cỡ nếu Andy đồng ý.
- Đưa bài học vào B1 (RPT-029): định nghĩa lớp từ **nhãn người + khoảng số đo**; gouge / nick = vết **ngắn (≤ ~130 px), dài / rộng ≤ ~3,5, có lõm** — cần nhãn Andy xác nhận.

## Lịch sử phiên bản
| Phiên bản | Ngày | Nội dung |
|---|---|---|
| v0.1 | 2026-11-06 | DRAFT — Andy phiên 25 "ok duyệt" (cho viết kế hoạch lọc nhãn bằng DINOv2); chờ Andy duyệt chính README này (QĐ 109) |
| v0.1 APPROVED | 2026-11-06 | Andy "duyệt" (phiên 25) → **QĐ 159** ([nguồn](../../docs/records/source/20261106_andy_aln_qd159_duyet_exp042_loc_nhan_gpt.md)) |
| v1.0 DONE | 2026-11-06 | Chạy 0 USD · 288 / 398 box nghi lẫn — bộ lọc không thu hẹp; gợi ý số đo có ích hơn |
