# ALN-EXP-117 — Độ sâu hõm: tách khoét / ngấn (lỗi) ↔ vết nhỏ chưa gọi lỗi (QĐ 302 bước 3)
ID: ALN-EXP-117 | Version: v1.1 | Status: **DONE — KHÔNG ĐẠT (tập A)** (README APPROVED QĐ 305, Andy Tin #1538) | Date: 2026-11-14
Truy vết: [QĐ 302](../../docs/records/source/20261114_andy_aln_qd302_cay_gom_4_buoc.md) (cây gom 4 bước) · [BANG_40_O §5](../ALN-EXP-072_20261110_VUNG_SCRATCH_DAY_DAC/BANG_40_O_ANDY_SO_DO.md) (Q1 KHÔNG tách được bằng số hiện có) · kế hoạch chuẩn ALN-RPT-046 V11 | Bước pipeline: 8
Owner: Andy Phan | Author: Claude | Phần nặng: `runs/ALN-EXP-117/` (ngoài git) | Dự án: AutoLine | Train: KHÔNG | Chi phí: 0 USD, CPU

---

## 0. Vì sao
Cây gom QĐ 302 bước 3: vết **ngắn < 1,5 sợi** đang phải **người xem** vì máy không tách được **khoét / ngấn (lỗi, gộp scratch — QĐ 213 / 214)** khỏi **vết nhỏ chưa gọi lỗi**. Trên 40 ô EXP-072: cỡ, tương phản, số px vết **đều chồng nhau** (tương phản 0,25–0,55 ↔ 0–0,84; rộng 0,22–0,51 ↔ 0,10–0,66). Andy Tin #1528: *"… hay cần khảo sát thêm chỉ tiêu"* → Tin #1529 *"ok"* cho viết README này. Mắt người thấy khoét là **hõm có đáy + thành**, không phải vệt mờ — đo đúng cái đó.

## 1. Câu hỏi
Chỉ số **hình hõm** (đáy · thành · viền) có tách khoét / ngấn ↔ vết nhỏ chưa gọi lỗi không — ở **thang người** (QĐ 300, không zoom hiển vi)?

## 2. Dữ liệu
| Tập | Dương (lỗi — khoét / ngấn) | Âm (nhỏ chưa gọi lỗi) | Vai trò |
|---|---|---|---|
| A — 40 ô EXP-072 (nhãn Andy Tin #1522–#1526) | 3 · 14 · 37 · 38 (3 = 23 = 31) + ngấn nhẹ 10 · 24 | 2 · 4 · 7 · 8 · 11 · 12 · 13 · 18 · 19 · 21 · 30 | hiệu chỉnh |
| B — [tấm chấm mở rộng](../ALN-EXP-072_20261110_VUNG_SCRATCH_DAY_DAC/figs/tam_cham_mo_rong_ANDY.xlsx) 34 ô (Andy chấm mù) | ô Andy ghi R mà dài < 1,5 sợi | ô Andy ghi C | **kiểm** (khi Andy chấm xong) |
Không dùng gold E3, video nghiệm thu `_09` / `_14`, nhãn LineVue v1.5 (QĐ 92).

## 3. Cách đo (khoá trước)
1. Ảnh về **thang người** T = 35 px / sợi (QĐ 300); chuẩn z theo 6 cửa sổ nền cùng ảnh (họ `z6_nen_box`).
2. Trong box: lõi tối (z ≤ −2) lớn nhất → trục chính (PCA) → **3 lát cắt ngang** (¼ · ½ · ¾ dọc trục), mỗi lát dài 1 sợi.
3. Mỗi lát đo:
   - **D độ sâu đáy** = −min z trên lát;
   - **W bề rộng đáy** (sợi) = đoạn z ≤ −D/2;
   - **G độ dốc thành** = max |dz / dx| ở hai mép đáy (z / sợi);
   - **E viền sáng** = max z trong 0,15 sợi ngoài mép đáy (khoét hay có viền sáng — thành hứng sáng);
   - **A bất đối xứng** = (z mép phía đèn − z mép xa) theo hướng đèn EXP-116 (hõm: phía đèn tối hơn).
4. Mỗi box: trung vị 3 lát; chỉ số gộp **H = D × G** (sâu và dốc).

## 4. Đánh giá · tiêu chí (ghi trước)
- AUC từng chỉ số (dương ↔ âm), KTC 95 % bootstrap theo video; ngưỡng Youden; liệt kê ô sai.
- **ĐẠT:** ≥ 1 chỉ số AUC ≥ 0,80 và cận dưới KTC > 0,5 trên tập A, **và** giữ chiều + AUC ≥ 0,70 trên tập B.
- **Đạt →** thay bước 3 cây gom: ngắn < 1,5 sợi **và** H ≥ ngưỡng → 1 vết scratch (khoét); H < ngưỡng → "chưa gọi lỗi" (vẫn ghi nhận, người xem mẫu). Ghi REF-018 V3 (MEASURED → chỉ gắn cờ / xếp hàng người xem).
- **Không đạt →** bước 3 giữ "người xem"; ghi rõ.

## 5. Rủi ro
- Tập A ít (dương 5–6, âm 11) → KTC rộng; tập B quyết định.
- Vết rất nhỏ (< 0,2 sợi) ở thang 35 px / sợi chỉ còn vài px → lát cắt nhiễu; báo theo cỡ.
- Khoét nông (ngấn nhẹ 10 · 24) có thể giống vết nhỏ — báo riêng.

## 6. Kết quả (14/11 — [do_sau_hom.py](do_sau_hom.py), tham số khoá)
Tập A: khoét / ngấn 6 (3 · 10 · 14 · 24 · 37 · 38) ↔ nhỏ chưa gọi lỗi 11; 3 lát cắt / box ở thang 35 px / sợi; KTC theo video. Số: `runs/ALN-EXP-117/ket_qua.json`.
| Chỉ số | AUC (khoét ↔ nhỏ) [KTC 95 %] | Đọc |
|---|---|---|
| D độ sâu đáy | 0,32 [0,06–0,63] | **ngược**: vết nhỏ tối sâu hơn |
| W rộng đáy | 0,29 [0,06–0,65] | ngược, KTC chứa 0,5 |
| G dốc thành | 0,41 [0,08–0,73] | không tách |
| E viền sáng | 0,67 [0,46–0,86] | yếu, KTC chứa 0,5 |
| **A bất đối xứng theo đèn** | **0,23** [0,04–0,33] → đảo **0,77** | **đúng chiều giả thuyết** (hõm: mép phía đèn tối hơn) · KTC không chứa 0,5 · nhưng < 0,80 |
| H sâu × dốc | 0,36 [0,08–0,68] | không tách |
**Tập B:** tấm mở rộng Andy chấm **không có nhãn "C nhỏ chưa gọi lỗi"** (Andy dùng R / V / gộp / deposit / abrasion / khác) → chưa có tập B cho cặp này.

![chỉ số hõm](figs/chi_so_hom.png)

## 7. Kết luận — KHÔNG ĐẠT (tập A)
1. Không chỉ số nào đạt AUC ≥ 0,80. **Độ sâu (độ tối đáy) ngược chiều**: vết Andy gọi "nhỏ chưa lỗi" lại tối hơn vết khoét → "chưa gọi lỗi" **không phải vì nông / mờ**.
2. **Tín hiệu duy nhất đúng hướng: A bất đối xứng theo đèn** (đảo 0,77, KTC [0,67–0,96] sau đảo) — khoét có mép phía đèn tối, mép xa sáng (dạng hõm). n = 6 ↔ 11 (2 + 4 ô không tính được A).
3. Bước 3 cây gom (ngắn < 1,5 sợi) **giữ người xem**. Đề xuất: (a) Andy chấm thêm ~20 vết ngắn (khoét ↔ chưa gọi lỗi) mù để kiểm A; (b) hỏi Andy tiêu chí mắt "chưa gọi lỗi" (vết nhỏ tối mà không gọi lỗi = bẩn / chấm?) — có thể là **lớp khác (OTHER bụi / chấm đen)** chứ không phải "scratch nhỏ".

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v1.1 DONE | 2026-11-14 | chạy tập A: KHÔNG ĐẠT; tín hiệu A bất đối xứng đảo 0,77; độ sâu ngược chiều |
| v1.0 APPROVED | 2026-11-14 | **QĐ 305** Andy Tin #1538 "duyệt" |
| v0.1 DRAFT | 2026-11-14 | Andy Tin #1529 "ok" (sau QĐ 302) |
