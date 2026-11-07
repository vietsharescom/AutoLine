# ALN-REF-016 — Protocol vẽ box + chấm LineVue v1 (M0)
ID: ALN-REF-016 | Version: v0.1 | Status: DRAFT — chờ Andy duyệt | Date: 2026-11-07
Nguồn: QĐ 133 (FID-014 §3.14 Q1–Q5) · QĐ 161 (IoU 0,3) · QĐ 163 / 164 (0,5 sợi) · QĐ 165 (RPT-032 §3A giai đoạn 0) · ý GPT M0 ([ALN-CONS-054](../consultations/ALN-CONS-054_20261107_CONSULTATION_REPORT_TONG_HOP_KE_HOACH_PRECISION_RECALL.md) §2.4) — Claude soạn, phiên 27 | Độ tin cậy: V1 cho phần trích QĐ · V3 cho phần đề xuất mới (đánh dấu **[MỚI]**) | Thẻ: nhãn, chấm điểm, LineVue
Dự án: AutoLine (project_id: autoline) · Backlog: **ALN-202**

## 1. Tóm tắt
1. Một box = **một vùng vết liền mạch**, detector **1 lớp** (chưa gán lớp — lớp theo B1 sau). Đoạn cách nhau ≤ **0,5 bề rộng sợi** → gộp 1 box (QĐ 164).
2. Bụi, bóng, khe sợi, kết cấu bề mặt, phụ kiện **không vẽ**. Vùng người không chắc → box nhãn **`bat_dinh`** **[MỚI]**: không tính TP / FP / FN, ảnh có `bat_dinh` không dùng làm ảnh rỗng.
3. Chấm LineVue: số chính **P / R @ IoU 0,3**, kèm @ 0,5 + ghép tâm + **thao tác người / ảnh** (giữ · kéo sửa · xoá · vẽ thêm).
4. Chia theo **video**; ngưỡng chỉ chọn trên validation theo video; E3 · Q4 · tập video mới chỉ để nghiệm thu.
5. Đường cơ sở (baseline) khoá: nháp U2 + lọc dải cáp + gộp 0,5 sợi, `configs/stage1_nhap.yaml` sha `3527400dd4a210b2…`.

## 2. Dùng cho
F1 + FN audit (ALN-203, EXP-045) · D1 B2-box 79 ảnh (ALN-196) · M1a sửa / vẽ lại thước E3 + Q4 (ALN-197) · M1b đo lặp (ALN-206) · tập video mới (ALN-205) · nghiệm thu vòng 1 (ALN-208). Bộ nhãn vẽ theo protocol này ghi `quy_uoc_ve: REF016_v1` trong `data_sources.yaml`.

## 3. Nội dung
### 3.1 Vẽ box (người + máy dùng chung)
| # | Luật | Nguồn |
|---|---|---|
| V1 | 1 box cho 1 vùng vết liền mạch; box thẳng, chỉ xoay khi vết xiên rõ | QĐ 133 Q1 / Q2 |
| V2 | Hai đoạn cùng trục (chồng ngang ≥ 50 %), khe dọc trục ≤ **0,5 sợi** → 1 box; khe > 0,5 sợi → 2 box. Bề rộng sợi: A 69 · B 56 · C 44 px (`soi_px.json`, EXP-044) | QĐ 164 |
| V3 | Không 2 box cho 1 vết; không box lồng | QĐ 133 Q3 |
| V4 | Broken / welded nhiều phần rời → mỗi phần 1 box | QĐ 133 Q4 |
| V5 | **[MỚI]** Hai vết **giao nhau** (chữ X / chữ T): mỗi vết 1 box, chấp nhận box chồng nhau | đề xuất Claude (GPT M0 hỏi, chưa có QĐ) |
| V6 | **[MỚI]** Vết **đứt đoạn** (chuỗi chấm / vệt ngắn) cùng trục: áp V2 cho từng khe | suy từ QĐ 164 |
| V7 | Chỉ vẽ vết **trên dải cáp**; vết trên bu-lông / kẹp / phụ kiện không vẽ | mask dải cáp (Qwen3-VL + SAM 3, lọc k = 8 ở `stage1_nhap.yaml`) |

### 3.2 Vết hay không vết
| Không vẽ (không phải vết) | Mã nguyên nhân F1 |
|---|---|
| Bụi / bẩn bám (lau được, không đổi bề mặt sợi) | N01 |
| Bóng / phản sáng | N02 |
| Khe giữa sợi (đường tối song song sợi, đều) | N03 |
| Kết cấu / vân bề mặt bình thường | N04 |
| Bu-lông · kẹp · phụ kiện | N05 |
**[MỚI]** Không chắc là vết hay N01–N04 → vẽ box nhãn `bat_dinh` (không đoán). Đích: `bat_dinh` ≤ 10 % số box mỗi lô; vượt → đưa ra bàn (F1 / B1).

### 3.3 Ảnh âm (ảnh rỗng dùng train)
Ảnh chỉ được tính **ảnh âm** khi: (a) người đã rà hết dải cáp, (b) không box vết, (c) **không** box `bat_dinh`. Vùng chưa rà / không chắc **không bao giờ** coi là âm (cảnh báo GPT: crop âm chứa vết thật làm hỏng recall).

### 3.4 Chấm
| Mục | Định nghĩa |
|---|---|
| TP | box máy ghép 1–1 với box người, IoU ≥ 0,3 (LineVue, QĐ 161); Hydro IoU 0,5 |
| FP | box máy không ghép được và không chồng `bat_dinh` |
| FN | box người không ghép được |
| `bat_dinh` **[MỚI]** | box máy chồng `bat_dinh` (IoU ≥ 0,3) → bỏ khỏi đếm; box `bat_dinh` không tính FN |
| Số kèm | P / R @ 0,5 · R ghép tâm (dung sai max(5 px, 25 % cạnh ngắn) — **nới**, chỉ chẩn đoán) · thao tác / ảnh: giữ · kéo sửa (đúng chỗ, IoU < 0,3) · xoá · vẽ thêm · tách theo cáp A / B / C |
| Báo | luôn có cỡ mẫu (ảnh · vết) + KTC 95 % bootstrap theo **video** |

### 3.5 Chia tập
- Khoá chia LineVue theo video (`projects/autoline/split/linevue/`, QĐ 153); `old_video_N` = `old_old_video_N` cùng video.
- Train / validation: theo video, ngưỡng · top-k · hậu xử lý chọn trên validation.
- E3 (20 ảnh) · Q4 (30 ảnh) · tập video mới (ALN-205): **chỉ nghiệm thu**, không chọn gì trên đó; E3 / Q4 cùng lượt quay với pilot (`CUNG_VIDEO_KHAC_KHUNG`).

### 3.6 Đường cơ sở khoá (V0, EXP-044 Q4, trung bình 3 seed)
P @ 0,3 **0,148** · R @ 0,3 **0,424** · R tâm 0,776 · box / ảnh 5,33 · thao tác / ảnh **4,90** (kéo 0,64 · xoá 3,84 · vẽ thêm 0,41). Mọi cải tiến so với dòng này, cùng thước.

### 3.7 Kiểm vết thiếu (FN audit — dùng cho thước + lô)
Mỗi lần chấm, in danh sách box máy "xoá" có **điểm tin cao** + box người không ghép → người xem lại mù nguồn: "vết thật chưa vẽ" → sửa thước (ghi phiên bản thước mới, không sửa đè); "không vết" → giữ. Tỉ lệ "vết thật chưa vẽ" báo cạnh P.

### 3.8 Andy cần quyết (3 câu)
1. Dùng nhãn **`bat_dinh`** (bỏ khỏi đếm) như §3.2 / §3.4? — khuyến nghị **có**.
2. **V5** vết giao nhau: mỗi vết 1 box, cho chồng? — khuyến nghị **có**.
3. Đích `bat_dinh` ≤ 10 % / lô? — khuyến nghị **có**.

## Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 DRAFT | 2026-11-07 | QĐ 165 giai đoạn 0 (M0) — Claude soạn từ QĐ 133 / 161 / 164 + ý GPT; 3 câu chờ Andy |
