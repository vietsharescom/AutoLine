# ALN-RPT-044 — Tổng kết từ khi có B3 (Hạng 1, 12/11) đến 13/11: đã làm gì · kết quả · ghi ở đâu · kế hoạch còn treo
ID: ALN-RPT-044 | Version: v0.2 | Status: DRAFT — cho Andy | Date: 2026-11-13
Truy vết: SRS-S1-004 · SRS-CS-004 · [ALN-RPT-039](../ALN-RPT-039_20261112_HANG1_B3_CHI_RF/README.md) (B3) · [ALN-RPT-042](../ALN-RPT-042_20261112_MEETING_Y_CHINH/README.md) (meeting 12/11) · [ALN-RPT-043](../ALN-RPT-043_20261112_KE_HOACH_TONG_THE_PHIEN39/README.md) (kế hoạch KH-1…6) · [ALN-RPT-038 §9b–9d](../ALN-RPT-038_20261111_TONG_KET_PHIEN36_VA_KE_HOACH/README.md) · EXP-094…100 · QĐ 252–267 · [ALN-CONS-065](../../consultations/ALN-CONS-065_20261113_CONSULTATION_REQUEST_BANG_DAC_TINH_KY_THUAT.md)
Owner: Andy Phan | Author: Claude AutoLine | Hình: [make_figs.py](make_figs.py) → [figs/](figs/) — số chép nguyên từ README / báo cáo nguồn (V0)
Yêu cầu: Andy phiên 43, Tin #1263 *"báo cáo tổng kết từ sau khi có b3 … đến nay đã làm những gì ghi ở đâu?"* → Tin #1264 *"đúng làm"*

## 0. Tóm tắt (đọc 30 giây)
1. **Chỉ số tốt nhất vẫn là B3 (12/11)** — LineVue Q4: **P 0,27 · R 0,38 · F1 0,32 @IoU 0,3** · 2,59 thao tác người / ảnh (vẽ tay toàn bộ 1,83). **Sau B3 chưa chạy lại pipeline lần nào** trên Q4 / E3.
2. Từ 12/11 công sức chuyển sang **khảo sát đặc tính từng lớp lỗi + bảng đặc tính kỹ thuật** (QĐ 259: khách mới ít ảnh vẫn nhận dạng được): 7 thử nghiệm EXP-094 → 100, khảo sát đủ scratch Hydro, bảng chính BANG_CHINH.
3. **Kết quả chính:** đặc tính mỗi lớp **rõ trong cùng nguồn** nhưng **không chuyển nguồn / cáp** (EXP-095: 8 / 8 riêng nguồn); scratch đo tốt **khi có mask**, LineVue không có mask và chưa cách nào vẽ được mask scratch (SAM 3 · Mask2Former hỏng; pixel lệch nền tốt nhất 69 %).
4. **Đạt được ở mức L1** (máy gợi ý, người xác nhận — QĐ 265 / 266): chữ ký scratch gợi lớp (Hydro P 0,61 · R 0,65) · SAM 3 mask nháp cho welded / broken / deposit / crushed (IoU 0,47–0,59). **Chưa đo trên LineVue.**
5. **Kế hoạch sau B3 chưa triển khai:** KH-1…6 (RPT-043) và 7 việc của RPT-042 (luật vùng dày đặc · gộp · định nghĩa chấm tối · bổ sung đáp án · chấm E3 · đo giờ · lọc rác) — đều còn chờ / chưa làm. Đã đưa câu hỏi thứ tự việc vào phiếu tư vấn CONS-065 (Q12).

## 1. Mốc B3 — chỉ số tốt nhất hiện nay
![B3](figs/f1_pipeline_b3.png)
*Cách đọc: trái = chỉ số box trên cùng 30 ảnh Q4, cam = 4/11, xanh = B3 (cao hơn = tốt hơn); phải = thao tác người / ảnh (thấp hơn = tốt hơn), xanh lục = vẽ tay toàn bộ. Nguồn: ALN-RPT-042 §4 (RPT-041 so_sanh.json, 3 seed).*

| Lô Q4 (30 ảnh · 55 vết) | 4/11 | **B3** | Nguồn |
|---|---|---|---|
| Precision / Recall / F1 @0,3 | 0,16 / 0,45 / 0,23 | **0,27 / 0,38 / 0,32** | RPT-042 §4 |
| Precision / Recall / F1 @0,5 | 0,09 / 0,27 / 0,14 | 0,14 / 0,20 / 0,17 | RPT-042 §4 |
| Box máy / ảnh | 5,3 | 2,6 (vết thật 1,8) | RPT-042 §3 |
| Thao tác / ảnh (chỉnh · xoá · vẽ) | 4,87 (0,59 · 3,86 · 0,42) | **2,59** (0,41 · 1,44 · 0,73) | RPT-042 §4 |
| Pilot 23 ảnh — precision | — | 0,44 | RPT-039 |
B3 = RF-DETR cùng model 4/11 + luật sau model (ngưỡng điểm + tối đa 7 box · chỉ box trên dải cáp · nối mảnh khe ≤ 0,5 sợi · bỏ trùng IoU thay IoMin) + **tắt GPT**. Giới hạn: Q4 / pilot đã dùng nhiều lần (số có thể lạc quan); E3 chưa chấm; đáp án thiếu vết: ≈ 22 % box bị xoá (19 / 85, EXP-045) là vết thật chưa vẽ — không suy ra precision thật.

## 2. Đã làm gì — theo phiên, ghi ở đâu
| Phiên (ngày) | Việc chính | Ghi ở đâu |
|---|---|---|
| **38** (12/11) | Báo cáo meeting B3 (key points: giảm box xấu −58 %, vì sao P 0,27, Hydro ↔ LineVue khác bề mặt) | [ALN-SES-38](../../sessions/2026-11/ALN-SES-20261112-38.md) · [RPT-042](../ALN-RPT-042_20261112_MEETING_Y_CHINH/README.md) · [RPT-039](../ALN-RPT-039_20261112_HANG1_B3_CHI_RF/README.md) · [RPT-041](../ALN-RPT-041_20261112_SO_SANH_TOT_NHAT/README.md) |
| **39** (12/11) | QĐ 252–257: RF thô thấy đủ vết, luật Hạng 1 làm mất → chọn vùng thay điểm (ALN-270) · tiêu chuẩn crushed mép T2-G14 · bảng tiêu chuẩn v2 theo lớp · EXP-094 deposit LineVue · deposit LineVue theo giai đoạn · **kế hoạch KH-1…6** · tranh luận T1–T14 | [ALN-SES-39](../../sessions/2026-11/ALN-SES-20261112-39.md) · [RPT-043](../ALN-RPT-043_20261112_KE_HOACH_TONG_THE_PHIEN39/README.md) · [RPT-038 §9b–9d](../ALN-RPT-038_20261111_TONG_KET_PHIEN36_VA_KE_HOACH/README.md) · [EXP-094](../../../../experiments/ALN-EXP-094_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_LV/README.md) |
| **40** (12/11) | QĐ 258–260: 6 dạng deposit LineVue vào bảng · **QĐ 259 chủ trương đặc trưng tổng quát mọi lớp** · EXP-095 8 lớp × 2 nguồn | [ALN-SES-40](../../sessions/2026-11/ALN-SES-20261112-40.md) · [EXP-095](../../../../experiments/ALN-EXP-095_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_HYDRO/README.md) |
| **41** (12/11) | QĐ 261–262: **khảo sát ĐỦ scratch Hydro** (515 box) · thư mục khảo sát 8 lớp (Andy1011, ngoài git) · deposit LineVue cũ không dùng · **bảng chính BANG_CHINH** + code đọc bảng · EXP-096 · CA-046 / 047 | [ALN-SES-41](../../sessions/2026-11/ALN-SES-20261112-41.md) · [KHAO_SAT_SCRATCH_HYDRO](../../Andy_Note/KHAO_SAT_SCRATCH_HYDRO/README.md) · [EXP-096](../../../../experiments/ALN-EXP-096_20261112_KIEM_LUAT_SCRATCH_DU_LIEU_THAT/README.md) · REF-018 V2 xlsx |
| **42** (13/11) | QĐ 263–264: EXP-097 chữ ký 7 lớp · EXP-098 luật đo trên box · EXP-099 SAM 3 mask · **ALN-282 RF nháp 10.249 box / 1.408 ảnh LineVue + trang review** · sheet BANG_CHINH_EN | [ALN-SES-42](../../sessions/2026-11/ALN-SES-20261113-42.md) · [EXP-097](../../../../experiments/ALN-EXP-097_20261112_CHU_KY_7_LOP_THEO_CAP/README.md) · [EXP-098](../../../../experiments/ALN-EXP-098_20261112_LUAT_SCRATCH_THUOC_BOX/README.md) · [EXP-099](../../../../experiments/ALN-EXP-099_20261112_SAM3_MASK_TU_BOX/README.md) |
| **43** (13/11, đang mở) | QĐ 265–267: tiêu chí mức L1 (sửa sau kết quả, ghi rõ) · EXP-100 Mask2Former · **phiếu tư vấn CONS-065** bảng đặc tính · báo cáo này | PROJECT_STATUS (hàng đợi phiên 43) · [EXP-100](../../../../experiments/ALN-EXP-100_20261113_MASK2FORMER_THU_MASK_30/README.md) · [CONS-065](../../consultations/ALN-CONS-065_20261113_CONSULTATION_REQUEST_BANG_DAC_TINH_KY_THUAT.md) · RPT-038 T22 / T23 |
Sổ cái: mục SC-20261112-15 → SC-20261113-08 trong [SO_CAI_AUTOLINE.md](<../../Andy_Note/Main reports/SO_CAI_AUTOLINE.md>). Quyết định đầy đủ: PROJECT_STATUS §QUYẾT ĐỊNH (nguyên văn ở `docs/records/source/`).

## 3. Kết quả thử nghiệm sau B3
| EXP | Hỏi gì | Kết quả (V0) | Kết luận |
|---|---|---|---|
| Khảo sát scratch Hydro | đặc tính scratch trên MỌI box | mask: nhám · cạnh AUC 0,89 (100 % vết đúng chiều) · góc trục 10–32°, 100 % vết > 10°; box: AUC ≤ 0,73 | rõ khi có mask |
| EXP-094 | đặc trưng deposit LineVue (431 điểm Andy) | L* p10 AUC 0,76 · coh 0,74 | MỘT PHẦN → bỏ, làm lại (QĐ 261) |
| EXP-095 | 8 lớp × Hydro + LineVue, chéo nguồn | trong nguồn AUC 0,85–1,00; chéo nguồn 0 / 8 | **RIÊNG NGUỒN 8 / 8** (sơ bộ — đo trước review, CA-047) |
| EXP-096 | luật scratch trên 7 lớp Hydro, bỏ-1-cáp | P 0,58 · R + báo 0,63 (thuôn ≥ 6: P 0,71 · R 0,54); nhầm crushed / broken; nhận dạng cáp 9 / 9 | KHÔNG ĐẠT |
| EXP-097 | chữ ký 7 lớp theo cáp | scratch P 0,61 (trong vết 0,84) · R + báo 0,65; nền gán lỗi 29 %; bỏ-1-cáp 0,25 | §4 cũ KHÔNG ĐẠT → **scratch ĐẠT L1** (QĐ 265) |
| EXP-098 | luật scratch đo trên box, 171 box LineVue | P 0,84 · R + báo 0,38 | KHÔNG ĐẠT (đúng nhưng bỏ sót) |
| EXP-099 | SAM 3 mask từ box (Hydro) | mảng IoU 0,47–0,59 · scratch 0,22 | MỘT PHẦN → **4 lớp mảng ĐẠT L1** (QĐ 266) |
| EXP-100 | Mask2Former Hydro trên 30 box scratch LineVue | góc > 10°: 48 % (SAM 50 % · pixel 69 %); 0 / 30 gán scratch | KHÔNG ĐẠT |

![scratch](figs/f2_scratch.png)
*Cách đọc: xanh = precision scratch, cam = recall (tự nhận + báo người); vạch = mức L1 0,60 (QĐ 265). Chỉ cột "chỉ trong vết" bỏ cửa sổ nền nên không có recall cùng thước. Nguồn: README EXP-096 / 097 / 098 §5.*

![mask](figs/f3_mask.png)
*Cách đọc: trái = IoU trung vị mask SAM 3 so mask chuyên gia Hydro theo lớp (xanh = đạt mức L1 0,45, QĐ 266); phải = % mask scratch LineVue lệch sợi > 10° trên 30 box (cao hơn = đúng hình vết hơn; vạch 80 % = ĐẠT, chấm = mask chuyên gia Hydro 93 %). Nguồn: README EXP-099 / 100 §5.*

## 4. Điều đã học
1. **Đặc tính lỗi riêng nguồn / riêng cáp.** Ngưỡng z theo nền cùng video vẫn không chuyển (EXP-095 / 097) → khách mới cần **nhận dạng cáp + hiệu chỉnh vài ảnh** (nhận dạng cáp đã 9 / 9), chưa có "một số chung".
2. **Đo đúng vùng vết quyết định tất cả.** Cùng chỉ tiêu: mask AUC 0,89 ↔ box 0,73. LineVue không có mask, và mọi model vẽ mask thử tới nay đều phủ cả box với vết mảnh.
3. **Luật 1 lớp đánh giá quá cao** khi chỉ đo trên chính lớp đó (EXP-096): phải kiểm trên đủ 7 lớp + nền cùng lúc.
4. **Bảng đặc tính hợp vai trò "gọi lớp sau RF" hơn "tách lỗi ↔ nền"** (nền bị gán lỗi 29 %).
5. **Tiêu chí ĐẠT phải neo đường cơ sở và mức L1 / L2 / L3** — các README đặt P ≥ 0,90 trong khi B3 precision 0,27 (tranh luận T22 / T23 → QĐ 265 / 266).

## 5. Kế hoạch sau B3 — đã làm hay chưa
**a) KH-1…6 (ALN-RPT-043, DRAFT chờ Andy)**
| KH | Việc | Backlog | Trạng thái 13/11 |
|---|---|---|---|
| 1 | Đổi nháp Stage 1 → Hạng 1 (B3) | ALN-268 | **chờ Andy QĐ** (chặn KH-6) |
| 2 | Vùng xước dày đặc — tìm K theo luật V8 | ALN-243 · ALN-210 | ALN-243 chờ Andy · ALN-210 bị chặn |
| 3 | Vết dài vỡ mảnh — đo khe thật trước | ALN-219 | chưa làm (Backlog) |
| 4 | 1 trạng thái "xám" thay 6 chữ cờ | ALN-209 | đang làm, chưa có kết quả mới |
| 5 | Tô nền dải cáp LineVue | ALN-166 | chưa làm (To Do; hoãn sau KH-2) |
| 6 | Nghiệm thu E3 một lần | ALN-030 | **chờ Andy** (sau KH-1) |

**Vì sao KH-1…6 chưa làm** (Andy Tin #1266; nguồn: PROJECT_STATUS hàng đợi phiên 39 / 40, ALN-SES-39 / 40):
1. RPT-043 v0.1 viết phiên 39 ở dạng **DRAFT chờ Andy** (ALN-269): Andy cần quyết KH-1 (ALN-268) và duyệt từng README (QĐ 109) — **chưa có QĐ / duyệt**; KH-6 (E3) phụ thuộc KH-1.
2. Phiên 40, Andy đặt **QĐ 259** (Tin #1121 / #1122: khảo sát lại toàn bộ đặc tính mọi lớp cho khách mới ít ảnh) → phiên 40–43 làm theo hướng này (ALN-278, EXP-095…100).
3. **Claude không nhắc KH-1…6 như việc chính** ở báo đầu / cuối phiên 40–43 — chỉ ghi "cũ còn treo: ALN-268"; báo đầu phiên 43 nêu 3 việc tiếp mà không có KH-1 / KH-6. Bài học: kế hoạch DRAFT chờ Andy phải nằm trong "Chờ Andy" mỗi lần báo, kèm hệ quả nếu hoãn.

**b) 7 việc của RPT-042 §Key point 2 / §6** — luật vùng dày đặc · máy gộp theo luật đó · định nghĩa chấm tối theo bộ dữ liệu · bổ sung đáp án rồi nới top-7 · chấm E3 một lần · đo giờ thao tác (Kinectrics) · bộ lọc rác để recall 0,5–0,6: **chưa việc nào xong**; chỉ "định nghĩa chấm tối" đang làm gián tiếp qua khảo sát đặc tính (deposit LineVue phải làm lại). Chi tiết bảng: CONS-065 §1.2 d.

**c) Việc mới phát sinh sau B3 còn treo**
- ALN-282: Andy review trang 10.249 box RF LineVue → nhãn làm thước LineVue (chờ Andy).
- ALN-270: tạo box từ vùng (RF thô → mask → hợp vùng) — đề xuất, chờ Andy.
- ALN-277: hiệu chỉnh ngưỡng bằng k = 1 / 3 / 5 ảnh khách mới — đề xuất.
- ALN-283: ghép Hydro + LineVue — đề xuất.
- ALN-287: gửi phiếu tư vấn CONS-065 (chờ Andy xem).
- Scratch hướng tiếp: (a) đo phần lệch mạnh nhất trong box · (b) lọc đường xước theo hướng · (c) chữ ký bỏ nền trên box RF có nhãn — chờ Andy chọn.

## 6. Đánh giá chung
Sau B3, dự án **chưa tăng được chỉ số pipeline**; đổi lại có **hiểu biết đo được** về từng lớp lỗi và vì sao bảng đặc tính chưa giúp pipeline (riêng nguồn · không có vùng vết LineVue · nền lẫn lỗi). Hai hướng đang chạy song song mà chưa nối với nhau: (1) kế hoạch pipeline sau B3 (KH-1…6, RPT-042) — gần như đứng; (2) khảo sát đặc tính (ALN-278) — có kết quả nhưng mới đạt mức L1 trên Hydro. Câu hỏi thứ tự (làm tiếp khảo sát hay quay lại KH-1…6 trước, kết hợp thế nào) đã đưa vào CONS-065 Q12.

## 7. Cần Andy quyết
1. KH-1 (ALN-268): dùng B3 làm nháp Stage 1? — mở được KH-6 chấm E3.
2. Gửi CONS-065 cho AI tư vấn trước, hay quyết thứ tự ngay?
3. Review trang ALN-282 (nhãn LineVue làm thước) khi nào?

## Lịch sử
| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| v0.2 | 2026-11-13 | Andy Tin #1288: đính chính §1 — 22 % là box bị xoá (19 / 85) là vết thật, không suy ra precision thật (CONS-065 REPORT §0A.6 R2) |
| v0.1 | 2026-11-13 | DRAFT theo Andy Tin #1263 / #1264 — tổng kết sau B3, 3 hình, trạng thái KH-1…6 + 7 việc RPT-042 |
