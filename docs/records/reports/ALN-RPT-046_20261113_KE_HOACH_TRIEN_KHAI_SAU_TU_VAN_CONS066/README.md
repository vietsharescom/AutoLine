# ALN-RPT-046 — Kế hoạch triển khai sau tư vấn CONS-066: đặc tính kỹ thuật lỗi cáp (hạng mục · đầu vào · đầu ra · đánh giá · thời gian) + phân tích tối ưu của Claude
ID: ALN-RPT-046 | Version: v0.3 | Status: DRAFT — chờ Andy duyệt (chưa phải QĐ; mỗi thử nghiệm vẫn cần README APPROVED trước khi chạy — QĐ 109) | Date: 2026-11-13
Truy vết: SRS-S1-004 · SRS-CS-004 · SRS-DATA-001 / 002 · [ALN-CONS-066 REPORT v0.6](../../consultations/ALN-CONS-066_20261113_CONSULTATION_REPORT_TONG_HOP_TU_VAN_DAC_TINH_KY_THUAT.md) (§2.2b GPT 74 dòng · §2.2c kiểm REF-018 V2 · §2.3b Grok 35 dòng · §3 so sánh · §4 phương án · §6 D1–D9) · [ALN-RPT-045](../ALN-RPT-045_20261113_KE_HOACH_CHI_TIET_SAU_TU_VAN/README.md) (kế hoạch sau CONS-065) · [ALN-RPT-039](../ALN-RPT-039_20261112_HANG1_B3_CHI_RF/README.md) (số B3 / vẽ tay) · CA-048 · tranh luận T24–T28 (ALN-RPT-038 §9b) · QĐ 92 / 107 / 109 / 119 / 192 / 201 / 215 / 262 / 268–274
Owner: Andy Phan | Author: Claude AutoLine | Backlog: ALN-299 (kế hoạch này) · ALN-298 (D1–D9) · ALN-282 · ALN-030 · ALN-290
Yêu cầu: Andy phiên 45, Tin #1356 *"tôi cần báo cáo đề xuất kế hoạch làm gì từ bảng phân tích tư vấn. có cột tên hạng mục chi tiết làm gì đầu vào là gì, mong đợi ra là gì? đánh giá thế nào? thời gian bao lâu. nghĩa là kế hoạch triển khai sau tư vấn có phân tích claude tối ưu thế nào kết luận và đề xuất"*

## 0. Đọc nhanh (1 phút)
- **Mục đích (QĐ 107 / 119):** giảm công người gán nhãn. Hiện máy nháp (B3, Hạng 1) **chưa ít công hơn vẽ tay**: Q4 **2,59 thao tác / ảnh** so vẽ tay **1,83** (RPT-039). Lý do chính: người phải xoá nhiều box rác, và chưa có cách máy tự nói "box này là lỗi gì, chắc hay không".
- **Tư vấn CONS-066 (Copilot · GPT · Grok, 3 / 3):** xây **đặc tính kỹ thuật để tra cứu sau khi RF tìm vùng** — kiến trúc **B** (đo chung, ngưỡng riêng theo nguồn / cáp, tầng quyết định được nói "không chắc"), thứ tự **D** (LineVue trước, Hydro hỗ trợ). Việc đầu tiên: **khoá từ điển đặc tính + cây lớp**, bắt đầu **scratch**, **không train RF** trong 3 thử nghiệm đầu.
- **Kế hoạch: 4 giai đoạn · 12 hạng mục · ~3 tuần** cho vòng scratch (§2). Thước cuối = **công người / ảnh**, không dùng IoU với box vẽ tay làm thước chính (CA-048).
- **Claude tối ưu so với lịch GPT (§3):** dùng lại cái đã có (trang review ALN-282 10.249 box, code đo EXP-095…098, `tieu_chuan.py`) → tuần 1 chủ yếu **ghi lại + khoá**, không đo mới; **gộp** việc Andy chấm mù (D9) vào cùng trang review; **thay** các việc W5–W9 của RPT-045 đã chạy KHÔNG ĐẠT; chặn 4 ý sai của Grok.
- **Chặn duy nhất hiện nay:** Andy quyết **D1–D9** (ALN-298). Có QĐ → Claude viết README đầu tiên (H2) ngay.

## 1. Điểm xuất phát (số đã đo, không dự báo)
| Mục | Hiện trạng | Nguồn |
|---|---|---|
| Nháp vận hành Stage 1 | Hạng 1 (B3 chỉ RF, lọc trùng IoU, GPT tắt) | QĐ 268 |
| Công người Q4 | B3 **2,59** thao tác / ảnh (chỉnh 0,41 · xoá 1,44 · vẽ 0,73) · vẽ tay 1,83 | RPT-039 |
| Thời gian thật | thử 10 ảnh: 1,97 phút / ảnh (log FID-009) — chưa đo theo lô | RPT-020 |
| RF tìm vùng | RF thô phủ 95–97 % vết Andy vẽ (pilot / Q4, **không phải gold**) | EXP-102 |
| Chỉnh hậu xử lý box | 5 thử nghiệm (EXP-104 / 106 / 108 / 109) chỉ đổi R ↔ công → **dừng** | QĐ 270–274 · CA-048 |
| Bảng đặc tính REF-018 V2 | 61 dòng có ngưỡng, nhưng n 12 · AUC 10 · vùng đo 10 · phiên bản phép đo 0 · APPROVED 0 | CONS-066 §2.2c |
| Ngưỡng chuyển nguồn | 0 / 8 lớp chuyển được Hydro ↔ LineVue (AUC trong nguồn 0,85–1,00) | EXP-095 |
| Dữ liệu scratch có sẵn | Hydro: 515 box · 24 vết · 142 mask (phiên 41) · LineVue: 171 box Andy (EXP-098) · 30 box (EXP-100) · RF nháp 10.249 box / 1.408 ảnh (ALN-282, ngoài git) | SES-41 / 42 |
| Đo scratch trên vùng nào | mask AUC 0,89 > box 0,73 → đo trên **vùng vết**, không trên box | EXP-101 §1 |

## 1A. Bảng đặc tính kỹ thuật — hiện trạng REF-018 V2 và hướng V3 (Andy Tin #1359)
Số đọc thẳng từ `ALN-REF-018_TIEU_CHUAN_KY_THUAT_V2.xlsx` sheet BANG_CHINH (qua `src/autoline/tieu_chuan.py`, 13/11). Cột "Xếp sơ bộ V3" là **Claude xếp tạm theo 4 trạng thái GPT** — chỉ là giả thuyết, H6 (EXP-111) đo mới quyết.

### 1A.1 Tổng quan 61 dòng theo lớp
| Lớp | Số dòng | Có n Hydro | Có AUC Hydro | Có AUC LineVue | Trạng thái V2 | Trong kế hoạch |
|---|---|---|---|---|---|---|
| **scratch** | 12 | 12 | 10 | 9 | CHỜ ANDY REVIEW 12 | **vòng 1 (H2–H8)** |
| deposit | 11 | 0 | 0 | 0 | TẠM 5 · REVIEW 6 | vòng 2 (H9) |
| welded strand | 10 | 0 | 0 | 0 | TẠM 4 · REVIEW 6 | sau |
| abrasion | 8 | 0 | 0 | 0 | TẠM 5 · REVIEW 3 | vòng 3 (H9, cùng crushed) |
| crushed | 7 | 0 | 0 | 0 | TẠM 4 · REVIEW 3 | vòng 3 (H9) |
| spaced / bent / broken strand | 4 · 4 · 4 | 0 | 0 | 0 | TẠM 1 · REVIEW 3 (mỗi lớp) | sau |
| corrosion | 1 | 0 | 0 | 0 | CHƯA 1 | sau |
→ **Chỉ scratch có số đo kèm n + AUC**; 49 dòng của 8 lớp còn lại là ngưỡng mô tả / tạm, chưa có cỡ mẫu → chuyển sang V3 với trạng thái `UNVALIDATED`, giữ nguyên số cũ (D10).

### 1A.2 Scratch — 12 dòng hiện có (đầu vào trực tiếp của H2)
Hydro đo trên **mask chuyên gia** (n 140–142); LineVue đo trên **box GPT** (n 209) — **khác vùng đo**, nên AUC hai bên chưa so thẳng được (EXP-101 §1: cùng chỉ tiêu, mask 0,89 vs box 0,73).
| Mã | Chỉ tiêu | Đơn vị | Hydro (mask): ngưỡng · AUC · n | LineVue (box): AUC · n | Chiều 2 nguồn | Xếp sơ bộ V3 (Claude, chờ H6) | Việc ở H2 |
|---|---|---|---|---|---|---|---|
| goc_truc | Góc trục vết lệch hướng sợi | độ | ≥ 10° · **0,97** · 140 (100 % vết > 10°; bent 1,9° · spaced 2,1°) | chưa tin cậy (mask pixel không đạt IoU) · 200 | — | Hydro: MEASURED · LineVue: UNVALIDATED | đo lại LineVue trên vùng vết (mask SAM / người); ghi rõ cách lấy trục sợi |
| dai_rong_mask | Độ thuôn dài / rộng (PCA mask) | lần | ≥ 6 · — · 142 (82 % scratch ≥ 6; broken 46 %) | chưa | — | Hydro: MEASURED (chưa AUC) · LineVue: UNVALIDATED | thêm AUC; đổi sang **bề rộng theo sợi** |
| nham | Độ nhám \|Laplace\| | z | ≥ 2,37 · **0,89** · 142 | **0,88** · 209 | **cùng chiều** | ứng viên **COMMON_MEASURE_DOMAIN_THRESHOLD** | khoá công thức + cửa sổ nền 3 vòng |
| canh | Năng lượng cạnh | z | ≥ 2,18 · **0,887** · 142 | **0,88** · 209 | cùng chiều | như nhám — **gần trùng nhám** | đo tương quan với nhám; giữ 1 trong 2 |
| b | Độ vàng b* thấp hơn nền | z | ≤ −2,01 · 0,761 · 142 | 0,70 · 209 | cùng chiều | ứng viên COMMON_MEASURE_DOMAIN_THRESHOLD (yếu) | chỉ dấu hiệu phụ |
| lech_huong | Hướng vân lệch sợi | z | ≥ 3,27 · 0,801 · 142 | 0,68 · 209 | cùng chiều | ứng viên, chưa kiểm | so với lọc Gabor (EXP-101) nếu duyệt |
| ti_sang | Tỉ lệ pixel sáng | z | ≥ 3,15 · 0,915 · 142 (yếu ở cáp C1) | 0,60 · 209 | **LineVue không sáng hơn nền** | **DOMAIN_SPECIFIC** (Hydro) | giữ dấu z; chỉ hồ sơ Hydro |
| L_p90 | Độ sáng chỗ sáng nhất | z | ≥ 1,86 · 0,895 · 142 | 0,61 · 209 | lệch | DOMAIN_SPECIFIC (Hydro) | như trên |
| L_p10 | Độ sáng chỗ tối nhất | z | yếu · 0,719 · 142 | 0,71 · 209 | LineVue tối hơn nền | DOMAIN_SPECIFIC (LineVue) | ứng viên `depth_visual_proxy` (tối = gián tiếp, không phải độ sâu) |
| L_tb | Độ sáng trung bình L* | z | — · 0,849 · 142 | **0,41** · 209 | **ngược chiều** | DOMAIN_SPECIFIC — không dùng chung | — |
| coh | Độ đồng hướng vân | z | đổi chiều theo cáp · 0,596 · 142 | 0,40 · 209 | đổi chiều | **loại** | không đưa vào dictionary |
| luat_scratch | Luật quyết định (góc ≥ 10° + nhám / cạnh + 1 dấu hiệu tầng 2) | — | EXP-096 bỏ-1-cáp: P 0,58–0,71 · R 0,54–0,63 — **KHÔNG ĐẠT** | chưa kiểm | — | không phải đặc tính → bảng DECISION_RULES V3, trạng thái UNVALIDATED | không dùng tự động cho tới H8 |

### 1A.3 Đặc tính scratch đề xuất thêm (từ tư vấn) — chưa đo
| Mã đề xuất | Chỉ tiêu | Đơn vị | Nguồn ý | Vì sao |
|---|---|---|---|---|
| be_rong_soi | Bề rộng vết theo số sợi (distance transform trên skeleton) | sợi | GPT Q4 · Grok Q4 | ảnh LineVue không có scale mm (GPT P27) — đo theo sợi so được giữa cáp |
| so_manh · lien_tuc | Số mảnh rời / độ liên tục skeleton | mảnh · tỉ lệ | GPT Q4 / Q7 | vết dài vỡ mảnh (EXP-064 Q4 62 %) |
| kc_loi_gan | Khoảng cách tới lỗi gần nhất | sợi | Grok Q4 | phân biệt vết đơn / vùng dày đặc |
| depth_visual_proxy | Độ tối + bóng mép (gián tiếp) | z | GPT P28 · Grok G12 | thay "độ sâu" — ảnh 2D không đo độ sâu thật |
| gabor_huong | Đáp ứng lọc Gabor theo hướng lệch sợi | z | CONS-065 Q2 · EXP-101 | chỉ thêm nếu Andy duyệt EXP-101 |

### 1A.4 Mỗi dòng V3 sẽ có thêm (D10, GPT P46)
`vung_do` (mask người / mask SAM / vùng lệch nền / box) · `phep_do` + `version` (hàm + commit) · `n` · `so_video` · `so_cap` · AUC trong nguồn · AUC bỏ-1-cáp · chiều theo từng cáp · `transfer_status` (4 trạng thái) · `decision_eligibility` (được tự quyết / chỉ gợi ý / không) · trạng thái 7 bậc MEASURED → FINAL. Test máy chặn: thiếu `n` / `vung_do` / `version` → không lên MEASURED.

## 2. Kế hoạch triển khai — bảng hạng mục
Thời gian = **ước của Claude** (phiên Claude ≈ một buổi làm việc; giờ Andy là công người). Mọi tiêu chí số ở cột "Đánh giá" là **đề xuất ban đầu** — chốt trong README từng thử nghiệm khi Andy duyệt. Số EXP lấy từ **110** (103 / 105 / 107 đã giữ chỗ trong RPT-045).

### Giai đoạn 0 — Quyết định (chặn mọi việc sau)
| # | Hạng mục | Chi tiết làm gì | Đầu vào | Đầu ra mong đợi | Đánh giá thế nào | Thời gian | Ai |
|---|---|---|---|---|---|---|---|
| **H0** | **Quyết D1–D9** (ALN-298) | Andy chọn đồng ý / sửa từng điểm D1–D9 CONS-066 §6; Claude ghi QĐ, cập nhật bộ FINAL (CONS-040 · lưu đồ) + pipeline.html cùng lượt | CONS-066 §6 + bảng §3 dưới | QĐ mới (D1–D9) · REF-018 V2 **ngừng thêm ngưỡng** | Đủ 9 điểm có câu trả lời; bộ FINAL + test `test_bo_chot` xanh | Andy ~15 phút · Claude 0,5 phiên | Andy → Claude |

### Giai đoạn 1 — Khoá khung đo (tuần 1)
| # | Hạng mục | Chi tiết làm gì | Đầu vào | Đầu ra mong đợi | Đánh giá thế nào | Thời gian | Ai |
|---|---|---|---|---|---|---|---|
| **H1** | **Cây lớp (taxonomy) + bảng ánh xạ** | Dựng L0 (LỖI / KHÔNG LỖI / KHÔNG CHẮC) · L1 nhóm · L2 lớp · L3 biến thể; tách **lớp · thuộc tính** (tối, mảnh, xiên, dày đặc) **· trạng thái** (cảnh báo, không chắc); bảng `nhãn nguồn → lớp chuẩn → độ tin cậy` cho Hydro 7 lớp + LineVue; xếp chấm đen / bóng / loá / đổi màu theo D8 | QĐ H0 · QĐ 18 / 84 / 215 · danh sách lớp Hydro + LineVue | `CANONICAL_CLASSES v0.1` · `SOURCE_CLASS_MAPPING v0.1` (YAML + sheet duyệt) | Mọi nhãn Hydro / LineVue đang dùng ánh xạ được, không nhãn mồ côi (test máy); Andy duyệt | 0,5 phiên + Andy duyệt ~20 phút | Claude · Andy duyệt |
| **H2** | **EXP-110 (EXP-FEATURE-01) — Từ điển đặc tính scratch + kiểm đo lặp lại** | Chọn ~10–15 đặc tính scratch **đã có code đo** (góc trục so sợi, thuôn, bề rộng theo sợi, tương phản L* có dấu, nhám, mật độ cạnh, coherence hướng, số mảnh, khoảng cách tới lỗi gần nhất — mới từ Grok); mỗi đặc tính ghi **định nghĩa · đơn vị · công thức · vùng đo (mask / vùng lệch nền) · phiên bản code**; đổi "độ sâu" thành `depth_visual_proxy`; thêm **nền 3 vòng** (2 bên vết · cùng loại sợi · toàn vùng cáp lành) + cờ `background_unreliable`; chạy đo 2 lần + đo trên mask người vs mask SAM | Hydro 142 mask scratch · LineVue 30 + 171 box scratch · code đo EXP-095 / 096 / 097 / 101 · `tieu_chuan.py` | `FEATURE_DICTIONARY v0.1` (scratch) · module đo có version + test · báo cáo chất lượng đo | (1) chạy lại cùng đầu vào → **giống hệt** (máy kiểm); (2) đổi mask người ↔ SAM: ghi độ lệch từng đặc tính, đặc tính lệch lớn gắn cờ "nhạy vùng đo"; (3) 100 % đặc tính có đủ 5 trường định nghĩa | README 0,5 phiên · chạy + báo cáo 1 phiên | Claude (máy, 0 USD) |
| **H3** | **REF-018 V3 — sổ đặc tính có trạng thái** | Excel = giao diện duyệt; logic = code có test; mỗi dòng có `vung_do · phep_do + version · n · so_video · AUC · transfer_status · decision_eligibility` + thang 7 bậc MEASURED → … → FINAL; **chuyển 61 dòng V2 sang V3 với trạng thái thật** (đa số UNVALIDATED), **không xoá số cũ** | REF-018 V2 BANG_CHINH · H1 · H2 | `ALN-REF-018 V3` + `tieu_chuan.py` đọc V3 + test | Test: dòng thiếu n / vùng đo / version **không** được gắn trạng thái ≥ MEASURED; dòng chưa VALIDATED **không** được phép ra quyết định tự động | 1 phiên | Claude · Andy duyệt mẫu |
| **H4** | **Andy chấm mù — độ nhất quán (D9)** | ~30 vùng scratch / không-scratch (gồm ca khó: bóng, chấm đen, khe sợi) trộn ngẫu nhiên, Andy chấm 2 lần cách ≥ 48 giờ, không thấy kết quả lần trước | 30 vùng chọn từ RF nháp ALN-282 + pilot | Tỉ lệ đồng ý với chính mình theo lớp + danh sách ca hay đổi ý | Biết **trần** của thước người: nếu Andy tự đồng ý < ~80 % ở lớp nào → lớp đó cần định nghĩa lại (H1) trước khi đo; mốc 80 % là đề xuất | Claude 0,3 phiên dựng · Andy ~20 phút × 2 lần | Andy · Claude |

### Giai đoạn 2 — Hồ sơ đặc tính LineVue scratch (tuần 2)
| # | Hạng mục | Chi tiết làm gì | Đầu vào | Đầu ra mong đợi | Đánh giá thế nào | Thời gian | Ai |
|---|---|---|---|---|---|---|---|
| **H5** | **Người xác nhận mẫu (kho dương + âm khó + nền lành)** | Trang review ALN-282 thêm nút: scratch · lỗi khác (lớp) · không lỗi + lý do (bụi · mốc · bóng · loá · mép cáp · khe sợi) · không chắc; chọn mẫu **phân tầng** theo điểm RF × loại cáp × video; mục tiêu ~30–50 scratch dương / loại cáp + ~50–100 nền khó / loại cáp (mốc GPT) | 10.249 box RF / 1.408 ảnh LineVue (Andy1011) · H1 | Kho có nhãn người: dương · âm khó · nền lành · không chắc (JSON, có phiên bản, chia **theo video**) | Đủ cỡ mẫu tối thiểu mỗi loại cáp; 0 ảnh của E3 trong kho (máy kiểm chống rò); tỉ lệ "không chắc" báo riêng | Claude 0,5 phiên sửa trang · **người 2–4 giờ** | Người xác nhận (Andy hoặc người gán nhãn) · Claude |
| **H6** | **EXP-111 (EXP-FEATURE-02) — Đặc tính chung hay riêng theo cáp / nguồn** | Đo H2 trên kho H5 + Hydro; mỗi đặc tính chạy 6 bước kiểm GPT (ổn định đo · chiều · phân biệt · bỏ-1-cáp / bỏ-1-nguồn · ổn định ngưỡng · tác động công); gắn 1 trong 4 trạng thái **COMMON · COMMON_MEASURE_DOMAIN_THRESHOLD · DOMAIN_SPECIFIC · UNVALIDATED**; ngưỡng đặt trên **cả** phân bố lỗi **và** nền (không chỉ p10–p15 phía lỗi — sửa Grok G14) | H2 · H3 · H5 · Hydro 142 mask | `LINEVUE_SCRATCH_PROFILE v0.1` (trạng thái PROVISIONAL) · cập nhật dòng scratch REF-018 V3 | Mỗi đặc tính báo AUC trong nguồn, AUC bỏ-1-cáp, chiều, chênh ngưỡng, khoảng tin cậy; mốc đề xuất (GPT, sẽ chốt trong README): AUC nội miền ≥ 0,80 · bỏ-1-cáp ≥ 0,75 · không đảo chiều | README 0,5 phiên · chạy 1 phiên | Claude (máy) |

### Giai đoạn 3 — Tra cứu sau RF + đo công người (tuần 3)
| # | Hạng mục | Chi tiết làm gì | Đầu vào | Đầu ra mong đợi | Đánh giá thế nào | Thời gian | Ai |
|---|---|---|---|---|---|---|---|
| **H7** | **Log công người theo lô** (W2 RPT-045) | Kiểm FID-009 log ghi đủ giữ / chỉnh / xoá / vẽ + thời gian + `khong_chac`; dùng cho H8 | FID-009 (APPROVED) | Bảng thời gian / thao tác theo ảnh, theo loại box | Log ↔ CVAT lệch ≤ ~6 % như thử 10 ảnh (RPT-020: −5,7 %) | 0,3 phiên | Claude |
| **H8** | **EXP-112 (EXP-FEATURE-03) — Tra cứu sau RF: có giảm công không** | Luồng: ảnh → nhận dạng cáp (+ độ tin cậy, nếu không chắc → hồ sơ bảo thủ) → RF Hạng 1 → đo H2 trên vùng vết → tra hồ sơ H6 → mỗi box: **giữ + gợi lớp · loại (rác) · báo người · ngoài phân phối**; so 2 nhánh trên **lô Stage 1 mới** (không pilot / Q4 / E3): (A) Hạng 1 hiện tại · (B) Hạng 1 + tra cứu | RF `p23_hydro1` · H6 · lô LineVue mới chưa dùng · người xác nhận | Báo cáo: công người / ảnh A vs B · số vết thật bị loại nhầm · **tỉ lệ "báo người" đúng** (Grok) · danh sách đặc tính dùng tự động / chỉ hỗ trợ | **Giữ B khi:** công / ảnh giảm (mốc đề xuất ≥ 15 % — GPT) **và** vết thật bị loại nhầm không tăng; thước = công người, kèm P / R theo **nhãn người đã duyệt của chính lô** | README 0,5 phiên · chạy 1 phiên · **người xác nhận lô 2–4 giờ** | Claude · người gán nhãn |

### Sau vòng scratch — có điều kiện (không làm trước khi H8 có kết quả)
| # | Hạng mục | Chi tiết làm gì | Điều kiện mở | Đầu ra | Thời gian |
|---|---|---|---|---|---|
| H9 | Lặp H2 → H8 cho **deposit**, rồi **crush / abrasion** | dùng lại khung đã khoá | H8 có kết quả (đạt hay không vẫn học được cách làm) | hồ sơ deposit / crush v0.1 | ~1 tuần / lớp (ước) |
| H10 | **Hydro song song H0–H3** (GPT): H0 LineVue hiện hành · H1 thêm Hydro cùng lớp · H2 Hydro lớp mới · H3 trộn cân bằng | tập kiểm LineVue cố định; tụt → quay về H0 | D3 được duyệt + có tập kiểm LineVue người xác nhận | báo cáo chọn cách thêm Hydro | 1–2 phiên / nhánh, train trên máy Andy (QĐ 201) |
| H11 | **Chuẩn hoá nhãn train + mẫu âm khó → fine-tune RF** | chỉ trên mẫu người đã duyệt theo luật đã khoá; không tự sửa nhãn cũ bằng bảng | đặc tính FINAL (D6) **và** ≥ ~100 vết / lớp đã chuẩn hoá (mốc GPT 100–300) | RF mới so `p23` trên lô mới | ≥ 2 phiên (ước) |
| H12 | **Nghiệm thu E3** (ALN-030 / W4 RPT-045) | chấm cấu hình đã chọn **một lần**, khoá sha | Andy nói "nghiệm thu"; lưu ý E3 cũng vẽ theo mắt (T26) → chỉ là số tương đối | báo cáo nghiệm thu | 1 phiên |

### Lịch gộp
```
Tuần 1  H0 (Andy) ──► H1 ─┬─► H2 EXP-110 ──► H3 REF-018 V3
                          └─► H4 chấm mù lần 1 ······ (≥ 48 giờ) ······ lần 2
Tuần 2  H5 xác nhận mẫu (người 2–4 giờ) ──► H6 EXP-111 hồ sơ scratch LineVue
Tuần 3  H7 log ──► H8 EXP-112 tra cứu sau RF trên lô mới (người 2–4 giờ) ──► kết luận vòng scratch
Sau     H9 deposit → crush  ·  H10 Hydro H0–H3  ·  H11 train lại RF (có điều kiện)  ·  H12 E3
```
**Phụ thuộc cứng:** H1–H4 cần H0 · H6 cần H2 + H3 + H5 · H8 cần H6 + H7 + lô mới. **Chạy song song được:** H2 với H4; H5 bắt đầu được ngay khi có H1 (không cần chờ H2).
**Tổng ước vòng scratch:** Claude ~8–9 phiên · người ~5–9 giờ (H0 · H4 · H5 · H8) · 0 USD.

## 3. Phân tích tối ưu của Claude
### 3.1 So lịch 3 tuần của GPT — Claude đổi gì, vì sao
| # | GPT / tư vấn đề xuất | Claude tối ưu | Lý do / bằng chứng | Lợi |
|---|---|---|---|---|
| T1 | Tuần 1 khoá khung đo từ đầu | **Dùng lại code đo đã có** (EXP-095 / 096 / 097 / 101, `tieu_chuan.py`): H2 chủ yếu là ghi định nghĩa + version + test, không viết phép đo mới | Các đặc tính scratch đã đo ở 4 thử nghiệm; thiếu là **hồ sơ** (n · vùng đo · version), không thiếu code (§2.2c) | Tuần 1 ngắn, ít rủi ro |
| T2 | 2 người độc lập + người thứ 3 cho mẫu khó (GPT P32) | **Thay bằng Andy chấm mù 2 lần (H4)**, gộp vào cùng trang review H5 | Hiện chỉ có Andy; QĐ 192 không giao CVAT cho Andy; trang review ALN-282 đã có, chỉ thêm chế độ "mù" | Không cần người thứ 2; vẫn đo được độ tin của thước |
| T3 | Kho mẫu người xác nhận (GPT Q5, Copilot) | **Nguồn = 10.249 box RF đã nháp** (ALN-282), chọn mẫu phân tầng — người chỉ bấm, không vẽ | Đúng chủ trương "máy đề xuất, người xác nhận" (QĐ 119); RF phủ 95–97 % vết | Công người thấp nhất cho cùng số mẫu |
| T4 | Ngưỡng ở p10–p15 phía lỗi (Grok G14) | **Ngưỡng trên cả 2 phân bố** lỗi + nền lành / âm khó | Chỉ nhìn phía lỗi không biết báo nhầm bao nhiêu | Tránh bảng "giữ hết" |
| T5 | Thước Q4 / E3 làm tập kiểm (Grok G26) | **Chỉ lô Stage 1 mới + người xác nhận** cho H8; E3 để riêng nghiệm thu một lần (H12) | Q4 chung 9 / 10 video với pilot (T24); E3 vẽ theo mắt (T26) | Số không bị rò |
| T6 | Train RF 1 lần trong 2–3 tuần (Grok G33) | **Không train RF** trong vòng scratch; H11 có điều kiện | Pilot 76 vết / mọi lớp < mức tối thiểu chính Grok nêu; EXP-049–051 / 063 train lại chưa thắng `p23` | Không tốn phiên vào hướng đã thua 4 lần |
| T7 | Khe < 0,5 sợi → gộp 1 box (Grok G18) · dịch toàn bộ ngưỡng z (G23) | **Không dùng** | EXP-109: luật này thực chất bỏ box trùng, R vết dài thấp nhất · EXP-095: 0 / 8 chuyển | Không lặp lại thử nghiệm đã hỏng |
| T8 | 9 lớp / nhiều lớp cùng lúc | **Scratch trước** (D5), lớp sau dùng lại khung (H9) | Scratch có nhiều dữ liệu nhất (Hydro 142 mask + LineVue 201 box) | Một lớp xong trọn vẹn, có cách làm cho lớp sau |

### 3.2 Ánh xạ với kế hoạch cũ RPT-045 (sau CONS-065) — tránh làm trùng
| RPT-045 | Tình trạng | Trong kế hoạch này |
|---|---|---|
| W1 EXP-102 truy vết | DONE (QĐ 269) | — (đã dùng làm điểm xuất phát §1) |
| W2 EXP-103 thời gian | chưa làm | **H7** (giữ) |
| W3 FID-017 trang review v3 | chưa làm | **H5** (gộp, thêm chế độ mù H4) |
| W4 EXP-080 nghiệm thu E3 | chờ Andy | **H12** (để sau, số tương đối) |
| W5 EXP-104 luật · W9 EXP-106 xếp hạng / RAG | DONE KHÔNG ĐẠT (QĐ 270 / 273) | **thay** bằng H6 + H8 (tra cứu theo đặc tính đã kiểm, thước công người) |
| W6 EXP-105 vùng dày đặc | chưa làm | để sau H8; dùng 3 khái niệm GPT (Review ROI · instance · cluster) khi làm |
| W7 EXP-101 Gabor | DRAFT | đặc tính hướng Gabor **vào danh sách H2** nếu Andy duyệt EXP-101; không chạy riêng trước |
| W8 EXP-047 định nghĩa "là lỗi" | chưa làm | **H1** (cây lớp) + H5 (ảnh neo từ kho người xác nhận) |
| W10 FID-021 bảng v3 | chưa làm | **H3** (REF-018 V3) |
→ Đề xuất: RPT-045 giữ làm lịch sử; **RPT-046 là kế hoạch hiện hành** cho phần đặc tính kỹ thuật.

### 3.3 Rủi ro và cách chặn
| Rủi ro | Dấu hiệu | Cách chặn |
|---|---|---|
| Vòng lặp tự xác nhận (bảng tự quyết nhãn rồi tự chấm) | Số tốt trên kho, xấu trên lô mới | Kho H5 chia theo video; H8 chỉ dùng lô mới; bảng không gắn nhãn tập kiểm (GPT P59) |
| Thước người không ổn | H4 Andy tự đồng ý thấp | Sửa định nghĩa lớp (H1) trước khi đo H6 |
| Đo phụ thuộc vùng (mask người ≠ SAM) | H2 độ lệch lớn | Gắn cờ đặc tính, không dùng tự động |
| Không đủ mẫu một loại cáp | H5 thiếu cỡ mẫu | Hồ sơ cáp đó giữ COLD_START → mọi box "báo người" |
| Lại thành "nhiều số không kiểm" (GPT §19) | REF-018 V3 thêm dòng không có n / vùng đo | Test H3 chặn (không lên MEASURED) |

## 4. Kết luận
1. Ba tư vấn đồng thuận và khớp bằng chứng dự án: **đặc tính kỹ thuật dùng để tra cứu sau khi RF tìm vùng**, không để thay detector, không ép ngưỡng chung Hydro ↔ LineVue (EXP-095 0 / 8).
2. Vấn đề hiện tại không phải thiếu phép đo mà **thiếu hồ sơ đo đáng tin** (REF-018 V2: 0 / 61 dòng duyệt) và **thiếu thước công người** — nên làm **khoá khung đo** trước, rồi **kiểm trên lô mới bằng công người**.
3. Vòng scratch ~3 tuần, 0 USD, người ~5–9 giờ; trả lời được câu then chốt: **tra cứu đặc tính có làm giảm công người / ảnh không** (H8). Nếu không giảm → dừng hướng bảng đặc tính cho tự động, giữ làm tài liệu hỗ trợ người gán nhãn.

## 5. Đề xuất — Andy quyết
| # | Đề xuất | Claude khuyên |
|---|---|---|
| P1 | Duyệt **D1–D9** (CONS-066 §6) — D8 theo đề xuất Claude: bóng / loá / đổi màu = cờ, chấm đen đo tách deposit / cảnh báo | Duyệt cả gói |
| P2 | Duyệt **kế hoạch này (RPT-046)** làm kế hoạch hiện hành cho đặc tính kỹ thuật; RPT-045 W5–W10 thay theo §3.2 | Duyệt |
| P3 | Cho Claude viết **H1 + README EXP-110 (H2)** ngay sau QĐ | Có |
| P4 | Người xác nhận H5 / H8: **Andy** hay người gán nhãn Kinectrics? | Andy làm H4 (20 phút × 2); H5 / H8 nên là người gán nhãn nếu có — nếu không, Andy làm theo trang review (chỉ bấm, không vẽ) |

## 5A. ALN-298 — Phiếu quyết định D1–D9 (Andy Tin #1357 "viết lại bài bản chi tiết đầy đủ")
Cách dùng: mỗi dòng Andy ghi **Đồng ý / Sửa (ghi sửa gì) / Không**. Gõ "ok D1–D9" = đồng ý toàn bộ cột "Claude khuyên". Có QĐ → Claude ghi QĐ + cập nhật bộ FINAL + pipeline.html cùng lượt (H0), rồi làm H1 / H2.

### 5A.1 Bảng tóm tắt
| Mã | Quyết gì (lời thường) | Claude khuyên | Mở việc nào | Andy chọn |
|---|---|---|---|---|
| D1 | Kiến trúc: **một RF chung tìm vùng + bảng đặc tính tra cứu sau**, đo chung, ngưỡng riêng theo nguồn / cáp (B); làm **LineVue trước** (D) | Đồng ý | H1–H8 | |
| D2 | **Cùng cách đo** cho Hydro + LineVue, **không bắt cùng ngưỡng** | Đồng ý | H2 · H3 · H6 | |
| D3 | LineVue = hồ sơ dùng thật ưu tiên; Hydro = hồ sơ riêng + dùng **khởi tạo RF** (giữ `p23_hydro1`) | Đồng ý | H6 · H10 | |
| D4 | Cây lớp nhiều tầng; tách **lớp lỗi · thuộc tính · trạng thái cảnh báo** | Đồng ý | H1 | |
| D5 | Làm **scratch trước**, rồi deposit, rồi crush / abrasion | Đồng ý | H2–H8 · H9 | |
| D6 | Chỉ đưa đặc tính vào RF (train) khi đã **FINAL + kiểm chứng độc lập** | Đồng ý | H11 (khoá đến lúc đủ) | |
| D7 | Thước quyết định cuối = **công người / ảnh** + giới hạn bỏ sót; IoU box vẽ tay chỉ tham khảo | Đồng ý | H7 · H8 · FID-000 | |
| D8 | Chấm đen · bóng · loá · đổi màu: lỗi hay không? | Tách từng loại (5A.2 D8) | H1 · H5 | |
| D9 | Andy chấm mù ~30 vùng 2 lần cách ≥ 48 giờ để biết độ ổn của thước người | Đồng ý | H4 | |
| D10 | REF-018 V2 **ngừng thêm ngưỡng**; dựng **V3** có trạng thái thật, không xoá số cũ | Đồng ý | H3 | |
| D11 | Gửi tiếp Grok vòng 2, hay quyết theo 3 bản đã có? | **Không gửi** — 3 / 3 đã đồng thuận phần chính; Grok sai 4 chỗ chi tiết đã ghi §5 CONS-066 | — | |

### 5A.2 Chi tiết từng điểm
**D1 — Kiến trúc B, thứ tự D**
| Mục | Nội dung |
|---|---|
| Câu hỏi | Xây đặc tính kỹ thuật **tách riêng từng nguồn (A)**, **đo chung + ngưỡng riêng, một RF chung (B)**, hay **gộp hết (C)**? Làm LineVue trước (D) hay Hydro trước (E)? |
| Nghĩa đơn giản | RF (một model) chỉ việc **tìm chỗ nghi lỗi**. Sau đó máy **đo** chỗ đó (góc, độ tối, nhám…) và **tra bảng** của đúng loại cáp để gợi lớp hoặc nói "không chắc → người xem". |
| Phương án | A tách riêng: tốn công duy trì, khách mới ít ảnh không làm được (QĐ 259) · **B** · C gộp: EXP-095 cho thấy ngưỡng không chuyển nguồn (0 / 8) · D LineVue trước · E Hydro trước: EXP-020 RF Hydro trên LineVue R tâm 0,07 |
| Tư vấn | Copilot B+ · GPT B + D · Grok B + D — **3 / 3** |
| Bằng chứng | EXP-095 (0 / 8 chuyển nguồn) · EXP-027 (Hydro khởi tạo RF tốt hơn COCO: R tâm 0,567 vs 0,433) · EXP-102 (RF thô phủ 95–97 % vết) |
| Nếu duyệt | Bộ FINAL (CONS-040 · lưu đồ ô 5) thêm tầng "đo + tra cứu sau RF"; mở H1–H8 |
| Nếu không | Giữ Hạng 1 như hiện tại; không có cách tự gọi lớp / tự loại rác theo bằng chứng → công người không giảm (Q4 2,59 > 1,83) |

**D2 — Đo chung, không ép ngưỡng chung**
| Mục | Nội dung |
|---|---|
| Câu hỏi | Đặc tính dùng **cùng định nghĩa + cùng code đo** ở mọi nguồn, nhưng **ngưỡng** được phép khác theo nguồn / cáp? |
| Nghĩa đơn giản | "Góc trục scratch" đo giống nhau ở Hydro và LineVue; nhưng "bao nhiêu độ thì là scratch" có thể khác. |
| Tư vấn | GPT (câu then chốt: đặc tính ≠ ngưỡng) · Copilot · Grok — 3 / 3 |
| Bằng chứng | BANG_CHINH: độ sáng scratch **ngược chiều** giữa 2 nguồn; nhám / cạnh cùng chiều · EXP-095 AUC trong nguồn 0,85–1,00 nhưng ngưỡng không chuyển |
| Nếu duyệt | Mỗi đặc tính có 4 trạng thái (COMMON · đo chung-ngưỡng riêng · riêng nguồn · chưa kiểm) — H6 |
| Nếu không | Phải chọn 1 ngưỡng chung → đã đo hỏng (EXP-095), hoặc đo khác nhau mỗi nguồn → không so được |

**D3 — LineVue ưu tiên, Hydro hỗ trợ**
| Mục | Nội dung |
|---|---|
| Câu hỏi | LineVue là nơi dùng thật (khách); Hydro chỉ làm hồ sơ riêng + nguồn khởi tạo RF, **không** quyết ngưỡng LineVue? |
| Tư vấn | GPT D3 · Copilot (Hydro = kiến thức chuyên gia) · Grok (khởi tạo từ Hydro) |
| Bằng chứng | EXP-027 Hydro làm nền RF tốt hơn · EXP-020 RF Hydro thẳng trên LineVue kém · EXP-049–051 / 063 train lại chưa thắng `p23_hydro1` |
| Nếu duyệt | Giữ RF `p23_hydro1`; đặc tính Hydro đo song song (H6), thêm Hydro vào train theo 4 nhánh H0–H3 sau (H10) |
| Nếu không | Phải chọn Hydro trước (E) → kéo dài, kết quả không dùng thẳng cho LineVue |

**D4 — Cây lớp nhiều tầng, tách lớp / thuộc tính / trạng thái**
| Mục | Nội dung |
|---|---|
| Câu hỏi | Dựng cây L0 (LỖI / KHÔNG LỖI / KHÔNG CHẮC) → L1 nhóm → L2 lớp → L3 biến thể; "tối, mảnh, xiên, dày đặc" là **thuộc tính**, "cảnh báo, không chắc" là **trạng thái**, không phải lớp? |
| Nghĩa đơn giản | Không đẻ thêm lớp kiểu "scratch dày đặc tối"; một vết = 1 lớp + vài thuộc tính. Vùng trộn nhiều vết = **vùng hỗn hợp** có danh sách vết, không tạo lớp ghép. |
| Tư vấn | GPT (L0–L3, Review ROI · instance · cluster) · Copilot (ontology, `region_mixed`) · Grok (lõi chung · riêng nguồn · cảnh báo) |
| Bằng chứng | QĐ 84 bộ lớp 3 tầng (cùng tinh thần) · QĐ 18 Hydro 7 lớp không `other` (giữ nhãn Hydro gốc) |
| Nếu duyệt | H1: `CANONICAL_CLASSES v0.1` + bảng ánh xạ nhãn nguồn → lớp chuẩn |
| Nếu không | Danh sách lớp phẳng như hiện tại → khó xử lý vùng dày đặc, chấm đen / bóng không có chỗ đặt |

**D5 — Scratch trước**
| Mục | Nội dung |
|---|---|
| Câu hỏi | Làm trọn một lớp (scratch) trước khi sang deposit, crush / abrasion? |
| Tư vấn | GPT D5 · Copilot · Grok (scratch + deposit + abrasion) |
| Bằng chứng | Scratch có nhiều dữ liệu nhất: Hydro 515 box · 142 mask · LineVue 171 + 30 box; đã có 4 thử nghiệm đo (EXP-096…098, 100) |
| Nếu duyệt | H2–H8 chỉ scratch; H9 lặp cho deposit sau |
| Nếu không | Làm nhiều lớp cùng lúc → dàn trải, không lớp nào xong (GPT P66) |

**D6 — Chỉ đưa đặc tính FINAL vào RF**
| Mục | Nội dung |
|---|---|
| Câu hỏi | Đặc tính chỉ được dùng để **sửa nhãn train / train lại RF** khi đã FINAL + kiểm chứng độc lập (không phải ngay)? |
| Nghĩa đơn giản | Andy muốn "dùng đặc tính để RF học giỏi hơn" (Tin #1339) — vẫn làm, nhưng **sau** khi đặc tính đã chứng minh đúng trên lô mới; nếu không, bảng sai sẽ dạy RF sai rồi tự chấm đúng (vòng lặp tự xác nhận). |
| Tư vấn | GPT (không train RF trong 3 EXP đầu) · Copilot (3 giai đoạn) · Grok (muốn train 1 lần trong 2–3 tuần — Claude không nhận, G33) |
| Bằng chứng | Pilot 76 vết cho mọi lớp < mức tối thiểu cả GPT (100–300) lẫn Grok (80–120 / lớp) · train lại 4 lần chưa thắng `p23` |
| Nếu duyệt | H11 khoá tới khi đủ điều kiện |
| Nếu không | Train sớm trên ít mẫu → rủi ro lặp EXP-063 (thua `p23`), tốn phiên GPU máy Andy |

**D7 — Thước cuối = công người / ảnh**
| Mục | Nội dung |
|---|---|
| Câu hỏi | Quyết giữ / bỏ thay đổi theo **công người / ảnh** (thời gian + thao tác) kèm giới hạn bỏ sót; P / R theo IoU với box vẽ tay chỉ để tham khảo? |
| Tư vấn | 3 / 3 (GPT §15.6 "tiêu chí quyết định"; Grok thêm "tỉ lệ báo người đúng") |
| Bằng chứng | CA-048 + T26 / T27: box Andy vẽ và GT Hydro vẽ theo mắt → IoU không là thước chuẩn · RPT-039: nháp 2,59 vs vẽ tay 1,83 thao tác / ảnh |
| Nếu duyệt | H7 log công + H8 so công; FID-000 thêm cột công người khi sửa |
| Nếu không | Tiếp tục tối ưu theo IoU box vẽ tay → lặp lại vòng EXP-104…109 |

**D8 — Chấm đen · bóng · loá · đổi màu**
| Mục | Nội dung |
|---|---|
| Câu hỏi | Bốn hiện tượng LineVue này là **lỗi**, **lớp riêng**, hay **tình trạng bề mặt (cờ, không tính lỗi)**? |
| Tư vấn (khác nhau) | Copilot: không lỗi / tình trạng bề mặt · GPT: bóng không tự động là lỗi, đổi màu "bất thường bề mặt", chấm đen phải tách · Grok: lớp riêng nguồn LineVue, mốc nhẹ = cảnh báo |
| Bằng chứng | QĐ 215 (loá = cờ) · QĐ 219 / 220 (deposit ↔ mốc, overheat = deposit) · QĐ 261 deposit LineVue cũ không dùng · chưa có đặc tính đo tách đổi màu khỏi ánh sáng |
| **Claude khuyên** | **Bóng · loá** = KHÔNG LỖI, gắn cờ · **Chấm đen** = đo: đạt đặc tính deposit → **deposit (lỗi)**; bụi / mốc nhẹ / dưới ngưỡng → **cảnh báo, không tính lỗi** · **Đổi màu** = thuộc tính / cờ "bất thường bề mặt", **không tính lỗi** tới khi có đặc tính phân biệt được với ánh sáng |
| Nếu duyệt | H1 đặt 4 hiện tượng vào L0 / thuộc tính; H5 có nút lý do "bóng / loá / chấm đen / đổi màu" → thành **mẫu âm khó** cho tra cứu |
| Nếu không (Andy muốn tính lỗi) | Thêm lớp L2 riêng LineVue; cần đo đặc tính + mẫu riêng cho mỗi hiện tượng (thêm ~1 tuần / hiện tượng) |

**D9 — Thử độ nhất quán của Andy**
| Mục | Nội dung |
|---|---|
| Câu hỏi | Andy chấm mù ~30 vùng 2 lần, cách ≥ 48 giờ? |
| Nghĩa đơn giản | Nếu chính người chấm lần 1 và lần 2 khác nhau ở một lớp, thì máy cũng không thể "đúng" hơn ở lớp đó — biết trước để không đuổi số ảo. |
| Tư vấn | Copilot đề xuất · GPT (2 người độc lập — hiện không có người thứ 2) |
| Nếu duyệt | H4: Claude dựng trang (0,3 phiên), Andy ~20 phút × 2 lần |
| Nếu không | Không biết trần thước người; kết quả H6 / H8 khó diễn giải |

**D10 — REF-018 V3**
| Mục | Nội dung |
|---|---|
| Câu hỏi | Ngừng thêm ngưỡng vào V2; dựng V3 (Excel để duyệt, logic trong code có test), chuyển 61 dòng cũ với trạng thái thật, **không xoá số cũ**? |
| Bằng chứng | CONS-066 §2.2c: 61 dòng · n 12 · AUC 10 · vùng đo 10 · version phép đo 0 · APPROVED 0 · GPT §19 "một bảng nhỏ, đo lặp lại được, có kiểm chứng giá trị hơn bảng lớn toàn REVIEW / TẠM" |
| Nếu duyệt | Sửa QĐ 262 (BANG_CHINH là bảng chính) → V3; H3 |
| Nếu không | Bảng tiếp tục lớn lên mà không biết dòng nào dùng được |

**D11 — Gửi tiếp Grok?**  Claude khuyên **không**: phần chính 3 / 3 đã đồng thuận; 4 chỗ Grok sai (G9 · G18 · G23 · G33) đã có bằng chứng phản bác trong dự án. Gửi tiếp chỉ khi Andy muốn hỏi riêng D8.

## 6. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.3 | 2026-11-13 | + §1A bảng đặc tính kỹ thuật: 61 dòng V2 theo lớp · 12 dòng scratch (Hydro mask / LineVue box, chiều, xếp sơ bộ V3) · 5 đặc tính đề xuất thêm · trường V3 (Andy Tin #1359) |
| v0.2 | 2026-11-13 | + §5A phiếu quyết định ALN-298 D1–D11 (tóm tắt + chi tiết: câu hỏi · nghĩa đơn giản · tư vấn · bằng chứng · nếu duyệt / không) (Andy Tin #1357) |
| v0.1 | 2026-11-13 | Bản đầu từ CONS-066 REPORT v0.6 (Andy Tin #1356): 12 hạng mục H0–H12, 4 giai đoạn, phân tích tối ưu 8 điểm, ánh xạ RPT-045, rủi ro, kết luận, 4 đề xuất |
