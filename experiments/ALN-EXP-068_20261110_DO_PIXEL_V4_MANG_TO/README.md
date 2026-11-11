# ALN-EXP-068 — Đo pixel v4: nền theo SỢI LÀNH để thấy mảng to + loại khe rộng
ID: ALN-EXP-068 | Version: v0.1 | Status: APPROVED (QĐ 230 — Andy: "làm tiếp cho xong và cả hydro … cực quan trọng", phiên 34) | Date: 2026-11-10
Truy vết: SRS-DATA-001 / 002 · QĐ 92 / 109 / 201 / 217 / 222 / 225 · [EXP-065 báo cáo §7.3–7.4](../ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/BAO_CAO_THU_NGHIEM.md) · [EXP-067](../ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA/README.md) | Bước pipeline: 2 + 8
Owner: Andy Phan | Author: Claude | Phần nặng: `runs/ALN-EXP-068/`
Loại: **sửa cách đo + kiểm offline** — không đổi vận hành | Train? **KHÔNG** · GPT? **KHÔNG** · GPU? **KHÔNG** (mask dải cáp có sẵn từ EXP-065 / 067) · 0 USD (QĐ 201)
Backlog: **ALN-239** · **Điều kiện chạy:** chỉ chạy nếu EXP-067 cho thấy mảng to bị nuốt vào nền (vết / box deposit trung vị thấp, tấm kiểm khối chỉ trúng một góc mảng)

## 1. Mục tiêu
Lời Andy (QĐ 225): *"khảo sát … từ các pixel defect thực tế"* · *"mọi đặc tính tốt xấu … đưa vào tiêu chuẩn kỹ thuật"*.
**Vấn đề:** đo pixel v3 (`nen_theo_soi_v3.py`) lấy nền = trung vị cùng vị trí ngang trên sợi trong cửa sổ ±2,5 sợi dọc sợi → mảng deposit dài hơn ~2,5 sợi trở thành "nền", không còn tối hơn nền → máy chỉ thấy mép mảng (chạy thử EXP-067: khối = 0,2 % box LineVue). Khe giữa sợi rộng > 0,25 sợi lọt bộ lọc vạch (EXP-065 §7.4).
**Câu hỏi:** nền lấy từ **sợi lành** (loại pixel bất thường trước khi tính nền) có làm vết trong box deposit đúng cỡ mảng mà không sinh thêm vết giả ngoài box?

## 2. Kế hoạch + tiêu chí (chốt TRƯỚC khi chạy — không sửa sau)
**Dữ liệu:** đúng tập EXP-067 đợt 1: Hydro deposit 39 vết × ≤ 3 khung (anomaly_id, seed 20261110) · LineVue deposit 56 box (`nhom_andy_v2_20261110.csv`, bỏ E3 / Q4). Gold Hydro chưa chia (ALN-025) → chỉ mô tả, không chốt ngưỡng.

**Cách làm (v4 = v3 + 2 thay đổi, tham số khác giữ nguyên):**
1. **Nền 2 lượt theo sợi lành:** lượt 1 như v3 → đánh dấu pixel |z| ≥ 2,0; lượt 2 tính lại nền theo (sợi, ngăn) chỉ từ pixel KHÔNG bị đánh dấu, cửa sổ dọc sợi nới tới **±8 sợi**; ngăn nào < 10 pixel lành → lấy nền ngăn đó từ các sợi cùng vị trí ngang (cùng ngăn f) trong ±2 sợi bên cạnh.
2. **Khe rộng:** vết tối dạng vạch (dài / rộng ≥ 3) **nằm trên đường khe** (≥ 70 % pixel trong dải khe ±0,3 sợi) → bỏ, bất kể bề rộng (thay luật "rộng < 0,25 sợi").
3. Đo lại cùng khung / box, cùng luật khối của EXP-067 (`do_vet_box.py`, chỉ đổi hàm đo).

**Số đo so v3 ↔ v4 (theo vết):**
| Số | Ý nghĩa |
|---|---|
| S1 vết / box deposit (trung vị) | v4 thấy được bao nhiêu phần mảng |
| S2 vết tối rõ ngoài mọi box / khung (trung vị) | vết giả có tăng không |
| S3 % box không có vết rõ | sót |
| S4 tấm kiểm 50 ô (chia đều 2 bộ): Andy ghi ô khối SAI chỗ | trúng mảng |

**Tiêu chí**
| Kết luận | Điều kiện |
|---|---|
| **DÙNG v4** | S1 tăng ≥ 2 lần ở cả 2 bộ **và** S2 tăng ≤ +20 % **và** S4 đúng chỗ ≥ 80 % |
| **MỘT PHẦN** | S1 tăng ở 1 bộ, hoặc S4 60–80 % → dùng v4 cho bộ đạt, ghi giới hạn |
| **GIỮ v3** | S1 không tăng, hoặc S2 tăng > +20 % |

**Giới hạn biết trước:** ±8 sợi có thể trùm hết đoạn cáp trong khung Hydro ngắn · mảng phủ ngang nhiều sợi liền nhau → bước thay nền từ sợi bên cạnh cũng bẩn · tấm kiểm phụ thuộc mắt Andy · bóng T1-15 chưa khoá (EXP-074).

## 3. Cách chạy
`python experiments/ALN-EXP-068_20261110_DO_PIXEL_V4_MANG_TO/nen_theo_soi_v4.py` (hàm đo) + `so_v3_v4.py --lop deposit` → `runs/ALN-EXP-068/` · `figs/`. CPU, 0 USD. **Code viết SAU khi Andy duyệt.**

## 4. Kết quả (phiên 34, 10/11)
Code agent viết, Claude chính QC (chấp nhận 2 lệch có ghi: luật vạch-trên-khe thêm "rộng ≤ 0,5 sợi" để không bỏ dải deposit bị khe cắt · nhánh vết MÀU bổ sung theo QĐ 230, ngưỡng ΔE ≥ 12 / ΔC ≥ 8 TẠM). `so_v3_v4.py --lop deposit`, 4 tiến trình; v3 dùng lại EXP-067 (QĐ 227). 171 / 173 việc (2 không có v3 — 2 khung lỗi EXP-067). Số: `runs/ALN-EXP-068/ket_qua.json`.

| Số | Hydro v3 → v4 | LineVue v3 → v4 |
|---|---|---|
| S1 vết / box deposit (trung vị) | 0,9 % → **7,9 %** (×8,5) — chỉ vết tối 2,1 % (×2,2) | 1,6 % → 1,7 % (×1,1) |
| S2 vết rõ ngoài box / khung | 67 → 91 (**+36 %**) | 20 → **6 (−70 %)** |
| S3 box không có vết rõ | 11,1 % → 1,7 % | 7,4 % → 7,4 % |
| box deposit có vết MÀU | 97 % (nhiễu) | 30 % |
| **KHE:** vạch trên đường khe bị bỏ / khung (v4) | 139 | 77 |
| **MÉP:** vết sát mép < 0,25 sợi / khung | 7 → 11 | 18 → **3** |

**Tấm kiểm 50 ô (Claude nhìn, V3 — chờ Andy chấm S4):** [tam_kiem_50.png](figs/tam_kiem_50.png) + [csv](figs/tam_kiem_50.csv) · **phiếu Excel Andy điền: [tam_kiem_50_ANDY_v2.xlsx](figs/tam_kiem_50_ANDY_v2.xlsx)** (47 ô, thang 2 / 1 / 0 so khung đỏ với VẾT thật: 2 phủ gần hết · 1 một phần hoặc trùm quá rộng · 0 trượt; bản đầu [1 / 0](figs/tam_kiem_50_ANDY.xlsx) bỏ). Hydro: khối v4 (đỏ) phủ được mảng đen to mà v3 (vàng) chỉ lấy một góc (ô 2, 3, 4, 12, 20–23) và bắt được deposit cam / vàng (ô 6, 19); nhưng một số khối v4 phình trùm cả bề ngang cáp (ô 10, 17, 24) và sơn trắng vẫn trượt (ô 13, 14) — khoảng 13 / 25 đúng. LineVue: ít đổi, khoảng 8 / 22.

![tấm kiểm 50](figs/tam_kiem_50.png)

### 4b. CHẨN ĐOÁN vì sao khối lệch / sai (Andy phiên 34: "kiểm tra lại thuật toán … kiểm tra trước khi sửa" — ô 5, 6, 7, 11 · C2:062) — CHƯA SỬA
Cách khối được chọn (code `so_v3_v4.py` → `do_vet_box.khoi`): lấy mọi vết **TỐI + MÀU** có tỉ lệ tương phản ≥ 0,30 và **TÂM** nằm trong box (nới 0,25 sợi) → nối các vết gần nhau → giữ **MỘT cụm có nhiều pixel nhất** → khung = hộp bao **toàn bộ** các vết trong cụm. Hình chẩn đoán (trái = ảnh + box xanh · phải = mọi vết v4: đỏ tối, cam màu, xanh nhạt sáng, nét chấm = tương phản < 0,30 · xanh lá = khối):

| Ô | Thấy gì | Nguyên nhân (thuật toán) |
|---|---|---|
| [5 — C1:012](figs/chan_doan/chan_doan_o5.png) | deposit **SƠN TRẮNG**; khối = 1 vệt nhỏ trên khe | **A — chỉ xét vết tối + màu, bỏ vết SÁNG** → lớp trắng không được tính, máy lấy mẩu nhiễu |
| [6 — C1:013](figs/chan_doan/chan_doan_o6.png) | deposit cam; khối kéo dài suốt cả đoạn cáp | **B — khung = hộp bao toàn vết**: 1 vết màu (vệt cam chạy dọc sợi, 121 × 416 px) có tâm trong box nhưng thân dài ra ngoài → khối phình, **không cắt theo box** |
| [7 — C1:023](figs/chan_doan/chan_doan_o7.png) | deposit lốm đốm dọc mép, box dài 635 px; khối chỉ ở cuối box | **C — deposit loang vỡ thành nhiều vết nhỏ** (34 vết, tương phản sát 0,30) → giữ MỘT cụm lớn nhất = một góc |
| [11 — C2:048](figs/chan_doan/chan_doan_o11.png) | deposit xám loang sát mép; khối ở góc trên | **C** (như ô 7) + giả thuyết E: nền "sợi lành" mượn từ sợi bên cạnh cũng dính deposit → tương phản thấp |
| [C2:062](figs/chan_doan/chan_doan_C2_062.png) | dải đen dọc mép cáp; máy chỉ bắt mẩu trong | **D — luật mép T2-S15** "bỏ bóng liền dọc mép" (sát mép < 0,25 sợi, dài, mảnh) xoá dải deposit ở mép |

**Mức phổ biến (đếm tự động trên 171 việc — ước lượng, ngưỡng đếm Claude đặt):**
| Nguyên nhân | Hydro (117) | LineVue (54) |
|---|---|---|
| A — vùng sáng trội (px vết sáng > 2 × tối + màu) | 5 | 15 |
| B — khối nằm ngoài box > 50 % | 11 | 10 |
| C — vỡ mảnh (≥ 8 vết, khối chứa < 40 % px) | 14 | 7 |
| không có khối | 2 | 4 |
→ khoảng **1 / 4 Hydro và 2 / 3 LineVue** dính ít nhất một nguyên nhân (có trùng). Tấm kiểm hiện tại phản ánh các lỗi này → **chưa nên chấm S4 trước khi sửa**.

**Đề xuất sửa (chờ Andy):** (A) xét cả vết SÁNG cho deposit (sơn trắng / phồng) · (B) cắt khối theo box (nới 0,25 sợi) trước khi tính khung + đặc tính · (C) thay "một cụm lớn nhất" bằng **toàn bộ vết rõ trong box** (vùng = hợp các vết; báo thêm số mảnh) · (D) luật mép chỉ bỏ dải **mỏng, đều, chạy suốt** đoạn cáp — giữ dải dày cục bộ · (E) kiểm nền sợi lành khi deposit phủ nhiều sợi. Sau đó đo lại 068 + 067 (dùng lại px, ~30–40 phút) rồi tấm kiểm mới.

### 4c. Thử SỬA khối trên 5 ca (Andy: "sửa trước các hình trên tôi xem") — [khoi_v2.py](khoi_v2.py), chưa áp toàn bộ
Khối v2 = vùng PIXEL (không tô khung vết): tối / sáng |ảnh − nền v4| / nền ≥ 0,30 · màu ΔE ≥ 15 và đậm màu hơn (C* +8) · bỏ pixel khe trừ phần thuộc mảng dày (còn sau mở 0,2 sợi) · cắt theo box nới 0,25 sợi · lấy HẾT các mảnh. Hình trước / sau: [o5](figs/sua_khoi/o5.png) · [o6](figs/sua_khoi/o6.png) · [o7](figs/sua_khoi/o7.png) · [o11](figs/sua_khoi/o11.png) · [C2_062](figs/sua_khoi/C2_062.png).
| Ca | Trước (khối v4) | Sau (khối v2) — Claude nhìn, V3 |
|---|---|---|
| o6 cam | khung kéo suốt cáp | **tốt** — vùng phủ đúng mảng cam, khung trong box (vùng / box 0,52) |
| o7 lốm đốm dọc mép | 1 góc cuối box | khung phủ đúng cả đoạn; vùng tím chỉ là các đốm tối nhất (92 mảnh) |
| o11 xám loang | góc trên | khung đúng vùng; vùng tím rải rác (32 mảnh) — phần loang nhạt chưa đạt 0,30 |
| C2:062 dải đen mép | mẩu nhỏ | khung phủ đúng dải; vùng tím chỉ một phần dải (cần kiểm mask mép / nền tại dải) |
| o5 sơn trắng | vệt trên khe | **chưa được** — sơn trắng gần sáng bằng mặt sợi (tương phản < 0,30), chỉ bắt viền |
→ Sửa B (cắt theo box) + C (lấy hết mảnh) + khung từ pixel: **khung đúng chỗ 4 / 5**. Chưa giải: deposit **loang nhạt** (vùng chỉ phủ phần tối nhất) và **sơn trắng** (cần dấu hiệu "che vân" / mất khe thay vì độ sáng).

### 4d. Che vân (thử) — dấu hiệu "lớp phủ che mất vân / khe" cho sơn trắng + deposit loang nhạt — [che_van.py](che_van.py), chưa áp toàn bộ
Code agent viết (dừng do lỗi đăng nhập API), fork khác đọc lại + sửa + chạy (phiên 34). Lưới ô 0,5 × 0,5 sợi trong box nới 0,25 sợi ∩ mask; mỗi ô (gộp lân cận 3 × 3 ô ≈ 1,5 × 1,5 sợi): năng lượng vân E = |gradient ngang| · tỉ lệ khe (bản đồ khe v4, npz dùng lại) · ΔE Lab so trung vị ô lành · |tương phản| so nền v4. **Ô che vân ⇔ (E < 0,5 × E lành HOẶC khe mất ≥ 0,6) VÀ ΔE ≥ 6 VÀ |t| ≥ 0,10** (ngưỡng TẠM fork đặt, chưa chọn trên dữ liệu). Vùng v3 = khối v2 ∪ ô che vân. Số: `runs/ALN-EXP-068/che_van_thu.json`.
**Sửa giữa chừng (lượt 1 → 2):** lượt 1 dùng ô 0,5 sợi đơn lẻ + điều kiện "ΔE HOẶC |t|" → **cửa sổ sợi lành bị gắn che vân 40–64 %** (ô nhỏ hơn khoảng khe ~1 sợi nên nhiều ô lành không có khe → "khe mất" giả) → gộp lân cận 3 × 3 ô + đòi "ΔE VÀ |t|".

| Ca | v2 / box | che vân / box | v3 / box | Nhận xét (Claude nhìn hình, V3) |
|---|---|---|---|---|
| o5 sơn trắng C1:012_00 | 0,057 | **0** | 0,057 | **chưa bắt** — sơn trắng gần cùng màu (ΔE < 6) và độ sáng với sợi; khe vẫn còn trong ô gộp |
| o6 cam C1:013_00 | 0,524 | 0,231 | 0,577 | thêm phần cam che vân (10 ô, do E thấp) |
| o7 lốm đốm C1:023_01 | 0,081 | 0,092 | 0,163 | thêm 12 ô dọc mép (do khe mất) |
| **o11 xám loang C2:048_00** | 0,061 | **0,329** | **0,357** | **bắt được mảng loang** (19 / 63 ô) — đúng vùng xám che vân |
| C2:062 dải đen mép | 0,099 | 0,036 | 0,133 | chỉ thêm 1 ô — dải hẹp hơn ô gộp 1,5 sợi |
| LV f10642 (deposit LineVue, thêm) | 0,356 | 0 | 0,356 | — |
| LV f11560 (deposit LineVue, thêm) | 0,057 | 0 | 0,057 | — |
| **10 cửa sổ SỢI LÀNH** (6 Hydro · 4 LineVue, ngoài mọi box) | 0–0,17 | **0 (cả 10)** | 0–0,17 | **không báo nhầm** che vân (v2 có sẵn 0,09–0,17 ở 2 cửa sổ LineVue) |
Hình: [o11](figs/sua_khoi/che_van_o11.png) · [o5](figs/sua_khoi/che_van_o5.png) · [o6](figs/sua_khoi/che_van_o6.png) · [o7](figs/sua_khoi/che_van_o7.png) · [C2_062](figs/sua_khoi/che_van_C2_062.png) · cửa sổ lành ví dụ [lanh_o5_0](figs/sua_khoi/che_van_lanh_o5_0.png).

![che vân o11](figs/sua_khoi/che_van_o11.png)

**Kết luận thử (V0, 5 ca + 10 cửa sổ lành):** che vân **giúp deposit loang nhạt rộng** (o11 0,06 → 0,36; o6, o7 thêm) mà **0 / 10 báo nhầm** trên sợi lành; **KHÔNG giải sơn trắng** (o5) và dải mép hẹp (C2:062). Sơn trắng cần dấu hiệu khác (vd mặt phẳng mịn không còn đỉnh / đáy sợi theo hồ sơ ngang, hoặc gradient dọc sợi) — chưa thử. Mẫu nhỏ, ngưỡng tạm → chưa áp vào đo lại toàn bộ.

## 5. Kết luận — **MỘT PHẦN** (theo bảng tiêu chí: S1 ≥ 2 lần cả 2 bộ ✗ · S2 ≤ +20 % cả 2 bộ ✗ · S4 chờ Andy)
1. **KHE / MÉP (Andy QĐ 230 — trọng tâm): v4 có ích rõ ở LineVue** — vết rõ giả ngoài box giảm 70 % (20 → 6 / khung), vết sát mép 18 → 3 / khung nhờ bỏ vạch nằm trên đường khe. → đề xuất đưa **luật "vạch trên khe" của v4** vào chuẩn khe / mép (T2-S15) cho LineVue.
2. **Mảng to (deposit): v4 có ích ở Hydro** — thấy mảng đen to + deposit màu cam / vàng, S3 11 % → 2 %; nhưng vết giả ngoài box Hydro +36 % và khối có lúc phình cả bề ngang → **chưa thay v3**; dùng v4 cho Hydro chỉ trong box.
3. **Nhánh màu:** bắt deposit vàng / cam (giới hạn B của EXP-067) nhưng nhiễu nặng trên Hydro (97 % box có "vết màu", nền xanh / nén ảnh) → cần nâng ngưỡng theo bộ trước khi dùng.
4. Sơn trắng (deposit sáng) chưa bắt được — cần nhánh vết SÁNG (cùng ALN-228).
5. Việc tiếp: Andy chấm S4 · đo lại EXP-075 / 073 bằng v4 trong box · kiểm luật vạch-trên-khe cho lớp scratch (scratch nằm DỌC sợi, không trên khe — cần xác nhận không bỏ nhầm).

## 6. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-10 | DRAFT phiên 34 — QĐ 225, danh mục EXP-067 §0 |
