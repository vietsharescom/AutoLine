# ALN-EXP-073 — Mốc / bụi đen ↔ deposit trên MẪU MỚI: kiểm lại ngưỡng T2-S16 + tên lớp cảnh báo (QĐ 225 điểm 7)
ID: ALN-EXP-073 | Version: v0.2 | Status: APPROVED QĐ 229 · ĐÃ CHẠY — kết quả V0 "NGƯỠNG CŨ CẦN SỬA"; chưa DONE: chờ Andy chấm tấm kiểm âm + chạy lại qua run_exp.py | Date: 2026-11-10
Truy vết: SRS-DATA-001 / 002 · QĐ 92 / 109 / 201 / 217 / 219 / 222 / 225 · [EXP-067](../ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA/README.md) (vết đại diện deposit) · [EXP-065 §7.3](../ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/BAO_CAO_THU_NGHIEM.md) · tiêu chuẩn T2-S16 / T2-03 | Bước pipeline: 2 + 8
Owner: Andy Phan | Author: Claude | Phần nặng: `runs/ALN-EXP-073/`
Loại: **đo + thống kê offline** — không đổi vận hành | Train? **KHÔNG** · GPT? **KHÔNG** · GPU? **KHÔNG** (dùng lại mask + số đo EXP-067 / kho_ve) · 0 USD (QĐ 201)
Backlog: **ALN-244** · Phụ thuộc: **EXP-067** (vết đại diện deposit + vết ngoài box)

## 1. Mục tiêu
Lời Andy (QĐ 225 điểm 7, phiên 34): *"…hay là mold vết đen…"*.

**Câu hỏi:** ngưỡng T2-S16 (vết tối rõ ≥ 0,014 sợi² → deposit; < 0,01 sợi² hoặc rộng < 0,07 sợi → mốc / bụi) — vốn **chọn trên chính mẫu 27 deposit / 18 mốc** — còn đúng trên **mẫu mới độc lập** (Hydro + LineVue, đo trong box) không? Đặc trưng nào tách mốc / bụi đen với deposit tốt nhất?
**Đầu ra:** dòng "mốc / bụi đen ↔ deposit" trong BẢNG CẶP DỄ NHẦM (kiểm độc lập) + đề xuất tên lớp CẢNH BÁO cho mốc / bụi (không phải lỗi) — **Andy quyết tên**.

## 2. Kế hoạch + tiêu chí (chốt TRƯỚC khi chạy — không sửa sau)
**Dữ liệu**
- **Deposit (dương):** vết đại diện EXP-067 — Hydro **39 vết** (anomaly_id) + LineVue **56 box** (nhóm Andy v2, bỏ E3 / Q4).
- **Mốc / bụi (âm):** (a) vết tối rõ (≥ 0,30) **nhỏ, ngoài mọi box** trong cùng khung EXP-067 (đã đo, số (c)) — cùng camera, cùng ánh sáng; (b) mẫu mốc / bụi cũ kho_ve (18 vết) — **chỉ để so**, không dùng chọn ngưỡng (đã dùng đặt T2-S16).
- Không nhãn / số LineVue v1.5 (QĐ 92). **Gold Hydro chưa chia (ALN-025) → không chốt ngưỡng mới; chỉ kiểm ngưỡng cũ + mô tả.**
- Lưu ý: vết ngoài box **có thể là lỗi chuyên gia không vẽ** → tấm kiểm 20 vết âm to nhất để Andy loại vết rõ ràng là lỗi trước khi tính (ghi số loại).

**Cách làm**
1. Deposit: lấy vết đại diện từ `runs/ALN-EXP-067/deposit/ket_qua.json`. Âm (a): EXP-067 chỉ lưu SỐ LƯỢNG vết ngoài box, không lưu đặc trưng → đọc danh sách vết từ `runs/ALN-EXP-067/deposit/px/*.json` (cùng ảnh đã chuẩn hoá) + đo màu cho vết chọn; bốc ≤ 5 vết / khung (seed 20261110), thống kê theo khung. *(QC Claude chính: bản agent ghi "không đo lại" — sai, đã sửa.)*
2. Đặc trưng mỗi vết: diện tích (sợi²) · rộng (sợi) · dài (sợi) · tỉ lệ tương phản · ΔL* · C* · Δa* · Δb* (deposit_mau.do, cửa sổ nới ≥ 1 sợi như EXP-067).
3. **Kiểm ngưỡng cũ T2-S16** trên mẫu mới: % deposit qua (≥ 0,014 sợi²) · % mốc / bụi qua · vùng 0,01–0,03 sợi² theo luật phụ (ΔL* ≤ −35 và C* ≤ 6 → deposit; C* ≥ 10 → mốc) — riêng Hydro, riêng LineVue.
4. AUC deposit ↔ mốc / bụi từng đặc trưng, KTC 95 % bootstrap theo vết / khung (2.000 lần); so AUC mẫu cũ (diện tích 0,92 · rộng 0,92 · C* 0,69).
5. Đề xuất tên lớp cảnh báo (vd "đốm bẩn / bụi đen") + định nghĩa bằng số (Andy chọn tên; không gọi deposit — Andy phiên 33).

**Tiêu chí**
| Kết luận | Điều kiện |
|---|---|
| **NGƯỠNG CŨ GIỮ** | trên mẫu mới cả 2 bộ: deposit qua ≥ 85 % và mốc / bụi qua ≤ 25 % |
| **NGƯỠNG CŨ CẦN SỬA** | đạt ở 1 bộ hoặc lệch quá 10 điểm % so mẫu cũ (93 % / 17 %) → ghi đặc trưng thay / ngưỡng riêng bộ (TẠM, chốt sau ALN-025) |
| **KHÔNG TÁCH** | AUC diện tích < 0,70 ở cả 2 bộ → T2-S16 không dùng để tách, chỉ gắn cờ đưa người xem |

**Giới hạn biết trước:** âm (a) có thể lẫn lỗi chưa vẽ (tấm kiểm Andy giảm bớt) · vết đại diện EXP-067 phụ thuộc đo pixel v3 (mảng to có thể bị nuốt — EXP-068) · màu Hydro / LineVue khác camera → màu so riêng từng bộ · deposit LineVue box từ GPT + Andy xếp.

## 3. Cách chạy
Code viết SAU khi Andy duyệt (và sau EXP-067). Dự kiến: `python experiments/ALN-EXP-073_20261110_MOC_DEN_DEPOSIT/moc_deposit.py` → `runs/ALN-EXP-073/ket_qua.json` + `figs/tam_kiem_am.png` · `figs/deposit_vs_moc_moi.png`. CPU, 0 USD.

## 4. Kết quả (phiên 34, 10/11 — V0: đo thật, mẫu mới, nhãn âm chưa qua Andy)
Chạy: `python experiments/ALN-EXP-073_20261110_MOC_DEN_DEPOSIT/moc_deposit.py` (2 tiến trình, CPU, 0 USD) → `runs/ALN-EXP-073/ket_qua.json`. Dùng lại số đo pixel EXP-067 (QĐ 227), không đo lại.
**Dữ liệu thực:** 137 khung duy nhất (Hydro 115 · LineVue 22). Dương = vết đại diện deposit EXP-067: Hydro 37 vết · LineVue 21 vết. Âm (a1) mọi vết tối rõ ngoài box, ≤ 5 / khung: Hydro 572 · LineVue 82; (a2) bỏ vạch: Hydro 554 · LineVue 56.

**Phân bố vết tối rõ ngoài box / khung:** Hydro trung vị **67** (p10–p90 10–183), dạng vạch 15 % · LineVue trung vị 20 (0–48), dạng **vạch 78 %** (khe / mép cáp).

**Kiểm ngưỡng cũ T2-S16 (≥ 0,014 sợi² và rộng ≥ 0,07 sợi → deposit) trên mẫu mới:**
| Bộ | Âm | deposit qua | âm qua | Mẫu cũ (kho_ve) |
|---|---|---|---|---|
| Hydro | a1 | **94,6 %** (35 / 37) | **44,2 %** | deposit 92,6 % · mốc 16,7 % |
| Hydro | a2 (bỏ vạch) | 94,6 % | **50,5 %** | |
| LineVue | a1 | **100 %** (21 / 21) | **34,1 %** | |
| LineVue | a2 | 100 % | **37,5 %** | |
Luật đủ (kể vùng 0,01–0,03 theo ΔL* / C*): âm Hydro a2 → deposit 283 · mốc 139 · người xem 132; LineVue a2 → deposit 18 · mốc 30 · người xem 8.

**AUC deposit ↔ âm (KTC 95 % bootstrap theo khung):**
| Đặc trưng | Hydro a1 | Hydro a2 | LineVue a1 | LineVue a2 | Mẫu cũ |
|---|---|---|---|---|---|
| diện tích (sợi²) | **0,96** [0,91–1,00] | **0,95** [0,89–0,99] | **0,96** [0,91–1,00] | **0,95** [0,89–0,99] | 0,92 |
| rộng (sợi) | 0,96 [0,91–1,00] | 0,95 [0,89–0,99] | 0,98 [0,95–1,00] | 0,94 [0,87–0,98] | 0,92 |
| dài (sợi) | 0,95 | 0,95 | 0,92 | 0,91 | 0,91 |
| tỉ lệ tương phản | 0,74 | 0,74 | 0,64 | 0,52 | 0,65 |
| ΔL* | 0,34 (= 0,66 đảo) | 0,40 | 0,35 | 0,48 | — |
| C* | 0,60 | 0,64 | 0,38 | 0,51 | (0,69) |
| Δa* · Δb* | 0,68 · 0,41 | 0,67 · 0,42 | 0,65 · 0,41 | 0,56 · 0,47 | (Δa* 0,76) |
Trung vị: deposit Hydro 0,20 sợi² / rộng 0,67 · âm Hydro 0,015 / 0,12 · deposit LineVue 0,29 / 1,11 · âm LineVue 0,011 / 0,10.
**Ngưỡng Youden diện tích trên mẫu mới (chỉ MÔ TẢ — gold Hydro chưa chia, không chốt):** Hydro **0,059 sợi²** (deposit qua 89 % · âm qua 4 %) · LineVue **0,167 sợi²** (81 % · 5 %).

**Tấm kiểm (Claude nhìn, V3 — chờ Andy):** [figs/tam_kiem_am.png](figs/tam_kiem_am.png) — 20 vết âm to nhất: **Hydro** (A03 …) phần lớn là vết lõm / xước nhỏ / chấm trên sợi — có thể là **lỗi chuyên gia không vẽ** hoặc vân bề mặt; ô 6 sát một mảng deposit lớn (phần deposit tràn ra ngoài box). **LineVue** (ô 1, 7, 9, 11, 12, 19) là **mép cáp / mép kẹp / khe** — không phải mốc.

![tấm kiểm âm](figs/tam_kiem_am.png)
![deposit vs âm mới](figs/deposit_vs_moc_moi.png)

### 4c. ĐO LẠI dương trên khối vùng pixel (phiên 34, `--khoiv2`, `runs/ALN-EXP-073_khoiv2/`, hình [figs_khoiv2/](figs_khoiv2/))
Deposit (dương) nay là VÙNG khối (trung vị 2,7 sợi² Hydro) còn âm vẫn là VẾT ĐƠN (0,014 sợi²) → AUC cỡ ≈ 1,00 **không có nghĩa** (khác đơn vị đo — giới hạn 5 đã nêu nay rõ hơn). Ngưỡng cũ T2-S16 trên âm KHÔNG đổi: âm qua 34–50 % → kết luận **CẦN SỬA** giữ nguyên. Muốn so công bằng: âm cũng phải gom thành vùng theo cùng luật khối (việc tiếp).

## 5. Kết luận — **NGƯỠNG CŨ CẦN SỬA** (V0)
1. Theo tiêu chí §2: deposit qua ≥ 85 % ở cả 2 bộ ✓ (94,6 % · 100 %) nhưng âm qua **34–50 %** ≫ 25 % và lệch > 10 điểm so mẫu cũ (16,7 %) → **ngưỡng 0,014 sợi² quá thấp** trên mẫu mới.
2. **Cỡ (diện tích / rộng / dài) vẫn là đặc trưng tách mạnh nhất ở CẢ 2 bộ** (AUC 0,91–0,98, cận dưới KTC ≥ 0,84) → giữ hướng T2-S16 "tách theo CỠ"; chỉ dời ngưỡng. Youden mô tả: Hydro ~0,06 sợi², LineVue ~0,17 sợi² (khác nhau ~3 lần → ngưỡng RIÊNG theo bộ, TẠM, chốt sau ALN-025).
3. **Màu không tách** trên mẫu mới (ΔL* / C* / Δa* / Δb* AUC 0,38–0,68) → luật phụ vùng 0,01–0,03 theo ΔL* / C* **không dùng được** (mẫu cũ C* 0,69 không lặp lại).
4. **"Âm" không thuần mốc / bụi:** Hydro lẫn vết lõm / xước chưa vẽ; LineVue chủ yếu mép cáp / kẹp / khe (78 % dạng vạch). → Tên lớp cảnh báo cho mốc / bụi **chưa đề xuất được bằng số** từ mẫu này; cần Andy chấm tấm kiểm (loại vết là lỗi thật) rồi tính lại.
5. Giới hạn: dương = KHỐI (gộp vết liền trong box, đã bỏ vạch) còn âm = vết ĐƠN → cỡ dương bị phóng → AUC cỡ có thể lạc quan; dương phụ thuộc pixel v3 (mảng to bị nuốt — EXP-068); deposit màu / sáng không có trong dương.

**Việc Andy:** xem [tam_kiem_am.png](figs/tam_kiem_am.png), ghi số ô là LỖI THẬT (không phải mốc / bụi) → Claude tính lại ngưỡng + đề xuất tên lớp cảnh báo.

## 6. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-10 | DRAFT phiên 34 — QĐ 225 điểm 7, danh mục EXP-067 §0 |
| v0.2 | 2026-11-10 | APPROVED QĐ 229 → chạy: §4 kết quả + §5 kết luận NGƯỠNG CŨ CẦN SỬA (V0) |
