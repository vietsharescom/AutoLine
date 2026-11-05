# Báo cáo thử nghiệm ALN-EXP-029 — Máy điền sẵn lớp lỗi cho Stage 1: kết quả, phân tích, đề xuất làm lại
Phiên bản: v1.0 · Ngày: 2026-11-05 · Người viết: Claude AutoLine · Người duyệt: Andy Phan
Hồ sơ gốc: [README EXP-029](README.md) v1.0 DONE · [ket_qua.json](ket_qua.json) · hình: `figs/` (script [gt.py](gt.py) bước e · [make_bao_cao.py](make_bao_cao.py))
Mức bằng chứng: **V0** số chạy thật · **V1** suy từ số · **V3** ý kiến. Số tính **sau khi xem thước** ghi rõ "mô tả".

## 1. Tóm tắt — đọc phần này là đủ
1. **Câu hỏi:** máy điền sẵn lớp (crushed · long scratch · deposit · welded) cho mỗi box Stage 1 bằng engine nào, có đủ tin không (QĐ 136 — luôn điền top-1, người sửa khi sai).
2. **Kết quả theo luật ghi trước (§2.5 README): INCONCLUSIVE.** Engine tốt nhất A1 (DINOv2 kNN) thắng trên cả 2 thước, nhưng trên gold E3 chỉ hơn đối chứng hình học **+0,03** (cần ≥ 0,10).
3. **Nguyên nhân chính (V0):** máy **nhận ra đúng "vết bề mặt"** (gộp crushed + long scratch thì đúng **96–98 %**) nhưng **không tách được crushed với long scratch** (đảo cặp 15 / 50 trên E3, 19 / 48 trên Q4, **cả hai chiều**). Khớp QĐ 138: nhãn "crushed" LineVue phần lớn thực ra là vệt xước → **ranh giới trong nhãn không nhất quán**, engine không học được.
4. **Không phải lỗi đặc trưng:** cùng DINOv2 trên nhãn chuyên gia Hydro đạt 0,65–0,69 (hơn GPT zero-shot 0,579).
5. **Về công người (mô tả):** A1 bớt số box phải sửa lớp từ 57 % → 45 % (E3) và 75 % → 45 % (Q4) so với đường cơ sở "luôn đoán lớp đông nhất".
6. **Đề xuất:** (1) **sửa nhãn crushed trước** (ALN-176, Andy ~15–20 phút) rồi chạy lại phần DINOv2 (vài phút, không train); (2) Stage 1 tạm: **gộp crushed + long scratch thành một lớp**, A1 điền, gắn cờ — đo lại ở lô kế; (3) gom thêm mẫu deposit / welded; (4) lần sau lấy **số thao tác / box** làm chỉ số chính. Chi tiết §6.

## 2. Thí nghiệm đã làm gì
| Mục | Nội dung |
|---|---|
| Mục tiêu | chọn **engine điền lớp** + **ngưỡng cờ "kiểm kỹ"** cho FID-009 phần B (QĐ 136) |
| Dữ liệu học | pilot LineVue **76 vết** (23 ảnh; long scratch 35 · crushed 32 · deposit 8 · welded 1) · nhánh phụ + lô L01 (60 vết) |
| Thước | gold **E3** 60 vết (đọc **lần 7**, một lượt) · **Q4** 55 vết (ghi sổ) — cả hai Andy vẽ mù, cùng lượt quay với pilot |
| Chia | **5 nhóm lượt quay** (QĐ 137): vết thước của nhóm k chỉ được đoán bởi model không thấy lượt quay đó |
| Engine tầng A (crop quanh box) | A1 DINOv2 kNN k = 5 · A2 linear probe · A3 prototype · K5 chỉ hình học box (đối chứng) · đường cơ sở luôn đoán lớp đông nhất |
| Engine tầng B (RF-DETR) | K3 (khởi tạo Hydro 1 lớp, đầu 4 lớp mới) · R7k (giữ đầu 7 lớp Hydro) — 10 lần train, ~67 phút GPU |
| Chi phí | 0 USD · GPU ~70 phút · Andy 0 phút |

## 3. Kết quả chính
![macro-F1](figs/f1_macro_engine.png)
*Hình 1 — macro-F1 (4 lớp) theo engine; xanh = gold E3, cam = Q4; vạch = min–max 5 nhóm lượt quay.*

| Engine | E3 | Q4 | Ghi chú |
|---|---|---|---|
| **A1 DINOv2 kNN** | **0,31** | 0,51 | thắng cả 2 thước (trong tầng A) |
| R7k RF-DETR Hydro 7 | 0,31 | **0,54** | E3 dao động rất rộng giữa nhóm (0,08–0,56) |
| A2 linear probe | 0,27 | 0,44 | engine duy nhất có ngưỡng cờ đạt trong phần học |
| A3 prototype | 0,27 | 0,43 | |
| K3 RF-DETR 4 lớp | 0,14 | 0,35 | học lớp kém ngay trên ô train (23–74 %) |
| K5 chỉ hình học box | 0,27 | 0,31 | đối chứng |
| Đường cơ sở (luôn đoán lớp đông nhất) | 0,20 | 0,17 | mức sàn |
**Luật §2.5:** A1 hơn max(đường cơ sở, K5) +0,03 (E3) / +0,20 (Q4) → E3 không đạt 0,10 → **INCONCLUSIVE**. Tầng B không thay tầng A (R7k − A1 = +0,03 trên Q4).

## 4. Phân tích — vì sao chưa đạt
### 4.1 Lỗi nằm trong cặp crushed ↔ long scratch
![nhầm](figs/f2_nham_engine_thang.png)
*Hình 2 — ma trận nhầm A1: lỗi dồn ở 2 ô chéo crushed ↔ long scratch (E3: 6 + 9; Q4: 12 + 7); deposit / welded bị đổ về crushed.*

![cặp](figs/f3_cap_crushed_long_scratch.png)
*Hình 3 — trên các vết thuộc cặp: tách 2 lớp chỉ đúng 42–71 %, **gộp thành một lớp "vết bề mặt" thì đúng 84–98 %** (mô tả, sau khi xem thước).*

Đọc: máy **không nhầm** vết bề mặt với deposit / welded hay nền — nó chỉ không chọn được giữa crushed và long scratch, theo **cả hai chiều**. Lỗi hai chiều cân nhau là dấu hiệu nhãn không có ranh giới rõ, không phải engine lệch về một lớp.

### 4.2 Ảnh thật — nhãn "crushed" trông giống vệt xước
![ví dụ](figs/f6_vi_du_q4.jpg)
*Hình 4 — Q4: hàng 1 người gắn crushed / A1 đoán long scratch; hàng 2 ngược lại; hàng 3–4 A1 đúng. Khung vàng = box người vẽ. (Q4 đọc ghi sổ; không dùng gold E3.)*

Nhiều box "crushed" (hàng 1, 3) là **vệt tối mảnh dọc sợi** — đúng điều RPT-021 / QĐ 138 đã ghi: định nghĩa Hydro "crushed" = sợi bị **dập / ép dẹp / lõm**; trên cáp LineVue sợi bản rộng, phần lớn nhãn crushed là vệt xước hoặc lỗ nhỏ. Một số box rất dài (Q18 109 × 1.079 px, Q19 76 × 963 px — gần hết chiều cao ảnh) chứa nhiều vệt → crop quanh box gần như là cả sợi.

### 4.3 Không phải lỗi đặc trưng DINOv2
![miền](figs/f5_mien_hydro_linevue.png)
*Hình 5 — cùng DINOv2: Hydro (nhãn chuyên gia, 7 lớp) 0,65–0,69 > GPT M1 0,579; LineVue E3 0,27–0,30, Q4 0,43–0,51.*

### 4.4 Các điểm phụ
- **deposit / welded gần như luôn sai** — chỉ 8 / 1 mẫu học; E3 có 7 + 3 vết hai lớp này kéo macro-F1 4 lớp xuống.
- **Cờ "kiểm kỹ" tách kém:** phần không cờ của A2 chỉ đúng 0,52 (E3) / 0,67 (Q4) < 0,80 ghi trước.
- **Thêm L01 không giúp** (A2 E3 0,27 · Q4 0,49): box L01 là sửa từ nháp máy, quy ước khác box vẽ mù.
- **K3 kém** vì đầu 4 lớp mới học chưa tới trong 15 epoch; R7k (giữ đầu Hydro) khớp nhãn train 96–100 %.
- **E3 khó hơn Q4** (V3, chưa tách): E3 có thêm 3 welded; long scratch E3 bị gọi crushed nhiều hơn (11–16 / 24); box Q4 vẽ dài hơn.
- Kiểm tự động bắt 2 lỗi kỹ thuật **trước khi mở thước**: class_id RF-DETR đếm từ 0 + ô "không phải lớp"; cách kiểm ánh xạ v1 bị pha loãng → v2 (README §4.2).

## 5. Ý nghĩa vận hành cho Stage 1 (mô tả, sau khi xem thước)
![thao tác](figs/f4_thao_tac_sua_lop.png)
*Hình 6 — % box người phải sửa lớp (QĐ 136: điền sai = 1 thao tác, như để trống). Thấp hơn = tốt hơn.*

| Phương án điền lớp | Sửa lớp E3 | Q4 |
|---|---|---|
| Theo luật INCONCLUSIVE: đường cơ sở + cờ mọi box | 57 % | 75 % |
| **A1 + cờ mọi box** | **45 %** | **45 %** |
| A1, **gộp crushed + long scratch** thành một lớp tạm | **20 %** (2 sai / 50 vết cặp + 10 / 10 deposit · welded sai → 12 / 60) | **11 %** (1 / 48 + 5 / 7 deposit → 6 / 55) |
| R7k | 62 % | 38 % |
(Dòng "gộp" là ước từ ma trận nhầm — V1, chưa đo trên người; lớp gộp phải tách lại sau ALN-176.)

## 6. Đề xuất — làm lại gì, cải thiện gì
| # | Việc | Vì sao | Ai · công | Cần QĐ? |
|---|---|---|---|---|
| **Đ1** | **Sửa nhãn crushed (ALN-176)**: xem 139 box crushed (pilot 33 · E2 21 · Q4 26 · L01 33 · E3 26) theo luật Q5 — chỉ giữ crushed khi dập / lõm thật | gốc rễ (§4.1–4.2) | Andy ~15–20 phút trên CVAT · Claude dựng task + khoá nhãn mới | có (nhãn mới → gold E3 bản mới) |
| **Đ2** | **Chạy lại tầng A** (A1 / A2 / A3 + K5 + đường cơ sở) trên nhãn mới — giữ nguyên chia 5 nhóm, chọn crop / ngưỡng lại trên pilot mới | đo lại sau khi nhãn có ranh giới | Claude, vài phút, 0 GPU-train | có (đọc gold E3 bản mới — lần 8) |
| **Đ3** | **Stage 1 tạm** (tới khi xong Đ1–Đ2): lớp gộp **"long scratch / crushed"** + A1 điền + cờ mọi box; deposit / welded A1 điền có cờ | bớt công ngay, rủi ro thấp (máy đúng 96–98 % trên cặp — V1) | Claude cấu hình FID-009 phần B | có (đổi bộ lớp Stage 1 — QĐ 84 cho phép) |
| **Đ4** | **Đo thật ở lô Stage 1 kế** (L02): thao tác sửa lớp / box + giờ (nhật ký FID-009) + ảnh gold cài ẩn để đo **lỗi lọt do neo** (người giữ lớp máy sai) | số §5 là mô tả sau khi xem thước | Andy duyệt lô · Claude đo | — |
| Đ5 | **Gom mẫu deposit / welded**: chọn lô Stage 1 có chủ đích (active learning) ưu tiên ảnh nghi deposit / welded; ngân hàng kNN thêm ngay sau mỗi lô (không train) | 8 / 1 mẫu học là quá ít | Claude chọn lô | — |
| Đ6 | **Bỏ K3** khỏi ứng viên; R7k chỉ xét lại sau Đ1 (E3 quá dao động) | K3 kém ngay trên train | — | — |
| Đ7 | **Lần sau ghi trước chỉ số vận hành** (% box phải sửa lớp) làm số chính, macro-F1 làm số phụ; báo riêng lớp < 10 mẫu | macro-F1 4 lớp bị 2 lớp hiếm chi phối, không phản ánh công người | Claude (mẫu README) | — |
| Đ8 | Crop theo trục vết (dùng bước co bề ngang của FID-008) thay crop s50 cho box rất dài | box gần hết chiều cao ảnh → crop ≈ cả sợi (§4.2) | sau FID-008 | — |

**Thứ tự khuyến nghị:** Đ3 (ngay, để Stage 1 chạy) ‖ Đ1 → Đ2 → Đ4. Đ5–Đ8 đi kèm các lô sau.

## 7. Giới hạn
- `CUNG_VIDEO_KHAC_KHUNG`: E3 · Q4 · pilot cùng các lượt quay (khác cụm khung) — chia nhóm lượt quay giảm rò **trong** bộ này, không thay cho video mới.
- Một người (Andy, không chuyên) vẽ cả dữ liệu học lẫn thước; nhãn crushed chưa chỉnh theo QĐ 138.
- Số §5 và Hình 3 / 6 tính **sau khi xem thước** từ dự đoán đã lưu — mô tả, không thay luật §2.5.
- Hình 4 đọc nhãn Q4 thêm 3 lần để vẽ (ghi sổ `runs/ALN-EXP-029/so_doc_q4.jsonl`); không đọc gold E3.
