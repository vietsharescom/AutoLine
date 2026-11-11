# ALN-EXP-072 — Vùng long scratch DÀY ĐẶC LineVue: mật độ vết, ngưỡng "dày đặc" ↔ "vết rời", quy ước box vùng (QĐ 225 điểm 7)
ID: ALN-EXP-072 | Version: v0.1 | Status: APPROVED (QĐ 230 — Andy: "làm tiếp cho xong và cả hydro … cực quan trọng", phiên 34) | Date: 2026-11-10
Truy vết: SRS-DATA-001 / 002 · QĐ 92 / 109 / 174 / 201 / 213 / 217 / 222 / 225 · [EXP-067 §0 danh mục](../ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA/README.md) · [EXP-069](../ALN-EXP-069_20261110_LOP_BE_MAT/README.md) (thẻ scratch) · tiêu chuẩn T2-01 / T2-S7 / T2-S15 | Bước pipeline: 2 + 8
Owner: Andy Phan | Author: Claude | Phần nặng: `runs/ALN-EXP-072/`
Loại: **đo + thống kê offline** — không đổi vận hành, không đổi nhãn | Train? **KHÔNG** · GPT? **KHÔNG** · GPU? **CHỈ** chạy mask dải cáp SAM 3 (Qwen + SAM 3, cấu hình EXP-019, máy Andy) cho ảnh LineVue chưa có mask · 0 USD (QĐ 201)
Backlog: **ALN-243** · Phụ thuộc: **EXP-069** (đo vết scratch, có thể cần đo pixel v4 EXP-068)

## 1. Mục tiêu
Lời Andy (QĐ 225 điểm 7, phiên 34): *"…hay là vùng dày đặc long scratch của linvue…"*.

**Câu hỏi:** vùng long scratch **dày đặc** LineVue (nhiều vết xước sát nhau, QĐ 174 cho phép box vùng) khác **vết rời** ở số đo nào — mật độ vết, khoảng cách, hướng — và từ mật độ bao nhiêu thì nên vẽ **box vùng** thay vì box từng vết?
**Đầu ra:** dòng "vùng scratch dày đặc" trong BẢNG CẶP DỄ NHẦM + đề xuất quy ước box vùng ↔ box từng vết bằng số (Andy quyết).

## 2. Kế hoạch + tiêu chí (chốt TRƯỚC khi chạy — không sửa sau)
**Dữ liệu**
- **LineVue** ALN-DS-003 nhóm Andy v2 (`nhom_andy_v2_20261110.csv`): long scratch **248 box** + gouge **87 box** (gộp scratch, QĐ 213); bỏ E3 / Q4; không nhãn / số LineVue v1.5 (QĐ 92). Box = chỗ tìm (QĐ 222).
- **Hydro** ALN-DS-002 long scratch 515 box / **24 vết** (394 light · 121 important) — để so; ≤ 3 khung / anomaly_id, seed 20261110. **Gold Hydro chưa chia (ALN-025) → không chốt ngưỡng.**
- Mask dải cáp: LineVue SAM 3 kho EXP-065 (thiếu → GPU máy) · Hydro theo màu nền xanh (EXP-067).

**Cách làm**
1. Đo pixel (bản EXP-069 dùng: v3, hoặc v4 nếu EXP-068 đạt) cả dải cáp mỗi khung; bóng T1-15 bản hiện hành.
2. Trong mỗi box (nới 0,25 sợi): vết rõ (tỉ lệ tương phản ≥ 0,30, tối + sáng; ngưỡng vết sáng chưa kiểm — ALN-228) → 
   - **Mật độ:** số vết rõ / sợi² và tổng diện tích vết / diện tích box ∩ mask.
   - **Khoảng cách:** khoảng cách tâm–tâm tới vết gần nhất (sợi), trung vị trong box.
   - **Hướng:** góc trục dài từng vết so trục sợi; độ phân tán góc (vòng tròn) trong box.
   - **Phủ ngang:** số sợi khác nhau có vết / bề rộng box theo sợi.
3. Nhóm box — nhãn **ĐỘC LẬP với số đo** (không lấy "số vết rõ" làm nhãn rồi lại đo mật độ → vòng lặp): **vùng** = tên GPT số nhiều / vùng (cột `ten_gpt` "Long scratches", "multiple …") · **rời** = tên số ít ("Long scratch"). Nếu một bên < 20 box → thêm tấm kiểm 40 box để Andy chấm vùng / rời (≈ 5 phút), dùng làm nhãn. *(QC Claude chính: bản agent định nghĩa "vùng = ≥ 2 vết rõ" — vòng lặp, đã sửa.)*
4. Phân bố mật độ / khoảng cách (min / p10 / trung vị / p90 / max) theo bộ; AUC vùng ↔ rời cho từng đặc trưng, KTC 95 % bootstrap theo ảnh (2.000 lần).
5. **Đề xuất ngưỡng "dày đặc"** (Youden trên LineVue, chỉ mô tả) + đếm: nếu áp ngưỡng, bao nhiêu box từng vết hiện có sẽ gộp thành box vùng, bao nhiêu box vùng sẽ tách → tấm kiểm 20 box sát ngưỡng cho Andy.
6. So Hydro: chuyên gia vẽ long scratch dày đặc thế nào (box vùng hay từng vết) — chỉ mô tả.

**Tiêu chí**
| Kết luận | Điều kiện |
|---|---|
| **CÓ NGƯỠNG ĐỀ XUẤT** | mật độ hoặc khoảng cách AUC vùng ↔ rời ≥ 0,80, cận dưới KTC > 0,70 → đề xuất quy ước box vùng bằng số (Andy quyết) |
| **MỘT PHẦN** | AUC 0,65–0,80 → ghi đặc trưng + vùng xám, box sát ngưỡng để người quyết |
| **KHÔNG** | AUC < 0,65 → quy ước box vùng giữ theo mắt (QĐ 174), ghi lý do |

**Giới hạn biết trước:** box LineVue từ GPT + Andy xếp (không phải chuyên gia) · "vùng" / "rời" dựa nhãn có sẵn, có thể lẫn · ngưỡng vết sáng chưa kiểm (ALN-228) · đo pixel v3 có thể nuốt vết dài vào nền (chờ EXP-068) · Hydro chỉ 24 vết.

## 3. Cách chạy
Code viết SAU khi Andy duyệt (và sau EXP-069). Dự kiến: `python experiments/ALN-EXP-072_20261110_VUNG_SCRATCH_DAY_DAC/vung_day_dac.py` → `runs/ALN-EXP-072/ket_qua.json` + `figs/tam_kiem_sat_nguong.png`. Ảnh ALN-DS-002 / 003; seed 20261110; CPU (+ GPU mask nếu thiếu), 0 USD.

## 4. Kết quả (phiên 34, chạy đủ sau EXP-069)
`vung_day_dac.py` trên số đo EXP-069 (không đo lại, QĐ 227): LineVue 332 / 332 box có số đo (nhãn tên GPT: vùng 105 · rời 140 · không rõ 87; 38 ảnh) · Hydro 74 box. Số: `runs/ALN-EXP-072/ket_qua.json`.
| Đặc trưng | AUC vùng ↔ rời [KTC] | Trung vị vùng / rời |
|---|---|---|
| mật độ vết (vết / sợi²) | 0,55 [0,44–0,67] | 2,04 / 1,56 |
| phủ diện tích | 0,50 | 0,038 / 0,036 |
| khoảng cách vết gần nhất (sợi) | 0,55 | 0,24 / 0,23 |
| hướng · phân tán góc · phủ ngang | 0,45 · 0,55 · 0,53 | — |
→ **KHÔNG** (mọi AUC ≈ 0,5). Hydro: box long scratch chuyên gia rất DÀI (vd 1,3 × 35–50 sợi), mật độ vết 0,14 / sợi² (LineVue 1,6–2,0) — chuyên gia khoanh cả đoạn dọc sợi.
**Lý do (đúng QC đã báo trước):** nhãn tên GPT số nhiều / số ít KHÔNG phản ánh vùng dày đặc; nhìn 40 box mẫu ([andy_cham_vung_roi.png](figs/andy_cham_vung_roi.png)) đa số box GPT LineVue là **một vết đơn**, box vùng dày đặc hiếm (vd ô 1, 22, 24) → **cần Andy chấm** V / R 40 ô (README §2 bước 3) rồi chạy lại AUC với nhãn Andy.

![Andy chấm vùng / rời](figs/andy_cham_vung_roi.png)
Phiếu ghi: [andy_cham_vung_roi.csv](figs/andy_cham_vung_roi.csv) (cột `andy_V_R`) · **phiếu Excel: [andy_cham_vung_roi_ANDY.xlsx](figs/andy_cham_vung_roi_ANDY.xlsx)**. Chạy thử kiểm code (agent, phiên 34): 33 box có nhãn / 7 ảnh — **không dùng kết luận**. Hình thử: [phan_bo.png](figs/phan_bo.png) · [tam_kiem_sat_nguong.png](figs/tam_kiem_sat_nguong.png) + [csv](figs/tam_kiem_sat_nguong.csv).
**QC Claude chính (từ tấm kiểm thử):** nhãn "tên GPT số nhiều = vùng" KHÔNG đáng tin (box 1 vết vẫn "Long scratches"; box 20 vết lại "Surface abrasion") → nếu AUC thấp khi chạy đủ, cần tấm kiểm 40 box để Andy chấm vùng / rời (README §2 bước 3 cho phép).

## 5. Kết luận
*(chưa chạy)*

## 6. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-10 | DRAFT phiên 34 — QĐ 225 điểm 7, danh mục EXP-067 §0 |
