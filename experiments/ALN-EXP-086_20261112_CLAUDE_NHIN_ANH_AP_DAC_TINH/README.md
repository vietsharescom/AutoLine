# ALN-EXP-086 — Lô nhỏ: Claude tự nhìn ảnh + áp bảng đặc tính kỹ thuật (thước 1 sợi)
ID: ALN-EXP-086 | Version: v0.1 | Status: DONE — chạy theo QĐ 244 (Andy "thử nghiệm áp đặc tính kỹ thuật vào với khả năng của riêng claude …") · README viết ngay sau | Date: 2026-11-12
Truy vết: SRS-S1-004 · SRS-CS-004 · QĐ 109 (ngoại lệ QĐ 244) / 94 / 161 / 201 · [EXP-085](../ALN-EXP-085_20261112_CLAUDE_NHIN_ANH_LO_NHO/README.md) · bảng [tieu_chuan_ky_thuat.yaml](../../configs/tieu_chuan_ky_thuat.yaml) · ALN-260 | Bước pipeline: 8 (ô 5)
Owner: Andy Phan | Author: Claude | Luật: [luat_ap_dung.md](luat_ap_dung.md) (ghi trước khi nhìn) | Code: [chuan_bi.py](chuan_bi.py) · [cham.py](cham.py) | Box: [box_claude.json](box_claude.json) (sha256 `06e05d3f…53a2`) | Kết quả: [ket_qua.json](ket_qua.json)
Loại: Claude nhìn bằng Read trong phiên | API? KHÔNG · train? KHÔNG · E3? KHÔNG · 0 USD
⚠️ Chạy trước, README sau (QĐ 244).

## 1. Mục đích
Như EXP-085, nhưng Claude **phải áp bảng đặc tính** khi nhìn: đơn vị sợi (thước trên ảnh), ngưỡng cỡ vết, cách tách lớp, mốc / bụi không phải lỗi, vân cáp không phải lỗi. Xem bảng có giúp Claude nhìn tốt hơn không.

## 2. Cách làm
1. Ghi [luat_ap_dung.md](luat_ap_dung.md) (10 luật, mỗi luật một mã dòng bảng) **trước khi** nhìn ảnh.
2. [chuan_bi.py](chuan_bi.py): ảnh lưới như EXP-085 + **thước vàng 1 sợi + thước xanh 0,25 sợi** (sợi theo bảng EXP-044 của từng ảnh).
3. Claude nhìn 5 ảnh chưa thấy nhãn (P12, P14–P17), ghi box + lớp + mã dòng + mức tin vào [box_claude.json](box_claude.json), kèm danh sách vết **bỏ theo luật**.
4. Chấm như EXP-085 (@IoU 0,3; tâm trong vết = chẩn đoán, QĐ 94). **Sai sót:** P17 không thuộc 23 ảnh pilot có chấm (cùng P19) — Claude chọn ảnh chưa kiểm danh sách → chấm 4 ảnh; box P17 giữ nguyên trong tệp.

## 3. Dữ liệu
pilot P12, P14, P15, P16: 10 vết người vẽ (crushed 7 · deposit 2 · scratch 1). P15 không có vết.

## 4. Kết quả (V0)
![so sánh](figs/so_sanh.png)
Đỏ = Claude · trắng = người vẽ · xanh = chỉ RF (seed 0).

| Cách (4 ảnh) | Box | TP | FP | FN | P | R | F1 @0,3 | Thao tác / ảnh | Box có tâm trong vết |
|---|---|---|---|---|---|---|---|---|---|
| **Claude + bảng** | 5 | 1 | 4 | 9 | 0,20 | 0,10 | **0,13** | **2,75** | **4 / 5** |
| B0 (GPT ∪ RF) | 23 | 5 | 17,5 | 5 | 0,22 | 0,50 | 0,31 | 4,62 | — |
| Chỉ RF | 15 | 3,5 | 11,5 | 6,5 | 0,23 | 0,35 | 0,28 | 3,75 | — |
| *EXP-085 Claude không bảng (5 ảnh khác)* | 18 | 4 | 11 | 12 | 0,27 | 0,25 | 0,26 | 4,0 | 7 / 18 |
Lớp trên box trúng: 1 / 1 đúng (deposit P16). Mức tin: vừa 1 / 3 trúng · thấp 0 / 2.

### 4b. Ngưỡng luật có hạn chế Claude không (Andy hỏi — [danh_gia_nguong.py](danh_gia_nguong.py) → [danh_gia_nguong.json](danh_gia_nguong.json), đo trên nhãn pilot 23 ảnh)
| Luật | Ngưỡng | Nhãn pilot thực tế | Hạn chế? |
|---|---|---|---|
| 1 (T1-09) | vết ngang ≥ 0,25 sợi | Vạch Claude bỏ theo luật này: **2 / 2 là vết thật** (P12, P16). Box scratch người vẽ: trung vị ngang 0,34, p10 0,24 sợi, 17 % box < 0,25 — vạch thật còn mảnh hơn box | **CÓ.** Số 0,25 lấy từ bề ngang **box** người vẽ (p10), Claude áp cho bề ngang **vạch** → quá chặt |
| 3 (T2-G12) | crushed dài ≤ 1,5 sợi, gọn | crushed pilot: trung vị dài **2,29 sợi**, **66 %** > 1,5 sợi, dài / rộng 3,0 | **CÓ.** Ngưỡng lấy từ khảo sát 95 ảnh LineVue (crushed dài 0,93); pilot vẽ crushed dài hơn |
| 9 (T2-01 / T2-03) | box ôm sát vết | scratch dài 2,89 · deposit 1,76 sợi (box người) | **CÓ** với crushed (như trên); scratch / deposit gần đúng |
| 4, 5, 8 | deposit ≥ 0,35 · mốc không vẽ · vân không phải lỗi | deposit ngang p10 0,38 sợi | Không thấy hạn chế (4 / 5 box tâm đúng, deposit đúng lớp) |

### 4c. Nếu chỉnh luật — trên CHÍNH lô này (Andy hỏi; [chinh_luat.py](chinh_luat.py) → [box_claude_v2.json](box_claude_v2.json) · [ket_qua_v2.json](ket_qua_v2.json))
Không nhìn lại ảnh (Claude đã thấy nhãn). Chỉ biến đổi máy móc: thêm lại 2 vạch bỏ theo luật 1 (toạ độ ghi trước khi chấm) · kéo box crushed theo cỡ pilot (dài 2,29 · rộng 0,63 sợi). ⚠️ Cỡ lấy từ nhãn pilot gồm cả 4 ảnh này → **số lạc quan**, không phải đánh giá độc lập.
| Bản (4 ảnh) | Box | TP | FP | FN | P | R | F1 @0,3 | Box tâm trong vết |
|---|---|---|---|---|---|---|---|---|
| v1 luật gốc | 5 | 1 | 4 | 9 | 0,20 | 0,10 | 0,13 | 4 / 5 |
| **v2 chỉnh luật** | 7 | 2 | 5 | 8 | **0,29** | 0,20 | **0,24** | 6 / 7 |
| B0 | 23 | 5 | 17,5 | 5 | 0,22 | 0,50 | 0,31 | — |
| Chỉ RF | 15 | 3,5 | 11,5 | 6,5 | 0,23 | 0,35 | 0,28 | — |
![v2](figs/so_sanh_v2.png)
Thêm vạch luật 1 → +1 TP (P16 scratch đúng lớp). Kéo crushed → vẫn chưa trúng ở P12: người vẽ box crushed dài **gần hết chiều cao ảnh** (> 2,29 sợi). P14 sót vì luật 1 bỏ "nhiều vạch" không ghi toạ độ.

## 5. Kết luận
**KHÔNG ĐẠT** — F1 @0,3 0,13, kém B0 (0,31) và chỉ RF (0,28) trên cùng 4 ảnh.
1. **Bảng giúp Claude chọn ĐÚNG CHỖ:** 4 / 5 box có tâm nằm trong vết người vẽ (EXP-085 không bảng: 7 / 18). Box rác giảm mạnh (18 → 5 box), thao tác / ảnh thấp nhất (2,75).
2. **Nhưng box quá nhỏ so với cách người vẽ:** người vẽ crushed LineVue thành box dài cả đoạn sợi (P12, P14 — hình); Claude vẽ đúng đốm lỗi theo luật "ôm sát vết" → IoU < 0,3 → tính FP + FN. Luật 9 (cỡ box theo T2-01 / T2-03) chưa có số cho crushed kiểu LineVue.
3. **Luật "bỏ vạch < 0,25 sợi" (T1-09) làm sót vết:** Claude bỏ nhiều vạch mảnh — R chỉ 0,10.
4. Mẫu rất nhỏ (4 ảnh, 10 vết) → chỉ là tín hiệu.

## 6. Đánh giá, bài học
- **Đánh giá:** bảng đặc tính làm Claude **chính xác về vị trí hơn** (ít box rác, tâm trúng) nhưng **lệch quy ước vẽ box** của LineVue và **bỏ sót vết mảnh**. Muốn dùng cần thêm quy ước cỡ box crushed LineVue và hạ ngưỡng T1-09 — đây là chỉnh theo kết quả, phải thử trên ảnh khác.
- **Bài học:** kiểm danh sách ảnh có chấm trước khi chọn (lỗi P17).
- **Chưa biết:** nếu chấm theo tâm (vị trí đúng) thì Claude + bảng có thể làm "người kiểm vị trí" cho box RF không — chưa đo.

## 7. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-12 | QĐ 244 — chạy trước, README sau |
