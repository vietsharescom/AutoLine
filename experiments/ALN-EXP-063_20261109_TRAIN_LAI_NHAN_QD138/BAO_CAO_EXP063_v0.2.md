# Báo cáo ALN-EXP-063 — Đ2: train lại RF-DETR trên nhãn pilot lớp QĐ 138
Phiên bản báo cáo: v0.2 · Ngày: 2026-11-09 · Trạng thái EXP: **DONE — KHÔNG ĐẠT** (QĐ 210 APPROVED) · Người viết: Claude · Người duyệt: Andy Phan
Hồ sơ đầy đủ: [README EXP-063](README.md) · số liệu `ket_qua.json` · GPU máy Andy (RTX 2060), 0 USD, không GPT.

## 1. Tóm tắt một trang
- **So với mẫu nào:** model đang vận hành **`p23_hydro1`** + pipeline **B0**. Giữ nguyên công thức train, ảnh chấm, cách chấm — **chỉ đổi nhãn train** (lớp theo QĐ 138 + 12 vết chưa vẽ).
- **Kết quả: KHÔNG ĐẠT.** Điểm RF trên vết thật **tăng** (+0,056, có ý nghĩa thống kê) nhưng điểm **rác cũng tăng** → RF không tách vết khỏi rác tốt hơn. Qua B0 người phải làm **nhiều thao tác hơn**:

| | `p23` (mẫu) | EXP-063 | Chênh |
|---|---|---|---|
| Pilot — thao tác / ảnh | 4,63 | 5,11 | **+0,48 (tệ hơn 10 %)** |
| Pilot — P@0,3 | 0,328 | 0,294 | −0,034 |
| Pilot — R tâm | 0,737 | 0,743 | +0,006 (≈ +0,5 vết / 76) |
| Q4 — thao tác / ảnh | 4,19 | 4,83 | **+0,64 (tệ hơn 15 %)** |
| Q4 — P@0,3 | 0,159 | 0,129 | −0,030 |
| Q4 — R tâm | 0,770 | 0,806 | +0,036 (≈ +2 vết / 55) |

- **Quyết định đề xuất:** giữ `p23_hydro1_s0` + B0; **dừng hướng "train lại trên 23 ảnh"** (lần thứ 4 không thắng `p23`, sau EXP-049 / 050 / 051). Việc kế: **Đ8 — cỡ box** (EXP-064, chờ duyệt).

## 2. Vì sao làm
EXP-060 thấy nhiều vết thật (nhất là **crushed**) có box RF ôm đúng nhưng điểm < 0,10. Giả thuyết: checkpoint `p23` học **nhãn pilot bản cũ** — 9 ảnh có crushed khác định nghĩa QĐ 138 — và thiếu 12 vết chưa vẽ. Sửa **chỉ nhãn**, giữ nguyên công thức → nếu đúng, điểm vết thật tăng và tách khỏi rác tốt hơn (RPT-035 §5.1, Đ2).

## 3. Làm gì
- **Nhãn:** tệp khoá QĐ 138 (sha `8477c301…`): 21 box crushed → long scratch ở 10 ảnh; lớp train cũ long scratch 35 · crushed 32 · deposit 8 · welded 1 → mới **67 · 12 · 8 · 1** (gồm 12 vết bổ sung).
- **Công thức y hệt `p23`:** RF-DETR Small, khởi tạo Hydro 1 lớp, ô 512 dọc dải cáp, 15 epoch, batch 2 × 8, lr 1e-4, checkpoint cuối.
- **18 model:** OOF pilot 5 fold × 3 seed (tập chính) + cả pilot × 3 seed → chấm Q4 (chẩn đoán). ~6 phút / model, VRAM 4,6 GB.
- **Chấm 4 lớp:** (A) điểm RF trên từng vết · (B) đường cong RF thô theo ngưỡng (C0b) · (C) qua B0 / S3 · (D) chênh ghép cặp theo ảnh, khoảng tin cậy 95 % bootstrap theo video.
- **Luật kết luận khoá trước:** mức **A** cần cả hai: điểm crushed tăng (KTC > 0) **và** ở cùng thao tác, P@0,3 cao hơn mà R tâm không thấp hơn quá 1 vết.

## 4. Kết quả
### 4.1 Điểm RF trên vết thật — tăng
![điểm vết](figs/exp063_diem_vet.png)
*Hình 1 — Điểm RF cao nhất trên vết pilot: cam (mới) cao hơn xanh (`p23`) ở mọi nhóm trừ deposit.*

| Nhóm (pilot) | Số vết | `p23` | Mới | Chênh | KTC 95 % |
|---|---|---|---|---|---|
| Tất cả | 76 | 0,254 | 0,310 | **+0,056** | [0,027 · 0,084] |
| Crushed (lớp QĐ 138) | 12 | 0,242 | 0,291 | +0,049 | [0,010 · 0,093] |
| Crushed (lớp cũ) | 32 | 0,209 | 0,277 | +0,069 | [0,037 · 0,111] |
| Vết yếu (`p23` < 0,10) | 11 | 0,045 | 0,121 | +0,076 | [0,019 · 0,115] |
| Deposit | 8 | 0,263 | 0,246 | −0,017 | [−0,043 · 0,070] |
→ Vế 1 của mức A **đạt**.

### 4.2 Đầu ra detector — rác cũng tăng
![đường cong](figs/exp063_duong_cong.png)
*Hình 2 — Cam (mới) nằm **bên phải / dưới** xanh (`p23`): cần nhiều thao tác hơn cho cùng R tâm. Ô vuông = B0, tam giác = S3.*

| Tập · ngưỡng | `p23`: thao tác · R tâm · P@0,3 | Mới |
|---|---|---|
| Pilot · 0,10 | 8,74 · 0,842 · 0,222 | 15,96 · 0,928 · 0,141 |
| Pilot · 0,20 | 3,80 · 0,599 · 0,387 | 6,17 · 0,750 · 0,268 |
| Pilot · 0,30 | 3,02 · 0,421 · 0,489 | 3,63 · 0,533 · 0,401 |
| Q4 · 0,20 | 4,39 · 0,812 · 0,205 | 5,68 · 0,806 · 0,138 |
| Q4 · 0,30 | 2,22 · 0,558 · 0,307 | 3,41 · 0,697 · 0,183 |
Số box ≥ 0,10 trên pilot: 10,9 → **18,7 / ảnh**. Ở cùng mức thao tác, P@0,3 của model mới **không** cao hơn; R tâm lúc hơn lúc kém (+2,6 / −2 vết tuỳ điểm). → Vế 2 của mức A **trượt**.

### 4.3 Qua pipeline — tệ hơn ở mọi seed
| Tập · cấu hình | Chênh thao tác (mới − `p23`) theo seed, KTC 95 % |
|---|---|
| Pilot · B0 | s0 **+0,70** [0,12 · 1,35] · s1 +0,26 [−0,37 · 0,80] |
| Pilot · S3 | s0 **+0,65** [0,10 · 1,19] · s1 +0,22 [−0,43 · 0,78] |
| Q4 · B0 | s0 **+0,87** [0,30 · 1,34] · s1 +0,53 [−0,13 · 1,03] · s2 +0,53 [−0,03 · 1,03] |
| Q4 · S3 | s0 +0,40 · s1 **+0,57** [0,13 · 0,93] · s2 +0,27 |
Cùng chiều xấu ở mọi seed; nhiều KTC > 0 → nghiêng **mức C (có hại cho vận hành)**.

### 4.4 Đặt vào cả chặng cải tiến (thao tác / ảnh, thấp = tốt)
| Mốc | Pilot | Q4 | Bớt so điểm xuất phát |
|---|---|---|---|
| ① Điểm xuất phát | 6,93 | 5,91 | — |
| ③ B0 (vận hành) | 4,63 | 4,19 | −33 % · −29 % |
| ④ S3 (tốt nhất hiện có) | **4,46** | **3,99** | **−36 % · −32 %** |
| EXP-063 + B0 | 5,11 | 4,83 | −26 % · −18 % ← lùi |
| EXP-063 + S3 | 4,89 | 4,40 | −29 % · −26 % ← kém ④ |

## 5. Kết luận
**KHÔNG ĐẠT.** Giả thuyết đúng một nửa: nhãn QĐ 138 làm RF **tự tin hơn trên mọi box** (cả vết thật lẫn rác), nhưng **không xếp hạng vết tốt hơn**. Không áp dụng; giữ `p23_hydro1_s0` + B0. Andy quyết đổi checkpoint (không tự đổi).

## 6. Bài học
1. **4 lần train lại không thắng `p23`** → với 23 ảnh pilot, đổi nhãn / dữ liệu train nhỏ không phải đòn bẩy; dừng hướng này.
2. **"Điểm RF trên vết tăng" một mình gây hiểu nhầm** — phải đọc cùng đường cong đầu ra detector; luật mức A khoá trước đã chặn đúng.
3. Theo EXP-062, phần mất lớn nhất còn lại là **cỡ box máy nhỏ hơn box người** (Q4: đúng tâm 77 % nhưng khớp IoU 0,3 chỉ 39 %) → **Đ8 / EXP-064**.

## 7. Sự cố khi chạy (đã xử lý, không ảnh hưởng kết quả)
- **Guard rò dữ liệu R20 chặn** sau 3 / 20 model: tập valid fold 4 / 5 có ô ảnh P17 / P19 (cùng cụm gold E3) → bỏ khỏi valid và khỏi dự đoán; pilot vẫn chấm 23 ảnh như mọi EXP.
- **Lệch kế hoạch:** model đối chứng `p23` seed 2 fold 4 / 5 không train lại được (tập cũ chứa P17 / P19) → so ghép cặp pilot dùng **seed 0 / 1**; Q4 đủ 3 seed.
- **Windows khoá tệp** ở model `moi_s1_full` sau khi đã train đủ 15 epoch → `last.ckpt` kiểm đủ epoch 14 / step 105, giữ, không train lại.

## 8. Việc tiếp + Andy quyết
| # | Việc | Ai | Trạng thái |
|---|---|---|---|
| 1 | Duyệt README **EXP-064 (Đ8 — cỡ box)** | Andy | chờ |
| 2 | QĐ luật kết luận A / B / C / D | Andy | chờ |
| 3 | Chốt checkpoint `p23_hydro1_s0` + B0 làm mốc đo | Andy | chờ (RPT-035 §6) |

## 9. Giới hạn
- Pilot 23 ảnh / ~15 video: chênh < 0,28 thao tác / ảnh không phân biệt được (EXP-062).
- Q4 đã xem nhiều lần → chỉ chẩn đoán. Gold E3 **không chấm** (QĐ 154 / 192); nhãn LineVue v1.5 LVL không dùng (QĐ 92).
