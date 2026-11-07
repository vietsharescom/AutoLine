# ALN-CONS-051 — Tổng hợp tư vấn: đánh giá ý kiến GPT về xây lại chuẩn lỗi chung Hydro + LineVue · train lại RF-DETR · GPT gọi đúng lớp — phần đồng thuận và phương án
ID: ALN-CONS-051 | Version: v0.2 | Status: DRAFT | Date: 2026-11-07
Loại: TỔNG HỢP TƯ VẤN
Liên quan: phiếu [ALN-CONS-050](ALN-CONS-050_20261107_CONSULTATION_REQUEST_EXP043_DINOV2_NHAN_ANDY.md) (bổ sung v0.2 từ báo cáo này) · [ALN-RPT-029](../reports/ALN-RPT-029_20261106_KE_HOACH_BO_TRAIN_CHUAN_V1/README.md) (B1–B4, APPROVED QĐ 160) · [ALN-RPT-017](../reports/ALN-RPT-017_20261103_KHOI_TAO_HYDRO_VAI_TRO_GPT/README.md) · [ALN-RPT-016](../reports/ALN-RPT-016_20261103_STAGE0_CHAY_LAI_PHUONG_AN/README.md) · [ALN-EXP-041](../../../experiments/ALN-EXP-041_20261106_BAN_DO_DAC_TRUNG_RFDETR/README.md) · [ALN-EXP-043](../../../experiments/ALN-EXP-043_20261107_DINOV2_TREN_NHAN_ANDY/README.md) · ALN-195 · ALN-199 · ALN-200
Nguồn tư vấn: GPT (1 báo cáo, trả lời câu Andy tự gửi, **không** theo phiếu CONS-050) — nguyên văn `ALN-CONS-050/gpt_vong0_chuan_loi_chung_20261107.md` (chép byte-y-hệt từ `docs/records/Andy_Note/GPT.md`, sha256 đầu `94C18D9D10D7`; không sửa)

<!-- Andy phiên 27 (07/11): "đánh giá phân tích gpt báo áo. …\Andy_Note\GPT.md" → Claude đánh giá trong chat
     → Andy: "claude lưu ý đồng thuận và phương án vào báo cáo. trùng kế hoạch thử nghiệm này …ALN-CONS-050… thì bổ sung và gửi lại cho gpt." -->

## 1. Nguồn tư vấn
| Nguồn | Câu hỏi | Ngày | Tệp |
|---|---|---|---|
| GPT | Andy (nguyên văn): *"kết quả thử nghiệm quy trình chưa tốt … recall max chỉ 56 % nhưng precision 25 % … gpt khi định danh gọi tên lỗi cũng chưa đúng … chuyên gia hydro cũng làm confuse ví dụ space strand hay crush … hydro và linevue tập trung vào 2 loại lỗi khác nhau … build lại 1 tiêu chuẩn defect chung … 1. dùng gpt, chuyên gia và andy xem lại tất cả defect … 2. train cho rf detr (vì trước kia không có gpt rf cũng đạt 80 %) 3. cải thiện gọi tên đúng lớp lỗi"* | 2026-11-07 | `ALN-CONS-050/gpt_vong0_chuan_loi_chung_20261107.md` |
| Copilot | Andy gửi cùng lượt (câu hỏi gửi Copilot không lưu; nội dung trả lời bàn **RPT-016 phương án B**, không bàn chuẩn lỗi chung) | 2026-11-07 | `ALN-CONS-050/copilot_vong0_20261107.md` (chép byte-y-hệt từ `docs/records/Andy_Note/COPILOT.md`, sha256 đầu `53B0B8C465B4`) |
Cả GPT và Copilot chỉ có ALN-RPT-016 (03/11) làm ngữ cảnh, không có các kết quả 04–07/11.

## 2. Phân tích từng báo cáo
### 2.1 GPT — kiểm số (V0: Claude đối chiếu tệp)
| GPT nói | Kiểm | Kết luận |
|---|---|---|
| "56 % / 25 % không trùng số RPT-016" | Số Andy đến từ **RPT-017**: RF-DETR khởi tạo Hydro **1 lớp**, học ~20 ảnh pilot, **R @ IoU 0,3 = 0,56 · P = 0,28** (5 fold theo lượt quay) | GPT **đúng** (không có trong RPT-016). Số đúng: P **0,28**, thước **IoU 0,3** (nới hơn 0,5) |
| "RF 80 % là Hydro trong miền, không suy ra LineVue" | 80 % ≈ **tìm lỗi 78,5** (không lớp) · đúng lớp F1 69,0 — dự án trước, **Hydro trong miền** (bảng kết quả BO_CHOT dòng A5 / C16). Chạy thẳng LineVue: EXP-020 125 / 137 box ngoài cáp · EXP-041 bắn bu-lông / kẹp | GPT **đúng** |
| GPT gọi tên 82 box T11: 44 / 82 · crushed 0 / 33 | RPT-016 (V1 — trích lại) | khớp nguồn GPT đọc |
| N1: M1 0,579 vs M2 0,252 | EXP-017 / bảng kết quả N8 (V0) | đúng |
| "Spaced strand ↔ crushed" là cặp nhầm của chuyên gia | **Không có số AutoLine** cho cặp này. Cặp nhầm có số: **spaced ↔ bent** (EXP-041: 7 / 18 box bent là spaced) · **crushed ↔ long scratch** (EXP-029) · welded ↔ broken · deposit ↔ welded (RPT-029 §2.1) | GPT **suy theo lời Andy**, chưa có bằng chứng — xếp ưu tiên theo số |

### 2.2 GPT — từng ý
| # | Ý GPT | Claude | Hiện trạng / lý do |
|---|---|---|---|
| G1 | Thứ tự: chuẩn lớp + Class Card → nhãn phân xử → (GPT gọi tên) → train RF-DETR → đánh giá quy trình | **Đồng ý thứ tự chính** (chuẩn trước, train sau) | = RPT-029 B1 → B2 → B4 (đã APPROVED) |
| G2 | Hai tầng family / subtype + severity là thuộc tính | **Đồng ý** | đã có RPT-029 §2.1 (G1–G3 + lớp chi tiết); severity chưa có — để sau |
| G3 | Trạng thái uncertain / out_of_scope / not_defect / needs_expert_review — không phải lớp, không vào detector | **Đồng ý** | đã có `uncertain` + `reject_reason` (CVAT) · "không lỗi" (danh_dau); **thêm** `out_of_scope` (vd corrosion "khác" 5 box) |
| G4 | Class Card: ID bất biến · tên + đồng nghĩa · định nghĩa quan sát · **ảnh dương + ảnh âm** · dấu hiệu phân biệt · loại trừ · khi nào chuyển phân xử · nguồn | **Đồng ý — ý mới đáng lấy: ảnh âm + dấu hiệu phân biệt với lớp gần nhất** | REF-015 hiện chỉ có ảnh dương. EXP-043 sinh được ảnh **biên / bị kNN đoán sai** → làm ảnh âm |
| G5 | Bảng câu hỏi phân biệt từng cặp lớp | **Đồng ý dùng**, đổi thứ tự theo số (§2.1 dòng cuối) | |
| G6 | Không ghi đè nhãn gốc Hydro; bảng ánh xạ nguồn → chuẩn mới + lý do + người duyệt | **Đồng ý** | ghi rõ ở B1 |
| G7 | Chọn ảnh phân xử có chủ đích: điển hình + khó + GPT sai + người không chắc + **ảnh âm (bóng, khe sợi, bụi, nền)** — không chỉ ảnh GPT sai | **Đồng ý** | 702 box hiện là **box GPT** → thiên theo GPT; cần thêm box người vẽ + ảnh âm |
| G8 | **Chuyên gia** gán mù độc lập → Andy gán mù → GPT dự đoán sau → chuyên gia phân xử; đo đồng thuận liên chuyên gia | **Không nhận nguyên dạng** (§5) — đổi thành phương án khả thi §4 P1 | dự án **không có chuyên gia** Hydro / khách; chủ trương Andy + Claude (+ AI) tự quyết |
| G9 | Cổng chấp nhận chuẩn lớp: báo đồng thuận tổng · theo lớp · ma trận cặp · tỉ lệ uncertain · lớp chỉ một bộ — đăng ký trước, không ngưỡng tuỳ ý | **Đồng ý** | lớp kém đồng thuận → sửa định nghĩa / gộp lên family / giữ "chưa đủ điều kiện" — **không chọn vì điểm model tăng** |
| G10 | RF-DETR **3 nhánh H / L / H+L** cùng chuẩn mới, đánh giá riêng từng bộ; domain là metadata, không phải lớp | **Đồng ý — ý mới đáng lấy** cho B4 | hiện chỉ có "khởi tạo Hydro → học LineVue"; thêm nhánh L (COCO + LineVue) và H+L |
| G11 | Đo 3 tầng: tìm vùng · định vị (phân bố IoU) · gọi tên **trên box đã khớp**; báo cả micro + macro | **Đồng ý** | đã làm một phần (IoU 0,5 + ghép tâm; EXP-029 gọi tên trên box người) → ghi thành luật chung |
| G12 | Chia theo video / cụm; holdout LineVue không dùng chọn prompt / ngưỡng / epoch / chỉnh chuẩn | **Đồng ý** | đã có (QĐ 153, khoá chia LineVue, gold E3 / Q4 / `_09`) |
| G13 | GPT gọi tên: G0 tên lớp · G1 + Class Card · G2 + ảnh dương / âm — trên box đã xác nhận, cho phép "uncertain" | **Đồng ý làm, nhưng không làm cổng chặn train** | trần GPT gọi tên Hydro đã đo 0,579 (EXP-017, 8 USD) — chạy song song, rẻ (mẫu nhỏ) |
| G14 | Đặt GPT gọi tên (G3) **trước** train RF-DETR (G4) | **Không nhận thứ tự chặn** (§5) | RF-DETR học trong miền cho lớp rõ hơn GPT (EXP-041 §6); mục tiêu dự án = giảm công người, RF-DETR là đường chính |
| G15 | Catalog lớp ID bất biến; mỗi khách (customer profile) chỉ bật lớp phù hợp | **Đồng ý — ý mới đáng lấy** | hợp mục tiêu "khách cáp điện sau này" (lời Andy) |
| G16 | Không gọi nhãn Andy là expert gold | **Đồng ý** | đã ghi: Andy không chuyên; gold = thước đo, không phải chuẩn chuyên gia |
| G17 | Viết protocol nghiên cứu mới đủ giả thuyết, ma trận dữ liệu, chống rò, metric, điểm dừng | **Một phần** | đã có RPT-029 (APPROVED) — **bổ sung** vào RPT-029 / README EXP, không viết protocol song song |

### 2.3 Copilot — kiểm số + từng ý
**Kiểm số (V0, đối chiếu RPT-016):** GPT v2.3 R ghép tâm 0,53 · R @ 0,3 0,33 (dòng 12) · RF-DETR học pilot R ghép tâm 0,58 · R @ 0,3 0,33 · P 0,10 (dòng 61) · "Hydro F1 ~72 %" = GPT-6 Astra zero-shot Hydro 72,1 @ 0,3 (dòng 70) — **khớp nguồn**. Lỗi gõ "R tâm ≈ 058" = 0,58.

| # | Ý Copilot | Claude | Hiện trạng / lý do |
|---|---|---|---|
| C1 | Stage 0 là để tạo gold LineVue sạch + trả lời "mở Stage 1 chưa", không phải tìm model tốt nhất | **Đồng ý** | đúng slide James ô 2 / ô 5 |
| C2 | Gold LineVue sạch là thiếu hụt lớn nhất; pilot T11 đã dùng train (EXP-021) nên không còn là gold | **Đồng ý — nhưng đã làm** | gold **E3** 20 ảnh khoá 03/11 (`e3_khoa_20261103.json`, 60 vết) + **Q4** 30 ảnh (QĐ 134) |
| C3 | GPT = máy đề xuất (proposal), không phải detector chính | **Đồng ý — đã là chủ trương** | QĐ 99 (dừng tối ưu prompt) · pipeline v0 = GPT ∪ RF-DETR (U2) |
| C4 | "Claude tiên đoán ô 5 = NO, nên phải chứng minh NO trước khi mở Stage 1" | **Không nhận — đọc sai RPT-016** | phương án B của RPT-016 đã ghi **"→ mở Stage 1 ngay"**, không chặn; B' của Copilot ≈ B |
| C5 | B': chấm GPT + RF-DETR trên E3 → ghi số → **không coi YES / NO là cổng chặn** → mở Stage 1 → dùng gold đo tiến bộ | **Đồng ý — đã làm** | E3 chấm (EXP-027) · **QĐ 119: cổng ô 5 = YES có giới hạn** · Stage 1 lô L01 đã chạy (RPT-020) |
| C6 | Tăng ưu tiên model Hydro làm nền (H1 / H6: detector khởi tạo Hydro + người sửa) | **Đồng ý — đã làm** | RPT-017: khởi tạo Hydro R @ 0,3 0,35 → **0,56**; pipeline v0 dùng RF-DETR Hydro 1 lớp `p23_hydro1`. **Lưu ý:** chạy thẳng model Hydro trên LineVue thì hỏng (EXP-020 · EXP-041) — Hydro chỉ là **điểm khởi tạo**, phải học thêm nhãn LineVue |
| C7 | "Prompt + anchor không phải hướng thắng" | **Đồng ý** | QĐ 99; trần GPT gọi tên Hydro 0,579 (EXP-017) |
| C8 | Giá trị lớn nhất = vòng **model → người sửa → train lại** dựa trên gold chuẩn Hydro | **Đồng ý** | = Stage 1 → 2 (slide James) + RPT-029 B2 → B4 |
**Đọc chung:** Copilot không trả lời câu Andy hỏi lần này (chuẩn lỗi chung · R / P · gọi tên lớp) — bàn RPT-016 (03/11). Mọi ý **đúng hướng nhưng đã làm** từ 03–05/11. Không có ý mới cho EXP-043 / B1 ngoài việc **củng cố** P4 (Hydro làm điểm khởi tạo + học LineVue) và C8.

## 3. So sánh
Một nguồn (GPT) — so với kế hoạch đang có (RPT-029 APPROVED · EXP-043 DRAFT · CONS-050):
| Nội dung | RPT-029 / EXP-043 | GPT | Chọn |
|---|---|---|---|
| Thứ tự chuẩn → nhãn → train | có | có | giữ |
| Ảnh âm trong Class Card | không | có | **thêm** |
| 3 nhánh H / L / H+L | không | có | **thêm** (B4) |
| Đồng thuận trước khi chốt lớp | chỉ gouge-nick (Andy 2 lần) | chuyên gia mù | **Andy gán lại mù + mốc Hydro** (P1) |
| GPT gọi tên | đã đo, dừng tối ưu prompt | G0 / G1 / G2 làm cổng | song song, mẫu nhỏ, không chặn |
| Catalog + bật lớp theo khách | không | có | **thêm** (B1) |
| Bằng chứng 04–07/11 (nhãn Andy 702 · EXP-041 phụ kiện · spaced 6 / 48 LineVue · CA-035) | có | **không biết** | gửi lại GPT qua CONS-050 v0.2 |

GPT ↔ Copilot:
| Nội dung | GPT | Copilot | Chọn |
|---|---|---|---|
| Model Hydro | không suy 80 % Hydro sang LineVue | tăng ưu tiên Hydro làm nền | **cả hai đúng**: Hydro = điểm khởi tạo, không dùng thẳng (RPT-017 vs EXP-041) |
| Cổng trước khi làm tiếp | GPT gọi tên trước train | không chặn Stage 1 bằng YES / NO | **không chặn** (Copilot; = QĐ 119) |
| Gold / chuẩn | chuẩn lớp + Class Card + đồng thuận | gold LineVue sạch đo tiến bộ | **cả hai**: gold đo (đã có E3 / Q4) + chuẩn lớp v1 (B1, việc kế) |

## 4. Phương án tốt nhất (đề xuất — chưa QĐ; Andy quyết)
- **P1 — Đồng thuận khi không có chuyên gia** (thay G8):
  1. mốc tham chiếu = **nhãn chuyên gia Hydro** (3.864 box) cho 7 lớp Hydro;
  2. **Andy gán lại mù** một mẫu (~60–100 box, chọn đều theo lớp + cỡ, gồm box kNN đoán khác) **cách ≥ 2 ngày**, không nhìn nhãn cũ → đo **đồng thuận lặp** từng lớp (κ / % trùng + ma trận cặp);
  3. trên Hydro: Andy gán mù ~50 box có nhãn chuyên gia → **Andy ↔ chuyên gia** (biết Andy lệch chuyên gia ở cặp nào);
  4. GPT (Class Card) + DINOv2 kNN = **"người thứ ba"** chỉ để phát hiện mâu thuẫn, không bỏ phiếu.
  Lớp không đạt đồng thuận → gộp lên family hoặc "chưa đủ điều kiện".
- **P2 — Class Card có ảnh âm:** mỗi lớp ≥ 3 ảnh dương + ≥ 3 ảnh âm (lớp gần nhất / bóng / khe sợi / phụ kiện) + dấu hiệu phân biệt. Ảnh âm lấy từ EXP-043 (box biên / kNN đoán sai) + EXP-041 (bu-lông, kẹp). → B1 (ALN-195).
- **P3 — Catalog lớp:** ID bất biến, `domain_scope` từng lớp, bảng ánh xạ nhãn nguồn → chuẩn v1 (không ghi đè), trạng thái `uncertain` / `out_of_scope` / `not_defect`. → B1.
- **P4 — RF-DETR 3 nhánh H / L / H+L** cùng chuẩn v1, cùng chia theo video, có **nền âm phụ kiện** + lọc dải cáp; đánh giá riêng Hydro / LineVue, 3 tầng đo (G11). → B4 (ALN-199).
- **P5 — GPT gọi tên G0 / G1 / G2** trên box đã duyệt, mẫu nhỏ, cho phép uncertain, chạy **song song** B2 — không chặn B4. Cần README EXP riêng + Andy duyệt (QĐ 109; có tiền GPT).
- **P6 — Luật đo chung:** gọi tên chấm trên **box đã khớp**; báo micro + macro; IoU 0,5 là số chính (CA-029), IoU 0,3 / ghép tâm chỉ chẩn đoán.
- **P7 — Phần trùng EXP-043:** P1 bước 2 (đồng thuận lặp = trần cho kNN) · P2 (ảnh âm từ kNN) · G11 (gọi tên tách khỏi tìm vùng — EXP-043 đã dùng box cố định) → **bổ sung vào CONS-050 v0.2** (§1.2h + Q18–Q21) và gửi lại GPT kèm bằng chứng 04–07/11.

## 5. Không nhận
| Ý | Lý do |
|---|---|
| G8 chuyên gia gán mù + phân xử + đồng thuận liên chuyên gia | không có chuyên gia; chủ trương Andy + Claude (+ AI) quyết, không chờ khách → thay bằng P1 |
| G14 GPT gọi tên là cổng trước train | trần GPT gọi tên đã đo (0,579 Hydro); RF-DETR là đường chính giảm công → P5 song song |
| G17 viết protocol mới riêng | RPT-029 đã APPROVED — bổ sung vào đó, tránh 2 kế hoạch trôi dạt |
| "spaced ↔ crushed" làm cặp ưu tiên | chưa có số; ưu tiên cặp có số (spaced ↔ bent · crushed ↔ long scratch) |
| Copilot C4 "Claude định chứng minh NO trước khi mở Stage 1" | đọc sai RPT-016 (phương án B đã mở Stage 1 ngay); việc đã qua (QĐ 119) |

## 6. Việc tiếp theo
1. Andy gửi **CONS-050 v0.2** cho GPT (cùng phiên chat đã trả lời GPT.md) **và Copilot** — Copilot đang đọc RPT-016 (cũ), nên phiếu tự đủ CONS-050 cập nhật nó lên bằng chứng 04–07/11.
2. Trả lời → `ALN-CONS-050/` → Claude tổng hợp **ALN-CONS-052** (gộp với báo cáo này) → Andy quyết P1–P7 (QĐ) → sửa EXP-043 v0.2 + RPT-029 (B1 / B4) cùng lượt.
3. Chưa đổi kế hoạch / QĐ nào ở báo cáo này (trao đổi ≠ quyết định).

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 DRAFT | 2026-11-07 | Andy phiên 27: "claude lưu ý đồng thuận và phương án vào báo cáo" — kiểm số GPT (56 % / 25 % = RPT-017; 80 % = Hydro trong miền) · 17 ý: đồng ý 13, một phần 2 (G13 · G17), không nhận 2 (G8 · G14) + 1 cặp lớp chưa có số · phương án P1–P7 · phần trùng EXP-043 → CONS-050 v0.2 |
| v0.2 DRAFT | 2026-11-07 | Andy: "tôi sẽ gửi tiếp của copilot …COPILOT.md" → thêm nguồn Copilot (§1, §2.3: 8 ý — đồng ý 7, đều **đã làm** 03–05/11; không nhận C4 đọc sai RPT-016) · so GPT ↔ Copilot (§3) · §6 gửi CONS-050 v0.2 cho cả Copilot |
