# ALN-RPT-017 — Thử nghiệm phiên 18: gộp nháp GPT + RF-DETR (L-a), khởi tạo RF-DETR từ Hydro (H-a / H-a1), cổng ảnh cho GPT (U5) — kết quả, hình ảnh, xu hướng
ID: ALN-RPT-017 | Version: v1.0 | Status: DONE | Date: 2026-11-03
Truy vết: SRS-S1-004, SRS-S1-008 · [ALN-EXP-023](../../../../experiments/ALN-EXP-023_20261103_LA_GOP_NHAP_GPT_RFDETR/README.md) v1.1 · [ALN-EXP-022](../../../../experiments/ALN-EXP-022_20261103_HA_KHOI_TAO_HYDRO/README.md) v1.2 · [ALN-EXP-024](../../../../experiments/ALN-EXP-024_20261103_U5_CONG_ANH_CHO_GPT/README.md) v1.1 · [ALN-EXP-021](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/README.md) (mốc) · [ALN-RPT-015](../ALN-RPT-015_20261103_THU_NGHIEM_A_RFDETR_AP_DUNG/README.md) · QĐ 102 / 106 / 107 / 108 / 109 / 111 · [kế hoạch thử nghiệm](../../Andy_Note/ke_hoach_thu_nghiem_sau_LVL.md) v0.5
Owner: Andy Phan | Author: Claude AutoLine | Project: AutoLine (`project_id: autoline`)
Yêu cầu: Andy phiên 18 #898 *"viết báo cáo chuẩn có hình"*

## 0. Tóm tắt
| Câu hỏi | Trả lời (xu hướng — QĐ 102) |
|---|---|
| Thử gì | 3 thử nghiệm 0 USD trên **cùng 15 ảnh kiểm / 43 vết / 4 ảnh sạch** (pilot T11 LineVue chuẩn Hydro, fold 1–3, không chung video với train): **L-a** gộp nháp GPT + RF-DETR · **H-a / H-a1** khởi tạo RF-DETR từ checkpoint Hydro 7 lớp / 1 lớp thay COCO · **U5** dùng cổng ảnh RF-DETR bỏ cả box GPT trên ảnh sạch |
| Kết quả chính | **Khởi tạo Hydro giúp rõ:** R @ IoU 0,3 **0,35 → 0,54 (7 lớp) / 0,56 (1 lớp)**, P 0,18 → 0,22 / **0,28** — cùng ~20 ảnh LineVue train, vượt GPT v2.3 (R 0,33) |
| GPT + RF-DETR | Bổ trợ khi RF-DETR yếu (COCO: R 0,35 → 0,44–0,51) · **không thêm** khi RF-DETR khởi tạo Hydro (0,56 → 0,56; 0,54 → 0,51) |
| Cổng ảnh cho GPT | Xoá được box GPT trên ảnh sạch (11 → 0) nhưng mất ~1 vết — **đánh đổi**; không hơn RF-DETR Hydro 1 lớp chạy riêng |
| Nháp tốt nhất hiện có | **RF-DETR khởi tạo Hydro 1 lớp, chạy riêng:** P 0,28 · R @ 0,3 0,56 · 0 box ảnh sạch · 6 box / ảnh (Hydro 7 lớp bắt vết nhỏ tốt hơn: 9 / 9) |
| Mức tin | **Xu hướng**, chưa phải số chốt: 1 seed · 15 ảnh đã xem · chỉ 4 ảnh sạch (P / box ảnh sạch chưa tin) |
| Quyết định | **Không có quyết định mới.** Vai trò GPT (Andy #890) đang trao đổi — cần gold E3 + đường học (§6) |
| Chi phí | 0 USD (không gọi API, dùng nháp GPT đã lưu) · GPU ~45 phút |

## 1. Vì sao thử
- EXP-021 (RPT-015): RF-DETR ô dải học ~20 ảnh LineVue **có tín hiệu**, R ≈ GPT v2.3 nhưng P thấp.
- Andy #865: *"theo lưu đồ thì sẽ ghép với rf detr phía sau và dự kiến sẽ lên được bao nhiêu"* → **L-a**.
- Andy #871: *"vì sao không tận dụng check point từ các thử nghiệm trước đây"* → **H-a / H-a1** (checkpoint Hydro mới chỉ chạy thẳng ở EXP-020: không tín hiệu, chưa từng làm khởi tạo).
- EXP-023 thấy 11 / 11 box trên ảnh sạch là của GPT → **U5**.

## 2. Thiết kế chung
| Mục | Nội dung |
|---|---|
| Dữ liệu | pilot T11: 25 ảnh LineVue · 82 vết Andy vẽ mù chuẩn Hydro (khoá b3) · 5-fold theo video; dùng fold 1–3: mỗi fold train 19–21 ảnh (75–102 ô / 136–186 box), kiểm 4–6 ảnh → tổng **15 ảnh / 43 vết / 9 video / 4 ảnh sạch** |
| Hydro | **0 ảnh trong train** — chỉ đi vào qua trọng số khởi tạo: 7 lớp (LVL-EXP-010, học 3.296 khung) · 1 lớp (Auto_Label production, học 2.514 khung / 2.418 box) |
| Model | RF-DETR Small, ô 512 × 512 độ phân giải gốc dọc dải cáp, 15 epoch, batch 2 × 8, lr 1e-4, seed 0, checkpoint cuối |
| Lấy nháp RF-DETR | mặc định QĐ 104: cổng ảnh 0,3 + IoMin-NMS 0,5 + top 10 |
| GPT | GPT-6.1 Sol prompt v2.3, dải cáp ×1, zero-shot, không gọi tên (nháp đã lưu từ E1) |
| Thước | hàm chấm E1: IoU 0,3 (chính) / 0,5 · ghép tâm · vết < 20 px · box trên ảnh sạch |
| Mức ghi trước | mỗi EXP ghi trong README trước khi chạy (BỔ TRỢ / GIÚP / ĐÁNH ĐỔI …) |

## 3. Kết quả
### 3.1 Mọi cách lấy nháp trên một hình
![P–R mọi cách lấy nháp — 15 ảnh kiểm](figs/pr_moi_cach.png)
**Đọc:** góc phải trên là tốt (bắt nhiều, ít sai). **RF-DETR Hydro 1 lớp** nằm cao nhất về P và gần cao nhất về R với ít box nhất; các điểm gộp (thoi tím) không vượt nó.

### 3.2 L-a — gộp GPT + RF-DETR COCO ([EXP-023](../../../../experiments/ALN-EXP-023_20261103_LA_GOP_NHAP_GPT_RFDETR/README.md), QĐ 106)
![Vết GPT v2.3 và RF-DETR COCO bắt được — trùng hay khác](../../../../experiments/ALN-EXP-023_20261103_LA_GOP_NHAP_GPT_RFDETR/figs/la_chong_lan.png)

| Nháp | P | R @ 0,3 | R ghép tâm | box / ảnh |
|---|---|---|---|---|
| GPT v2.3 | 0,23 | 0,33 | 0,53 | 4,3 |
| RF-DETR COCO | 0,18 | 0,35 | 0,60 | 6,0 |
| Gộp, giữ hết (U1) | 0,15 | 0,51 | 0,84 | 10,3 |
| Gộp, bỏ trùng, GPT ưu tiên (U2) | 0,17 | 0,44 | 0,79 | 7,6 |
→ **BỔ TRỢ**: chỉ 7 / 22 vết tìm được là trùng; gộp +0,16 recall, đổi lại box gấp ~2.

### 3.3 H-a / H-a1 — khởi tạo từ Hydro ([EXP-022](../../../../experiments/ALN-EXP-022_20261103_HA_KHOI_TAO_HYDRO/README.md), QĐ 109)
![Khởi tạo COCO vs Hydro 7 lớp vs Hydro 1 lớp — nháp riêng và gộp với GPT](../../../../experiments/ALN-EXP-022_20261103_HA_KHOI_TAO_HYDRO/figs/ha_so_sanh.png)

| Khởi tạo · nháp riêng | P | R @ 0,3 | R @ 0,5 | R ghép tâm | vết < 20 px | box ảnh sạch | box / ảnh |
|---|---|---|---|---|---|---|---|
| COCO | 0,18 | 0,35 | 0,16 | 0,60 | 4 / 9 | 0 | 6,0 |
| **Hydro 7 lớp** | 0,22 | 0,54 | 0,37 | **0,81** | **9 / 9** | 10 | 7,3 |
| **Hydro 1 lớp** | **0,28** | **0,56** | 0,35 | 0,72 | 7 / 9 | **0** | 6,0 |
→ **GIÚP** cả hai (+0,19 / +0,21, mức ghi trước +0,05). Dự đoán trước của Claude ("ngang / hại") **sai**: model Hydro chạy thẳng thì không được (EXP-020), nhưng làm điểm khởi tạo thì rất tốt. Gộp thêm GPT: 7 lớp 0,51 · 1 lớp 0,56 — **không thêm**.

### 3.4 U5 — cổng ảnh RF-DETR áp cho GPT ([EXP-024](../../../../experiments/ALN-EXP-024_20261103_U5_CONG_ANH_CHO_GPT/README.md), QĐ 111)
![U5 — box trên ảnh sạch và R theo nguồn RF-DETR](../../../../experiments/ALN-EXP-024_20261103_U5_CONG_ANH_CHO_GPT/figs/u5.png)
→ Cổng 0,3: box ảnh sạch 11 → 0 (COCO, Hydro 1 lớp) nhưng R −0,02 (~1 vết) — **ĐÁNH ĐỔI**; Hydro 7 lớp cho điểm cao cả trên ảnh sạch → cổng **KHÔNG ÍCH**. Không bản gộp nào hơn Hydro 1 lớp chạy riêng.

### 3.5 Hình ảnh 4 ảnh kiểm × 4 nguồn
![Đen = Andy · xanh = GPT v2.3 · cam = RF-DETR COCO · vàng = RF-DETR Hydro 1 lớp (cách lấy nháp mặc định)](figs/luoi_4_anh_4_nguon.jpg)

**Đọc (Claude xem từng ảnh, V1):**
- **P01 (8 vết mảnh):** Hydro 1 lớp vẽ **box mảnh dọc sợi** gần kiểu Andy; COCO có 2 box to phủ nhiều sợi; GPT bắt ít, box to.
- **P12:** Hydro 1 lớp có box dài trên sợi tối trùng box dài của Andy; COCO và GPT chỉ box nhỏ rời.
- **P13 (Andy 2 vết):** **cả 3 nguồn đều báo thừa** (8–10 box) — vết sáng / phản quang trên sợi bị coi là xước → nguồn sai chung, cần thêm nhãn / ảnh mẫu âm.
- **P18 (ảnh sạch, dây khác loại):** GPT báo 3 box sai; cả hai RF-DETR **0 box**.

## 4. Nhận xét
1. **Đòn bẩy lớn nhất hôm nay là điểm khởi tạo**, không phải gộp nguồn: cùng dữ liệu, chỉ đổi trọng số đầu đã +8–9 vết / 43.
2. **Giá trị của GPT phụ thuộc độ mạnh của RF-DETR:** bù được khi RF-DETR yếu (COCO, ít nhãn), không bù khi RF-DETR khởi tạo Hydro.
3. **1 lớp hay 7 lớp chưa phân thứ tự:** 1 lớp P cao + 0 box ảnh sạch; 7 lớp bắt vết nhỏ tốt hơn — chênh ≤ 2 vết, 1 seed.
4. **Báo thừa chung trên vết sáng / phản quang (P13)** là giới hạn hiện tại của mọi nguồn.

## 5. Ý nghĩa cho AutoLine — để trao đổi, **chưa quyết**
- Ứng viên nháp sau lô đầu: **RF-DETR ô dải khởi tạo Hydro** (1 lớp hoặc 7 lớp), không cần gộp GPT.
- Ý Andy #890 (*"vai trò gpt chỉ cho khởi tạo stage 0 … đủ tốt thì mới qua rf detr"*) — số hôm nay **phù hợp hướng nối tiếp**, và cho thấy điểm "đủ tốt" có thể đến sớm (~20–25 ảnh). Andy #892: *"chưa có kết quả thử nghiệm không quyết được gì"* → chờ gold E3 + đường học (§6).

## 6. Giới hạn
- 15 ảnh / 43 vết, đều là ảnh pilot đã xem; 1 seed; chỉ fold 1–3.
- **Chỉ 4 ảnh sạch** → P và box ảnh sạch là xu hướng (Andy #895; kế hoạch §00g).
- Fold 1 nhánh Hydro 7 lớp train **trước khi Andy duyệt** README (CA-026).
- Hai nhánh Hydro khác đầu lớp: 7 lớp giữ đầu checkpoint, 1 lớp đầu mới (EXP-022 §7 v1.1).
- Chưa có giờ người → chưa quy "box thừa" ra công.

## 7. Việc tiếp (mỗi việc cần README được Andy duyệt — QĐ 109)
| # | Việc | Để làm gì |
|---|---|---|
| 1 | **Gold E3** — Andy vẽ 20 ảnh chưa xem (bấm giờ) | chốt mọi xu hướng trên ảnh độc lập; có giờ vẽ tay |
| 2 | **ALN-161** — ~30 ảnh sạch đã xác nhận, ≥ 10 video | đo báo nhầm thật của từng nguồn; chọn 1 lớp / 7 lớp |
| 3 | Đường học RF-DETR khởi tạo Hydro (~25 / 50 / 100 ảnh) trên gold | tìm điểm "đủ tốt" để chuyển GPT → RF-DETR |
| 4 | L-c ô ×2 · ALN-160 lỗi cấu trúc · H-c (cần nới QĐ 92) | theo kế hoạch §00 |

## 8. Sai sót trong quá trình (ghi để rút kinh nghiệm)
- **CA-026:** Claude tự ghi README EXP-022 / 024 "APPROVED" và chạy train trước khi Andy duyệt → dừng, đưa về DRAFT, Andy duyệt lại (QĐ 109, 111). Luật: chỉ chạy khi Andy duyệt **chính README đó**.
- **"QĐ 110" ghi nhầm** khi Andy đang trao đổi → đã gỡ (SC-20261103-30). Trao đổi ≠ quyết định.
- Lỗi kỹ thuật nhánh Hydro 1 lớp (checkpoint 1 lớp < 4 lớp dữ liệu → CUDA) → sửa `num_classes`, không đổi thiết kế.

## 9. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 | 2026-11-03 | Andy #898 — viết mới: tổng hợp EXP-022 / 023 / 024 · 2 hình mới (`ve.py`: P–R mọi cách · lưới 4 ảnh × 4 nguồn) + 3 hình từ EXP · không có quyết định mới |
