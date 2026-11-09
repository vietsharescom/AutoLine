# ALN-EXP-064 — Đ8: vì sao máy đúng chỗ mà trượt IoU 0,3 — đo lệch cỡ box người ↔ máy, trần lợi ích nếu khớp cỡ
ID: ALN-EXP-064 | Version: v1.0 | Status: DONE — ĐẠT (chẩn đoán; QĐ 211 APPROVED) | Date: 2026-11-09
Truy vết: SRS-CS-004 · SRS-S1-004 · QĐ 161 (LineVue IoU 0,3) / 201 / 209 / 210 · [ALN-RPT-035](../../docs/records/reports/ALN-RPT-035_20261109_TONG_KET_CAI_TIEN_NHAP/README.md) §5 (Đ8) · [EXP-062](../ALN-EXP-062_20261109_RESET_DO_LAI_NEN/README.md) §4.3 / §4.7 · [EXP-063](../ALN-EXP-063_20261109_TRAIN_LAI_NHAN_QD138/README.md) §6 · [REF-016](../../docs/records/references/ALN-REF-016_20261107_PROTOCOL_VE_BOX_LINEVUE_V1.md) | Bước pipeline: 8
Owner: Andy Phan | Author: Claude | Chạy: chưa có | Phần nặng: `runs/ALN-EXP-064/`
Dự án: AutoLine (project_id: autoline) | Loại: **chẩn đoán + đo trần** — không đổi cấu hình vận hành | Train? **KHÔNG** · GPT? **KHÔNG** · GPU? **KHÔNG** (dùng dự đoán đã lưu) · 0 USD (QĐ 201)
Stage: 0
Backlog: **ALN-218**

## 1. Mục tiêu
EXP-062 đo (V0) — cuối B0, **R tâm 0,77 nhưng R@0,3 chỉ 0,39 trên Q4** (pilot 0,74 / 0,55); ~19–24 vết × seed ở trạng thái **lệch hình** (máy đúng chỗ, sai cỡ). Trung vị cỡ box (cạnh ngắn × dài): người **Q4 58 × 292**, pilot 31 × 180; máy B0 Q4 27 × 137, pilot 25 × 128. Hai câu hỏi:
1. **Lệch hình do đâu** (theo từng vết lệch hình): máy **nhỏ hơn** (phủ một đoạn vết) · máy **vỡ mảnh** (≥ 2 box máy trong một box người) · **người gom nhiều vết** vào một box to (vùng) · lệch hướng / lệch tâm?
2. **Trần lợi ích:** nếu box máy khớp cỡ người, P@0,3 / R@0,3 / thao tác lên tới đâu? Có đủ lớn (vượt MDE EXP-062: pilot 0,28 · Q4 0,18 thao tác / ảnh) để đáng làm một bước sửa cỡ box ở EXP sau không?

Không chọn cấu hình, không thêm rule vào vận hành (QĐ 209 tạm dừng rule mới tới khi có QĐ luật kết luận).

## 2. Kế hoạch (khoá trước khi chạy)
### 2.1 Dữ liệu
- Đầu ra B0 `p23` đã lưu: pilot OOF seed 0 / 1 (23 ảnh · 76 vết) · Q4 seed 0 / 1 / 2 (30 ảnh · 55 vết). Cùng nạp + cấu hình như EXP-062 (`G6.truy_vet_anh`, sha cấu hình ghi vào kết quả).
- GT: thước hiện hành (pilot nhãn khoá · Q4 GT gốc) — **không sửa GT**, không vẽ mới (QĐ 192). Không E2 · E3 · `_09` · `_14`; nhãn LineVue v1.5 LVL không dùng (QĐ 92).

### 2.2 Phần A — phân loại vết lệch hình (chỉ đo)
Với mỗi vết GT, trạng thái cuối B0 theo EXP-062 (`trang_thai_vet`): khớp IoU ≥ 0,3 · **lệch hình** (có box máy chứa tâm, IoU < 0,3) · mất hẳn. Vết lệch hình → gán **một** lý do theo thứ tự cố định:
| Mã | Lý do | Điều kiện (khoá trước) |
|---|---|---|
| L1 | **vỡ mảnh** | ≥ 2 box máy có tâm trong box người, và hợp các box đó (bao ngoài) đạt IoU ≥ 0,3 |
| L2 | **người gom vùng** | box người chứa tâm ≥ 2 vết người khác **hoặc** cạnh ngắn người ≥ 2 × bề rộng sợi tại đó (bảng sợi EXP-044) |
| L3 | **máy ngắn hơn** | cạnh dài máy < 0,5 × cạnh dài người (cùng hướng) |
| L4 | **máy mảnh hơn** | cạnh ngắn máy < 0,5 × cạnh ngắn người |
| L5 | khác | lệch tâm / lệch hướng / còn lại |
Báo: số vết × seed theo L1–L5, theo tập, theo lớp QĐ 138; tỉ lệ cỡ máy / người (trung vị, IQR); **ảnh có vết vs ảnh trống** cho P@0,3 (Đ8 vế 2).

### 2.3 Phần B — trần lợi ích (oracle, chỉ chẩn đoán, không phải cấu hình)
Đo trên cùng đầu ra B0, mỗi biến đổi **một** thứ:
| Mã | Biến đổi | Ý nghĩa |
|---|---|---|
| T0 | B0 nguyên | gốc |
| T1 | box máy lệch hình **thay bằng box người** chứa tâm (oracle cỡ) | trần nếu khớp cỡ hoàn hảo — không làm được trong thực tế |
| T2 | gộp các box máy vỡ mảnh (L1) thành bao ngoài (oracle nhóm) | trần của "gộp đúng" |
| T3 | **phóng box máy theo cạnh dài × k** (k ∈ {1,25 · 1,5 · 2,0}), giữ tâm + hướng, cắt trong ảnh — **không dùng GT** | biến đổi làm được thật; k **chọn trên OOF pilot**, Q4 chấm **một lần** |
Chỉ số: thao tác / ảnh (xoá + vẽ thêm; kéo sửa báo riêng) · P@0,3 · R@0,3 · R@0,5 · R tâm · số box / ảnh; Δ ghép cặp theo ảnh vs T0, KTC 95 % bootstrap cụm video (như EXP-062 D1); seed báo riêng.

### 2.4 Kết luận (khoá trước)
| Kết quả | Điều kiện |
|---|---|
| **ĐẠT (chẩn đoán)** | trả lời được câu 1 (tỉ lệ L1–L5 có số) **và** câu 2 (T1 / T2 / T3 có số + KTC) |
| **Đáng làm bước sửa cỡ** (đề xuất EXP sau, Andy quyết) | T3 tốt nhất (k chọn trên pilot) cho Q4: thao tác giảm ≥ MDE (0,18) **hoặc** P@0,3 tăng có KTC > 0, **và** R tâm không giảm |
| **Không đáng** | T1 (trần) < MDE → lệch cỡ không phải đòn bẩy; quay lại Đ3 |
| **Vấn đề ở thước** | L2 (người gom vùng) ≥ ½ số lệch hình → đề xuất chấm theo vùng (ALN-210 / REF-016 V8) thay vì sửa máy |
Dù kết quả nào: **không** đổi `stage1_nhap.yaml` — Andy quyết + QĐ luật kết luận (EXP-062 §2.6) trước.

### Giới hạn gold E3
`CUNG_VIDEO_KHAC_KHUNG`: gold E3 cùng lượt quay với pilot, khác cụm khung. Thí nghiệm này **không** chấm E3 (giữ nghiệm thu cuối — QĐ 154 / 192). Q4 đã xem nhiều lần → chỉ chẩn đoán; k của T3 chọn trên pilot.

## 3. Cách chạy (sau khi duyệt)
1. Test trước `tests/test_quy_uoc_co_box.py`: phân loại L1–L5 trên box giả có đáp án · T3 giữ tâm / hướng, cắt trong ảnh · T1 / T2 không dùng cho chọn k · bootstrap cụm video tái dùng EXP-062.
2. `python scripts/run_exp.py ALN-EXP-064 -- python experiments/ALN-EXP-064_20261109_QUY_UOC_CO_BOX/cb.py --buoc do` (CPU, dự kiến vài phút — V1 theo EXP-062).
3. Báo cáo §4–§6 + hình (cột L1–L5; đường T0 / T1 / T2 / T3) + sổ cái cùng lượt.

## 4. Kết quả — run `20261109t175424z-4172e8` (CPU, V0, [ket_qua.json](ket_qua.json)); 0 USD, 0 GPT
Kiểm: T0 tái lập đúng B0 (pilot 4,63 · Q4 4,19 thao tác / ảnh — khớp EXP-062).

### 4.1 Phần A — vì sao máy đúng chỗ mà trượt IoU 0,3
![lý do](figs/exp064_ly_do.png)
*Hình 1 — Tỉ lệ lý do trên các vết lệch hình (vết × seed).*

| Lý do | Pilot (34 vết × seed) | Q4 (65) |
|---|---|---|
| **L1 máy vỡ mảnh** (≥ 2 box máy trong một vết người, bao ngoài khớp) | 14 (**41 %**) | 40 (**62 %**) |
| L2 người gom vùng | 2 (6 %) | 1 (1,5 %) |
| **L3 box máy ngắn < ½** | 13 (**38 %**) | 19 (**29 %**) |
| L4 box máy mảnh < ½ | 2 (6 %) | 2 (3 %) |
| L5 khác | 3 (9 %) | 3 (5 %) |
- Vết L1: trung bình **2,6 box máy / vết** (pilot) · **3,75** (Q4; có vết 6–9 mảnh). Gần như toàn bộ là long scratch.
- Tỉ số cỡ máy / người (box máy tốt nhất, trung vị [Q1 · Q3]): cạnh dài pilot 0,40 [0,32 · 0,56] · Q4 **0,33** [0,22 · 0,53]; cạnh ngắn 0,45 / 0,42.
- **L2 (lỗi thước) chỉ 1,5–6 %** → không phải "người vẽ box quá to"; máy vẽ một vết dài thành nhiều đoạn ngắn.

### 4.2 Phần B — trần lợi ích
![biến đổi](figs/exp064_bien_doi.png)
*Hình 2 — T1 / T2 dùng đáp án (oracle) = mức trần; T3 làm được thật.*

| Biến đổi | Pilot: thao tác · kéo · xoá · P@0,3 · R@0,3 · R tâm | Q4 |
|---|---|---|
| T0 B0 | 4,63 · 0,59 · 3,13 · 0,328 · 0,546 · 0,737 | 4,19 · 0,69 · 3,07 · 0,159 · 0,388 · 0,770 |
| T1 oracle thay cỡ người | 4,04 · 0,00 · 3,13 · 0,434 · 0,724 · 0,724 | 3,51 · 0,01 · 3,07 · 0,311 · 0,758 · 0,764 |
| T2 oracle gộp mảnh | 4,07 · 0,35 · 2,74 · 0,392 · 0,599 · 0,704 | **2,83** · 0,24 · **2,09** · **0,318** · 0,594 · 0,733 |
| T3 phóng × 1,25 (k chọn pilot) | 4,63 · 0,59 · 3,13 · 0,328 · 0,546 · 0,737 | 4,12 · 0,62 · 3,07 · 0,174 · 0,424 · 0,752 |
T3 pilot: × 1,25 = 4,63 · × 1,5 = 4,67 · × 2,0 = 4,67 → chọn **1,25** (min thao tác, hoà → k nhỏ).

**Δ thao tác so T0, KTC 95 % cụm video:**
| | Pilot (seed 0 · 1) | Q4 (seed 0 · 1 · 2) |
|---|---|---|
| T1 | −0,61 [−1,00 · −0,24] · −0,57 [−0,88 · −0,26] | −0,70 [−0,97 · −0,41] · −0,67 [−1,05 · −0,31] · −0,67 [−0,97 · −0,33] |
| T2 | −0,52 [−1,00 · −0,10] · −0,61 [−1,19 · −0,10] | **−1,43** [−2,43 · −0,52] · **−1,30** [−2,44 · −0,31] · **−1,33** [−2,23 · −0,48] |
| T3 × 1,25 | −0,04 [−0,19 · 0,10] · +0,04 [−0,14 · 0,25] | −0,07 [−0,19 · 0,07] · 0,00 [−0,10 · 0,11] · −0,13 [−0,29 · 0,00] |
Tách ảnh: P@0,3 chỉ ảnh có vết — T0 pilot 0,365 · Q4 0,189; ảnh trống B0 vẫn ra 2,6 / 2,3 box / ảnh (toàn rác).

## 5. Kết luận
**ĐẠT** (chẩn đoán — trả lời được câu 1 và câu 2 bằng số + KTC, §2.4).
1. **Lệch cỡ là đòn bẩy thật, vượt MDE:** trần T1 −0,59 pilot / −0,68 Q4; trần T2 −0,57 / **−1,36** thao tác / ảnh (Q4 P@0,3 0,159 → 0,318) — mọi KTC < 0.
2. **Cơ chế chính là VỠ MẢNH** (Q4 62 %): một vết dài người vẽ một box, máy ra 3–4 box ngắn → 1 kéo + nhiều xoá. Box ngắn đơn lẻ (L3) đứng thứ hai.
3. **Phóng box đều (T3) KHÔNG đáng:** Q4 −0,07 (< MDE 0,18), R tâm −0,018, P +0,015 → không đề xuất bước phóng box.
4. **Không phải lỗi thước:** L2 1,5–6 % (< ½) → không chuyển sang chấm theo vùng vì lý do này.
**Báo cáo Word cho Andy:** [ALN-EXP-064_BAO_CAO_v1.0.docx](ALN-EXP-064_BAO_CAO_v1.0.docx) (nguồn [BAO_CAO_EXP064_v1.0.md](BAO_CAO_EXP064_v1.0.md)).
→ Hướng đề xuất (EXP sau, cần README + Andy duyệt + QĐ luật kết luận theo QĐ 209): **gộp mảnh không dùng đáp án** — nối các box máy thẳng hàng dọc một vết dài với khe lớn hơn luật gộp hiện tại (0,5 sợi), ngưỡng chọn trên OOF pilot, Q4 chấm một lần; theo dõi gộp nhầm (R tâm). Không đổi `stage1_nhap.yaml`.

## 6. Đánh giá, bài học
- Giả định ban đầu "box máy nhỏ hơn" (từ trung vị cỡ EXP-062) **đúng hiện tượng, sai cơ chế**: không phải mỗi box đều nhỏ đồng đều (phóng đều không lợi) mà là **một vết bị cắt thành nhiều đoạn**. Bài học: đo theo từng vết trước khi chọn cách sửa.
- Luật gộp vết dài QĐ 164 (khe ≤ 0,5 sợi) chỉ bắt được một phần mảnh; phần còn lại có khe lớn hơn hoặc lệch trục — cần đo phân bố khe giữa các mảnh L1 ở EXP sau.
- T1 / T2 là oracle (dùng GT) → chỉ là trần; con số thực của bước gộp mảnh làm được sẽ thấp hơn.
- Giới hạn: pilot 23 ảnh / Q4 30 ảnh (~15 video); Q4 đã xem nhiều lần (chỉ chẩn đoán); box trục thẳng (không xoay) — "cùng hướng" ở L3 so cạnh dài với cạnh dài.

## 7. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v1.0 DONE | 2026-11-09 | QĐ 211 chạy CPU: L1 vỡ mảnh 41 % / 62 % · trần T2 −0,57 / −1,36 thao tác · T3 phóng đều không lợi → đề xuất gộp mảnh không đáp án (EXP sau) |
| v0.1 DRAFT | 2026-11-09 | Andy "viết Đ8" — từ RPT-035 §5 Đ8 + số đo EXP-062 / 063 |
