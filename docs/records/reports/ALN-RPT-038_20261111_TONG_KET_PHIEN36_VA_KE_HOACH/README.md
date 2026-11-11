# ALN-RPT-038 — Tổng kết phiên 36 (11/11/2026) và kế hoạch tiếp theo
ID: ALN-RPT-038 | Version: v1.2 | Status: DRAFT — chờ Andy đọc | Date: 2026-11-11
Truy vết: SRS-S1-004 · SRS-CS-004 · QĐ 238 / 239 · CA-044 · EXP-079 v0.3 · EXP-080 v0.1 · EXP-081 v0.1 · sổ cái SC-20261111-06…09 · bước pipeline 8 (ô 5 "Good enough?")
Owner: Andy Phan | Author: Claude | Bản tiếng Anh: [REPORT_EN.md](REPORT_EN.md)

## 1. Tóm tắt (đọc 30 giây)
1. **Chưa có tiến triển về chỉ số chính.** P / R / F1 của box B0 giữ nguyên: pilot 0,33 / 0,55 / 0,41 · Q4 0,16 / 0,39 / 0,23 · E2 0,35 / 0,37 / 0,36. Chưa biến thể nào tăng F1 trên **mọi** bộ.
2. **Lần đầu bảng đặc tính kỹ thuật được áp đúng nguyên văn** vào đầu ra máy (EXP-081, code đọc số theo mã dòng YAML). Có ích: 2 cờ "không thấy vết" (T2-S15) và "mốc / bụi" (T2-S16) bắt box rác với P 0,97 trên pilot, nhưng chỉ bắt 23 % số box rác, và không bật trên L01 / E2.
3. **Tìm ra nguyên nhân lớn nhất làm P thấp:** luật gộp U2 lấy hợp GPT ∪ RF. Box chỉ GPT có P 0,11–0,31 và chiếm số đông; box GPT + RF cùng chỉ có P 0,50–0,65 nhưng chỉ 6–9 box (EXP-078). → Việc kế ưu tiên 1 là **đổi luật gộp**, không phải thêm đặc tính.
4. Claude nhận sai sót **CA-044**: Andy yêu cầu áp bảng đặc tính nhiều lần nhưng chưa có bước nào trong pipeline đọc bảng; EXP-079 v1 dùng luật Claude tự đặt và đem box đi xoá, trong khi bảng ghi "chỉ cờ".

![tổng quan](figs/tong_quan.png)

## 1b. Kết quả nào khả thi (Andy hỏi 12/11: "tối qua đã làm gì, có kết quả gì khả thi")
| Kết quả | Khả thi? | Bằng chứng | Dùng thế nào |
|---|---|---|---|
| 2 cờ "không thấy vết" (T2-S15) + "mốc / bụi" (T2-S16) | **Có, dùng được ngay (giới hạn)** | pilot: cờ đúng box rác 97 % (P 0,97), ẩn box bị cờ → FP 85,5 → 73, F1 0,41 → 0,44, không mất vết | Xếp box bị cờ xuống cuối, không xoá (ALN-254); còn kiểm thêm trên Q4 vì L01 / E2 gần như không bật |
| Đổi luật gộp GPT ∪ RF | **Hướng khả thi nhất, chưa chạy** | EXP-078: box chỉ GPT P 0,11–0,31 (gây 60–67 % box phải xoá); box GPT + RF cùng chỉ P 0,50–0,65 | EXP-082 (ALN-252), ½ ngày, 0 USD, dữ liệu có sẵn |
| Gợi ý lớp theo bảng nguyên văn | Chưa | Chỉ thắng "mọi box = scratch" ở pilot (0,65 vs 0,48); thua ở L01 (0,78 vs 0,88), E2 (0,57 vs 1,00) | Đo lại ngưỡng tách lớp trên box máy (ALN-255) |
| Luật pixel lọc / xoá box (T2-L1) | Không | L01 F1 0,83 → 0,78 (xoá 5 box đúng); E2 không cờ box nào | Đã dừng (QĐ 238) |
| Gom vùng dày đặc cùng lớp (T2-G4) | Không | L01 R 0,85 → 0,68 | Không dùng |

## 2. Việc đã làm (theo thứ tự tin Andy)
| # | Việc | Kết quả | Hồ sơ |
|---|---|---|---|
| 1 | Mở phiên | 1258 test đạt, 2 hỏng do `Andy1011/` · HEAD `ef507e3`, chưa push 3 commit | PROJECT_STATUS #1 |
| 2–3 | **EXP-079 v3:** dòng T2-L1 (tương phản p95 < 0,33, đọc từ YAML) trên 2 bộ chưa dùng chọn ngưỡng | L01: **C (gây hại)**, cờ 5 box đều là box đúng, F1 0,83 → 0,78 · E2 (chỉ RF): không cờ box nào | [EXP-079 §4c](../../../../experiments/ALN-EXP-079_20261111_AP_DAC_TINH_KIEM_BOX_B0/README.md) · SC-06 |
| 4–5 | Andy hỏi đánh giá trung thực → **QĐ 238**: dừng hướng luật pixel lọc box, viết README nghiệm thu B0 | [EXP-080 v0.1 DRAFT](../../../../experiments/ALN-EXP-080_20261111_NGHIEM_THU_B0_E3/README.md): B0 khoá sha, gold E3 chấm một lần | SC-07 |
| 6–7 | Andy hỏi ngưỡng ĐẠT "đã chạy chưa", "sao không có precision" | Chưa chạy, đó là ngưỡng đặt trước. Claude tự phát hiện §5 dùng R tâm làm số chính (lệch QĐ 94) và thiếu P → đề xuất §5 mới có P / R / F1 + thao tác (chờ Andy) | PROJECT_STATUS #6–7 |
| 8 | Kiểm tra: đặc tính áp ở đâu, vì sao gộp kém, ràng buộc pipeline | Pipeline không đọc bảng tiêu chuẩn; luật U2 = hợp, GPT ưu tiên; ràng buộc liệt kê ở §4 | #8 |
| 9 | Khoảng cách box, vùng dày đặc, long scratch, deposit theo px | Chỉ T2-G2 (gộp vết dài 0,5 sợi) đang chạy, mà còn trái thói quen người vẽ (T2-13: người tách 51 % cặp khe ≤ 0,5 sợi). Các dòng khác chưa áp | #9 |
| 10 | "Vì sao không áp dụng" | **CA-044** | SC-08 |
| 11 | **QĐ 239 → EXP-081:** áp bảng (gợi ý lớp · cờ · gom vùng cùng lớp, không xoá) | Kết quả ở §3 | [EXP-081](../../../../experiments/ALN-EXP-081_20261111_AP_BANG_TIEU_CHUAN_VAO_B0/README.md) · SC-09 |
| 12–15 | Chỉ số TP / FP / FN · tiến triển · box sai có giảm không · vì sao L01 cao | §3 · §5 | EXP-081 §4b |

## 3. Kết quả các thử nghiệm hôm nay
### 3.1 Box B0 — TP / FP / FN · P / R / F1 @IoU 0,3 (pilot = trung bình 2 lượt)
| Bộ | Biến thể | TP | FP | FN | P | R | F1 |
|---|---|---|---|---|---|---|---|
| pilot | B0 | 41,5 | 85,5 | 34,5 | 0,33 | 0,55 | 0,41 |
| pilot | ẩn box bị 2 cờ | 41,5 | **73** | 34,5 | **0,36** | 0,55 | **0,44** |
| L01 | B0 | 51 | 12 | 9 | 0,81 | 0,85 | 0,83 |
| L01 | + T2-L1 (EXP-079 v3) | — | — | — | 0,79 | 0,77 | 0,78 |
| L01 | + vùng cùng lớp | — | — | — | 0,75 | 0,68 | 0,71 |
| L01 | ẩn box bị 2 cờ | 49 | 12 | 11 | 0,80 | 0,82 | 0,81 |
| E2 (chỉ RF) | B0 | 10 | 19 | 17 | 0,35 | 0,37 | 0,36 |
| E2 (chỉ RF) | ẩn box bị 2 cờ | 10 | 18 | 17 | 0,36 | 0,37 | 0,36 |

![EXP-079 v3](figs/exp079_v3.png)

### 3.2 Gợi ý lớp theo bảng (box trúng vết) — F1 theo lớp
| Bộ | scratch: bảng · mọi box = scratch | crushed: bảng · scratch | deposit: bảng |
|---|---|---|---|
| pilot | **0,77** · 0,65 | **0,54** · 0 | 0,39 |
| L01 | 0,88 · **0,94** | 0,53 · 0 | 0 (nhầm 3 box) |
| E2 | 0,73 · **1,00** | 0 (nhầm 4) | 0 (nhầm 4) |
→ Chỉ có ích ở pilot (có nhiều crushed). Ở L01 / E2 bảng gắn nhầm scratch sang crushed / deposit, vì ngưỡng trong bảng đo **vết ↔ nền**, chưa đo **lớp ↔ lớp trên box máy**.

![EXP-081](figs/exp081_so_sanh.png)
![EXP-081 ảnh](figs/exp081_anh.png)

### 3.3 Cờ bắt box rác — P · R · F1
| Cờ | pilot | L01 | E2 |
|---|---|---|---|
| không thấy vết (T2-S15) | **1,00** · 0,13 · 0,23 | không bật | không bật |
| mốc / bụi (T2-S16) | **0,93** · 0,10 · 0,18 | 0 (cờ nhầm 2 box đúng) | 0 |
| gộp 2 cờ | **0,97** · 0,23 · 0,37 | 0 | 0 |

## 4. Phát hiện chính
1. **P thấp do luật gộp.** U2 = GPT ∪ RF, bỏ box chồng IoMin ≥ 0,5, giữ box GPT khi chồng. Box chỉ GPT: P 0,11 (Q4) – 0,31 (pilot), chiếm phần lớn; box cả hai cùng chỉ: P 0,50–0,65.
   ![TP FP theo nguồn](figs/exp078_tp_fp_nguon.png)
2. **Bảng đặc tính chỉ có 1 / 84 dòng đang chạy** (T2-G2 gộp vết dài), và dòng đó trái thói quen người vẽ (T2-13).
   ![bảng vs pipeline](figs/bang_vs_pipeline.png)
3. **Ngưỡng trong bảng đo trong box chuyên gia (vết ↔ nền)** nên tách vết khỏi nền thì được (2 cờ trên pilot), tách lớp và tách box đúng / sai thì chưa.
4. **Luật lọc pixel làm mất vết** (EXP-079 v1 / v3, gom vùng). Đã dừng theo QĐ 238.
   ![T2-L1 qua các bộ](figs/t2l1_qua_cac_bo.png)
5. **L01 không dùng làm số thật.** Nhãn do người sửa từ nháp máy (xoá 10 · sửa hình 16 · thêm chỉ 3) nên F1 0,83 nghiêng theo máy. Năng lực thật của máy: F1 0,23–0,41 trên các bộ vẽ độc lập.
6. **Rủi ro chưa kiểm:** `gop_u2` chỉ duyệt các ảnh có trong kết quả GPT, nên ảnh mà GPT không trả về có thể mất box RF.
7. **Ràng buộc pipeline B0** (`stage1_nhap.yaml`): GPT prompt v23 1 lượt · RF ngưỡng điểm 0,3, tối đa 7 box / ảnh, IoMin 0,5 · gộp U2 · giữ box có tâm trong dải cáp giãn 8 px · gộp vết dài 0,5 sợi · không gán lớp, không mask.

## 5. Quyết định · sai sót · hồ sơ trong phiên
- **QĐ 238:** dừng hướng luật pixel lọc box → viết README nghiệm thu B0 ([nguồn](../../source/20261111_andy_aln_qd238_dung_luat_pixel_nghiem_thu_b0.md)).
- **QĐ 239:** áp bảng đặc tính vào B0 ngay, EXP-081 chạy trước, README sau ([nguồn](../../source/20261111_andy_aln_qd239_ap_bang_tieu_chuan_vao_b0.md)).
- **CA-044:** không áp bảng đặc tính như Andy yêu cầu, lần quần đo / hỏi / đổi hướng.
- Thí nghiệm: EXP-079 v0.3 · EXP-080 v0.1 DRAFT · EXP-081 v0.1. Sổ cái SC-20261111-06 / 07 / 08 / 09. 0 USD, không gọi GPT, không train, không đụng E3.

## 6. Kế hoạch tiếp theo (đề xuất — mỗi việc ghi "gỡ lỗi nào trên B0", theo CA-043)
| Thứ tự | Mã | Việc | Gỡ lỗi nào trên B0 | Dữ liệu | Đo | Ước | Cần Andy |
|---|---|---|---|---|---|---|---|
| **1** | ALN-252 | **EXP-082 luật gộp mới:** (a) U2 hiện tại · (b) chỉ RF · (c) cả hai + chỉ RF, bỏ box chỉ GPT · (d) xếp hạng: cả hai → chỉ RF → chỉ GPT, cắt theo số box / ảnh. Kèm kiểm rủi ro `gop_u2` mất box RF | FP do box chỉ GPT (60–67 % box xoá) | pilot OOF 2 lượt + Q4 3 lượt (đều có GPT) · L01 tham khảo | TP / FP / FN · P / R / F1 @0,3 · thao tác / ảnh · vết mất | ½ ngày · 0 USD | Duyệt README (hoặc "làm ngay" như QĐ 237 / 239) |
| 2 | ALN-253 | **Gộp vết dài theo cách người vẽ:** thử khe 0 / 0,25 / 0,5 sợi | Box lệch đáp án vì gộp ngược T2-13 | pilot + Q4 | P / R / F1 @0,3 và 0,5 | ½ ngày | Duyệt README |
| 3 | ALN-254 | **2 cờ T2-S15 + T2-S16 → "xếp cuối"** trong `stage1_lo.py` (không xoá); kiểm thêm trên Q4 | Box rác nền trơn / mốc | Q4 + pilot | P cờ ≥ 0,9 và mất vết = 0 | ½ ngày | Andy "ok" đưa vào vận hành |
| 4 | ALN-255 | **Gợi ý lớp đo trên box máy:** mặc định scratch; đo đặc trưng tách crushed ↔ scratch ↔ deposit trên **box máy** trúng vết | Công gán lớp (5,8 thao tác / ảnh L01) | pilot (26 crushed · 7 deposit / lượt) + Hydro | F1 theo lớp so với "mọi box = scratch" | 1 ngày | Duyệt README |
| 5 | ALN-030 | **Nghiệm thu EXP-080 trên E3, một lần**, sau khi 1–4 chọn xong cấu hình | — | gold E3 20 ảnh / 60 vết | P / R / F1 · TP / FP / FN · thao tác (§5 mới) | ½ ngày | Duyệt §5 mới + README |
| 6 | ALN-256 | Dọn hồ sơ: đăng ký 5 test mồ côi (EXP-068…072) ở AIMS §6 · sinh lại Excel tiêu chuẩn | — | — | check_docs 0 lỗi mới | 15 phút | — |
Không chạy trên E2 các biến thể có GPT vì E2 chưa có kết quả GPT; gọi GPT là tốn tiền (QĐ 201), Andy quyết.

## 7. Chờ Andy
1. Cho chạy **ALN-252 (luật gộp mới)**: duyệt README, hoặc "làm ngay".
2. Duyệt §5 mới của EXP-080 (P / R / F1 + thao tác).
3. Xoá `Andy1011/` (2 test hỏng) · commit / push (chưa push 3 commit + toàn bộ phiên 36).
4. Từ trước: RPT-037 §0.5 (luật A–D · bỏ 4 phiếu ALN-251 · GPT E2) · ALN-250.

## 9. Sau phiên 36 (12/11): kết quả EXP-082…091 và phân tích vì sao tích hợp GPT + RF + Claude chưa tốt
### 9.1 Kết quả (F1 @IoU 0,3 trừ khi ghi khác)
| EXP | Thử gì | Kết quả |
|---|---|---|
| [082](../../../../experiments/ALN-EXP-082_20261112_LUAT_GOP_GPT_RF/README.md) | Luật gộp GPT + RF | **Chỉ RF tốt nhất**: pilot 0,43 · Q4 0,28; thao tác −18 % / −26 % |
| [083](../../../../experiments/ALN-EXP-083_20261112_GACH_CO_BOX_GPT/README.md) | Gạch / gắn cờ box GPT bằng RF + 2 cờ bảng | = B0 — KHÔNG ĐẠT |
| [084](../../../../experiments/ALN-EXP-084_20261112_DO_PIXEL_BE_MAT_PILOT/README.md) | Claude dò pixel cả ảnh bằng bảng | 0,04 — KHÔNG ĐẠT |
| [085](../../../../experiments/ALN-EXP-085_20261112_CLAUDE_NHIN_ANH_LO_NHO/README.md) | Claude tự nhìn ảnh | 0,26 (chỉ RF 0,63) — KHÔNG ĐẠT |
| [086](../../../../experiments/ALN-EXP-086_20261112_CLAUDE_NHIN_ANH_AP_DAC_TINH/README.md) | Claude nhìn + bảng | 0,13 — KHÔNG ĐẠT |
| [087](../../../../experiments/ALN-EXP-087_20261112_LUAT_CHINH_ANH_MOI/README.md) | Luật chỉnh, ảnh mới | 0 — KHÔNG ĐẠT |
| [088](../../../../experiments/ALN-EXP-088_20261112_CLAUDE_DUYET_BOX_GPT/README.md) | Claude duyệt box GPT | B0 0,19 → 0,22 — ĐẠT tín hiệu |
| [089](../../../../experiments/ALN-EXP-089_20261112_CLAUDE_DUYET_BOX_RF/README.md) | Claude duyệt box chỉ RF | 0,39 → 0,44; thao tác 5,4 → 3,6 — ĐẠT tín hiệu |
| [090](../../../../experiments/ALN-EXP-090_20261112_GPT_RF_CLAUDE_CUNG_LUC/README.md) | GPT + RF + Claude cùng lúc | 0,17 < B0 0,21 — KHÔNG ĐẠT |
| [091](../../../../experiments/ALN-EXP-091_20261112_GPT_RF_CLAUDE_HYDRO/README.md) | Như 090, trên Hydro | @0,5: 0,13 = B0 — KHÔNG ĐẠT |

### 9.2 Vì sao tích hợp chưa tốt — 4 nguyên nhân
1. **Gộp có giảm FN (đúng như Andy nói), nhưng FP tăng nhiều hơn.** Gold E3 ([EXP-027](../../../../experiments/ALN-EXP-027_20261103_STAGE0_GOLD_E3/README.md)), P / R / F1: chỉ GPT 0,33 / 0,37 / 0,35 · chỉ RF 0,23 / 0,42 / 0,30 · gộp 0,24 / **0,52** / 0,32.
2. **Hậu xử lý B0 chặn vết RF đã thấy — nguyên nhân lớn nhất.** [EXP-046A](../../../../experiments/ALN-EXP-046_20261108_GOP_U2_VA_GOP_XIEN/README.md), số vết còn @IoU 0,3: pilot RF thô 72 / 76 → cuối 42 (mất 43 %) · Q4 54 / 55 → 21 (mất 60 %). Bước làm mất: NMS IoMin ("box to chứa box nhỏ = trùng"), gate cả ảnh (top-1 < 0,3 thì bỏ hết RF ảnh đó), top-7, U2 IoMin. Bản sửa EXP-046B (B3 = NMS + U2 dùng IoU) trên Q4: thao tác 4,19 → 3,34 / ảnh, P 0,16 → 0,23, R 0,39 → 0,45 — chưa đưa vào vì R tâm giảm do bước gộp vết dài nối các box lồng nhau.
3. **Dữ liệu / cách chấm.** [EXP-045](../../../../experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/README.md): 22 % box máy bị tính "xoá" thật ra là vết thật chưa vẽ (box GPT 30 %) → FP bị thổi phồng. EXP-085…091 mỗi lô chỉ 5 ảnh → kết quả đảo chiều giữa các lô. Hydro (EXP-091) dùng model p23 đã tinh chỉnh trên LineVue + gate cả ảnh → RF gần như không ra box.
4. **Code chấm khớp:** B0 ra đúng số EXP-078 ở EXP-082 / 083 / 088. Lỗi Claude tự nhận: luật 9 "box ôm sát" gạch nhầm box to (EXP-090) · ngưỡng 0,25 sợi áp nhầm cho bề ngang vạch (EXP-086) · chọn nhầm ảnh P17 (không thuộc bộ chấm).

### 9.3 Việc làm ngay (QĐ 250)
EXP-092 gỡ chặn hậu xử lý trên pilot + Q4 (dự đoán đã lưu, 0 USD): NMS / U2 dùng IoU thay IoMin · bỏ gate cả ảnh · bỏ / giữ top-7 · bỏ / giữ gộp vết dài; có / không GPT. Không sửa `configs/stage1_nhap.yaml` (đổi vận hành cần QĐ riêng). Chi tiết: [README EXP-092](../../../../experiments/ALN-EXP-092_20261112_GO_CHAN_HAU_XU_LY/README.md).

**Kết quả EXP-092 (IoU 0,3, V0):**
| Biến thể | pilot P · R · F1 · thao tác / ảnh | Q4 P · R · F1 · thao tác / ảnh |
|---|---|---|
| a B0 hiện hành | 0,33 · 0,55 · 0,41 · 4,63 | 0,16 · 0,39 · 0,23 · 4,19 |
| c B3 (NMS + U2 IoU, GPT + RF) | 0,38 · 0,52 · **0,44** · 4,04 | 0,23 · 0,45 · **0,30** · 3,34 |
| h B3 chỉ RF | **0,44** · 0,42 · 0,43 · **3,39** | **0,27** · 0,38 · **0,32** · **2,59** |
| e gỡ 3 chặn (+ bỏ gate cả ảnh, bỏ gộp dài) | 0,22 · **0,65** · 0,33 · 8,15 | 0,12 · **0,57** · 0,19 · 8,19 |
| f gỡ 4 chặn (+ bỏ top-7) | 0,03 · **0,96** · 0,07 · 91,2 | 0,02 · **0,98** · 0,03 · 103,1 |
![EXP-092](../../../../experiments/ALN-EXP-092_20261112_GO_CHAN_HAU_XU_LY/figs/so_sanh.png)
- **Logic Andy đúng:** RF thô đã thấy 96–98 % vết; gỡ chặn thì FN giảm mạnh. Nhưng FP tăng nhanh hơn (f: ~100 box / ảnh).
- **Chặn đáng gỡ ngay: "chứa = trùng" (IoMin → IoU).** c tăng F1 cả 2 bộ; h giảm thao tác 27–38 %.
- **Gate cả ảnh, top-7, gộp dài đang làm bộ lọc rác thô** → chỉ gỡ khi có bộ lọc rác tốt đặt sau (Claude duyệt EXP-089 bớt 45 % FP; ALN-209).

### 9.4 Tổng hợp tới 12/11 — kết quả nào tốt nhất (Andy hỏi)
![tổng hợp](figs/tong_hop_tot_nhat.png)

**A. So trên 2 bộ lớn (pilot 23 ảnh / 76 vết + Q4 30 ảnh / 55 vết, IoU 0,3, EXP-092) — số tin được nhất:**
| Hạng | Cách | pilot P · R · F1 · thao tác / ảnh | Q4 P · R · F1 · thao tác / ảnh | Khi dùng |
|---|---|---|---|---|
| **1** | **B3 chỉ RF** | 0,44 · 0,42 · 0,43 · **3,39** | 0,27 · 0,38 · **0,32** · **2,59** | Ít công người nhất (−27 % / −38 % so B0), không tốn GPT |
| **2** | **B3, GPT + RF** | 0,38 · 0,52 · **0,44** · 4,04 | 0,23 · 0,45 · 0,30 · 3,34 | Muốn bắt nhiều vết hơn (R cao hơn) |
| 3 | Chỉ RF (luật B0) | 0,39 · 0,49 · 0,43 · 3,80 | 0,22 · 0,38 · 0,28 · 3,10 | — |
| 4 | B0 hiện hành (GPT ∪ RF) | 0,33 · 0,55 · 0,41 · 4,63 | 0,16 · 0,39 · 0,23 · 4,19 | Đường cơ sở |
B3 = NMS + U2 dùng IoU thay IoMin (bỏ luật "chứa = trùng"). RF ở đây là p23_hydro1_s0 đã train trên pilot → dùng từ lô 2 trở đi; lô đầu (cold start) vẫn cần GPT zero-shot.

**B. Thử trên lô nhỏ 5 ảnh — chỉ là tín hiệu, không chọn được:**
| Cách | Kết quả | Kết luận |
|---|---|---|
| Claude duyệt box (EXP-088 / 089 / 090 / 093) | Tốt ở 088 / 089 (FP −45 %), xấu ở 090 / 093 (F1 giảm, gạch nhầm vết trên sợi tối) | Không ổn định → dừng |
| Claude tự tìm vết (EXP-084…087) | F1 0–0,26 | Không dùng |
| Luật pixel / gom vùng / cờ bảng (EXP-079 / 081 / 083) | Lợi nhỏ hoặc hại | Không dùng; 2 cờ T2-S15 / S16 chỉ giúp ở pilot |
| Gỡ hết chặn (EXP-092 e / f) | R tới 0,96–0,98 nhưng ~10–100 box / ảnh | Chỉ khi có bộ lọc rác tốt |

**Đề xuất:** đổi nháp sang **B3 chỉ RF** (cần QĐ đổi `stage1_nhap.yaml`), rồi nghiệm thu **một lần trên E3** (pilot / Q4 đã dùng nhiều lần).

## 10. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v1.2 | 2026-11-12 | §9 phân tích sau phiên 36 (QĐ 250) + Word · §9.4 tổng hợp kết quả tốt nhất (EXP-082…093) |
| v1.1 | 2026-11-12 | Thêm §1b "kết quả nào khả thi" + xuất Word `ALN-RPT-038_TONG_KET_PHIEN36.docx` (Andy "báo cáo file word") |
| v1.0 | 2026-11-11 | Tạo theo Andy "viết tôi báo cáo tổng kết hôm nay chi tiết Việt và Anh, đề xuất kế hoạch chi tiết tiếp theo, và end" |
