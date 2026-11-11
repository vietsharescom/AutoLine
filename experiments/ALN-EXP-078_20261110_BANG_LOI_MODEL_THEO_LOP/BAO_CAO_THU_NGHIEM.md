# Báo cáo thử nghiệm ALN-EXP-078 — Máy nháp B0 làm được gì, sai ở đâu, người phải sửa bao nhiêu · đề xuất giải pháp
ID: ALN-EXP-078 | Version: v1.1 báo cáo | Date: 2026-11-11 | QĐ 236 | Người viết: Claude · Người đọc: Andy · Word: [ALN-EXP-078_BAO_CAO_THU_NGHIEM_v1.0.docx](ALN-EXP-078_BAO_CAO_THU_NGHIEM_v1.0.docx)
Dữ liệu: pilot T11 **23 ảnh / 76 vết** (OOF 2 seed, bỏ P17 / P19 cùng cụm E3) · Q4 **30 ảnh / 55 vết** (3 seed) · cấu hình B0 = `stage1_nhap.yaml` hiện hành · thước IoU 0,3 (QĐ 161) · không E3 / `_09` / `_14` · số = trung bình seed (V0). E2 chưa chạy (lượt 2).

## 1. Sơ đồ luồng + số box qua từng bước
![sơ đồ](figs/so_do_luong.png)
- Máy ra **box chữ nhật**, **chưa có tên lớp**, **chưa có mask**.
- RF-DETR sinh hàng nghìn box thô; sau ngưỡng + top-7 + ghép GPT + lọc dải cáp + gộp vết dài còn **~130 box / tập** (5,7 / ảnh pilot · 4,5 / ảnh Q4).

## 2. Kết quả chính
| Chỉ số (IoU 0,3) | Pilot | Q4 |
|---|---|---|
| Vết người vẽ | 76 | 55 |
| Box máy | 130,5 | 136,0 |
| **TP** (box khớp vết) | **41,5** | **21,3** |
| **FP** (box không khớp) | **85,5** | **112,7** |
| **FN** (vết không có box khớp) | **34,5** | **33,7** |
| Precision | 0,33 | 0,16 |
| Recall | 0,55 | 0,39 |
| **F1** | **0,41** | **0,23** |
| Recall theo tâm (có box chạm vết) | 0,74 | 0,77 |

## 3. Người phải làm gì (tổng tập, trung bình seed)
| Việc người | Pilot | Q4 | Ý nghĩa |
|---|---|---|---|
| **Giữ** | 41,5 | 21,3 | box máy đúng |
| **Kéo sửa / vẽ lại** | 13,5 | 20,7 | box lệch nằm trên vết, chỉnh lại khung |
| **Xoá** | **72,0** | **92,0** | box thừa |
| **Vẽ thêm** | 21,0 | 13,0 | vết máy bỏ sót hoàn toàn |
| **Thao tác / ảnh** | **4,63** | **4,19** | so vết / ảnh: 3,3 · 1,8 |
→ **Xoá box thừa = 67 % (pilot) · 73 % (Q4) công người.**

## 4. GPT chẩn đoán thế nào — TP / FP theo nguồn box
![TP FP theo nguồn](figs/tp_fp_fn_nguon.png)
| Nguồn box cuối | Pilot: box · TP · FP (kéo / xoá) · **P** | Q4: box · TP · FP (kéo / xoá) · **P** |
|---|---|---|
| **chỉ GPT** | 77,5 · 23,0 · 52,0 (9,5 / 42,5) · **0,31** | 87,3 · 9,3 · 76,3 (14,3 / 62,0) · **0,11** |
| chỉ RF-DETR | 44,5 · 13,0 · 30,5 (3,0 / 27,5) · **0,30** | 43,0 · 9,3 · 33,7 (5,7 / 28,0) · **0,22** |
| **GPT + RF cùng chỉ** | 8,5 · 5,5 · 3,0 (1,0 / 2,0) · **0,65** | 5,7 · 2,7 · 2,7 (0,7 / 2,0) · **0,50** |
- **GPT tạo ~60 % box cuối và ~60–67 % số box phải xoá.** Trên Q4, GPT chỉ đúng 1 / 9 box (P 0,11).
- GPT vẫn mang **một nửa TP pilot** (23 / 41,5): bỏ hết box GPT thì mất vết (đã thử ở EXP-055 / 061 → mất vết).
- **Khi GPT và RF cùng chỉ một chỗ, precision 0,50–0,65** (gấp 2–3 lần) nhưng chỉ ~6 % box.

## 5. Hình ảnh mẫu
![pilot](figs/anh_b0_pilot.png)
![q4](figs/anh_b0_q4.png)
*Xanh lá = người vẽ · xanh dương = máy khớp · vàng = máy lệch (kéo) · đỏ = máy thừa (xoá) · tím đứt = máy bỏ sót.*

## 6. Phân tích — vì sao CHƯA ĐẠT
**6.1 So với đích bàn giao** (RPT-029 §8, đã duyệt kế hoạch):
| Chỉ số | Đích | Pilot | Q4 | Đạt? |
|---|---|---|---|---|
| Precision @IoU 0,3 | ≥ 0,60 | 0,33 | 0,16 | ❌ |
| Recall theo tâm | ≥ 0,90 | 0,74 | 0,77 | ❌ |
| Công người so vẽ tay | ≤ 50 % | 4,63 thao tác / ảnh **>** 3,3 vết / ảnh | 4,19 **>** 1,8 | ❌ — tính theo số thao tác, sửa nháp còn **tốn hơn** vẽ tay |
| Lớp đúng | ≥ 0,85 | không có lớp | không có lớp | ❌ (phần A không gán lớp) |

**6.2 FN quá nhiều** — pilot **34,5 / 76 vết (45 %)** · Q4 **33,7 / 55 vết (61 %)** không có box khớp IoU 0,3:
- **Box lệch** (có box trên vết nhưng sai khung → người kéo sửa / vẽ lại): pilot 13,5 · Q4 20,7. Nguyên nhân chính theo EXP-045 (FN audit): **"máy lệch" 68 %**. Gồm người vẽ 1 box rộng cho **vùng dày đặc** nhưng máy cắt vụn (`vung_day_dac`), box người rộng hơn vết (`gt_rong`), vết xiên không gộp (`gop_xien`).
- **Bỏ sót hẳn** (người vẽ thêm): pilot 21 · Q4 13. Chỉ 4 / 25 ca EXP-045 là vết mờ máy thật sự không thấy.

**6.3 Người phải xoá chiếm phần lớn công** — xoá **72 (pilot) · 92 (Q4)** box = **67 % · 73 %** tổng thao tác.

**6.4 Vì sao máy tạo quá nhiều box sai**
| # | Lý do | Bằng chứng (số đã đo) |
|---|---|---|
| L1 | **GPT không có định nghĩa, không có ngưỡng, không có luật loại bỏ** → khoanh mọi thứ trông lạ: **mốc / chấm đen, bụi bẩn, xước trầy nhẹ, loá, bóng, khe sợi, mép cáp** | Box chỉ-GPT: precision **0,31 pilot · 0,11 Q4**. GPT tạo ~60 % box cuối, **60–67 % số box phải xoá** (§4) |
| L2 | **Rác thật lớn nhất là bụi / bẩn / mốc đen**; không lớp nào / ngưỡng nào loại chúng | EXP-045: box xoá = rác thật 41 %, trong đó **N01 bụi / bẩn / mốc 43 %**; rồi kết cấu, bóng, khe |
| L3 | **Vùng dày đặc bị cắt vụn**: người vẽ 1 box vùng, máy ra nhiều box nhỏ → mảnh thừa phải xoá + box lệch phải kéo | Vỡ mảnh long scratch Q4 **1,18 thao tác / ảnh = 28 %** (EXP-078); 62 % vết Q4 bị chia mảnh (EXP-064) |
| L4 | **B0 chỉ lọc bằng hình học** (top-7, dải cáp, gộp): **không bước nào nhìn pixel** để hỏi "có vết thật vượt nền không, là lớp gì" | cấu hình `stage1_nhap.yaml`: `lop: nhap` (lớp trống) · `mask: false` · không có ngưỡng pixel |
| L5 | **RF-DETR chấm điểm rác gần bằng vết thật** → ngưỡng điểm không tách được | EXP-062 ĐẠT: RF thấy vết nhưng xếp hạng kém; train lại 4 lần không thắng (EXP-049 / 050 / 051 / 063) |
| L6 | **Chưa có lớp** → không loại được box theo lớp, không kiểm cặp dễ nhầm | B0 không gán lớp (QĐ 131 phần A) |
| L7 | **Thước còn thiếu** → một phần "FP" là vết thật chưa vẽ (precision bị đo thấp hơn thật) | EXP-045: **22 %** box xoá là vết thật chưa vẽ |

**Kết luận phân tích:** box sai **không phải vì máy không thấy vết** (recall theo tâm 0,74–0,77), mà vì **thiếu định nghĩa + ngưỡng + luật loại bỏ ở mức pixel**. Do đó GPT khoanh lộn xộn (mốc / chấm đen, xước trầy, loá, khe), vùng dày đặc bị cắt vụn, và không có lớp để kiểm. **Đây là lý do phải xây dựng đặc tính kỹ thuật**, và đặc tính phải được **áp vào box của máy** (lọc / kiểm / gộp), chứ không chỉ đo trong box chuyên gia.

**6.5 Vì sao phiên 34–35 đi lạc hướng (tự đánh giá, CA-043):** đặc tính được đo theo lớp **trong box chuyên gia** (bent, mốc, bề mặt…) mà **không áp lên box GPT / RF của B0** → chưa gỡ được box sai nào; Claude chạy theo từng câu hỏi, không đọc lại EXP-045 / RPT-035. Từ nay mỗi việc phải ghi *gỡ lỗi nào trên đầu ra B0, đo trên B0*.

## 7. Đề xuất giải pháp (theo số trên)
| # | Giải pháp | Gỡ gì | Căn cứ số | Việc / kế hoạch |
|---|---|---|---|---|
| G1 | **BỘ KIỂM BOX theo đặc tính kỹ thuật** (việc CHÍNH): mỗi box GPT / RF qua kiểm pixel — vết thật vượt nền chuẩn (T2-S0) + ngưỡng thấy rõ 0,30 (T2-S15) · loại mốc / chấm đen / bụi (T2-S16), khe sợi, loá, bóng (T1-15), mép cáp · box không qua → xuống cuối danh sách / cờ, **không xoá thẳng** | L1 · L2 · L4 · L5 (FP xoá) | GPT 60–67 % box xoá; bỏ thẳng GPT mất vết (EXP-055 / 061) | README mới (K4, RPT-037) — đo trên B0 pilot + E2 |
| G2 | **Ưu tiên chỗ GPT + RF cùng chỉ** (xếp đầu cho người xem) | precision nhìn thấy | P 0,50–0,65 vs 0,11–0,31 | gộp vào G1 |
| G3 | **Gộp mảnh + gộp xiên + box vùng cho vùng dày đặc** + giữ R tâm | L3 (xoá mảnh + kéo, long scratch) | Q4 vỡ mảnh 31 % thao tác (EXP-078 §4) · 62 % (EXP-064) | K3 (ALN-219) |
| G4 | **Gán tên lớp cho box cuối** (lớp RF + kiểm cặp dễ nhầm) | chưa có lớp | B0 không gán lớp (QĐ 119 cần) | việc mới — thêm vào RPT-037 |
| G5 | **Gắn mask** (khối v3 / SAM 3) cho box cuối | chưa có mask | QĐ 119 cần mask | việc mới — thêm vào RPT-037 |
| G6 | E2 lượt 2 | kiểm số trên bộ chưa dùng | — | EXP-078 lượt 2 |

**Ước lợi (trần, V1):** nếu G1 bỏ được một nửa box xoá từ GPT mà không mất vết → pilot −21 · Q4 −31 thao tác (~−0,9 / −1,0 thao tác / ảnh); G3 theo trần EXP-064 −32 % Q4. Số thật đo ở K5 (EXP-076).

## 8. Giới hạn
Pilot dùng chọn ngưỡng nhiều lần (lạc quan) · ~15 video · thước pilot có vết chưa vẽ (EXP-045: 22 % box xoá là vết thật) → một phần FP là vết thật · không có vết spaced trong thước · không chấm gold.
