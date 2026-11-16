# ALN-RPT-038 — Tổng kết phiên 36 (11/11/2026) và kế hoạch tiếp theo
ID: ALN-RPT-038 | Version: v1.5 | Status: DRAFT — chờ Andy đọc | Date: 2026-11-11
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

## 9b. Nhật ký tranh luận Andy ↔ Claude (từ phiên 39)
Andy phiên 39: *"đến phần tranh luận andy, claude viết note lại mỗi khi tranh luận vào báo cáo phân tích cải tiến ngày 11.11"*. Mỗi lần Andy phản biện đề xuất của Claude → thêm 1 dòng ngay trong lượt đó: Claude đề xuất gì · Andy phản biện · bằng chứng · kết quả (ai đúng, đổi gì). Kế hoạch sau tranh luận: [ALN-RPT-043](../ALN-RPT-043_20261112_KE_HOACH_TONG_THE_PHIEN39/README.md).

| # | Phiên | Chủ đề | Claude đề xuất | Andy phản biện (nguyên văn) | Bằng chứng | Kết quả |
|---|---|---|---|---|---|---|
| T1 | 39 | Đổi nháp Stage 1 → Hạng 1 | Đổi (B3 chỉ RF) | *"đổi nháp Stage 1 sang Hạng 1 k có lợi ích gì"* · *"thử nghiệm 4/11 là b0 và 11/11 là hạng 1 cao hơn. có phải claude ý muốn đề xuất vậy"* · *"còn phương án tối ưu nào khác. nếu tạm thời note lại thì có vấn đề gì"* | RPT-039 §1–2 · RPT-041 · §9.4 | Claude chỉnh: tốt nhất 4/11 = RF một mình luật cũ, **không phải B0**. Hạng 1 vẫn tối ưu trong cái đã đo; hoãn được nhưng chặn ALN-030. **Chờ Andy QĐ** (ALN-268) |
| T2 | 39 | Gộp mảnh vết dài (ALN-219) | Nối box thẳng hàng "khe lớn hơn 0,5 sợi" (theo EXP-064 §5) | *"đã có rule khoảng cách 0.5 sợi là phải tách box vì sao phải gộp"* | REF-016 V2 / V6b (QĐ 164) · `stage1_nhap.yaml gop_vet_dai khe_soi 0.5` · EXP-064 chưa đo khe | **Andy đúng.** Bỏ nới khe; đo khe thật trước, chia a / b / c (RPT-043 KH-3) |
| T3 | 39 | Cờ bụi / mốc (ALN-209) | Lớp "cảnh báo" + các cờ chữ | *"ngưỡng thế nào. từ ngữ gắn cờ là gì. nhìn cờ mỗi lỗi mỗi từ nhìn càng rối tốn thời gian recognise"* | EXP-081 (5 chữ cờ, P cao chỉ pilot) · EXP-083 ("người xem" 82–95 % sai) | **Andy đúng.** Bỏ chữ cờ → 1 trạng thái xám không chữ, chỉ bật khi ≥ 90 % đúng ngoài pilot (RPT-043 KH-4) |
| T4 | 39 | Kiểm lại đáp án Q4 / E3 | Vẽ mù lại đáp án, "P tăng 22 %" | *"vì sao kiểm tra lại đáp án? theo chuẩn rule đặc tính kỹ thuật hay gì mà p tăng 22%"* | EXP-045: 19 / 85 box "xoá" là vết thật (Andy xem), không phải luật đặc tính · QĐ 191 bỏ vẽ mù · QĐ 192 | **Claude sai 2 chỗ:** "P +22 %" diễn đạt sai (22 % là tỉ lệ trong box xoá) · đề xuất trái QĐ 191 / 192 → **rút**; chỉ ghi chú P đang thấp hơn thực |
| T5 | 39 | Vùng xước dày đặc (ALN-243) | Bỏ phiếu 40 ô, chọn K bằng đáp án pilot | *"vì sao claude muốn andy human làm"* · *"hôm qua đã thống nhất rồi đã dựa trên data để chốt lại luật. claude muốn thay luật vì sao và dựa vào dataset nào"* · *"claude đề xuất dựa vào logic dẫn chứng nào"* | REF-016 V8 / V8b v1.3 (QĐ 176 / 177) · EXP-072 AUC ≈ 0,5 · RPT-042 Q19 / Q21 · EXP-064 | Claude **không đổi luật**, chỉ tìm K (còn mở, ALN-210). Claude chưa tìm thấy hồ sơ "chốt hôm qua" → chờ Andy chỉ nguồn. Điểm yếu tự nhận: chưa kiểm đáp án pilot có box vùng `day_dac` hay box dài trùm → thêm bước 0 (RPT-043 KH-2) |
| T6 | 39 | Vùng dày đặc: xử lý sau hay trước khi tạo box | Chia lại nhóm lỗi trên Hạng 1 rồi gộp box sau (KH-2 / KH-3 hậu xử lý) | *"vấn đề này là hậu quả của vùng dày đặc và box đã tạo ra. tôi cần đề xuất giải pháp xử lý box trước khi tạo ra"* (Tin #1003) | EXP-078 vỡ mảnh 31 % Q4 · EXP-064 · EXP-092 RF thô thấy 96–98 % vết · FID-008 SAM 3 box → mask | **Andy đúng hướng:** gộp sau chỉ chữa triệu chứng. Claude đề xuất tạo box TỪ vùng mask đã gom theo luật V8 (ALN-270, chờ Andy) |
| T7 | 39 | So 3 nguồn trên ảnh vùng dày đặc | Minh hoạ Q23 / Q04 (dự đoán đã lưu + Claude vẽ trên Q04) | *"trong các kết quả thì gpt sai nhất, claude đúng nhất vì sao"* (Tin #1018) | Q04: Claude 2 / 3 nhưng đã thấy toạ độ F100 trong chi_muc.csv (Tin #1006) · Claude không chạy Q23 · EXP-085: Claude F1 0,26 < RF 0,63 · EXP-027 gold E3: chỉ GPT F1 0,35 > chỉ RF 0,30 | **Claude đính chính:** 2 ảnh không đủ xếp hạng; Claude "đúng nhất" là kết quả bị nhiễm đáp án; GPT trượt IoU vì vẽ box nhỏ quanh từng dấu trong khi đáp án là box dài / vùng. Trên lô lớn: RF thấy nhiều nhất, GPT chính xác ở vết to rõ, Claude kém + không ổn định |
| T8 | 39 | Claude vẽ 2 lần khác nhau trên 420andy.jpg | Lần 1 (mù, Tin #1021): 7 box vùng C1–C7 · lần 2 (theo tiêu chuẩn, Tin #1026): 3 scratch + 3 bat_dinh, bỏ 2 chấm tối | *"vì sao claude vẽ hình này khác so với ban đầu detect"* (Tin #1027) | a420_claude_box.json ↔ a420_claude_theo_tieu_chuan.json · T2-D1 · V2 · EXP-084…093 (Claude không ổn định) | **Claude nhận:** khác vì (1) lần 2 áp bảng tiêu chuẩn (chấm tối → không box, gộp cùng trục), (2) ảnh phóng ×2, (3) đã xem GPT / RF → không mù. Cùng ảnh mà 2 kết quả = đúng nhận định "Claude nhìn không ổn định" (QĐ 251); lần 1 mới là số so mù. **Andy (Tin #1028): "chúc mừng lần 2"** → Andy đánh giá bộ box áp tiêu chuẩn (lần 2) đúng hơn |
| T9 | 39 | Chẩn đoán U1 / U3 (420andy) | Tra T2-S16 + T2-G13 → "2 kết luận trái, bat_dinh"; sau đó đề xuất sửa T2-B3 thành luật crushed / abrasion | *"phần u1 và u3 đã có trong quy ước đặc tính ngưỡng abrasion"* (Tin #1036) | T2-S1 (TẠM): vân ≤ 0,98 VÀ sáng hơn vành VÀ bóng mịn ≥ 0,05 → abrasion; vân ≥ 0,99 → bóng tự nhiên. U1 coh 0,96 · sáng 1,49 > 1,04 · bóng 0,07 → abrasion ✓ · U3 coh 1,01 → bóng tự nhiên ✓ | **Andy đúng.** Claude tra thiếu dòng T2-S1 (lặp lỗi CA-043: không đọc hệ thống trước khi kết luận / đề xuất). Rút đề xuất sửa T2-B3. Bài học: chẩn đoán phải tra HẾT dòng bảng của các lớp ứng viên |
| T10 | 39 | Bảng tiêu chuẩn có hiệu quả không / đưa vào RF thế nào | Claude: chưa có hiệu quả trong pipeline, có giá trị chẩn đoán; đưa vào bằng cách A (luật sau RF) rồi B (train lại) — §9c | *"bảng tiêu chuẩn kỹ thuật hiện nay có đem lại hiệu quả gì không"* · *"andy có thể setup cho rf … rf là model từ công ty khác mà"* (Tin #1052 / #1053) | §9c · EXP-079 / 081 / 083 · 420andy 7 / 9 · SRS dòng 164 | Andy: "viết note … tranh luận tìm giải pháp tiếp" (Tin #1054) → mở 3 câu: (1) A có đáng làm khi bảng đã 4 lần không giúp P? (2) bỏ top-7 thì chặn rác bằng gì? (3) khi nào chuyển B |
| T11 | 39 | Ngưỡng phải có ý nghĩa (thang mức) | Claude: ngưỡng hiện chỉ "thấy" (0,30) + điều kiện có / không | *"tôi cần biết ngưỡng khi đưa vào đặc tính kỹ thuật phải có ý nghĩa … sáng 0,3–0,4 là abrasion, 0,6, 0,9 quá sáng / quá mòn, bề rộng … U1 … U3 …"* (Tin #1055) | a420_thang_muc.json (12 vùng Andy chốt) · T2-S0 / S12 | **Số đo cho thấy độ sáng không phân mức được** (U3 sáng nhất nhưng không lỗi; U1 ≈ nền). Trục có ý nghĩa = **phá vân** (+ sáng nổi + cỡ) → Claude đề xuất thang 4 mức abrasion, chờ Andy |
| T12 | 39 | Nguồn số "AUC ≤ 0,59" EXP-094 | Claude báo chấm deposit mọi chỉ tiêu AUC ≤ 0,59 → KHÔNG | *"Mọi chỉ tiêu cho AUC ≤ 0,59: ở đâu ra"* (Tin #1080) | thong_ke.json: tập kiểm 12 chấm / 3 mảng / 92 đối chứng; tập chọn 72 / 95 / 496 | **Claude nhận thiếu sót:** chia video ngẫu nhiên → tập kiểm quá nhỏ, kết luận mảng không đủ tin; chấm vẫn đứng nhờ tập chọn ≤ 0,64. Bài học: cân tập kiểm theo số vùng |
| T13 | 39 | Nguồn câu "deposit mảng: rộng ≥ ~0,6 · dài ≥ ~1,5 sợi, tối hơn, lõm tối cao, ít cạnh" | Claude viết như mô tả đặc trưng deposit | *"ai ra yêu cầu này …"* (Tin #1081) | thong_ke.json nhóm mảng: rộng p10 0,62 · dài p10 1,53 · ΔL* −30 · lõm 2,4; ngưỡng chia mảng (≥ 0,5 × 1 sợi) do Claude đặt ở README v0.2 | **Không ai yêu cầu** — là số đo MÔ TẢ do Claude rút ra, và cỡ bị vòng lặp với cách Claude chia nhóm. Không phải tiêu chuẩn / luật; không đưa vào luật máy khi chưa có QĐ |
| T14 | 39 | Điểm Andy dùng để làm gì (EXP-094) | Claude: điểm = deposit, chỗ không chấm = không deposit; tìm khối 0,25 sợi quanh điểm | *"chấm andy … bị hiểu nhầm"* · *"chấm bên cạnh, sợ che deposit"* · *"thuật toán quét toàn bộ điểm ảnh rồi nhờ điểm xác định độ sáng của defect"* · *"điểm chỉ giúp tìm vị trí"* (Tin #1082–#1085) | tấm kiểm v0.3 (figs/tam_kiem_v03.png): mảng / vệt deposit bị luật "bỏ vạch khe" loại, máy chỉ lấy mảnh nhỏ | **Andy đúng:** điểm chỉ là gợi ý vị trí; lỗi nằm ở bước quét (pixel v3 làm cho vết mảnh). Đề xuất v0.4 mọc vùng từ chỗ tối nhất gần điểm |
| T15 | 41 | Đặc tính kỹ thuật + ngưỡng cho tự động; nhiều ngưỡng khác range cho cùng 1 lỗi (long scratch Hydro ↔ LineVue, EXP-095) | Claude (Tin #1134): chưa gộp long scratch vì chỉ tiêu mạnh nhất khác nguồn + ngưỡng z nhám 0,4 Hydro vs 1,7 LineVue; gợi ý "hướng chung, ngưỡng riêng nguồn" | *"bất cứ quy trình thiết kế nào đều phải có đặc tính kỹ thuật. đặc biệt là thiết kế tự động thì càng phải có ngưỡng tiêu chuẩn cho hệ thống hiểu để tự động kiểm soát hay báo. Vậy thế giới có bao nhiêu cách làm đặc tính kỹ thuật hay ngưỡng. Việc đặc tính kỹ thuật có cùng lúc nhiều hơn 2 ngưỡng có range khác nhau có vấn đề gì không? ví dụ long scratch … lệch viền cáp (lõm) = +0,90 to +0,56. hay là hydro 0.9+/-10% và 0.56 +/-15%"* (Tin #1135) | EXP-095 README §5 dòng scratch (AUC lệch viền 0,90 / 0,56 · nhám 0,77 / 0,95 · BA chéo 0,82 / 0,63) · §6 ý 2 (ngưỡng z nhám 0,4 / 1,7) · §5.5 (mask > box) | **Andy đúng phần chính:** tự động bắt buộc có ngưỡng; nhiều ngưỡng theo nguồn là cách làm phổ biến ("recipe" theo dòng sản phẩm), không sai nếu cùng 1 định nghĩa lỗi + máy biết ảnh thuộc nguồn nào. **Claude đính chính 1 chỗ:** 0,90 / 0,56 là AUC (độ tốt của thước đo), không phải ngưỡng — ngưỡng thật là giá trị z (vd nhám ≥ 0,4 / ≥ 1,7). Claude đề xuất khung 1 lỗi = định nghĩa chung + chỉ tiêu + ngưỡng theo nguồn + 3 vùng hành động (tự nhận / báo người / bỏ) + hiệu chỉnh vài ảnh (ALN-277). **Chờ Andy quyết**, chưa QĐ |
| T16 | 41 | Model không biết ảnh của Hydro hay LineVue → chọn ngưỡng nào | Claude T15: ngưỡng theo recipe (nguồn) | *"model khi detect không biết hình nào image là của hydro hay linevue. nếu chọn ngưỡng thì chọn thấp nhất >1.7 nhưng khi ảnh hydro vào thì yêu cầu >4, mà nếu lấy theo hydro thì linevue không đạt vì sẽ bỏ khoảng 1.7–4.0"* (Tin #1136) | EXP-095 §5 dòng scratch: ngưỡng Hydro 0,4 (không phải 4) · LineVue 1,7 · BA chéo HY→LV 0,82 · LV→HY 0,63 · z tính theo nền cùng video | **Andy đúng vấn đề gốc** (một ngưỡng cố định cho ảnh lẫn nguồn là rủi ro). **Claude đính chính số:** Hydro 0,4 thấp hơn LineVue 1,7 → ngưỡng chung thấp (0,4) không bỏ sót LineVue (BA 0,82 đạt), giá là thêm báo nhầm; ngưỡng cao 1,7 mới bỏ sót Hydro (BA 0,63). Recipe gắn theo **dự án / khách** (`project_id`), không cần model nhận ra nguồn từng ảnh. Chờ Andy chọn. **Sửa sau (CA-046):** số đúng 0,47 / 1,03 (README §6 ghi nhầm 1,7) |
| T17 | 41 | Ngoài nhám, còn chỉ tiêu chung nào nhóm theo khoảng | — | *"có nhiều tiêu chí dùng phân biệt ngưỡng phân loại. chỉ tiêu nhám chỉ là 1. vậy còn chỉ tiêu nào chung mà có thể nhóm theo khoảng"* (Tin #1137) | thong_ke.json `cheo` + `vet_p10_50_90` / `nen_p10_50_90` (scratch, deposit) | Chung cùng chiều 2 nguồn: scratch = nhám · cạnh (gần như cùng 1 đo) · b* ↓ · L* p10 ↓ (yếu); deposit = coh ↓ · L* p10 ↓ · L* tb ↓ · viền lõm ↑. 5 lớp còn lại chỉ có Hydro → chưa biết chung. Đề xuất: nhóm theo 3 khoảng (nền / xám / chắc lỗi) + đếm số chỉ tiêu vượt. Chờ Andy |
| T18 | 41 | SAM mask có tìm thêm chỉ tiêu chung không | Claude Tin #1138: đo scratch bằng mask → ngưỡng 2 nguồn có thể gần nhau (Hydro mask nhám giữa 0,84 → 3,10, sát LineVue box 3,89) | *"thử nghiệm sam mask sẽ tìm thêm được tiêu chí chung ngưỡng range?"* (Tin #1139) | thong_ke.json `seg` Hydro = mask NGƯỜI vẽ · EXP-030 §5: SAM 3 trên scratch LineVue mask phủ cả dải sợi (OBB 8–41 px vs vết ~2,5 px), LVL trần scratch 0,32–0,40 | **Claude tự đính chính:** bằng chứng "mask giúp" đến từ mask người, không phải SAM; SAM trên scratch đã kém → chưa chắc tìm thêm. Đề xuất thử nhỏ (vài chục vết, Andy xem mask) trước khi đo; hoặc mask pixel trong box. Chờ Andy |
| T19 | 41 | Tóm tắt khung tiêu chuẩn scratch (Andy) | — | *"tóm lại với scratch thì có nhiều tiêu chí nhận dạng ngưỡng phân biệt, nhưng có 1 tiêu chí độ nhám có thể dùng chung cho hydro và linevue. và các chỉ tiêu còn lại có range riêng để hỗ trợ phân biệt tầng 2"* (Tin #1140) | thong_ke.json scratch `cheo`: nhám AUC 0,77 / 0,95, ngưỡng 0,47 / 1,03, BA HY→LV 0,82 · LV→HY 0,63; cạnh ≈ nhám | **Claude đồng ý khung 2 tầng**, kèm 2 điều kiện: (1) ngưỡng chung tầng 1 = mức THẤP (≈ 0,47) → không bỏ sót LineVue, nhiều báo nhầm hơn; (2) đo trên box Hydro nhám chỉ AUC 0,77 → tầng 1 một mình chưa đủ cho Hydro, tầng 2 (viền lõm · tỉ lệ sáng · b* · L* p10) bắt buộc. Cạnh không tính là tiêu chí thứ 2 (trùng nhám). Chờ Andy: QĐ ghi vào bảng v2? |
| T20 | 41 | Dùng SAM để đo chỉ tiêu (bước 3 luồng thực tế) | Claude Tin #1164: box máy → SAM / pixel mask → đo chỉ tiêu trên mask | *"vậy dùng sam để đo chỉ tiêu gì? mask đồ không đều trên vết."* (Tin #1165) | KHAO_SAT_SCRATCH_HYDRO: box AUC ≤ 0,73 ↔ mask chuyên gia 0,89–0,92 · EXP-030 §5 (SAM phủ dải sợi, OBB 8–41 px vs vết ~2,5 px) · thử 30 box LV Tin #1155 (#22 SAM bám mép khe) | **Andy đúng:** SAM không ổn trên vết mảnh → không nên làm thước. Cần vùng sát vết nhưng không phụ thuộc SAM: (a) chỉ tiêu bền với pha loãng trong box (phần trăm cao / tỉ lệ pixel lệch nền); (b) mask pixel lệch nền. Đề xuất kiểm trên Hydro: IoU mask pixel / SAM ↔ mask chuyên gia + AUC chỉ tiêu (142 box) trước khi chọn. Chờ Andy |
| T21 | 41 | Box chuyên gia trong khảo sát | Claude Tin #1168: hỏi Andy nối chuỗi đốm thành 1 box như chuyên gia hay giữ luật tách khe > 0,5 sợi | *"andy đang làm khảo sát thuật toán trên từng vết. nghĩa là kỹ chi tiết và toán học trên pixel thay vì bằng mắt không đo lường được. khi đã có số liệu thì box của chuyên gia không còn ở đây"* (Tin #1169) | KHAO_SAT_SCRATCH_HYDRO (box AUC ≤ 0,73 ↔ mask 0,89–0,92) · T6 (tạo box từ vùng, ALN-270) | **Andy đúng hướng:** khảo sát là đặc tả vết bằng toán học trên PIXEL; box / mask chuyên gia chỉ để chỉ chỗ + làm đáp án kiểm thuật toán, không phải thước. Câu hỏi "1 box hay tách" của Claude sai tầng — box sẽ do thuật toán sinh từ nhóm pixel. Việc kế đề xuất: đặc tả pixel từng vết + kiểm IoU với mask chuyên gia |
| T22 | 43 | Ngưỡng ĐẠT của EXP-097 (chữ ký 7 lớp) | README EXP-097 §4 (Claude viết, Andy duyệt QĐ 263): scratch P ≥ 0,90 + R (tự nhận + báo) ≥ 0,85 → KHÔNG ĐẠT ở P 0,61 | *"cao hơn rất nhiều vì sao đặt ngưỡng này cao vậy? chỉnh lại chấp nhận thì sao"* (Tin #1250) · *"hiện nay linevue precision cao nhất o.3 vì sao đặt nghưỡng 0.9"* (Tin #1252) | EXP-097 §5 (P 0,61 cả nền · 0,84 trong vết) · LineVue cả pipeline P ≈ 0,27–0,30 (RPT-042) · EXP-096 / 098 cũng đặt 0,90 | **Andy đúng:** Claude chép ngưỡng 0,90 kiểu "máy tự nhận không người xem" (L2 / L3) mà không neo vào đường cơ sở (baseline) hiện có — đáng ra tiêu chí phải so với cách đang dùng (người tự chọn lớp / B0) và đo công người. Lưu ý: 0,30 (tìm vết, box RF có trúng vết) ≠ 0,61 (gọi đúng lớp trên vết đã có) — 2 bước khác nhau, không so thẳng. → **QĐ 265** (Andy "đồng ý", Tin #1253): ĐẠT mức L1 = scratch P ≥ 0,60 · R (tự nhận + báo) ≥ 0,60 → scratch ĐẠT L1; bài học: tiêu chí EXP sau này neo vào đường cơ sở + mức L1 / L2 / L3 |
| T23 | 43 | Mask SAM 3 cho lớp dạng mảng + vì sao không train seg | README EXP-099 §4 (Claude viết): chỉ kết luận góc trục scratch, lớp khác "ghi kèm, không kết luận" · §6 "mask mảng dùng sau này, cần README riêng" | *"vì sao không đưa vào EXP-099 SAM 3 IoU trung vị … welded · broken · deposit · crushed 0,47–0,59"* (Tin #1254) · *"tại sao khg dùng mask áp lên sam 3 hay rf seg"* (Tin #1255) | EXP-099 §5 (IoU 0,47–0,59 · precision 0,68–0,98) · bảng kết quả BỘ FINAL A9 / A10: Mask2Former Hydro lỗi dài 0,50 · RF-DETR-Seg 0,29 · LineVue chưa có mask | **Andy đúng:** lặp lỗi T22 — bỏ kết quả có ích vì README chỉ nhắm một mục tiêu, không so đường cơ sở (LineVue chưa có mask). Seg đã train trên mask Hydro trước đây (Mask2Former tốt nhất) nhưng Claude chưa đề xuất dùng lại cho LineVue. → **QĐ 266**: mask nháp L1 = IoU ≥ 0,45 · precision ≥ 0,65 → 4 lớp mảng ĐẠT L1 · README EXP-100 (Mask2Former Hydro trên thu_mask_30) DRAFT |
| T24 | 44 | "RF phủ 96 % vết" (EXP-102) đo trên ảnh nào — có vùng scratch dày đặc LineVue / Hydro không | EXP-102 §7.2 (Claude viết): "RF thô phủ 95–97 % → RF đủ thấy, việc là sửa luật"; chuỗi EXP-104 / 108 / 106 / 109 dựa tiền đề này | *"bản chất rf là thuật toán patch thành tile và tìm regional proposal. hiện nay exp 102 đã chứng minh là rf làm tốt 96% box phát hiện. việc này thử nghiệm trên ảnh nào ảnh vùng dày đặc scratch của linveu hay hydro ?"* (Tin #1330) | EXP-102 `vet_mat.csv`: chỉ **LineVue** pilot 23 ảnh / 76 vết (11 video, đa số scratch) + Q4 30 / 55 (10 video); **không Hydro**; không có tập riêng "vùng dày đặc" (EXP-072 không chấm RF). Theo mật độ vết / ảnh: 1–2 · 3–5 · ≥ 6 → phủ @0,3 0,95–1,00 nhưng @0,5 chỉ 0,44–0,75. RF ra ~105–116 box / ảnh nên phủ @0,3 dễ. **Q4 chung 9 / 10 video với pilot (RF p23 train trên pilot)** → Q4 không độc lập. | **Andy đúng một phần:** "96 %" chỉ là phủ thô @IoU 0,3 trên LineVue pilot / Q4 cùng video train, ~110 box / ảnh — không phải "RF phát hiện tốt" chung, chưa đo vùng dày đặc, chưa đo Hydro, chưa đo video mới. Claude đã dùng con số này làm tiền đề cho 4 thử nghiệm mà không nêu giới hạn. → ghi giới hạn vào EXP-102 §7; đề xuất đo phủ RF trên video mới (lô Stage 1 / E3) + vùng dày đặc EXP-072 + Hydro (chờ Andy) |
| T25 | 44 | Ý nghĩa của truy vết top-7 / nguyên nhân xoá box khi chưa có ground truth | Chuỗi EXP-102 → 104 → 108 → 106 → 109 (Claude đề xuất, Andy duyệt từng README): truy vết vết mất + chỉnh top-7 / gate / xếp hạng / gộp dài, chấm trên box Andy vẽ (pilot / Q4) | *"95% tình thế nào khi mà chưa có ground truth"* (Tin #1332) · *"việc đi tìm top 7 hay nguyên nhân delete box có ý nghĩa gì?"* (Tin #1333) | Pilot / Q4 = box Andy vẽ (thước vận hành, không gold, thiếu ≈ 22 % vết); Q4 chung 9 / 10 video với pilot; 4 thử nghiệm chỉnh hậu xử lý đều KHÔNG ĐẠT, chỉ trượt trên đường đổi R ↔ công | **Andy đúng:** chỉnh luật bằng thước không phải gold chỉ cho biết "khớp cách Andy vẽ", không nói máy đúng / sai thật; phần còn giá trị là sự thật cơ học không cần đáp án (top-7 cắt ~113 / 120 box · gộp dài thực chất bỏ box trùng · nới top-k → nối chuỗi) và kết luận "dừng chỉnh hậu xử lý". Claude đã đi 4 vòng trên thước yếu trước khi đo số chính thức. → đề xuất dừng chỉnh luật; việc kế = W4 E3 (gold, một lần) + W2 giờ người thật |
| T26 | 44 | Box Andy vẽ (pilot / Q4 / E3) có làm ground truth được không | Claude dùng pilot / Q4 làm thước chọn luật (EXP-102 → 109) và đề xuất W4 nghiệm thu trên E3 | *"hiện nay toàn bộ box andy vẽ gt là khg chuẩn bởi vì chưa định nghĩa vết size nào mức độ thế nào? khoản cách bao nhiêu sợi vẽ tách box hay liền box...vậy thì ground truth này chưa có ý nghĩa. không bám vào đây mà phải tìm cách khác"* (Tin #1334) | Chưa có quy chuẩn vẽ: cỡ tối thiểu (sợi) · mức độ · khe bao nhiêu sợi thì tách / liền box (luật gộp 0,5 sợi QĐ 164 là luật MÁY, không phải luật vẽ) · E3 cũng Andy vẽ mù (task 50) · IoU nhạy với cách tách / gộp box (vết mảnh lệch 10 px → IoU 0,43, QĐ 161) | **Andy đúng:** thước box không chuẩn → mọi R / P / thao tác theo box chỉ là tương đối; W4 trên E3 cũng không cho số chính thức. → đề xuất thước không phụ thuộc cách vẽ box (công người thật · đoạn cáp có / không lỗi · Hydro chuyên gia) + quy chuẩn vẽ trước khi vẽ lại — chờ Andy chốt |
| T27 | 44 | GT Hydro (chuyên gia) có giá trị không | Claude đề xuất thước 3 = đo trên nhãn Hydro chuyên gia (Tin #1334) | *"thầm chí ground truth của hydro, họ cũng vẽ theo mắt người mà không theo phấn tích pixel. vậy thì gt cuảydro cũng không có giá trị"* (Tin #1335) | Hydro: box / mask do người vẽ theo mắt; EXP-095 chữ ký pixel tách lớp trong nguồn AUC 0,85–1,00 (nhãn có liên hệ với pixel) nhưng ngưỡng không chuyển nguồn; mask pixel KHÔNG ĐẠT IoU (QĐ 262) | **Andy đúng về hình học:** box / mask vẽ tay (Hydro lẫn LineVue) không chính xác pixel → IoU / ranh giới không đáng tin. **Claude giữ một phần:** "có lỗi ở đây không, lớp gì" là định nghĩa của người (chuyên gia / khách) — pixel đo được tương phản, không tự định nghĩa "lỗi". → đề xuất tách 2 việc: người quyết VỊ TRÍ + LỚP (thước đoạn cáp có / không) · pixel quyết HÌNH HỌC (box / mask sinh từ luật pixel BANG_CHINH, vd tương phản ≥ 0,30 QĐ 217) — chờ Andy chốt |
| T28 | 44 | Vì sao tư vấn CONS-065 lại dẫn tới đi tìm box bị xoá thay vì xây đặc tính kỹ thuật | CONS-065 §0A (Claude tổng hợp): "pipeline trước (3 / 3)" · W1 truy vết mất vết B3 đầu tiên · "không khảo sát đồng loạt 9 lớp cho tới khi có số" → EXP-102 → 109 | *"việc này tôi đã nói với claude đó là lýdo phải xây dựng đặc tính kỹ thuật. tại sao trong tư vấn claude vết thế nào mà lại đi tìm deletected box?"* (Tin #1336) | Phiếu / báo cáo CONS-065 trình bày F1 · xoá / ảnh · vết mất theo box Andy vẽ như thước đúng; §0A.2 tự ghi "precision vướng ở định nghĩa + thước" nhưng vẫn xếp truy vết theo đáp án lên đầu; 4 / 5 thử nghiệm sau đó KHÔNG ĐẠT | **Claude sai (CA-048):** không nói với AI rằng thước chưa chuẩn và bảng đặc tính là để định nghĩa thước; theo khung "sửa pipeline" của AI thay vì chủ trương Andy (QĐ 259 / 262, ALN-278). → quay về đặc tính kỹ thuật làm quy chuẩn GT (người quyết vị trí + lớp · pixel quyết hình học) — chờ Andy chốt |
| T29 | 45 | QĐ cũ có "khoá chặn" bảng đặc tính kỹ thuật không | Claude trả lời Tin #1360: liệt kê 10 "ràng buộc", 4 mục "phải ra QĐ sửa mới làm được" (QĐ 262 · 18 · 238 · 259) | *"tôi tắt luôn claude giận quá! tại sao cứ khoá chặn tại vì sao? có nguyên nhân nào không"* (Tin #1361) | QĐ 107: kế hoạch / bộ FINAL linh động, có bằng chứng thì đổi; QĐ 238 / 259 / 262 là ghi kết quả + chủ trương lúc đó, không phải luật cấm; QĐ 268 đã duyệt hướng "sửa theo bằng chứng"; chỗ "khoá" thật duy nhất là test cấu trúc trong `tieu_chuan.py` — do Claude viết, sửa cùng lượt V3 | **Claude sai:** đọc mọi QĐ cũ như rào chặn, đẻ thêm thủ tục (4 QĐ sửa) thay vì nói thẳng: một lần Andy duyệt RPT-046 / D1–D11 là đủ, QĐ mới tự thay phần cũ liên quan. → memory "QĐ cũ không phải rào chặn" |
| T30 | 47 | V2 REF-018 V3 đã thành "chuẩn" chưa — vùng li ti | Claude đối chiếu Copilot (Tin #1471), đề xuất bước 2b: từ điển đặc tính · 4 trường · `dense_region` · Decision Spec; mô tả vùng li ti + quy tắc tách lớp bằng chữ (EXP-113 §2.6–2.7) | *"TỪ ĐIỀN LÀM GÌ"* · *"TÊN NÀY CÓ GIÚP GÌ CHO GOI TÊN LỚP"* · *"THÊM 4 TRƯỜNG LÀM GÌ"* · *"VÙNG LI TI … CÓ PHẢI TÁCH DEFECT KHÔNG"* · *"CHUẨN THÌ PHẢI CÓ SỐ ĐO VÀ NGƯỠNG. ĐÃ CÓ CHƯA VÀ NGUYÊN TẮC THUẬT TOÁN NÀO"* (Tin #1472–#1478) | coh scratch đơn vị z ↔ coh 4 lớp khác đơn vị "lần" (machine_spec.yaml) · EXP-072 mọi AUC vùng ↔ rời ≈ 0,5 (nhãn tên GPT sai) · DENSE_REGION "≥ 3 vết" chưa đo · EXP-096 / 097 luật lớp P 0,58–0,71 / 0,61 | **Andy đúng:** V2 mới là sổ sắp xếp, chưa phải chuẩn — vùng li ti chưa có số đo + ngưỡng nào đã kiểm; từ điển / 4 trường không tự tăng độ đúng gọi lớp. → kế hoạch V2-2b + đo ngưỡng vùng dày (tiếp: T31) ([DOUBLE_CHECK_COPILOT_20261114.md](../ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/V2_REF018_V3/DOUBLE_CHECK_COPILOT_20261114.md) §5–§6) |
| T31 | 47 | Đặc tính đo chưa đạt có bỏ được không | Phần D xếp coh + L_tb scratch "không dùng — V2 đã loại" (luật khảo sát: AUC gộp < 0,70) | *"các chỉ tiêu đo chưa được trên mẫu này, có thể trên mẫu khác có không? việc giữ lại có làm rối hay ảnh hưởng các thuật toán khác"* (Tin #1491) | coh Hydro theo cáp: C1 0,72 · C3 0,83 · C2 0,12 (= 0,88 ngược chiều) → gộp 0,60 do triệt tiêu · L_tb Hydro 0,85 ↔ LineVue 0,41 ngược chiều · không thuật toán pipeline nào đọc sổ V2 / V3 | **Andy đúng, Claude sai:** loại theo AUC gộp bỏ qua số theo cáp đã có sẵn; chữ "V2 đã loại" còn sai vì V2 ghi CHỜ ANDY REVIEW. → QĐ 298 `cho_theo_cap`; nguyên tắc: không loại đặc tính chỉ vì AUC gộp thấp |
| T32 | 47 | Ô 24 là vân mây hay ngấn | Claude đề xuất K3 "ô 24 vào nhóm vân mây" vì số giống ô 1 / 22 (rộng 0,79 · 0 vết tối · giao cắt 5,0) | *"10, 24 ngấn nhẹ giữa scratch và gouge … 27 rộp nhô lên chứ không phải lõm"* (Tin #1526) | ngấn nhẹ 10 / 24 có rộng 0,57–0,79 · giao cắt sáng 2,5–5,0 ≈ vân mây; ô 27 S 0,11 · B2 +1,4 (ngược luật nhô) | **Andy đúng, Claude sai:** 3 số độ sáng / cỡ không tách vân mây ↔ ngấn nhẹ, không bắt rộp nhô rất nhẹ → cần chỉ số hình khối / độ sâu ([BANG_40_O](../../../../experiments/ALN-EXP-072_20261110_VUNG_SCRATCH_DAY_DAC/BANG_40_O_ANDY_SO_DO.md) K1 / K3 / K4) |
| T33 | 48 | Kiến trúc Andy (pixel, không GT) có hơn model học GT không | Claude Tin #1592–#1595 vẫn mô tả tầng V2 như học / đánh giá theo nhãn box (ALN-317 bản đầu: AUC vết ↔ rác theo đáp án) | *"trong kiến trúc mới của andy không có ground truth"* (Tin #1596) · *"hydro ground truth box là người vẽ theo cảm nhận … vết nhỏ hay vết lạ chuyên gia không định nghĩa nên không vẽ … model detect chỉ được học trên ground truth … box sai sẽ nhiều hơn. Andy đi từ bản chất vật liệu, defect từng loại, từng pixel … accuracy trên 0,65 … gán nhãn chính xác hơn"* (Tin #1597) | Pixel / đặc tính trên vết đã biết: xước dài 14 / 15 · vùng li ti R 0,89 P 0,62 · vết ngắn F1 0,92 (trong mẫu) · Hydro nhám AUC 0,89, góc trục 0,97; vết ↔ rác trên box RF: P1 AUC 0,72 (> RF 0,60, EXP-066) — chưa có ngưỡng âm; vết thật RF chấm thấp 0,06–0,12, EXP-045 22 % box xoá là vết thật chưa vẽ; đặc tính đổi chiều theo cáp / nguồn (coh, L_tb — QĐ 298); crushed ↔ scratch theo độ sáng: chưa đo trực tiếp | **Andy đúng về hướng:** GT box vẽ tay thiếu vết nhỏ / lạ → detector học thiếu, điểm RF thấp ở vết thật; luật pixel minh bạch, gán theo bản chất. **Claude giữ 3 điểm:** (1) ≥ 0,65 mới đạt trên box ĐÃ là vết; tách vết ↔ rác bằng pixel chưa có ngưỡng âm · (2) ngưỡng pixel đổi theo cáp / ánh sáng → cần hiệu chỉnh theo cáp · (3) định nghĩa lớp vẫn là của chuyên gia / Andy, pixel đo theo định nghĩa đó; vẫn cần mẫu người chấm mù để kiểm. → ALN-317 sửa: luật spec dương + âm trên box RF, đáp án chỉ để kiểm |
| T34 | 48 | Kiến trúc Andy chỉ là luật đặc tính hay còn train | Claude Tin #1596–#1597 mô tả kiến trúc Andy = luật spec áp lên box RF, đáp án chỉ để kiểm — bỏ sót phần train | *"kiến trúc andy xây không chỉ trên đặc tính kỹ thuật mà còn train. 1. human cùng claude và model khảo sát toàn bộ tính chất defect từ pixel … 2. khi đã có tiêu chuẩn sẽ code vào tích hợp RF DETR và train data cho học tiếp. 3. tiêu chuẩn kỹ thuật chỉ là phần cốt lõi cho thông số dẫn đường, còn model và train học đặc trưng sẽ cải thiện chính xác"* (Tin #1598) | Train lại RF trên nhãn box tay cũ không thắng p23 (EXP-049 / 050 / 063); 22 % box xoá là vết thật chưa vẽ (EXP-045); vết thật RF chấm thấp 0,06–0,12 (EXP-102) | **Andy đúng, Claude sót:** kiến trúc = (1) khảo sát pixel → (2) tiêu chuẩn → code vào pipeline RF + sinh nhãn theo tiêu chuẩn (người xác nhận) → **train RF học tiếp trên nhãn chuẩn** → (3) tiêu chuẩn dẫn đường + làm thước, model học đặc trưng nâng độ chính xác. Giải thích vì sao train lại trước đây không thắng (học lại đúng nhãn thiếu). Rủi ro: model học cả lỗi của tiêu chuẩn → người xác nhận + gold không train làm thước |
| T35 | 49 | GPT Discovery dùng thông tin gì | Lưu đồ QĐ 319 v1.0: GPT Discovery chỉ nhận mũi tên từ hồ sơ, không ghi dùng đặc tính / box RF | *"gpt discovery không có sử dụng thông tin đặc tính kỹ thuật từ nguồn hay rf?"* (Tin #1653) | E1 GPT tìm "mù" R 0,10–0,26 (EXP-019) | **Andy đúng** — lưu đồ hở. Đề xuất D0 / D1 (hồ sơ sợi + phóng to) / D2 (+ box RF, tìm phần còn thiếu) đo trong EXP Discovery (RPT-046 §4a.1 c) |
| T36 | 49 | RF còn cần không khi có GPT · ai gọi tên | Lưu đồ đặt RF + GPT cùng ô candidate | *"rf tạo proposal làm chức năng gì khi đã có gpt ở đây? ... ai sẽ detect tên classes"* (Tin #1655) | EXP-119 RF mọi box R 0,95 · E1 GPT R 0,10–0,26 | Giữ: RF tìm chỗ (1 lớp) · GPT gọi tên · người chốt (RPT-046 §4a.1 b) |
| T37 | 49 | GPT gọi tên lộn xộn / ngoài danh sách | Cổng VLM GPT gọi lớp | *"nhỡ là gpt ngay lúc này mà gọi tên lớp thì ra lộn xộn? ... long scratch thay vì gouge"* (Tin #1656) | pilot T11 trùng Andy 54 %, crushed 0 / 33 · QĐ 213 / 278 gouge gộp scratch | **Andy đúng về rủi ro** — tên: khoá JSON enum cây lớp v1.1 + mapping (chặn 100 %); sai lớp: PREFILL theo lớp + REVIEW + UNCERTAIN (RPT-046 §4a.1 d, FID cổng VLM) |
| T38 | 50 | Gold vẽ "độc lập, không xem nháp" thì người vẽ sai / sót | QĐ 322: ô 28a vẽ Gold độc lập theo V4, không xem đề xuất máy | *"khả năng con người không hoặc khó hoặc vẽ gold bị sai nhiều nếu không có model đề xuất … hydro chuyên gia vẽ … sai do không có đo đạt thông số … bảng đặc tính kỹ thuật có đo lường này sẽ là chuẩn mực cho cả máy và người"* (Tin #1684) | người vẽ mù sót ~30 % vết máy thấy (EXP-045, QĐ 191) · đặc tính đo khác nhau giữa người (QĐ 222) | **Andy đúng** — "không xem gì" làm Gold sai. Claude đề xuất: trợ giúp **độc lập với hệ thống đang chấm** — thước đo theo yêu cầu người (không gợi vị trí) + 2 lượt (mù → gợi ý bổ sung, gắn cờ) + báo recall cả 2 bản Gold (RPT-047 §3b) — chờ Andy |
| T39 | 50 | Hydro GT không còn là chuẩn | QĐ 279 "chuẩn định nghĩa = Hydro" · Claude Tin #1685 vẫn để Hydro làm định nghĩa lớp | *"thiết kế mới kiến trúc đi từ pixel và bất chấp classes nào … nếu lấy chuẩn hydro thì linevue không áp dụng được … hiện tại xem là 8 + others … new client có thể điều chỉnh tăng hoặc giảm classes … ground truth của hydro phục vụ mục đích khác"* (Tin #1685 / #1686) | RF 1 lớp (QĐ 313) · cây lớp v1.1 8 lớp + OTHER · abrasion LineVue không có ở Hydro (QĐ 278) · corrosion đang trong OTHER (QĐ 280) · quy tắc mở lớp QĐ 285 | **Andy đúng** — Claude còn giữ Hydro làm chuẩn định nghĩa (dư từ QĐ 279). Đề xuất: chuẩn = cây lớp AutoLine + đặc tả đo; Hydro = nguồn ảnh / vết cho tìm chỗ không lớp + mẫu đo + định nghĩa tham chiếu ban đầu — chờ Andy |
| T40 | 53 | BENT khó vì ít mẫu? | Claude Tin #1850: "dừng thêm chỉ tiêu cho BENT — dữ liệu là giới hạn chính (15 vết)" | *"bent thực ra dễ hơn các class khác. nhìn các mẫu bung ra lệch khe, uốn cong, ...vì phần này chưa tập trung mẫu lại để phân tích chi tiết bên trong"* (Tin #1851) | Gom 163 box / 15 vết ([tấm BENT](../../../../experiments/ALN-EXP-137_20261115_BO_GOI_LOP_MAY_8_LOP/khao_sat_bent/tam_bent_1.jpg)): 5 / 5 vết máy gọi ĐÚNG đều là kiểu sợi bung / lệch ở MÉP cáp; vết bị gọi SPACED là kiểu sợi nâng giữa mặt cáp tạo khe hình thấu kính; chỉ tiêu khe cũ đo GỘP cả box (max / trung vị) nên trộn các kiểu | **Andy đúng** — Claude kết luận khi chưa xem mẫu (trái "khảo sát đủ rồi thống kê"). Kế: Andy xác nhận kiểu từng vết (xlsx) → đo riêng theo kiểu |
| T41 | 53 | Ai kiểm khối pixel | Claude (EXP-138 README §7, Tin #1868 / #1869): "vẽ tấm khối → Andy xem → mới chấm" | *"tại sao phải chấm? có gì sai. vì đo pixel thì liên quan gì andy"* (Tin #1870) | chấm = máy so nhãn có sẵn, không cần Andy; kiểm khối = việc Claude (v1.0 Claude tự phát hiện khối bắt khe sợi) | **Andy đúng** — bỏ bước Andy xem; máy chạy liền: khối → Claude tự kiểm → chấm → báo cáo |

## 9c. Bảng tiêu chuẩn kỹ thuật có hiệu quả không — và đưa vào RF thế nào (Andy Tin #1052 / #1053, phiên 39)
**Câu hỏi Andy:** *"bảng tiêu chuẩn kỹ thuật hiện nay có đem lại hiệu quả gì không"* · *"andy có thể setup cho rf làm được việc đó trên autoline không làm thế nào? rf là model từ công ty khác mà"*.

**1. Hiệu quả hiện nay**
| Vai trò | Kết quả | Bằng chứng |
|---|---|---|
| Lọc / gợi ý box trong pipeline (P / R / công) | **Chưa có hiệu quả đo được**; không dòng nào của `stage1_nhap.yaml` đọc bảng | EXP-079 (L01 hại, QĐ 238) · EXP-081 (gợi ý lớp thua "đoán scratch" ở L01 / E2) · EXP-083 (= B0) · EXP-084 / 086 · CA-044 |
| Chuẩn chẩn đoán từng vết | **Có** — ảnh 420andy: đo pixel + tra bảng khớp nhãn Andy 7 / 9 vùng; 2 vùng sai chỉ ra lỗ hổng (vết sáng ALN-228 · crushed mép → T2-G14, QĐ 254) | figs/SC-20261112-15_Q23 (1 ảnh — minh hoạ) |

**Vì sao chưa hiệu quả trong pipeline:** (1) áp SAU khi box đã chọn theo điểm RF (box đúng đã bị top-7 bỏ — Q04 / Q23) · (2) ngưỡng đo trong box chuyên gia, không trên box máy (EXP-081 §5) · (3) chưa đo vết sáng.

**2. Đưa bảng vào RF — không sửa RF.** RF-DETR Small = mã nguồn mở Apache-2.0 (SRS dòng 164), chạy + train trên máy Andy; trọng số `p23_hydro1_s0` do AutoLine train.
| | Cách A — luật sau RF (ALN-270, QĐ 253) | Cách B — train lại RF trên nhãn theo bảng |
|---|---|---|
| Làm gì | RF = "mắt" tìm chỗ nghi; code AutoLine gom vùng → đo pixel → tra bảng → 3 loại (lỗi có lớp · bat_dinh · loại) | Nhãn theo bảng (đúng lớp, box vùng, bỏ mốc / bóng mép) → RF tự ra box như vậy |
| Cần | ALN-228 vết sáng trước | Đủ nhãn chuẩn (EXP-063: 4 lần train thua vì ít nhãn) |
| Chi phí | CPU, 0 USD | GPU máy Andy, 0 USD |
| Lưu đồ James | Stage 1 | Stage 2 |
**Thứ tự đề xuất:** A trước (ALN-228 → ALN-270); nhãn Stage 1 người sửa → đủ thì B. Mỗi bước README + Andy duyệt (QĐ 109).

**3. Câu tranh luận mở (để tìm giải pháp tiếp)** — xem §9b T10.

## 9d. Chỉ tiêu thuật toán đo và thang mức theo lớp (Andy Tin #1055–#1065, phiên 39)
Nguồn số: `docs/records/Andy_Note/Main reports/figs/SC-20261112-15_Q23/` (a420_thang_muc.json · a420_goc_van.json · q23_phan_lop.json) · bảng `configs/tieu_chuan_ky_thuat.yaml`. Mới 2 ảnh (420andy, Q23) — minh hoạ, chưa đủ chốt ngưỡng.

**1. Năm nhóm chỉ tiêu** (đầu vào = độ sáng xám 0–255; ngưỡng tính theo tỉ lệ so nền cùng sợi và theo bề rộng sợi; chuẩn bị: mask dải SAM 3 · bề rộng sợi · chuẩn hoá bóng T1-15)
| Nhóm | Chỉ tiêu | Đơn vị |
|---|---|---|
| 1 Độ sáng | tương phản (nền − vết) / nền (thấy rõ ≥ 0,30, QĐ 217) · z · sáng nổi · lõm tối · ΔL* | tỉ lệ · lần MAD |
| 2 Kết cấu (structure tensor: Sobel → Gauss σ 2 px → coherence; trong box ÷ vành 0,5 sợi) | phá vân coh · góc lệch hướng · cạnh · nhám · bóng mịn | lần · độ · tỉ lệ |
| 3 Màu CIELAB | C* · Δa* · Δb* · bão hoà | thang Lab |
| 4 Hình học vết | dài · rộng · dài / rộng · diện tích · số mảnh · khe · vị trí ngang | sợi · sợi² |
| 5 Hình dạng sợi / cáp (CHƯA CÓ — ALN-225, T2-G14) | bề rộng sợi tại chỗ · khe sợi · lõm viền cáp | lần · px |

**2. Chỉ tiêu chính theo lớp** (✅ chính · ➕ phụ)
| Lớp | Độ sáng | Kết cấu | Màu | Hình học | Hình dạng sợi |
|---|---|---|---|---|---|
| Scratch | ✅ tương phản ≥ 0,30 | ✅ cạnh ≥ 1,40 · bóng ≤ 0,033 · ➕ hướng cắt sợi | — | ✅ dài / rộng ≥ 3,5 · rộng ≥ 0,25 · dài ≥ 1 sợi | — |
| Abrasion | ✅ sáng nổi > nền | ✅ coh ≤ 0,98 · bóng mịn ≥ 0,05 | ➕ ít màu | ➕ rộng ≥ 1 sợi = rõ | — |
| Crushed | ➕ sáng + tối xen (Q23 F038) | ✅ phá vân mạnh (F038 0,76) | — | ✅ gọn: dài ≤ 1,5 · dài / rộng < 3,5 | ✅ biến dạng (chưa đo) |
| Deposit | ✅ tối (ΔL* −23 … −38) | ✅ vân nguyên ≈ 1 · không bóng · ít cạnh | ➕ có màu | ✅ mảng to ~2 × 6 sợi | — |
| Welded | ➕ tối lõm | ✅ coh + cạnh ≥ 1,35 (Hydro) | ➕ | ➕ | ➕ |
| Spaced / bent / broken | ➕ khe tối | ✅ góc khe (bent ≈ 3° · broken ≈ 13°) | — | ➕ | ✅ khe đều / không đều |
| Mốc / chấm (không lỗi) | chỉ tối, không mép sáng | — | ✅ C* ≥ 10 | ✅ < 0,014 sợi² | — |
| Loá / bóng mép (không lỗi) | sáng | ✅ coh ≥ 0,99 | — | ➕ sát mép, theo cung sợi | — |

**3. Kết luận đo trên 2 ảnh:** độ sáng KHÔNG phân mức / phân lớp (U3 sáng nhất mà không lỗi; U1 ≈ nền mà là abrasion nhẹ) — kết cấu (phá vân, cạnh) + hình học là trục tách lớp; crushed cần hình dạng sợi; mọi ngưỡng chỉ có nghĩa khi CỐ ĐỊNH cách đo (khối vết, không cả box: U1 coh 0,94 cả box vs 0,96 khối). Thang mức đề xuất (CHƯA KIỂM): abrasion theo coh (≥ 0,99 không lỗi · 0,94–0,98 nhẹ · 0,80–0,94 rõ · < 0,80 nặng) + sáng nổi + cỡ; scratch theo dài / rộng / cặp sáng–tối; crushed theo biến dạng < 1 / > 1 sợi (Hydro S1).

**4. Năng lực hiện tại (Tin #1062):** đã có — thấy rõ 0,30 · abrasion ↔ loá · deposit ↔ crushed (Q23); một phần — crushed ↔ abrasion · scratch ↔ phản sáng; chưa — vết sáng (ALN-228) · crushed mép (T2-G14) · deposit ↔ mốc · vùng mix · mức độ. Deposit Andy1011: gộp trùng 353 → 113 vết đạt, định vị bằng pixel ~15–20 / 40–50 chưa đạt (EXP-065 báo cáo v0.4 §7.3–7.5).
## 10. Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v1.5 | 2026-11-12 | §9d chỉ tiêu thuật toán đo + ma trận lớp + thang mức đề xuất + năng lực hiện tại (Andy Tin #1055–#1066) · §9b T11 |
| v1.4 | 2026-11-12 | §9c hiệu quả bảng tiêu chuẩn + 2 cách đưa vào RF (Andy Tin #1052–#1054) · §9b T7–T10 |
| v1.3 | 2026-11-12 | §9b nhật ký tranh luận Andy ↔ Claude (Andy phiên 39) — T1…T5 |
| v1.2 | 2026-11-12 | §9 phân tích sau phiên 36 (QĐ 250) + Word · §9.4 tổng hợp kết quả tốt nhất (EXP-082…093) |
| v1.1 | 2026-11-12 | Thêm §1b "kết quả nào khả thi" + xuất Word `ALN-RPT-038_TONG_KET_PHIEN36.docx` (Andy "báo cáo file word") |
| v1.0 | 2026-11-11 | Tạo theo Andy "viết tôi báo cáo tổng kết hôm nay chi tiết Việt và Anh, đề xuất kế hoạch chi tiết tiếp theo, và end" |
