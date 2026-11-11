# ALN-RPT-037 — Kế hoạch chuẩn cải tiến nháp AutoLine: mục đích · khó khăn hiện tại · giải pháp đã thử / đang đề nghị · đặc tính kỹ thuật hỗ trợ model
ID: ALN-RPT-037 | Version: v0.9 | Status: APPROVED — QĐ 234 / 235 (kế hoạch); §0 v0.8 (kế hoạch triển khai ngay, tổng hợp phiên 35) chờ Andy duyệt | Date: 2026-11-11
Truy vết: SRS-CS-004 · SRS-S1-004 · QĐ 107 / 119 / 131 / 154 / 161 / 164 / 192 / 201 / 209 / 222 / 225 / 227 / 233 · bước pipeline 2 + 8 · [ALN-RPT-035](../ALN-RPT-035_20261109_TONG_KET_CAI_TIEN_NHAP/README.md) · [ALN-RPT-036](../ALN-RPT-036_20261109_DINH_NGHIA_LOI_VAO_MODEL/README.md) · [ALN-CONS-064](../../consultations/ALN-CONS-064_20261109_CONSULTATION_REPORT_TU_VAN_SAU_EXP064.md) · [EXP-067 §0.1](../../../../experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA/README.md)
Người viết: Claude · Người đọc: Andy · Mọi số trích từ EXP / RPT / CONS đã có (không đo mới), ghi nguồn từng dòng; số chưa có ghi "CHƯA ĐO".

## 0. KẾ HOẠCH TRIỂN KHAI NGAY — tổng hợp phiên 35 (v0.8, 11/11) · đọc phần này trước
Andy: *"viết tổng hợp kế hoạch triển khai ngay. rà lại toàn bộ báo cáo từ đầu phiên tới giờ, các tranh luận, kế hoạch đang làm dở dang, đặc tính kỹ thuật, bảng thông số … kế hoạch chi tiết làm ngay, có trình tự ưu tiên trước sau"*.
**Luật mọi việc (CA-043):** mỗi việc ghi 1 dòng **gỡ lỗi nào trên đầu ra B0 + đo trên B0**; Andy không gán / chấm / điền phiếu (QĐ 192); trả kết quả bằng hình + bảng P / R / F1 @IoU (memory).

### 0.1 Đã có (kết quả phiên 35)
| Hạng mục | Kết quả | Nguồn |
|---|---|---|
| **Chẩn đoán máy B0** | Pilot P 0,33 · R 0,55 · F1 0,41 · Q4 P 0,16 · R 0,39 · F1 0,23 @IoU 0,3 · người xoá 67–73 % công · FN 45–61 % · **box chỉ-GPT P 0,11–0,31, gây 60–67 % box xoá** · vỡ mảnh long scratch Q4 28 % · B0 chưa lớp, chưa mask (đúng thiết kế phần A, QĐ 131) | [EXP-078 báo cáo v1.1 + Word](../../../../experiments/ALN-EXP-078_20261110_BANG_LOI_MODEL_THEO_LOP/BAO_CAO_THU_NGHIEM.md) |
| **Lý do box sai** | GPT không định nghĩa / ngưỡng / luật loại → khoanh mốc, chấm đen, bụi, xước nhẹ, loá, khe, mép · vùng dày đặc cắt vụn · B0 chỉ lọc hình học · RF xếp hạng kém | EXP-078 §6 · EXP-045 · EXP-062 |
| **Bảng thông số kỹ thuật** | `tieu_chuan_ky_thuat.yaml` 83 dòng → Excel REF-018 · **3 cột mới** tiêu chuẩn Hydro / LineVue / tổng hợp (11 dòng có số) | `tc_3_cot.py` |
| Bề mặt chuẩn (nền) | **T2-S0 cả 2 bộ** (Hydro EXP-077: nhám 1,03 · chấm 0,33 / sợi²; chấm nền 2 bộ cùng 8 px; ngưỡng cỡ phải theo px) | EXP-077 |
| Đo vết khối v3 + thẻ 5 lớp | scratch CHUNG cạnh + nhám · deposit chưa có đặc tính chung | EXP-067 / 069 · `the_lop/` |
| Cặp dễ nhầm (Hydro) | bent ↔ broken 0,92 (có khe) · spaced ↔ bent 0,84 · welded ↔ deposit 0,90 | EXP-070 §4d · 071 · 075 |
| Quyết định | QĐ 232 (073 v0.4) · 233 (077) · 234 (RPT-037) · 235 (hiệu chỉnh pilot + E2, E3 để nghiệm thu) · 236 (078) | PROJECT_STATUS |

### 0.2 Đã chốt qua tranh luận
1. Đặc tính kỹ thuật = **bộ kiểm / lọc / gộp đứng quanh GPT + RF**, không phải máy dò độc lập (chạy cả ảnh không box còn kém).
2. 3 tầng khi ảnh đi qua: **nền bình thường → bỏ** · **khớp lớp → box + lớp** · **không khớp → "other" + cờ** (other cần QĐ sửa QĐ 18).
3. Chuẩn tổng hợp: **cùng luật, đo tương đối nền từng bộ**; cỡ chấm theo **px** (không theo sợi).
4. Không chấm gold bây giờ; **E3 để dành nghiệm thu chính thức** (QĐ 235).
5. **Bỏ T5 gán lặp** + **không giao phiếu cho Andy** (QĐ 192, CA-043).
6. Thước pilot / Q4 **không có spaced** → chưa đo được bỏ sót spaced trên LineVue.

### 0.3 Dở dang — xử lý thế nào
| Việc dở | Trạng thái | Xử lý trong kế hoạch |
|---|---|---|
| EXP-073 v0.5 deposit ↔ mốc (DRAFT §2c) | chưa duyệt | **gộp vào P1** (luật chấm theo px) — không chạy riêng |
| EXP-076 cờ tiêu chuẩn → P / R / F1 (DRAFT) | chưa duyệt + chưa QĐ luật A–D | thay bằng **P1** (đo trực tiếp) + P5 tổng hợp |
| EXP-078 lượt 2 E2 | **chưa có đầu ra GPT / RF trên E2** | P4: RF chạy máy (GPU, 0 USD); **GPT E2 cần gọi API (tốn tiền) → Andy quyết**, chưa có thì báo phần RF |
| 4 phiếu chấm giao Andy (068 · 070 · 072 · 073) | chờ Andy đồng ý bỏ | **bỏ** (QĐ 192) — chờ 1 chữ "ok" |
| Gộp mảnh ALN-219 | To Do | **P2** |
| Chấm nền bỏ khe (C3) · broken không khe (C1) · sơn trắng (C4) · bóng v2 (C7) | cải tiến | C3 gộp vào P1; còn lại làm sau |
| check_docs chặn "phiếu Andy" (CA-043) · 5 test exp068–072 chưa đăng ký §6 · `Andy1011/` chưa xoá · chưa commit / push | quản lý | P0 (Andy quyết) |

### 0.4 KẾ HOẠCH LÀM NGAY — trình tự ưu tiên
| Ưu tiên | Việc | Gỡ lỗi nào trên B0 | Nguồn / nguyên liệu | Làm gì | Thời gian (ước V3) | Cần Andy |
|---|---|---|---|---|---|---|
| **P0** | Quyết định chặn | — | §0.5 | Andy trả lời 5 câu ở §0.5 | Andy ~10 phút | ✅ |
| **P1** | **BỘ KIỂM BOX v1** (EXP-079) | **báo nhầm = 67–73 % công** (L1 · L2 · L4) — box chỉ-GPT | đầu ra B0 pilot OOF + Q4 (EXP-062 / 078) · T2-S0 2 bộ · T2-S15 ngưỡng 0,30 · T2-S16 / chấm px · T1-15 bóng · luật mép / vạch (EXP-078) | Mỗi box cuối qua 5 kiểm: (1) mép cáp (2) vạch / khe (3) chấm nhỏ theo px (4) **không có vết vượt nền** (tương phản < 0,30, đặc tính trong T2-S0) (5) bóng → box không qua: **cờ + xuống cuối** (không xoá); riêng box GPT + RF cùng chỉ: giữ đầu. Đo P / R / F1 @0,3 + recall tâm + thao tác / ảnh + **số vết mất** khi "người bỏ qua box có cờ" | README ~30 phút → code ~3 giờ → chạy ~20 phút → báo cáo + Word ~1 giờ ≈ **1 ngày** | duyệt README |
| **P2** | **Gộp mảnh + box vùng dày đặc** (EXP-080, ALN-219) | **vỡ mảnh + box lệch long scratch** (L3) — Q4 28 % + 16 % công | đầu ra B0 · luật gộp QĐ 164 · bề rộng sợi EXP-044 · ca FN EXP-045 (vùng dày đặc · gộp xiên) · trần EXP-064 | Nối box thẳng hàng dọc vết dài (khe > 0,5 sợi, cho xiên), không gộp khi chứa tâm ≥ 2 vết tách xa · cụm ≥ 3 box gần nhau → 1 box vùng (T2-G4) · đo như P1 + gộp nhầm | ≈ **1 ngày** (chạy song song P1) | duyệt README |
| **P3** | **QĐ luật kết luận A–D** | — | đề xuất sẵn EXP-076 §2b | Andy chọn / sửa → QĐ | Andy ~10 phút | ✅ |
| **P4** | EXP-078 lượt 2 trên **E2** | kiểm số P1 / P2 trên bộ chưa dùng | E2 10 ảnh / 27 vết (GT khoá) · `p23_hydro1_s0` | Suy luận RF (GPU máy) → B0 (phần RF; GPT nếu Andy cho) → bảng lỗi + áp P1 / P2 | ½ ngày | GPT E2 có / không |
| **P5** | **Tổng hợp P1 + P2 trên B0** | tổng | kết quả P1 / P2 | Áp cả hai → P / R / F1 / thao tác pilot + E2 + Q4 → kết luận A–D → đề xuất đưa vào `stage1_nhap.yaml` (phần A v2) | ½ ngày | Andy quyết đưa vào vận hành |
| **P6** | **Gán lớp cho box cuối** (phần B) | thiếu lớp (L6) | lớp RF 4 đầu · thẻ lớp + 3 cột tiêu chuẩn · cặp dễ nhầm (Hydro) | Lớp = lớp RF mạnh nhất trong box gốc → kiểm cặp dễ nhầm → cờ khi mâu thuẫn; đo lớp đúng trên pilot + E2 | ≈ 1 ngày | duyệt README |
| **P7** | **Gắn mask** (phần B) | thiếu mask | khối v3 (Andy duyệt) · SAM 3 (EXP-030) | Mask = vùng pixel khối v3 trong box; so SAM 3 | ≈ 1 ngày | duyệt README |
| **P8** | **Nghiệm thu chính thức E3** (K6) | — | gold E3 20 ảnh / 60 vết | B0 + cấu hình mới chấm **một lần** → báo cáo bàn giao L1 | ½–1 ngày | duyệt README nghiệm thu |

**Tổng (Claude):** P1 + P2 song song ~1 ngày → P4 + P5 ~1 ngày → P6 + P7 ~2 ngày → P8 ~1 ngày ≈ **5 ngày làm việc** + thời gian Andy duyệt.
**Làm sau (không chặn):** EXP-073 riêng · C1 broken không khe · C2 lệch 1 sợi · C4 sơn trắng · C5 mức light / important · C6 mẫu spaced LineVue · C7 bóng v2 / discoloration · C8 abrasion · C10 đo lại sau chia gold Hydro · tư vấn CR-1 / CR-2 (vùng bỏ sót, vùng dày đặc) nếu P2 chưa đủ.

### 0.5 Andy cần trả lời (P0)
1. **Duyệt kế hoạch §0** (trình tự P1 → P8).
2. **Luật A–D** (EXP-076 §2b) — dùng nguyên đề xuất hay sửa.
3. **Bỏ 4 phiếu chấm** (068 · 070 · 072 · 073) — "ok" là bỏ.
4. **GPT trên E2** (gọi API, ~0,03 USD / 10 ảnh theo giá lô thử phiên 21) — có / không.
5. **Commit + xoá `Andy1011/`** — khi nào.

### 0.6 KẾ HOẠCH ÁP BẢNG TIÊU CHUẨN VÀO B0 — giao phiên 36 (EXP-081, QĐ 239) · v0.9
Andy (11/11): *"vì sao bàn giao cho phiên mới không có báo cáo kỹ phương án … viết kế hoạch cho phiên kia chạy gồm 2 chi tiết cụ thể"*. Nguồn số: mapping bảng ↔ code của phiên 36 (dán lại cho Andy) + [`configs/tieu_chuan_ky_thuat.yaml`](../../../../configs/tieu_chuan_ky_thuat.yaml). **Luật chung:** mọi ngưỡng **đọc YAML theo mã dòng**, đổi sợi → px theo loại cáp (A 69 · B 56 · C 44 px / sợi); hành động đúng như bảng ghi: **cờ / gợi ý lớp / gom — không xoá box**; đo trên đầu ra B0 có sẵn.

**Dữ liệu (theo thứ tự tin cậy):** E2 phần RF (sạch) · L01 (đủ GPT + RF + nhãn người sửa, nghiêng theo máy) · Q4 (kiểm một lần) · pilot OOF (chỉ để so, đã dùng chọn ngưỡng nhiều lần). Không E3 (để nghiệm thu, EXP-080).
**Đo mỗi biến thể so B0:** P / R / F1 @IoU 0,3 · R tâm · box / ảnh · thao tác / ảnh (giữ · kéo · xoá · vẽ thêm) · số vết mất · số box bị cờ (đúng / sai). **Kết luận A–D** (EXP-076 §2b): A = thao tác giảm **và** R tâm giảm ≤ 0,03 ở bộ sạch.

#### CHI TIẾT 1 — Luật KHÔNG cần lớp (áp ngay trên B0)
| Mã thử | Dòng bảng | Luật (px theo cáp A / B / C) | Hành động | Biến thể thử | Gỡ lỗi B0 |
|---|---|---|---|---|---|
| **1a** | T2-G2 / QĐ 164 · **T2-13** | Gộp 2 box cùng trục khi khe dọc ≤ 0,5 sợi (35 / 28 / 22 px) — **đang chạy**; T2-13: người vẫn tách 51 % cặp khe ≤ 0,5 sợi | gộp | (i) giữ 0,5 · (ii) khe ≤ 0,25 sợi · (iii) chỉ gộp khi chồng ngang ≥ 50 % **và** lệch trục < 15° | box lệch / FN "máy lệch" 68 % (EXP-045) |
| **1b** | **T2-G4** / T2-12 | ≥ 3 box gần nhau, khe ≤ 0,5 sợi → 1 box vùng | gom | **có chặn** (sửa K6 EXP-079 mất vết): chỉ gom box cùng trục sợi (lệch < 15°) · bao ngang ≤ 2 sợi · không gom box GPT + RF cùng chỉ | vỡ mảnh long scratch (Q4 28 % công) |
| **1c** | **T2-L1** | tương phản p95 trong box < 0,33 | cờ | như EXP-079 v2 | báo nhầm (L1) |
| **1d** | **T1-09 · T2-B1** | box ngang < 0,25 sợi (17 / 14 / 11 px) **và** dài < 1 sợi | cờ "sát ngưỡng" | — | box vết li ti |
| **1e** | **T2-S16** | vết tối lớn nhất trong box < 0,014 sợi² (67 / 44 / 27 px²), mốc trung vị 0,007 sợi² (34 / 22 / 13 px²) | cờ "mốc / chấm" | — | bụi / mốc 43 % rác (EXP-045) |
Thứ tự chạy: từng mã riêng → gộp các mã đạt A / B. Thời gian ≈ ½ ngày (code dùng lại EXP-079 v2 + EXP-078).

#### CHI TIẾT 2 — Luật CẦN lớp (phải gán lớp trước — B0 chưa có lớp)
**Bước 2.0 gán lớp tạm (không train):** box có cha RF → lớp RF mạnh nhất (đầu 4 lớp `p23`: crushed · deposit · long scratch · welded; điểm `cid` có trong `runs/ALN-EXP-061/preds/`); box chỉ GPT → lớp GPT nếu có, không thì "chưa lớp". Đo **lớp đúng** so GT (QĐ 138) trước khi áp luật.
| Mã thử | Dòng bảng | Luật (px A / B / C) | Hành động | Gỡ lỗi |
|---|---|---|---|---|
| **2a** | **T2-01** scratch | chỉ báo khi ngang ≥ 0,25 sợi (17 / 14 / 11 px) **và** dài ≥ 1 sợi · mức light < 1/3 sợi ngang, important > 1/3 | dưới ngưỡng → cờ (T2-B1) · gợi ý mức | box scratch li ti · mức |
| **2b** | **T2-G12** | dài ≤ 1,5 sợi **và** dài / rộng < 3,5 → cờ "xem crushed" | cờ đổi lớp | sai lớp crushed ↔ scratch |
| **2c** | **T2-03** deposit | ngang ≥ 0,35 sợi (24 / 20 / 15 px) | dưới → cờ | box deposit nhỏ |
| **2d** | **T2-S16** deposit ↔ mốc | diện tích vết tối ≥ 0,014 sợi² → deposit; 0,01–0,03: ΔL* ≤ −35 **và** C* ≤ 6 → deposit · C* ≥ 10 → mốc | gợi ý lớp / cờ mốc | deposit ↔ mốc |
| **2e** | T2-S9 / T2-S10 | đặc trưng bề mặt scratch / deposit (TẠM, chưa đạt) | **chỉ báo, không dùng quyết định** | — |
Thời gian ≈ 1 ngày (2.0 ½ ngày + 2a–2d ½ ngày).

**Đầu ra phiên 36:** README EXP-081 §4 bảng biến thể × chỉ số (E2 · L01 · Q4) + hình 6 ảnh (box giữ / cờ + mã dòng) + sổ cái SC (gồm **QĐ 238 / 239** — sổ cái đang thiếu QĐ 239) + đề xuất mã nào vào `stage1_nhap.yaml` (Andy quyết).

---
*(Từ §1 trở xuống: kế hoạch v0.2–v0.7 — nền tảng / lịch sử; trình tự làm theo §0.)*

## 1. Mục đích + định hướng
- **Mục đích dự án** (QĐ 107 / 119): máy điền sẵn box + lớp + mask, người chỉ xác nhận / sửa → **giảm công người**. Thước đo chính = **thao tác người / ảnh** (sau là giờ người).
- **Ý Andy phiên 35** (một phần của kế hoạch): *"GPT và RF vẫn còn thấp precision và recall, một số vết spaced strand hay vùng dày đặc không detect được. Nên đặc tính kỹ thuật phải hỗ trợ."* → đặc tính kỹ thuật **đứng quanh model** để gỡ đúng lỗi model; làm theo **mức lỗi**, không theo thứ tự lớp.
- Kế hoạch này **gộp** 3 nguồn: (a) giải pháp đã đề nghị trong RPT-035 (Đ1–Đ8) · (b) tư vấn GPT + Copilot CONS-064 · (c) chương trình đặc tính kỹ thuật phiên 34–35 (EXP-067…077).

## 2. Hiện trạng — kết quả gần nhất (số đã đo)
| Chỉ số / kết quả | Giá trị | Nguồn |
|---|---|---|
| Cấu hình đang vận hành | `p23_hydro1_s0` + B0 (`stage1_nhap.yaml`); ứng viên S3 | RPT-035 §6 |
| Thao tác người / ảnh (so nháp thô ①) | B0 **−33 % pilot · −29 % Q4** (4,63 · 4,19); S3 −36 % · −32 % | RPT-035 §2 |
| Precision @IoU 0,3 | pilot 0,22 → **0,33** · Q4 0,11 → **0,16** | RPT-035 §2 |
| Recall theo tâm | pilot 0,83 → **0,73** (mất 7–8 / 76 vết) · Q4 **0,77** | RPT-035 §1 |
| Đích bàn giao (đề xuất RPT-035) | P ≥ 0,60 · R tâm ≥ 0,90 — **còn xa** | RPT-035 §1 |
| Thao tác / ảnh so số vết / ảnh | 4,0–4,5 > pilot 3,3 · Q4 1,8 → **theo thao tác, nháp chưa rẻ hơn vẽ tay**; theo **giờ**: CHƯA ĐO | RPT-035 §1 |
| RF thấy vết nhưng xếp hạng kém (điểm rác ≈ điểm vết) | MDE 0,28 / 0,18 | EXP-062 v1.1 ĐẠT |
| Train lại lần 4 (nhãn sửa QĐ 138) | **KHÔNG ĐẠT** — điểm vết +0,056 nhưng rác tăng; B0 pilot 4,63 → 5,11 | EXP-063 |
| Vỡ mảnh (1 vết → nhiều box) | **62 % Q4**; trần nếu gộp hoàn hảo −32 % thao tác | EXP-064 ĐẠT |
| Điểm đo pixel chấm lại box RF | AUC 0,72 > điểm RF 0,60 — **CHƯA RÕ** (chưa đủ chắc) | EXP-066 |
| Video mới `_09` | trúng 17 / 23 điểm lỗi Andy chấm | RPT-025 |
| Gold E3 với B0 | **CHƯA từng chấm** | CONS-064 §2 #11 |
| **Lỗi theo TỪNG LỚP** (bỏ sót / báo nhầm / sai lớp / vỡ mảnh theo lớp) | **CHƯA ĐO** | — |

## 3. Khó khăn đang gặp
| # | Khó khăn | Loại | Bằng chứng |
|---|---|---|---|
| V1 | Box rác nhiều (2–3 / ảnh) trên chấm, mốc, khe sợi, loá, bóng; RF chấm điểm rác ≈ vết thật | báo nhầm | EXP-062 · RPT-036 §4 |
| V2 | Bỏ sót: **spaced strand**, **vùng scratch dày đặc**, vết rất mảnh (< 16 px: 7 vết pilot); recall tâm giảm −0,10 do gộp / lọc | bỏ sót | Andy phiên 35 · RPT-035 §1 / §3.4 · RPT-034 ("đòn bẩy lớn còn lại = recall RF") |
| V3 | Nhầm lớp: bent ↔ spaced ↔ broken · welded ↔ deposit · deposit ↔ mốc · crushed ↔ abrasion | sai lớp | EXP-070 / 071 / 075 / 073 |
| V4 | Vỡ mảnh 62 % — đòn bẩy lớn nhất còn lại | vỡ mảnh | EXP-064 |
| V5 | Hậu xử lý an toàn **đã gần hết dư địa** (11 EXP 08–09/11 chỉ thêm 4–5 %); **train lại 4 lần không thắng** | giới hạn hướng cũ | RPT-035 §3.3 · EXP-063 |
| V6 | Box người Q4 to 1,6–1,9× pilot, box máy ngắn ~3× → IoU thấp dù đúng chỗ | thước | RPT-035 §3.4 H3 · EXP-064 (lỗi thước chỉ 1,5–6 %) |
| V7 | Đặc tính kỹ thuật phiên 34–35 xây **theo lớp**, **chưa nối với lỗi model**; chưa có bảng lỗi theo lớp | định hướng | phiên 35 |
| V8 | Code đặc tính chạy trên **cả ảnh không box** còn kém (Andy1011 deposit: vết lớn nhất trúng ~15 / 40) | giới hạn | EXP-065 §7.3 |
| V9 | LineVue thiếu mẫu spaced / bent / broken; mốc LineVue ngoài gold chỉ 10 vết | dữ liệu | EXP-067 §0.1 · EXP-073 §4f |
| V10 | Gold Hydro chưa chia → ngưỡng chọn trên mẫu, lạc quan · luật kết luận A–D chưa có QĐ · đo giờ thật + video mới cần người (QĐ 192) | đo lường / quyết định | ALN-025 · QĐ 209 · CONS-064 #8 |
| V11 | "Other" (vết lạ) vướng QĐ 18 | quyết định | QĐ 18 |

## 4. Giải pháp — đã thử gì, kết quả, dùng được / cần thử / cần tư vấn
Ký hiệu cột cuối: **✅ DÙNG** (đã có số, áp được) · **🧪 THỬ** (cần thử nghiệm, có README) · **❓ TƯ VẤN** (cần consultation request trước khi làm) · **⛔ DỪNG** (đã thử, không làm tiếp) · **👤 ANDY** (cần Andy quyết / người làm).

### 4.1 Giải pháp nháp / pipeline (RPT-035 Đ1–Đ8 + CONS-064)
| Giải pháp | Gỡ | Đã thử? kết quả | Trạng thái |
|---|---|---|---|
| Gộp vết dài 0,5 sợi | V4 | EXP-044 → QĐ 164: ≈ 50 % phần giảm thao tác | ✅ DÙNG (đang chạy) |
| Top-7 + lọc dải cáp | V1 | EXP-032 → QĐ 131: ≈ 40 % phần giảm | ✅ DÙNG (đang chạy) |
| S3 (RF ≥ 0,10 + U2 giữ RF) | V1 | EXP-059: −4,8 % Q4, 0 vết mất | 👤 ANDY (dùng tạm? — Đ7) |
| Đ1 RESET đo lại nền | chẩn đoán | EXP-062 ĐẠT: RF thấy vết, xếp hạng kém | ✅ xong |
| Đ2 train lại nhãn sửa | V1 / V2 | EXP-063 KHÔNG ĐẠT | ⛔ DỪNG |
| Train thêm ảnh / âm khó / lọc DINOv2 | V1 | EXP-048 / 049 / 050 / 051 không thắng | ⛔ DỪNG |
| Bỏ box GPT không RF đỡ | V1 | EXP-055 / 061: mất vết | ⛔ DỪNG |
| Đ3 ngưỡng theo box thay gate ảnh | V1 | EXP-053 / 054: tốt nhẹ, sát MDE | 🧪 THỬ (sau gộp mảnh) |
| Đ4 gộp vết dài giữ R tâm | V2 | chưa | 🧪 THỬ |
| **Gộp mảnh** (CT-027 / ALN-219) | **V4** | EXP-064: trần −32 % Q4 (oracle) | 🧪 THỬ — **ưu tiên P0** (CONS-064 §4 #2) |
| Đ5 video mới `_14` · Đ6 đo giờ thật | V10 | chưa | 👤 ANDY (ai vẽ / bấm giờ — QĐ 192) |
| Đ8 thống nhất cỡ box | V6 | EXP-064: lỗi thước 1,5–6 % → không phải đòn bẩy | ⛔ ưu tiên thấp |
| Điểm pixel chấm lại box RF | V1 | EXP-066: 0,72 > 0,60 CHƯA RÕ | 🧪 THỬ (gắn vào vai A §4.2) |
| Vùng dày đặc dạng box vùng (iscrowd) | V2 | EXP-062 F: Q4 −0,44 xoá / ảnh; pilot ~0 | 🧪 THỬ, ưu tiên thấp (CONS-064 C8) |
| Verifier defect / không defect sau RF | V1 | gần EXP-048 / 050 (chưa đủ) | ❓ TƯ VẤN nếu làm lại |
| **Nghiệm thu B0 trên gold E3 + Q4** (một lần) | V10 | chưa — E3 chưa từng chấm | 👤 ANDY nói "nghiệm thu" (ALN-030) |

### 4.2 Đặc tính kỹ thuật hỗ trợ model (ý Andy phiên 35) — 4 vai
| Vai | Gỡ | Đặc tính đã có (đã thử, kết quả) | Trạng thái |
|---|---|---|---|
| **A. Lọc nền** — bỏ box trên chấm / mốc / khe / loá / bóng | V1 | Bề mặt chuẩn T2-S0 **2 bộ** (EXP-077); bóng T1-15 bắt 94,9 %; chấm nền cùng 8 px 2 bộ; deposit ↔ chấm 2 lượt **không kết luận** (EXP-073) | ✅ nền chuẩn · 🧪 lọc chấm theo px (EXP-073 v0.5) · 🧪 khoá bóng |
| **B. Tìm vết bỏ sót** — vùng bất thường so nền mà model không có box → hỏi GPT / Qwen hoặc làm nháp RF | V2 | Khe spaced G4 / G5 (Hydro, 0,84); vùng dày đặc **chưa tách** (EXP-072); chạy cả ảnh không box còn kém (V8) | 🧪 THỬ · ❓ **TƯ VẤN** (cách tìm vùng nghi + đưa GPT / Qwen; vùng dày đặc) |
| **C. Kiểm lớp** — cặp dễ nhầm → sửa lớp / cờ người xem | V3 | bent ↔ broken 0,92 (có khe) · spaced ↔ bent 0,84 · welded ↔ deposit 0,90 · scratch CHUNG cạnh + nhám · deposit chưa có đặc tính chung · crushed ↔ abrasion yếu | ✅ 3 cặp (Hydro) · 🧪 đo gỡ được bao nhiêu (EXP-076) |
| **D. Mask + gộp** | V4 · QĐ 119 | khối v3 (Andy duyệt) = mask sẵn | ✅ mask · 🧪 gộp mảnh (ALN-219) |
| **"Other" + 3 tầng** (nền bỏ · lớp · other cờ) | V11 | chưa | 👤 ANDY (sửa QĐ 18) · ❓ TƯ VẤN thiết kế open-set |

### 4.3 Đề xuất consultation request (❓)
| # | Câu hỏi gửi AI tư vấn | Lý do |
|---|---|---|
| CR-1 | Cách dùng bản đồ bất thường so nền chuẩn (T2-S0) để **gợi ý vùng bỏ sót** cho GPT / Qwen / RF mà không tăng box rác; kinh nghiệm open-set / "other" cho kiểm tra cáp | vai B + other — chưa có thử nghiệm nào làm tốt trên cả ảnh (V8) |
| CR-2 | Tách **vùng scratch dày đặc** khỏi scratch rời bằng pixel khi nhãn GPT không ổn định | EXP-072 không tách; cả GPT + Copilot xếp P3 |
| CR-3 | (tuỳ) Mask từng sợi (SAM 3 / nhiều khung) để đo "lệch 1 sợi" bent / crushed | cải tiến C2, chưa gấp |
Gửi kèm ALN-REF-013 + bảng §2 / §3 (AIMS: AI mới cần bối cảnh). Andy quyết gửi hay không.

## 5. Kế hoạch
### 5.1 CHÍNH — làm trước, theo thứ tự
| # | Việc | Gỡ | Đầu ra | Ai / chi phí | Cần |
|---|---|---|---|---|---|
| ~~K0~~ | ~~Nghiệm thu B0 ngay~~ → **BỎ (QĐ 235)**: không chấm gold bây giờ; B0 chấm cùng cấu hình mới ở K6 | — | — | — | — |
| **K1** | **Bảng lỗi model theo lớp**: B0 / S3 trên **pilot T11 OOF + E2** (bộ hiệu chỉnh, QĐ 235) + Q4 kiểm nội bộ (không gold) → mỗi vết / box: bỏ sót · báo nhầm (rơi trên chấm / khe / loá / bóng / vết lạ) · sai lớp · vỡ mảnh | V7 | bảng lớp × loại lỗi + tấm ảnh mỗi nhóm | Claude, đọc kết quả sẵn, 0 USD | Andy duyệt README |
| **K2** | **Máy xếp hạng** nhóm lỗi từ K1 theo thao tác người (luật đặt trước) | — | danh sách ưu tiên | Claude (máy) | Andy chỉ xem, đổi nếu muốn |
| **K3** | **Gộp mảnh** (ALN-219) — P0 theo CONS-064, độc lập K1 | V4 | README + chạy; chỉ số CONS-064 §2 #3 | Claude, CPU / GPU máy, 0 USD | Andy duyệt README · QĐ luật A–D |
| **K4** | Với nhóm lỗi K2: **ghép đặc tính đúng vai** A / B / C (dùng lại số §4.2, chỉ đo phần thiếu); vd báo nhầm trên chấm → EXP-073 v0.5 | V1 / V2 / V3 | README từng nhóm | Claude | Andy duyệt từng README · CR-1 / CR-2 nếu vai B |
| **K5** | **Đo gỡ được bao nhiêu** (EXP-076): recall · precision · thao tác / ảnh, có / không đặc tính, pilot T11 + E2 + Q4 | — | số gỡ lỗi | Claude, GPU máy, 0 USD | Andy duyệt README 076 |
| **K6** | **Nghiệm thu chính thức** trên gold **E3** (QĐ 235): chấm **B0 + cấu hình mới cùng lúc, một lần** | V10 | báo cáo nghiệm thu + Word · bàn giao L1 | Claude, 0 USD | Andy duyệt README nghiệm thu |
| **K7** | Đo giờ thật + video mới (Đ5 / Đ6) | V10 | phút / ảnh | Kinectrics / người Andy chọn | 👤 Andy quyết người |
| **K8** | QĐ "other" + tên nhóm cảnh báo mốc / chấm | V11 | QĐ | — | 👤 Andy |

### 5.2 CẢI TIẾN — ghi nhận, làm sau (không chặn K0–K8)
| # | Việc | Nguồn |
|---|---|---|
| C1 | broken không khe tối: lòi mép ~10 · đầu sợi sáng ~6 · lỗ tối nhỏ ~4 | EXP-070 §4d · ALN-241 |
| C2 | "lệch 1 sợi" (Hydro S1) — mask từng sợi | ALN-241 · CR-3 |
| C3 | Đếm chấm nền sau khi bỏ khe sợi | EXP-077 §5 |
| C4 | Sơn trắng · dải mép hẹp | ALN-239 |
| C5 | Mức light / important theo vết pixel các lớp | EXP-067 §0.1 |
| C6 | Mẫu LineVue spaced / bent / broken | RPT-036 #4 |
| C7 | Bóng râm v2 · discoloration · corrosion | EXP-074 hoãn (QĐ 230) |
| C8 | Thang mức abrasion | ALN-228 |
| C9 | Đ3 ngưỡng theo box · Đ4 gộp giữ R tâm · vùng dày đặc iscrowd | RPT-035 · CONS-064 |
| C10 | Đo lại mọi ngưỡng sau khi chia gold Hydro | ALN-025 |

### 5.3 Đề xuất của các báo cáo trước → đưa vào kế hoạch này (v0.4, Andy: "báo cáo đề xuất từng phần làm gì cho vào kế hoạch")
**EXP-045 (audit box xoá + vết bỏ sót, DONE 08/11 — [README](../../../../experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/README.md) · [báo cáo](../../../../experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT/BAO_CAO_THU_NGHIEM.md)):** box xoá = rác thật 41 % (bụi / mốc 43 %) · vết thật chưa vẽ 22 % · hình học 11 %; FN = máy lệch 68 %.
| # | Đề xuất EXP-045 | Đã triển khai | Kết quả | **Đưa vào kế hoạch thế nào** |
|---|---|---|---|---|
| E1 | Vẽ lại thước pilot → Q4 → E3 theo REF-016 (ALN-197) | task máy điền sẵn (cvat_197) | ⏳ chưa xong — không có người vẽ (QĐ 192) | **Không chặn K1–K5.** K1 đếm riêng "báo nhầm thật" và "vết thật chưa vẽ" (dùng nhãn EXP-045) → báo precision 2 cách. Vẽ lại thước chuyển vào **K7** (người Andy chọn / Kinectrics), làm trước K6 nếu có người |
| E2 | Train âm khó bụi / mốc N01 (ALN-199) | EXP-050 · EXP-048 | ❌ không thắng model cũ | **Dừng hướng train.** Bụi / mốc chuyển sang **vai A lọc nền** bằng đặc tính (T2-S0 2 bộ · chấm theo px — EXP-073 v0.5) → K4 nếu K1 xác nhận báo nhầm trên chấm là nhóm lớn |
| E3 | Vết "máy lệch" → sửa luật gộp, không tăng độ nhạy (ALN-212 / EXP-046) | 046A xong · 046B chỉ hướng | ⚠️ một phần | **Gộp vào K3 gộp mảnh** (ALN-219): cùng EXP gồm gộp mảnh + gộp xiên + giữ R tâm (Đ4) + chỉ số CONS-064 §2 #3 |
| E4 | Chuẩn lớp có ngưỡng (bất định 14 + dưới ngưỡng 16 ô) (ALN-195 / EXP-047) | EXP-047 trượt → ngưỡng thấy rõ 0,30 (QĐ 217) · tiêu chuẩn phiên 34–35 | ⚠️ có ngưỡng chung, chưa khép lớp | **Vào K4 vai C / A:** box dưới ngưỡng thấy rõ → cờ "người xem" (không xoá); khép thẻ lớp **theo nhóm lỗi K2**, không theo thứ tự lớp |
| E5 | T5 gán lặp 25 ô | — | **bỏ theo QĐ 192** | **Không làm.** K1 dùng 147 nhãn EXP-045 như hiện có (V0, 1 người gán) |

**RPT-035 / CONS-064** đã nằm trong §4.1 (Đ1–Đ8, chương trình 1–5). Tóm tắt vị trí: Đ2 train lại ⛔ · Đ3 / Đ4 → C9 · Đ5 / Đ6 → K7 · Đ7 S3 → Andy quyết · Đ8 ⛔ · gộp mảnh → K3 · verifier → CR-1 nếu làm lại.
**RPT-036 (định nghĩa lỗi vào model):** việc #1 gán lại nhãn theo REF-017 = E1 (K7) · #2 mẫu "không lỗi" có xác nhận = vai A (K4, máy tìm ứng viên, người chỉ liếc) · #3 ngưỡng nhóm B = E4 · #4 spaced LineVue = C6 · #5 train lại = chỉ sau khi nhãn đồng bộ (sau K7).

### 5.4 Bảng task chi tiết (v0.5 — Andy: "từng task có cột nguồn nguyên liệu, làm gì, giải quyết gì, làm trong bao lâu")
Thời gian = **ước V3** (từ thời gian thật các EXP tương tự: EXP-045 gán 30–45 giây / ô · EXP-061 suy luận ~15 phút · EXP-051 train ~500 giây / lượt · EXP-077 đo ~10 phút). "Máy" = thời gian chạy; "Claude" = viết README + code + báo cáo; "Andy" = phần Andy phải làm. Mọi task: 0 USD (QĐ 201), không gold trừ K6.

**A. CHÍNH — theo thứ tự**
| Mã | Task | Nguồn / nguyên liệu cần | Làm gì | Giải quyết gì (lỗi / vấn đề) | Thời gian | Ai | Phụ thuộc → đầu ra |
|---|---|---|---|---|---|---|---|
| ~~T5~~ | ~~Gán lặp EXP-045~~ — **BỎ theo QĐ 192** (08/11: không giao gán / CVAT cho Andy; máy dùng thẳng 147 nhãn EXP-045) | — | — | — | — | — | K1 dùng 147 nhãn như hiện có, ghi rõ mức tin: 1 người gán, chưa đo nhất quán |
| **K1** | Bảng lỗi model theo lớp ([EXP-078](../../../../experiments/ALN-EXP-078_20261110_BANG_LOI_MODEL_THEO_LOP/README.md)) | Đầu ra B0 / S3 có sẵn: `runs/ALN-EXP-062/c0a/` (pilot OOF 2 seed · Q4 3 seed) · `runs/ALN-EXP-061/preds/` · GT pilot `pilot_t11_khoa_20261105_qd138.json` · GT E2 `e2_khoa_20261105_qd138.json` · GT Q4 `lo_quyet_dinh.json` · checkpoint `p23_hydro1_s0` (suy luận E2) · đáp án EXP-045 147 ô · tiêu chuẩn T2-S0 / T1-15 / T2-S15 (xếp "chỗ rơi") | Ghép box máy ↔ GT (tâm + IoU 0,3) → xếp mỗi vết / box: bỏ sót · báo nhầm (chấm / khe / loá / bóng / mép / vết lạ) · sai lớp · vỡ mảnh → theo lớp, theo nguồn GPT / RF → quy ra thao tác / ảnh → precision 2 cách (có / không "vết chưa vẽ") | **V6 / V7**: chưa biết lỗi nào lớn nhất để làm đặc tính trước | README duyệt → Claude code ~1,5 giờ · máy ~15 phút (E2 GPU) · báo cáo ~45 phút ≈ **½ ngày** | Claude | README APPROVED (dùng 147 nhãn EXP-045 như có — T5 bỏ, QĐ 192) → bảng lớp × loại lỗi + tấm ảnh |
| **K2** | Xếp hạng nhóm lỗi — **máy làm** (QĐ 192) | bảng K1 | Luật đặt TRƯỚC: xếp nhóm (lớp × loại lỗi) theo **số thao tác người / ảnh** giảm dần → lấy các nhóm cộng dồn ≥ 60 % tổng thao tác (tối đa 3 nhóm), bỏ nhóm < 5 vết / box (chỉ mô tả) → làm theo thứ tự đó | Tập trung công vào lỗi tốn thao tác nhất, không cần người chọn | máy ~5 phút (chung lượt K1) | Claude | K1 → danh sách ưu tiên, báo Andy trong báo cáo K1 (Andy đổi nếu muốn) |
| **K3** | Gộp mảnh + gộp xiên + giữ R tâm (ALN-219 · ALN-212 · Đ4) | đầu ra B0 như K1 · luật gộp hiện hành `gop_vet_dai` (QĐ 164) · bề rộng sợi theo video (EXP-044) · số vỡ mảnh EXP-064 (62 % Q4, trần −32 %) · ca FN "máy lệch" EXP-045 (gt_rong 9 · vùng dày đặc 4 · gộp xiên 3) · khối v3 (mask vùng vết) | Gộp các box cùng một vết thành 1 (theo trục sợi, cho phép xiên), không gộp khi box gộp chứa tâm ≥ 2 vết tách xa · đo box trước / sau, gộp đúng / gộp nhầm, P / R / R tâm, thao tác tách xoá / kéo / vẽ thêm (chỉ số CONS-064 §2 #3) | **V4 vỡ mảnh** + một phần **V2** (FN "máy lệch" 68 %) — đặc tính vai D | README ~30 phút → code ~2–3 giờ → máy ~30 phút (CPU, đầu ra sẵn) → báo cáo ~45 phút ≈ **1 ngày** | Claude | README APPROVED + **QĐ luật A–D** → cấu hình gộp mới (chưa vào vận hành) |
| **K4a** | Vai A — lọc box trên chấm / bụi / mốc (nếu K2 xếp vào nhóm ưu tiên) | T2-S0 bề mặt chuẩn 2 bộ (EXP-077) · chấm nền 8 px 2 bộ · 10 mốc LineVue Andy xác nhận · N01 (bụi / mốc) 15 box EXP-045 làm đáp án · EXP-073 v0.5 (DRAFT) | Đo vết đơn theo px trong box máy → box nằm trọn trong dải nền / là chấm nhỏ → **đưa xuống cuối / gắn cờ** (không xoá — QĐ 173) · bỏ khe sợi trước khi đếm chấm (C3) | **V1 báo nhầm** — rác lớn nhất 43 % là bụi / mốc (EXP-045) | README ~30 phút → code ~2 giờ → máy ~15 phút → báo cáo ~45 phút ≈ **¾ ngày** | Claude | K2 chọn + README APPROVED → cờ lọc + số gỡ trên pilot / E2 |
| **K4b** | Vai C — cờ "dưới ngưỡng thấy rõ" + kiểm cặp dễ nhầm (nếu K2 xếp vào nhóm ưu tiên) | T2-S15 ngưỡng 0,30 (QĐ 217) · 30 ô bất định / dưới ngưỡng EXP-045 · thẻ cặp: bent ↔ broken 0,92 · spaced ↔ bent 0,84 · welded ↔ deposit 0,90 (chỉ Hydro) · scratch CHUNG cạnh + nhám | Box có tỉ lệ tương phản < 0,30 → cờ "người xem"; box lớp nằm trong cặp dễ nhầm → đo đặc trưng cặp → đề xuất đổi lớp / cờ | **V3 sai lớp** + box mờ gây tranh cãi | ≈ **¾ ngày** | Claude | K2 chọn + README APPROVED → cờ lớp + số gỡ |
| **K4c** | Vai B — tìm vết bỏ sót (spaced · vùng dày đặc) (nếu K2 xếp vào nhóm ưu tiên) | bản đồ bất thường so T2-S0 · khe spaced G4 / G5 (Hydro) · EXP-072 (vùng dày đặc chưa tách) · **trả lời tư vấn CR-1 / CR-2** | Vùng bất thường ngoài mọi box máy → cắt ô → hỏi GPT / Qwen (ảnh đã lưu / Qwen local, 0 USD) hoặc làm nháp | **V2 bỏ sót** (Andy: spaced, vùng dày đặc) | **chưa ước được** — cần CR-1 / CR-2 trước; tối thiểu 1–2 ngày | Claude (+ AI tư vấn) | Andy gửi CR → README → … |
| **K5** | Đo gỡ được bao nhiêu ([EXP-076](../../../../experiments/ALN-EXP-076_20261110_CO_TIEU_CHUAN_VAO_PIPELINE/README.md)) | đầu ra B0 · cấu hình K3 + cờ K4 · pilot T11 + E2 (chọn / chỉnh) · Q4 (một lần) · luật A–D | Áp từng cờ rồi gộp lên B0 → recall / precision / F1 / thao tác / ảnh, KTC bootstrap theo video, ghép cặp | Chứng minh bằng số đặc tính **có giúp** model không | README cập nhật ~30 phút → code ~2 giờ → máy ~30 phút → báo cáo + Word ~1 giờ ≈ **1 ngày** | Claude | K3 + K4 xong + QĐ A–D → kết luận A / B / C / D từng cờ |
| **K6** | Nghiệm thu chính thức E3 (QĐ 235) | gold E3 20 ảnh / 60 vết (khoá sha) · GPT E3 đã lưu · B0 + cấu hình mới (K5 mức A) | Khoá sha cấu hình → chạy **một lần** cả B0 lẫn cấu hình mới → P / R / R tâm / thao tác → báo cáo nghiệm thu | Số thật trên ảnh tách riêng → bàn giao mức L1 | README nghiệm thu ~45 phút → máy ~30 phút → báo cáo + Word ~1,5 giờ ≈ **½–1 ngày** | Claude | Andy duyệt README nghiệm thu → báo cáo bàn giao |
| **K7** | Thước + giờ thật + video mới (E1 · Đ5 · Đ6) | nháp máy điền sẵn (cvat_197 task 59) · REF-016 v1.4 · REF-017 · video `_14` (226 ảnh khoá) · đồng hồ bấm giờ `bam_gio.py` | Người được Andy chọn sửa nháp theo quy ước · bấm giờ sửa nháp vs vẽ tay · vẽ ~30 ảnh video mới không nhìn box máy | Thước đúng (22 % "vết chưa vẽ") + quy thao tác ra **giờ** + kiểm số đứng vững trên video mới | người vẽ: pilot ~2–3 giờ · giờ thật ~30–40 phút · video mới ~3–4 giờ | người Andy chọn / Kinectrics | **Andy quyết người** (QĐ 192) |
| **K8** | QĐ "other" + tên nhóm cảnh báo mốc / chấm | QĐ 18 · K1 (số vết lạ) · K4a | Andy quyết có lớp "other" (vết lạ) không, tên nhóm mốc / chấm | Ca không khớp 7 lớp | Andy ~10 phút | Andy | → QĐ |

**Thứ tự + thời gian tổng (ước):** K1 + K2 (½ ngày, máy xếp hạng) → K3 (1 ngày, chạy song song K4 được) → K4a / K4b (¾ ngày mỗi việc) → K5 (1 ngày) → K6 (½–1 ngày) ≈ **4–5 ngày làm việc của Claude** + thời gian Andy duyệt. K4c tuỳ CR-1 / CR-2; K7 tuỳ người.

**B. CẢI TIẾN — làm sau (ước thời gian để xếp lịch, không chặn A)**
| Mã | Task | Nguồn / nguyên liệu | Giải quyết gì | Thời gian |
|---|---|---|---|---|
| C1 | broken không khe tối (lòi mép · đầu sợi sáng · lỗ nhỏ) | EXP-070 §4d · tấm 22 vết | broken 22 / 31 vết chưa bắt | ~1 ngày |
| C2 | "lệch 1 sợi" bent / crushed | SAM 3 / nhiều khung · CR-3 | mức light / important theo Hydro S1 | ~1–2 ngày |
| C3 | Chấm nền bỏ khe sợi | EXP-077 | đếm chấm lẫn khe (gộp vào K4a nếu chọn) | ~2 giờ |
| C4 | Sơn trắng · dải mép hẹp | EXP-068 §4d | deposit sáng / mép bị bỏ | ~½ ngày |
| C5 | Mức light / important các lớp | thẻ lớp · Hydro S1 | mức theo vết pixel | ~½ ngày |
| C6 | Mẫu LineVue spaced / bent / broken | Andy chỉ 3–5 ảnh | chuẩn hình dạng chỉ có Hydro | Andy ~15 phút · Claude ~½ ngày |
| C7 | Bóng v2 · discoloration · corrosion | EXP-074 | hoãn theo QĐ 230 | ~1 ngày |
| C8 | Thang mức abrasion | ALN-228 | mức abrasion | ~½ ngày |
| C9 | Đ3 ngưỡng theo box · vùng dày đặc iscrowd | RPT-035 · CONS-064 | lợi nhỏ, sát MDE | ~½ ngày mỗi việc |
| C10 | Đo lại ngưỡng sau khi chia gold Hydro | ALN-025 | ngưỡng lạc quan | ~1 ngày |

## 6. Cần Andy quyết (trình ký)
1. ~~Duyệt kế hoạch~~ — **ĐÃ DUYỆT QĐ 234**.
2. ~~K0 nghiệm thu B0~~ — **BỎ, QĐ 235**: hiệu chỉnh trên pilot T11 + E2, E3 để dành nghiệm thu chính thức (K6).
3. **K1** làm ngay (đọc kết quả sẵn) — Claude viết README trình duyệt.
4. **QĐ luật kết luận A–D** (cần cho K3 / K5).
5. **Consultation request** CR-1 / CR-2: gửi hay không.
6. S3 dùng tạm (Đ7) · người đo giờ / vẽ video mới (K7) · "other" (K8).
7. **§5.3 (v0.4)**: duyệt cách đưa đề xuất EXP-045 vào kế hoạch (T5 gán lặp BỎ theo QĐ 192 — Andy nhắc phiên 35).

## Giới hạn gold E3
Báo cáo này không chấm gold E3 / `_09`, không dùng gold để học hay chọn ngưỡng (QĐ 154 / 192). K1 / K3 / K4 / K5 chỉ dùng **pilot T11 + E2** (bộ hiệu chỉnh, QĐ 235) + Q4; gold E3 chỉ ở K6, một lần, sau khi Andy duyệt README nghiệm thu. Nhãn LineVue v1.5 LVL không dùng (QĐ 92).

## Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.9 | 2026-11-11 | Andy: "bàn giao phiên mới không có báo cáo kỹ phương án … viết kế hoạch cho phiên kia chạy gồm 2 chi tiết cụ thể" → §0.6: chi tiết 1 luật không cần lớp (1a–1e) · chi tiết 2 luật cần lớp (2.0 gán lớp tạm + 2a–2e), px theo cáp, dữ liệu E2 / L01 / Q4, đo + A–D |
| v0.8 | 2026-11-11 | Andy: "viết tổng hợp kế hoạch triển khai ngay … rà lại toàn bộ báo cáo, tranh luận, việc dở dang, đặc tính, bảng thông số … trình tự ưu tiên" → §0: đã có · đã chốt · dở dang · P0–P8 (P1 bộ kiểm box · P2 gộp mảnh / vùng dày đặc · … · P8 nghiệm thu E3) · 5 câu Andy |
| v0.7 | 2026-11-10 | Andy: "K2 Andy chọn 2–3 nhóm lỗi — lại andy chọn nhóm là gì" → K2 do máy xếp hạng theo thao tác người (luật đặt trước: cộng dồn ≥ 60 %, tối đa 3 nhóm, bỏ nhóm < 5), Andy chỉ xem (QĐ 192) |
| v0.6 | 2026-11-10 | Andy: "tại sao đã có hết mà vẫn bắt andy gán liên tục … claude tự làm được, và sau đó đã bỏ" → bỏ T5 / E5 theo QĐ 192 (Claude đưa lại nhầm) |
| v0.5 | 2026-11-10 | Andy: "viết lại chi tiết … từng task có cột nguồn nguyên liệu, làm gì, giải quyết gì, làm trong bao lâu" → §5.4 bảng task chi tiết (T5 · K1–K8 · C1–C10) + thứ tự / tổng thời gian ước |
| v0.4 | 2026-11-10 | Andy: "báo cáo đề xuất từng phần làm gì cho vào kế hoạch" → §5.3: 5 đề xuất EXP-045 (thước · âm khó · luật gộp · chuẩn ngưỡng · T5) + RPT-035 / CONS-064 / RPT-036 → vị trí trong K1–K7 / C9 |
| v0.3 | 2026-11-10 | QĐ 235 (Andy "dùng lại bộ cũ e2 pilot 11 … e3 để dành nghiệm thu chính thức"): bỏ K0 · bộ hiệu chỉnh = pilot T11 + E2 · K6 = nghiệm thu chính thức E3 (B0 + mới, một lần) |
| v0.2 DRAFT | 2026-11-10 | Andy: "khi viết vào claude phải cập nhật thông tin báo cáo gần đây nhất kết quả thử nghiệm gặp khó khăn gì và các giải pháp trong đề nghị … phần của andy chỉ là 1 phần kế hoạch … đã thử nghiệm được gì, phần nào dùng được, phần nào cần thử hay cần consultation request … bổ sung đầy đủ mới trình ký" → thêm hiện trạng EXP-062…066, khó khăn từ RPT-035 / CONS-064, bảng giải pháp đã thử + trạng thái, CR-1…3, K0 nghiệm thu + K3 gộp mảnh |
| v0.1 DRAFT | 2026-11-10 | Andy phiên 35: lập kế hoạch chuẩn theo lỗi model |
