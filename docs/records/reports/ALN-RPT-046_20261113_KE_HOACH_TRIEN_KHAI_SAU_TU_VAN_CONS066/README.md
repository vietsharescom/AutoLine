# ALN-RPT-046 — Kế hoạch triển khai sau tư vấn CONS-066 + CONS-067: đặc tính kỹ thuật lỗi cáp (hạng mục · đầu vào · đầu ra · đánh giá · thời gian) + phân tích tối ưu của Claude
ID: ALN-RPT-046 | Version: v1.3 | Status: DRAFT — **BẢN CUỐI trình Andy duyệt** (QĐ 276: Andy đồng ý cập nhật theo tư vấn + đề xuất Claude, Tin #1385; mỗi thử nghiệm vẫn cần README duyệt trước khi chạy — QĐ 109) | Date: 2026-11-13
Truy vết: SRS-S1-004 · SRS-CS-004 · SRS-DATA-001 / 002 · [ALN-CONS-066 REPORT v0.9](../../consultations/ALN-CONS-066_20261113_CONSULTATION_REPORT_TONG_HOP_TU_VAN_DAC_TINH_KY_THUAT.md) · [ALN-CONS-067 REPORT v0.3](../../consultations/ALN-CONS-067_20261113_CONSULTATION_REPORT_TONG_HOP_TU_VAN_QUY_CHUAN_VE_BOX.md) · [Grok đánh giá chéo](grok_danh_gia_cheo_v1.0_20261113.md) · [GPT audit](gpt_audit_v1.0_20261113.md) · [ALN-RPT-045](../ALN-RPT-045_20261113_KE_HOACH_CHI_TIET_SAU_TU_VAN/README.md) (kế hoạch sau CONS-065) · [ALN-RPT-039](../ALN-RPT-039_20261112_HANG1_B3_CHI_RF/README.md) (số B3 / vẽ tay) · CA-048 · tranh luận T24–T28 (ALN-RPT-038 §9b) · QĐ 92 / 107 / 109 / 119 / 192 / 201 / 215 / 262 / 268–274
Owner: Andy Phan | Author: Claude AutoLine | Backlog: ALN-299 (kế hoạch này) · ALN-298 (D1–D11 + E1–E9) · ALN-282 · ALN-030 · ALN-290
Yêu cầu: Andy phiên 45, Tin #1356 *"tôi cần báo cáo đề xuất kế hoạch làm gì từ bảng phân tích tư vấn. có cột tên hạng mục chi tiết làm gì đầu vào là gì, mong đợi ra là gì? đánh giá thế nào? thời gian bao lâu. nghĩa là kế hoạch triển khai sau tư vấn có phân tích claude tối ưu thế nào kết luận và đề xuất"*

> **Kế hoạch chuẩn APPROVED (QĐ 277, Tin #1388) — làm theo file này: [ALN-RPT-046_KE_HOACH_CHUAN_v1.4.md](ALN-RPT-046_KE_HOACH_CHUAN_v1.4.md)** (+ Word) — khung GPT, nội dung bản này (Andy Tin #1386). README này là bản làm việc chi tiết v1.3.

## 0. Đọc nhanh (1 phút)
- **Mục đích (QĐ 107 / 119):** giảm công người gán nhãn. Hiện nháp máy (Hạng 1) **chưa ít công hơn vẽ tay**: Q4 **2,59 thao tác / ảnh** so vẽ tay **1,83** (RPT-039) — người phải xoá nhiều box rác, máy chưa tự nói "box này là lỗi gì, chắc hay không".
- **Nguồn kế hoạch:** 2 đợt tư vấn × 3 AI — **CONS-066** (đặc tính kỹ thuật tách / gộp Hydro ↔ LineVue) + **CONS-067** (quy chuẩn vẽ box có số) — rồi **Grok đánh giá chéo** (v1.0 → v1.1) và **GPT audit lần cuối** (v1.0 → v1.2). Mọi ý từng bị Claude bỏ do áp QĐ cũ như rào đã đưa lại (QĐ 275).
- **Hướng (3 / 3 AI):** RF chung chỉ **tìm vùng** → máy **đo đặc tính** trên vùng vết → **tra hồ sơ theo loại cáp** → giữ + tên lớp + mức / xem lại / bỏ; đo chung, **ngưỡng riêng theo cáp / nguồn**; LineVue trước, Hydro hỗ trợ; **chưa train lại RF**.
- **Kế hoạch (§2): 19 việc V1–V19 · 5 giai đoạn · mục tiêu ~4 tuần cho V1–V14 · Claude ~27–31 phiên · Andy ~7–12 giờ + người 2 ~4–6 giờ · 0 USD.** Làm trước: **V1–V3** (máy, ngay) + **V4 quy chuẩn vẽ box** (thước người chung cho mọi phép đo sau). Thử nghiệm chốt: **V14 A/B** — tra cứu đặc tính sau RF **có giảm công người / ảnh trên lô mới không**.
- **Không có rào chặn (QĐ 275).** Chỗ dừng Andy giữ: duyệt README trước khi **chạy** từng thử nghiệm (QĐ 109) · gold / E3 không train, E3 chỉ nghiệm thu 1 lần · LineVue v1.5 khoá (QĐ 92) · không tốn tiền (QĐ 201).
- **Andy cần làm:** trả lời §5 — "duyệt" (hoặc sửa dòng nào trong D1–D11 / E1–E9).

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

### 1A.2 Scratch — 12 dòng hiện có (đầu vào trực tiếp của V7)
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
| gabor_response | Đáp ứng lọc Gabor theo hướng lệch sợi | z | GPT Q4 · CONS-065 Q2 | **v0.5 (GPT L3):** đo ngay trong H2 như mọi đặc tính; EXP-101 (tách vết bằng Gabor) là việc riêng |
| phan_nhanh | Số điểm đầu mút / điểm nối trên skeleton | số | GPT L9 | vết dài vỡ mảnh / vùng dày đặc |
| box_mask_overlap · box_rong_soi | Tỉ lệ box phủ mask · bề rộng box / bề rộng sợi | 0–1 · lần | GPT L9 | đo hình học box so vết thật — đầu vào sửa hình box (H8+ d) |
| nen_5_truong | `local_delta` · `local_abs_delta` · `local_robust_z` · `background_median` · `background_mad` (lưu cả dấu) + đối chứng **Retinex** | — | GPT L7 | truy lại được số đo nền; giá trị gốc không ghi đè |
| physical_depth · depth_status | Độ sâu vật lý (chỉ khi có đo 3D) · trạng thái NOT_MEASURED / VISUAL_PROXY / 3D_MEASURED | mm · nhãn | GPT L8 | không ghi depth_mm từ ảnh RGB |
| kc_mep_cap | Khoảng cách tới mép cáp (v0.4) | sợi | Grok G40 | mép cáp hay báo nhầm (bóng / mép sáng) |
| muc_do · loai_tru | Mức độ nghiêm trọng (nhẹ / rõ / nặng) · thuộc tính loại trừ ("không phải lớp này vì…") (v0.4) | bậc · cờ | Copilot C24 · Grok G41 | đầu ra "tên lớp + mức"; giảm nhầm giữa lớp |
| hieu_chinh_mau_kim_loai | Cân bằng màu theo vùng kim loại (đối chứng gray-world) (v0.4) | — | Grok G39 | chỉ nếu dùng b* / C* |

### 1A.4 Mỗi dòng V3 sẽ có thêm (D10, GPT P46)
`vung_do` (mask người / mask SAM / vùng lệch nền / box) · `phep_do` + `version` (hàm + commit) · `n` · `so_video` · `so_cap` · AUC trong nguồn · AUC bỏ-1-cáp · chiều theo từng cáp · `transfer_status` (4 trạng thái) · `decision_eligibility` (được tự quyết / chỉ gợi ý / không) · trạng thái 7 bậc MEASURED → FINAL. Test máy **cảnh báo** (QĐ 275): thiếu `n` / `vung_do` / `version` → không lên MEASURED.

### 1A.5 Bảng đặc tính 7 lớp + 3 nhóm LineVue — khung Specification v1 (v0.4, Copilot C25 / C27 / C28; trạng thái UNVALIDATED, đo dần)
Hiện trạng cột cuối đối chiếu BANG_CHINH §1A.1. Không có số nào ở đây là ngưỡng — chỉ là **cái cần đo**.
| Lớp / nhóm | Bản chất vật lý | Đặc tính chính cần đo | Đặc tính xác nhận | Hiện trạng | Hạng mục |
|---|---|---|---|---|---|
| scratch | cào / xước bề mặt | dài · rộng (sợi) · độ thuôn · góc lệch sợi | coherence · cạnh · nhám · số mảnh | 12 dòng V2 có n + AUC (Hydro mask · LineVue box) | H2 · H6 |
| deposit | vật chất bám bề mặt | diện tích (sợi²) · texture · sáng / tối | màu (b*, C*) · cạnh · độ đồng nhất | 11 dòng V2 chưa n; bộ LineVue cũ không dùng (QĐ 261) | H5b |
| crushed | sợi bị ép / dập | biến dạng tiết diện · lõm · bẹt | lệch viền sợi · độ rộng sợi · mất đối xứng | 7 dòng V2 chưa n | H9 |
| welded strand | sợi nóng chảy / dính | vùng hợp nhất · hình thái kim loại chảy | độ liên tục · ranh giới nóng chảy | 10 dòng V2 chưa n (QĐ 220: chảy = welded) | H9 |
| spaced strand | khe giữa 2 sợi tăng bất thường | bề rộng khe (sợi) · dài khe | lộ lớp dưới · lệch vị trí sợi | 4 dòng V2 chưa n | H9 |
| bent strand | sợi cong / lệch đường | góc lệch · độ cong · độ dịch | tính liên tục sợi | 4 dòng V2 chưa n; cần định nghĩa tách spaced | H9 |
| broken strand | sợi đứt | điểm đứt · đầu sợi · khoảng hở | sợi thò · số đầu đứt | 4 dòng V2 chưa n | H9 |
| **abrasion** (LineVue, QĐ 215) · subtype **gouge / nick** | mòn / mất lớp bề mặt; gouge sâu hơn scratch, nhẹ hơn crushed (ý Andy) | diện tích (sợi²) · dài / rộng (sợi) · L* p10 / p90 | **độ sắc mép** · phương sai texture · coherence | 8 dòng V2 chưa n; **không coi là scratch** | H5b |
| **chấm đen / mốc** (5 nhóm: bụi · mốc · deposit thật · chấm tối khe sợi · bóng) | dấu hiệu nhìn thấy, nghĩa nhãn khác nhau (EXP-047) | diện tích · dài · **circularity** · tương phản cục bộ | coherence · độ sắc mép · **vị trí so sợi** (khe / mặt sợi) | EXP-047 v0.7: dài + tương phản chưa đủ | H5b · D8 |
| **đổi màu / oxy hoá** | tình trạng bề mặt (3 AI cùng: không tự động là lỗi) | ΔL* · Δb* · ΔC* so nền | vân sợi còn nguyên? | chưa đo | D8 (cờ / thuộc tính) |
| **bóng** (v0.5, GPT L10) | hiệu ứng chiếu sáng, không tự động là lỗi | quan hệ hướng chiếu sáng · độ mềm biên | liên tục theo ánh sáng · vân sợi còn nguyên | chưa đo | D8 · mẫu âm khó H5 |
Mọi dòng thêm cột `muc_do` (nhẹ / rõ / nặng) + `loai_tru` (Copilot C24). Hồ sơ hiệu chỉnh theo **cáp × camera × ánh sáng** (C21).

## 2. Kế hoạch triển khai — bảng việc V1–V19 (bản cuối v1.3; viết lại gọn ở v1.0 — Andy Tin #1382)
**Đây là danh sách việc sẽ làm** (thay toàn bộ bảng H0–H17 cũ — giữ ở Phụ lục A làm lịch sử). Gom đủ ý 2 đợt tư vấn (CONS-066 + CONS-067 · GPT · Copilot · Grok), **bỏ trùng**, đánh số **V1 → V19 theo thứ tự làm**. Thời gian = **ước của Claude** (1 phiên ≈ một buổi làm việc); mọi con số ở cột "Đánh giá" là **mốc nháp** — chốt trong README từng thử nghiệm. Không có rào chặn (QĐ 275): chỉ việc **chạy thử nghiệm** cần Andy duyệt README (QĐ 109). Số EXP thật đặt khi viết README (dự kiến từ EXP-110).

### 2.1 Bảng việc
| # | Việc | Làm gì (cụ thể) | Đầu vào | Đầu ra mong đợi | Đánh giá thế nào | Thời gian (ước) | Ai | Gộp từ (bản cũ · nguồn ý) |
|---|---|---|---|---|---|---|---|---|
| **GIAI ĐOẠN 1 — CHUẨN BỊ (máy làm ngay, không cần chờ)** |||||||||
| **V1** | **Cây lớp + bảng ánh xạ** | L0 LỖI / KHÔNG LỖI / KHÔNG CHẮC → L1 nhóm (Material Removal · Deformation · Strand Separation · Fusion · Surface Deposit · Non-defect) → L2 lớp → L3 biến thể; lớp cha **SURFACE_DAMAGE**; subtype **abrasion / gouge-nick**; tách **lớp · thuộc tính · trạng thái**; bảng `nhãn nguồn → lớp chuẩn → độ tin → mapping_rule_version`; LineVue không đổi định nghĩa Hydro; chấm đen / bóng / loá / đổi màu xếp theo **D8** (3 cách để Andy chọn) | danh sách lớp Hydro + LineVue · QĐ 18 / 84 / 215 / 220 | `CANONICAL_CLASSES v0.1` + `SOURCE_CLASS_MAPPING v0.1` (YAML + sheet) | mọi nhãn đang dùng ánh xạ được (test máy); Andy xem | 0,5 phiên + Andy ~20 phút | Claude | H1 · Copilot C35 · GPT P53 / L11 |
| **V2** | **REF-018 V3 — sổ đặc tính 3 phần** | Tách **Defect Spec** (lỗi là gì: định nghĩa dương / âm, ảnh dương / âm) · **Annotation Spec** (người vẽ thế nào) · **Machine Spec** (máy tìm / nối / gọi lớp / từ chối); mỗi dòng có `vung_do` **bắt buộc 1 trong 4: `mask_nguoi` · `mask_SAM_nguoi_chinh` · `pixel_lech_nen` (ghi công thức + tham số) · `box` (tạm, ghi hạn chế)** — **không so Hydro ↔ LineVue khi khác vùng đo** (hiện BANG_CHINH scratch: Hydro mask ↔ LineVue box — phải đo lại cùng loại) (Grok đánh giá chéo P0-1) · `phep_do + measurement_version · n · so_video · so_cap · AUC · transfer_status · decision_eligibility` + trạng thái 7 bậc; chuyển 61 dòng V2 với trạng thái thật, **không xoá số cũ**; ngừng thêm ngưỡng vào V2 | REF-018 V2 BANG_CHINH · V1 | REF-018 V3 + `tieu_chuan.py` đọc V3 + test (cảnh báo khi thiếu n / vùng đo / version) | test xanh; Andy xem mẫu 5 dòng | 1 phiên | Claude | H3 · Copilot K2 / K42 · GPT P45 / P68 |
| **V3** | **Kiểm dữ liệu trước khi đo** | (a) đếm **video LineVue độc lập** (cho V11 / V14) = **không** nằm trong pilot · Q4 · E3 · ảnh train RF · và **chưa dùng chọn ngưỡng / luật** nào (Grok P0-2) · (b) Hydro có trường **mức độ** không · (c) **hướng cáp** Hydro · (d) RF đã cài: số proposal thực tế / ô + **tỉ lệ box trùng** (Grok P1) | kho LineVue · Hydro `cable_*.json` · rfdetr | bảng 4 kết quả | số thật (V0) | 0,5 phiên | Claude | GPT P40 / P49 / P37 · Copilot K26 |
| **GIAI ĐOẠN 2 — QUY CHUẨN VẼ + THƯỚC NGƯỜI (làm trước, vì mọi đo sau cần nhãn theo một chuẩn)** |||||||||
| **V4** | **EXP-A: Quy chuẩn vẽ box (Annotation Spec) v0.1 → v0.2 + đồng thuận** | **(1) Kết quả ngữ nghĩa 3 loại:** CONFIRMED_DEFECT · UNCERTAIN_CANDIDATE · NON_DEFECT — **dài / rộng / tương phản là thuộc tính đo, không tự loại vết** (vết < 1 sợi vẫn có thể là lỗi; QĐ 217 ≥ 0,30 chỉ là bằng chứng hỗ trợ cho vết **tối**). **(2) Định nghĩa hình học đủ để 2 người và code áp giống nhau:** box `(x_min, y_min, x_max, y_max)` · số nguyên hay thực + làm tròn · biên phải / dưới inclusive hay exclusive · clip vào ảnh · mask cùng cỡ ảnh gốc · instance bị che / đứt / mảnh rời (`fragment_ids`) · **tight_box** ôm vùng pixel người xác nhận là lỗi (lề 0) · **review_roi** (lề 1–2 sợi) **không dùng đo diện tích / bề rộng**. **(3)** mức nhẹ / rõ / nặng riêng theo lớp (`severity_label` người + `severity_features` máy) · số phiên bản quy chuẩn. **(4) 30–50 thẻ ảnh mẫu** đủ: dương · âm · không chắc · vùng dày · không vẽ · vẽ liền · vẽ tách · vùng trộn. **(5) Pilot 30 ROI** (≥ 10 dày đặc + vùng thưa, vết dài, vết mảnh, bóng / loá, ca không chắc) → sửa → **v0.2** → **100 ROI xác nhận từ video khác** nhóm đã dùng sửa (thiếu video → ghi "xác nhận nội bộ", không gọi độc lập) | 30 + 100 ROI LineVue phân tầng (RF nháp ALN-282, 3 cáp, nhiều video) · V1 | Annotation Spec v0.1 → v0.2 + thẻ mẫu · bảng bất đồng theo loại | **Báo riêng 5 phần:** (1) đồng thuận lỗi / không lỗi / không chắc · (2) số instance mỗi ROI · (3) lớp + mức (kappa · weighted kappa) · (4) **IoU box sau ghép cặp 1–1 (Hungarian)** + số box không ghép mỗi phía · (5) lệch diện tích / biên mask. Mốc nháp: số instance ≥ 85 % · kappa lớp ≥ 0,70 · kappa mức ≥ 0,60 · median IoU ≥ 0,70. **2 người độc lập = inter-rater; Andy vẽ 2 lần cách ≥ 48 giờ chỉ là intra-rater (độ lặp lại một người) — báo đúng tên, không thay nhau** | 2–3 phiên · Andy ~4 giờ + người 2 ~4 giờ | Claude · Andy · người 2 | H14 + H4 · GPT P5–P25 / P68–P72 · **GPT audit §2.1** · Grok R4–R9 · Grok đánh giá chéo P0-3 |
| **V5** | **Kho mẫu người xác nhận** | Trang review ALN-282 theo quy chuẩn V4: lớp · không lỗi + lý do (bóng · loá · mép cáp · khe sợi · bụi · mốc · phụ kiện · vân bình thường) · không chắc; **box RF chỉ là ứng viên** — vào kho dương khi người xác nhận; chọn mẫu phân tầng (lớp × cáp × video × điểm RF) và **lưu `sampling_stratum`** (để biết kho có lệch về box RF tự tin cao không); nền khó lấy **có chủ đích**; chia theo video. 30–50 dương / lớp / cáp · 50–100 nền khó / cáp là **mục tiêu**, không ép quota — thiếu thì báo số thật | 10.249 box RF / 1.408 ảnh LineVue · V4 | kho dương · nền khó · nền lành · không chắc (JSON có phiên bản + nguồn + lý do chọn) | **báo n · số video · số cáp thật từng nhóm**; 0 ảnh E3 trong kho (máy kiểm) | 0,5 phiên · người 2–4 giờ | Claude · người | H5 · GPT audit §2.2 |
| **V6** | **Ngưỡng "nhìn thấy" bằng số đo** | ≥ 100 vùng (rõ · nhẹ · nền khó; 3 cáp); **tách 3 phần theo video: calibration** (chọn ngưỡng theo lớp × cáp) · **validation** (so phương án, không chỉnh lặp vô hạn) · **test** video giữ riêng (không chỉnh); tách vết tối · vết sáng · abrasion; đo tương phản · dài · rộng (sợi) · diện tích · liên tục → đường P–R / ROC → chọn điểm theo **chi phí bỏ sót + báo nhầm + thao tác người** (không theo tối đa AUC — điều khoản trong README) | kho V5 · V4 | ngưỡng nhìn thấy v0.1 theo lớp × cáp (PROVISIONAL) → V2 | P / R trên phần **test**, bootstrap theo video | 1 phiên | Claude | H14b · GPT P12–P13 · GPT audit §2.2 |
| **GIAI ĐOẠN 3 — ĐẶC TÍNH KỸ THUẬT** |||||||||
| **V7** | **EXP-110: Từ điển đặc tính + kiểm độ ổn định đo** | 3 nhóm: **lõi** (góc · dài / rộng theo sợi · diện tích · tương phản có dấu · liên tục / số mảnh) · **texture** (nhám · cạnh · coherence theo cáp · Gabor) · **ngữ cảnh** (khoảng cách tới lỗi khác · tới mép cáp · box–mask overlap · phân nhánh); thêm độ sắc mép · `depth_visual_proxy` / `deformation_2d_score` · `severity_features`. **Đặc tả máy đọc mỗi đặc tính:** `feature_id · definition · unit · input_representation · measurement_region (1 / 4 loại) · preprocessing_version · formula_version · validity_conditions · invalid_reason · source_domain · sample_count · video_count · cable_count · measurement_code_version`. Nền 3 vòng + cờ `background_unreliable` + lý do; **Gabor lưu bank · scale · wavelength · orientation · gamma · phase · chuẩn hoá · version** (là đặc tính đo, chưa quyết lớp; EXP-101 tách vết là việc riêng); đối chứng chuẩn hoá Retinex · gray-world · vùng kim loại; hồ sơ cáp × camera × ánh sáng | Hydro 142 mask · LineVue box · kho V5 · code đo EXP-095 / 096 / 097 / 101 | `FEATURE_DICTIONARY v0.1` + module đo có version + test | (1) chạy lại cùng đầu vào giống hệt (**chỉ là tính xác định của code**) · (2) **độ ổn định đo:** độ nhạy khi đổi crop · mask (người ↔ SAM) · vị trí cửa sổ nền · ước lượng trục sợi → đặc tính nhạy gắn cờ · (3) 100 % đặc tính đủ đặc tả | 1,5–2 phiên | Claude (máy) | H2 · GPT audit §2.3 · Grok P0-1 |
| **V8** | **EXP-111: Đặc tính chung hay riêng theo cáp / nguồn** | Đo V7 trên kho V5 + Hydro; **trước hết kiểm tương đương vùng đo** Hydro ↔ LineVue (khác vùng đo → không gọi "cùng đặc tính"); 6 bước kiểm; chuyển nguồn 2 chiều + confusion matrix; AUC trên **cả mẫu lỗi lẫn nền**, báo n dương · n âm · số video · KTC; **bootstrap theo video**; **báo riêng từng cáp**; gắn COMMON (chỉ khi định nghĩa + phép đo + chiều diễn giải ổn định; ngưỡng vẫn có thể khác) / đo chung-ngưỡng riêng / riêng nguồn / chưa kiểm; **không tự chuyển ngưỡng vì AUC cao** | V7 · V5 · Hydro | `LINEVUE_SCRATCH_PROFILE v0.1` (PROVISIONAL) + hồ sơ Hydro riêng → V2 | mốc ≥ 0,80 / ≥ 0,75 / không đảo chiều là **bộ lọc sàng lọc nội bộ**, không phải chuẩn; **3 cáp → bỏ-1-cáp = 3 lượt: kiểm độ nhạy, không chứng minh tổng quát** | 1,5 phiên | Claude (máy) | H6 · GPT audit §2.4 |
| **V9** | **EXP-D (a): Khảo sát deposit · abrasion · gouge · crush · chấm đen** (khảo sát, **chưa tự động phân lớp**) | 120–180 vùng **tổng** (không đảm bảo đủ từng lớp), ≥ 5 video; mỗi mẫu có **lớp cha · lớp con · UNCERTAIN** (không ép chọn lớp con); **crush chỉ khi có bằng chứng biến dạng** — chỉ bề mặt → `SURFACE_DAMAGE` + `deformation_visible`; gouge / nick = nhãn ứng viên, định nghĩa bằng thẻ ảnh + người phân xử (không lấy định nghĩa chi tiết kim loại khác); **chấm đen tách nguyên nhân quan sát được** (deposit thật · bụi · mốc · chấm tối khe sợi · bóng) — không suy "đen = deposit"; đo 5 nhóm đặc tính; so 3 cách (lớp riêng · lớp cha + thuộc tính · lớp riêng có quyền "không chắc") | kho V5 · bộ deposit mới Andy chọn (QĐ 261) · V7 | hồ sơ khảo sát từng lớp v0.1 · đề xuất lớp cha / con | confusion matrix + **số mẫu mỗi lớp** + tỉ lệ UNCERTAIN + kết quả theo video + macro-F1 + LOVO; lớp con không ổn → **vận hành dùng lớp cha**, dữ liệu vẫn lưu lớp con ứng viên | 2 phiên · người chung V5 | Claude · người | H5b + H17 (a) · GPT audit §2.5 |
| **V10** | **EXP-C: Kiểm lại nhãn Hydro** | **Bước 0:** kiểm kê số mẫu thật từng tổ hợp **lớp × cáp** — tổ hợp không có ghi `NOT_AVAILABLE`, không lấy bù. **Bước 1:** audit **142 mask scratch** (nguồn tạo · độ phân giải · ranh giới · nhất quán); **không dùng cùng 142 mask vừa tối ưu thuật toán vừa báo kết quả cuối** (chia 2 phần). **Bước 2 — quy trình đúng (sửa lỗi thiết kế v1.0):** (1) người xác nhận vùng + lớp trên ảnh gốc → (2) **người vẽ** mask / box theo V4 → (3) thuật toán pixel / SAM tạo đề xuất **riêng** → (4) người đánh giá độc lập sửa / chấp nhận đề xuất → (5) **so thuật toán với hình học người vẽ**, không so với hình học do thuật toán tạo. Box + lớp chuyên gia vẫn dùng cho detector / ngữ nghĩa | Hydro 4.798 khung · 142 mask · V4 | bảng "phần nhãn Hydro dùng được cho việc nào" theo lớp × cáp → V2 | IoU mask / box người–người · thuật toán–người · boundary F-score · lệch diện tích · số sửa + thời gian | 2 phiên · Andy / Kinectrics vẽ + duyệt ~2–3 giờ | Claude · người | H16 · **GPT audit §2.6** · Grok P1 |
| **GIAI ĐOẠN 4 — MÁY: TÌM VÙNG · NỐI MẢNH · GỌI TÊN** |||||||||
| **V11** | **EXP-B: RF ở vùng dày đặc + luật nối mảnh** (thí nghiệm — **không đổi cấu hình vận hành** khi chưa có QĐ) | **Mật độ phân tầng theo số instance người xác nhận** trong Review ROI (1–2 · 3–5 · ≥ 6 · không đếm được), **không theo số box RF**; video độc lập theo V3 (mục tiêu ≥ 8 video · 200–300 ROI; thiếu → dùng hết, ghi PILOT; không thay video bằng frame liền kề); đóng băng baseline, **đổi 1 yếu tố / lượt**: ô 512 → 384 → 256 vùng dày → độ phân giải → query (**đổi cấu hình mô hình**: xác nhận implementation · checkpoint · fine-tune · `num_select` · VRAM · thời gian; chỉ khi V3 (d) cho thấy ô dày dùng gần hết query) → RF khoanh vùng + pixel tách. **Ghi mỗi lượt ô:** cỡ ô + chồng thật · cỡ ảnh trước / sau resize · **pixel / bề rộng sợi** · cách ghép vết qua biên ô · hợp nhất instance nhiều ô. Nối mảnh M0–M3 với **M3 đặc tả chạy lại được** (hướng trục 2 đoạn · khe theo trục vết · skeleton / ridge từ ảnh / mask nào · đường nối kiểm ở đâu · tương phản nối so nền · điều kiện nối / bắt REVIEW); 15° / 30° · 0,25 / 0,5 / 0,75 sợi là giá trị thử | dự đoán RF đã lưu · V3 · V4 · V5 | báo cáo 3 loại lỗi RF · cấu hình ô / luật nối tốt nhất (đề xuất, không tự áp) | **không tìm thấy** (instance người không có proposal) · **định vị kém** (có proposal, IoU / phủ không đạt) · **sai cấu trúc** (nhập / chia — merge / fragmentation error); recall @0,3 / 0,5 · số instance · số proposal · tỉ lệ trùng · thao tác + giây người / ROI; bootstrap theo video | 3 phiên (máy) · người xác nhận chung V5 | Claude (máy) | H15 + H8+ (b) · **GPT audit §2.7** · Grok P1 |
| **V12** | **EXP-D (b): Benchmark VLM chạy máy** (benchmark — **không dùng tự động**) | Kiểm VRAM · tốc độ · OOM · ổn định theo batch **trước** khi lấy mẫu lớn; mô hình ≤ 3B (Qwen2.5-VL-3B lượng tử hoặc tương đương); **chia video: tập phát triển prompt ≠ tập đánh giá cuối** (không sửa prompt sau khi xem tập đánh giá); lưu **model ID · lượng tử · runtime · prompt version · ảnh đầu vào · thứ tự ảnh mẫu · output nguyên bản**; hỏi 2 lượt; so CV · VLM · CV + VLM trên **cùng crop, cùng người xác nhận, thứ tự trình bày cân bằng**; VLM **không được** tạo GT · sửa mask · tự loại box; mâu thuẫn → CONFLICT_REVIEW | kho V5 · V1 · mô hình miễn phí | quyết định có dùng VLM gợi ý cho hiện tượng nào | **theo từng hiện tượng** (bóng · loá · chấm đen · đổi màu), không chỉ accuracy gộp · tỉ lệ "không chắc" · giây người tăng / giảm · VRAM; nhãn thiếu mẫu → ghi "chưa đủ mẫu" | 1,5 phiên | Claude (máy) | H17 (b) · **GPT audit §2.8** · Grok P1 |
| **V13** | **Đo công người — kiểm chất lượng log** | Log FID-009 ghi **riêng**: mở ảnh / chờ máy · **người xem + thao tác** · tải / chạy model · gián đoạn không liên quan; thao tác giữ · sửa · xoá · vẽ · nối · tách · đổi lớp · báo không chắc; báo **giây người chủ động / ảnh** và **thời gian hoàn tất / ảnh** (không trộn thời gian GPU với lao động người); thử **≥ 30 ảnh** + đối chiếu thủ công một phần | FID-009 | log đã kiểm, sai số thực tế | sai số log ↔ thủ công tính từ phép kiểm (mục tiêu ~±6 %; 10 ảnh cũ chưa đủ) | 0,5 phiên + người ~1 giờ | Claude · người | H7 · **GPT audit §2.9** |
| **V14** | **EXP-112: A/B tra cứu đặc tính sau RF — có giảm công người không** (thử nghiệm chốt; **README mới theo thiết kế dưới**) | **Tầng 1 — A/B công bằng:** A = Hạng 1 hiện tại · B = Hạng 1 + **lookup đặc tính cơ bản** (chưa DINOv2, chưa sửa hình, chưa đổi thứ tự xem); **cùng lô ảnh mới · cùng quy chuẩn V4 · cùng người**; thứ tự A / B **cân bằng hoặc crossover** (giảm hiệu ứng người học / mệt); người chấm không nhìn nhãn cũ. **Tầng 2 — ablation từng nhánh** (chỉ sau khi biết B có lợi không): DINOv2-kNN → sửa hình box / mask → xếp thứ tự xem → kết hợp nhánh đã có bằng chứng riêng | RF `p23_hydro1` · V7–V9 · V13 (log đã kiểm) · lô LineVue mới | báo cáo A vs B + ablation | **Thước chính:** giây người chủ động / ảnh + thao tác / ảnh — báo **median, P25 / P75, phân bố theo ảnh / video** (không chỉ trung bình). **Thước chất lượng:** người xác nhận độc lập trên lô: lỗi thật bị loại nhầm · bỏ sót · tỉ lệ báo người đúng. Mốc ≥ 15 % = **mục tiêu sơ bộ**; định trước mức giảm có ý nghĩa thực tế + KTC + guardrail recall; ít ảnh → ghi PILOT | 2,5 phiên · người xác nhận lô 2–4 giờ | Claude · người | H8 + H8+ · **GPT audit §2.10** |
| **V15** | **Hiệu chỉnh cho khách / cáp mới ít ảnh** (nghiên cứu, ngoài đường găng 4 tuần) | Giả lập bỏ-1-cáp: K = 1 / 3 / 5 / 10 + ảnh cáp lành → chỉnh chỉ đặc tính đã chứng minh cần; kết quả ban đầu chỉ **PROVISIONAL** (gợi ý + quyền từ chối) — **không gọi VALIDATED** vì đạt trên vài mẫu; đối chứng "dịch toàn bộ z" | V7 · V8 | đường K → độ chính xác / báo nhầm | P / R + báo nhầm nền lành của cáp bị bỏ | 1,5 phiên (máy) | Claude (máy) | H13 · GPT audit §2.11 |
| **V16** | **Thêm Hydro vào detector** (nghiên cứu, ngoài đường găng 4 tuần) | H0–H3 + 20 % / 40 % batch (**nhánh thử, không phải mặc định**) · mẫu âm khó + trọng số · RF nhóm L1 · đầu ra riêng theo nguồn; **tập kiểm LineVue cố định, chia theo video, không lọt vào train / chọn checkpoint**; **nhiều seed**; báo tác động theo cáp / lớp | `p23_hydro1` · Hydro · tập kiểm V5 | cách thêm Hydro tốt nhất (hoặc không thêm) | R / P LineVue không tụt (bootstrap, nhiều seed) + công người | 3 phiên (máy Andy, QĐ 201) | Claude (máy) | H10 · GPT audit §2.11 |
| **GIAI ĐOẠN 5 — SAU KHI CÓ KẾT QUẢ** |||||||||
| **V17** | **Chuẩn hoá nhãn + train lại RF** (mở khi có quyết định riêng) | (1) chuẩn hoá một phần nhãn pilot — **chỉ hình học + lớp theo V4**, người làm / xác nhận; vòng đầu **không dùng đặc tính máy tạo nhãn train** · (2) train lại RF: Andy quyết; 80–300 vết / lớp là **mốc lập kế hoạch**, số video · đa dạng hình thái · chất lượng nhãn quan trọng không kém | V4 · kho V5 | (1) nhãn pilot mới (`annotation_version`) · (2) RF mới so `p23` trên lô mới | công người + P / R lô mới | (1) 1 phiên · (2) ≥ 2 phiên | Claude · Andy quyết | H11 · Grok P1 · GPT audit §2.11 |
| **V18** | **Lặp cho lớp còn lại** | welded · spaced · bent · broken: lặp V7 → V8 → V14 **chỉ sau khi khung đo + quy chuẩn lớp đó đã có**; **không sao chép ngưỡng scratch** sang lớp khác (GPT audit §2.11) | kết quả V14 | hồ sơ từng lớp v0.1 | như V8 / V14 | ~1 tuần / lớp | Claude | H9 |
| **V19** | **Nghiệm thu E3** | **Khoá phiên bản code · model · config · taxonomy · Annotation Spec trước khi mở E3**; chạy **một lần** theo kế hoạch nghiệm thu đã duyệt; E3 **không** dùng chọn ngưỡng / mô hình / sửa prompt / sửa quy chuẩn; E3 vẽ theo mắt → không là chuẩn hình học tuyệt đối, nhưng giữ giá trị tập nghiệm thu cố định | E3 20 ảnh / 60 vết | báo cáo nghiệm thu | theo README nghiệm thu | 1 phiên | Claude · Andy nói "nghiệm thu" | H12 · ALN-030 · GPT audit §2.11 |
Gabor / Structure Tensor dùng để **tách vết** (EXP-101) là thí nghiệm riêng — chạy khi Andy duyệt README EXP-101; `gabor_response` làm **đặc tính đo** nằm trong V7.

### 2.2 Thứ tự và mốc (v1.2 — mốc theo điều kiện hoàn thành, GPT audit §4)
| Mốc | Điều kiện hoàn thành | Việc |
|---|---|---|
| **Tuần 1** | V1–V3 xong; V4 có v0.1 + 30 ROI pilot | trọng tâm V1 · V2 · V4 (Grok P0-5); nền máy: V3 · V10 bước 0–1 · V12 kiểm VRAM · viết README V7 |
| **Tuần 2** | V4 sửa thành v0.2; V5 / V6 bắt đầu; V7 có từ điển + test | V4 · V5 · V6 · V7 · V10 bước 2 (sau khi V4 đủ dùng) |
| **Tuần 3** | có kết quả ban đầu V8 / V9 / V10 / V11 / V12 / V13; **báo rõ phần thiếu mẫu** | V8 · V9 · V10 · V11 · V12 · V13 |
| **Tuần 4** | **V14 chạy khi điểm kiểm G1–G4 đạt** (§2.6); chưa đạt → báo Andy, lùi lịch (không bỏ qua điểm kiểm) | V14 tầng 1 → tầng 2 |
| **Ngoài 4 tuần** | nghiên cứu / khi có quyết định riêng | V15 · V16 · V17 · V18 · V19 |
4 tuần là **mục tiêu lập kế hoạch, không phải cam kết** — V9–V12 có thể thiếu mẫu, bất đồng người chấm, lỗi VRAM; **không giảm chất lượng kiểm chứng để khớp lịch**.
**Phụ thuộc dữ liệu (không phải rào):** V4 cần V1 · V5 / V6 / V9 cần V4 · V8 cần V7 + V5 · V14 cần V8 + V9 + V13 + lô mới · V15 cần V8 · V17 (1) cần V4 + V7.

### 2.3 Tổng công (ước)
| | Số lượng |
|---|---|
| Việc | 19 (V1–V19) · 6 thử nghiệm cần Andy duyệt README trước khi chạy: V4 · V7 · V8 · V9 · V11 · V14 (+ V10 · V12 · V15 · V16 nếu tính là thử nghiệm) |
| Claude | ~27–31 phiên cho V1–V14 + V17 (1) (v1.2 tính lại; V15 / V16 nghiên cứu thêm ~4–5 phiên) |
| Người | Andy ~7–12 giờ (V1 xem · V4 · V5 · V10 vẽ / duyệt · V13 · V14) · người thứ 2 ~4–6 giờ (V4 + kiểm chéo) — **ước sơ bộ**, có thể tăng nếu nhiều bất đồng |
| Tiền | 0 USD (máy Andy, mô hình miễn phí — QĐ 201) |
| Thời gian lịch | ~4 tuần cho V1–V14 (mục tiêu, theo mốc §2.2); V15–V19 ngoài 4 tuần |

### 2.4 Bảng đối chiếu bản cũ → bản mới (để không mất việc nào)
| Bản cũ (v0.7) | Bản mới |
|---|---|
| H0 quyết D1–D9 | §5A phiếu quyết (không phải việc làm) |
| H1 · H3 | V1 · V2 |
| H2 · H6 | V7 · V8 |
| H4 (Andy chấm mù) + H14 (EXP-A) | **gộp → V4** |
| H5 | V5 |
| H5b + H17 (a) | **gộp → V9** |
| H7 | V13 |
| H8 + H8+ (a, c, d, e) | **gộp → V14** |
| H8+ (b) vùng dày + H15 (EXP-B) | **gộp → V11** |
| H9 · H10 · H11 · H12 · H13 | V18 · V16 · V17 · V19 · V15 |
| H14b | V6 |
| H16 (EXP-C) · §2B "Hydro vẽ lại" | **gộp → V10** |
| H17 (b) VLM | V12 |
| §2B 31 ý · §2C E1–E9 | đã nằm trong cột "Gộp từ" của V1–V19; E1–E9 → §5A |
| (mới) | V3 kiểm dữ liệu |

### 2.5 Thước thành công vòng 1 (v1.1, Grok đánh giá chéo §6)
1. Có **quy chuẩn vẽ v0.1 → v0.2** và đồng thuận 2 người đạt mốc nháp (số vết khớp ≥ 85 % · kappa lớp ≥ 0,70 · median IoU ≥ 0,70 trên cặp cùng số vết).
2. **Từ điển đặc tính scratch** có vùng đo rõ (1 trong 4 loại) và trạng thái rõ (MEASURED / chung / riêng nguồn / chưa kiểm).
3. **V14** trên lô mới: công người / ảnh **giảm** (mốc nháp ≥ 15 %) — tối thiểu **không tăng** — mà vết thật bị loại nhầm không tăng.
Mọi bảng kết quả ghi kèm `annotation_version` · `measurement_version` · `mapping_rule_version` (Grok P1).

### 2.6 Điểm kiểm G1–G5 (GPT audit §3 — điểm Claude kiểm và báo Andy; QĐ 275: không phải rào, chỉ việc **chạy** EXP cần Andy duyệt README)
| Điểm kiểm | Đạt khi |
|---|---|
| **G1** sau V1–V3 | schema + mapping có test · không mất nhãn gốc · **danh sách chia dữ liệu (train / validation / test theo video) đóng băng** |
| **G2** sau V4–V6 | quy chuẩn áp dụng lặp lại được · bất đồng lớn đã có quy tắc xử lý · tập test không tham gia sửa quy chuẩn |
| **G3** sau V7–V8 (+ V10) | phép đo tái lập được + ổn định · nguồn + vùng đo truy vết được · hồ sơ có trạng thái rõ · chưa đủ chứng cứ thì chỉ gợi ý |
| **G4** sau V9–V13 | mỗi nhánh có báo cáo riêng · không đổi baseline vận hành khi chưa có kết quả · log công người đã kiểm |
| **G5** sau V14 | chỉ giữ lookup trong pipeline nếu **giảm công người** và không vượt giới hạn chất lượng (QĐ của Andy) |

### 2.7 Mẫu README chung cho mọi thử nghiệm từ EXP-110 (GPT audit §5)
| Trường | Yêu cầu |
|---|---|
| Mục tiêu | một câu hỏi chính, không gộp nhiều giả thuyết |
| Baseline | mã model · checkpoint · config · code commit · dữ liệu · seed |
| Dataset manifest | ID ảnh / video · nguồn · cáp · lớp · split · sha |
| Annotation | `annotation_version` · taxonomy version · nguồn GT · người xác nhận |
| Measurement | `measurement_version` · vùng đo (1 / 4 loại) · đơn vị · preprocessing |
| Leakage control | chia theo video; nêu rõ video trùng / không độc lập |
| Metrics | công thức · đơn vị · mức IoU · cách ghép cặp (1–1) |
| Uncertainty | số mẫu · số video · KTC · mẫu thiếu |
| Human effort | giây người / ảnh · thao tác / ảnh · cách ghi log |
| Decision | PASS / FAIL / **INCONCLUSIVE / PILOT**; điều kiện tiếp tục / dừng |
Quy tắc: (1) mỗi thử nghiệm đổi **một nhóm yếu tố** (trừ ablation thiết kế rõ) · (2) không ghi đè kết quả / báo cáo cũ · (3) cùng video ở train và test thì không gọi độc lập · (4) không nâng VALIDATED khi thiếu n / vùng đo / version / số video · (5) box vẽ tay cũ không là bằng chứng hình học tuyệt đối · (6) **E3 không dùng chọn / chỉnh gì** trước nghiệm thu · (7) không thay pipeline vận hành chỉ vì P / R tốt hơn — phải xem công người + bỏ sót.

## 3. Phân tích tối ưu của Claude (bản cuối)
### 3.1 Claude tối ưu gì so với các đề xuất tư vấn
| # | Tối ưu | Lý do / bằng chứng | Ở đâu |
|---|---|---|---|
| T1 | **Dùng lại cái đã có** — code đo EXP-095 / 096 / 097 / 101, `tieu_chuan.py`, trang review ALN-282 (10.249 box RF), RF `p23_hydro1`, SAM 3 mask | phần thiếu là **hồ sơ đo đáng tin** (REF-018 V2: 0 / 61 dòng duyệt, chỉ 12 dòng có n), không thiếu code | V2 · V5 · V7 |
| T2 | **Quy chuẩn vẽ box (V4) đi trước** mọi phép đo | mọi P / R / ngưỡng sau đều dựa vào nhãn người — CA-048: box vẽ tay chưa chuẩn làm hỏng 5 thử nghiệm EXP-104…109 | V4 → V5 / V6 / V8 / V9 / V14 |
| T3 | **Bỏ trùng** 5 cặp việc của bản nháp (chấm mù ↔ quy chuẩn · vùng dày ↔ RF dày · abrasion ↔ ranh giới lớp · tra cứu ↔ các nhánh · Hydro vẽ lại ↔ audit Hydro) | giảm phiên, một thước đo cho mỗi câu hỏi | §2.4 |
| T4 | **Thước = công người / ảnh trên lô mới**, P / R / IoU chỉ chẩn đoán | Q4 chung 9 / 10 video với pilot (T24); E3 vẽ theo mắt (T26); thử 10 ảnh: 1,97 phút / ảnh (RPT-020) | V13 · V14 |
| T5 | **Không train lại RF** trong vòng này; chuẩn hoá nhãn **chỉ hình học + lớp theo quy chuẩn**, không dùng đặc tính máy tạo nhãn | pilot 76 vết / mọi lớp; 4 lần train lại chưa thắng `p23` (EXP-049–051 / 063); tránh tự xác nhận | V17 |
| T6 | **Máy làm nền, người làm chỗ cần người** — việc chỉ máy (kiểm dữ liệu, kiểm 142 mask, đo VRAM, viết README) chạy song song, không tốn giờ Andy | Andy ít thời gian; QĐ 192 không giao CVAT cho Andy | §2.2 tuần 1 |
| T7 | **Giữ ý tư vấn chưa kiểm đúng thước** thay vì gạch: luật khe 0,5 sợi (Grok) đo lại ở M1; DINOv2 đo lại ở V14 tầng 2 | EXP-106 / 109 đo trên box vẽ tay **[làm rõ 14/11, CA-051: "đo trên box vẽ tay" = **chấm theo thước box Andy vẽ chưa chuẩn** (CA-048); box được xếp / học vẫn là **box RF sau NMS** — xh106.py:6 / 178]** | V11 · V14 |
| T8 | **Bỏ ý có số đo bác:** ngưỡng chung Hydro ↔ LineVue; dịch toàn bộ ngưỡng z cho khách mới (chỉ giữ làm đối chứng) | EXP-095: 0 / 8 lớp chuyển nguồn | V8 · V15 |
| T9 | **0 USD:** train / chạy trên RTX 2060 máy Andy; VLM ≤ 3B miễn phí; không gọi API trả tiền | QĐ 201 | toàn bộ |

### 3.2 Lỗi Claude được đánh giá chéo / audit bắt — đã sửa
| Lỗi ở bản trước | Ai bắt | Sửa (v1.1 / v1.2) |
|---|---|---|
| Chuẩn hoá nhãn pilot dùng cả đặc tính máy → máy tự xác nhận chính nó | Grok | V17: chỉ hình học + lớp theo quy chuẩn, người làm |
| Bảng đặc tính so Hydro (mask) với LineVue (box) — khác vùng đo | Grok | V2: vùng đo bắt buộc 1 / 4 loại; không so khác vùng |
| "Dài ≥ 1 sợi" dùng để loại vết | GPT | V4: 3 kết quả lỗi / không chắc / không lỗi; dài là thuộc tính |
| Coi "Andy vẽ 2 lần" như người thứ 2 | GPT | V4: 2 lần = độ lặp một người (intra), không phải đồng thuận 2 người (inter) |
| "Chạy lại giống hệt" coi là đo ổn định | GPT | V7: thêm độ nhạy theo crop · mask · nền · trục sợi |
| Audit Hydro: máy đề xuất → người chỉnh → so máy với chính nó | GPT | V10: người vẽ trước, máy đề xuất riêng, so máy với người |
| Thử nghiệm chốt bật mọi nhánh cùng lúc | GPT | V14: A/B 2 tầng (lookup cơ bản trước, từng nhánh sau) |
| Ngưỡng chọn và báo trên cùng 100 vùng | GPT | V6: calibration / validation / test theo video |

### 3.3 Rủi ro và cách giảm
| Rủi ro | Dấu hiệu | Cách giảm |
|---|---|---|
| Không đủ video LineVue độc lập (cần ~8) | V3 đếm < 8 | dùng hết video còn lại, ghi **PILOT**; không thay video bằng frame liền kề |
| Không có người thứ 2 | Kinectrics chưa tham gia | Andy vẽ 2 lần (ghi đúng là intra-rater); tìm người 2 cho vòng 100 ROI |
| Quy chuẩn không đạt đồng thuận | V4: số instance < 85 % / kappa < 0,70 | phân tích bất đồng (định nghĩa · mức · ranh giới · tách / liền), sửa thẻ mẫu, chấm lại — không chỉ tăng mẫu |
| Thiếu mẫu theo lớp × cáp | V5 / V9 / V10 báo n thấp | ghi `NOT_AVAILABLE` / INCONCLUSIVE; không lấy bù tổ hợp khác |
| Máy tự xác nhận | kết quả tốt trên kho, xấu trên lô mới | kho chia theo video; V14 chỉ lô mới; đặc tính không gắn nhãn tập kiểm |
| VLM vượt 6 GB / chậm | V12 kiểm OOM | lượng tử thấp hơn, chạy tuần tự / CPU; không đạt → bỏ nhánh VLM |
| V14 không giảm công | A ≈ B | dừng dùng tra cứu cho tự động; giữ bảng đặc tính làm tài liệu hỗ trợ người gán nhãn |

### 3.4 Đánh giá chéo bản v1.0 — Grok → v1.1 (Andy Tin #1383)
Nguyên văn: [grok_danh_gia_cheo_v1.0_20261113.md](grok_danh_gia_cheo_v1.0_20261113.md) (sha256 `58B614932B0B…`, không sửa). Grok kết luận: **"tốt, duyệt có điều kiện"** — 5 điểm P0 + 5 điểm P1. Grok gọi việc theo cả mã H cũ lẫn V mới (H14 = V4, H15 = V11, H16 = V10, H17 = V12 / V9, H11 = V17, H14b = V6).
| # | Grok nói | Claude đánh giá | Hiệu chỉnh v1.1 |
|---|---|---|---|
| G-P0-1 | **Vùng đo** bắt buộc 1 trong 4 (`mask_nguoi` · `mask_SAM_nguoi_chinh` · `pixel_lech_nen` + công thức · `box` tạm); **không trộn** khi so Hydro ↔ LineVue | ✅ **Đúng và quan trọng nhất** — BANG_CHINH scratch hiện đang trộn đúng kiểu này (Hydro mask ↔ LineVue box, CONS-066 §2.2c; EXP-101 §1 mask 0,89 vs box 0,73) | V2 |
| G-P0-2 | Ghi rõ "video chưa dùng train" = không pilot · Q4 · E3 · không dùng chọn ngưỡng; thiếu 8 video → thu nhỏ + ghi giới hạn | ✅ (GPT P40 cùng ý) | V3 (a) · V11 |
| G-P0-3 | Quy chuẩn có phiên bản; ảnh mẫu đủ "không vẽ · vẽ liền · vẽ tách · vùng trộn"; IoU median ≥ 0,70 **khi cùng số vết** | ✅ — chi tiết "IoU chỉ tính trên cặp cùng số vết" sửa đúng chỗ yếu (IoU vết mảnh nhạy, QĐ 161) | V4 |
| G-P0-4 | Ngưỡng nhìn thấy không chọn theo AUC; P–R + công người, ghi rõ trong README | ✅ (đã có; ghi thành điều khoản) | V6 |
| G-P0-5 | Tuần 1 chỉ H1 + H3 + H14 (+ H14b); việc song song khác **"chặn tạm"** tới khi Andy duyệt quy chuẩn v0.1 | ⚠️ **Nhận ý thu hẹp trọng tâm, không nhận chữ "chặn"** (QĐ 275). Lý do kỹ thuật đúng: đo cần nhãn người theo một chuẩn. Nhưng việc **chỉ máy, không cần nhãn mới** (V3 kiểm dữ liệu · V10 bước 1 kiểm 142 mask · V12 đo VRAM · viết README V7) không tốn công Andy, chạy nền được | lịch §2.2 tuần 1 |
| G-P1-1 | RF: đo số proposal / ô + **tỉ lệ query trùng** trước khi tăng `num_queries` | ✅ (V0: `num_queries = 300`; EXP-102 ~105–116 box / ảnh) | V3 (d) · V11 tăng query có điều kiện |
| G-P1-2 | Audit **142 mask scratch trước**, rồi 150–200 mẫu lớp khác | ✅ | V10 bước 1 / 2 |
| G-P1-3 | VLM ≤ 3B, đo VRAM + giây thật; mâu thuẫn → luôn CONFLICT_REVIEW | ✅ | V12 |
| G-P1-4 | Chuẩn hoá nhãn pilot **chỉ hình học + lớp** theo quy chuẩn; **không dùng đặc tính máy tạo nhãn train vòng đầu** | ✅ **Bắt được lỗi của v1.0** — V17 (1) cũ ghi "theo quy chuẩn V4 + đặc tính V7" → rủi ro tự xác nhận (GPT CONS-066 P56 cũng cảnh báo) | V17 (1) |
| G-P1-5 | Thêm `mapping_rule_version` + `measurement_version` vào mọi bảng kết quả | ✅ (+ `annotation_version`) | §2.5 |
| G-5 | ~4 tuần · 25–28 phiên · Andy 6–10 giờ khả thi; rủi ro tiến độ lớn nhất = chờ người thứ 2 / Andy vẽ mù → chuẩn bị Andy tự vẽ 2 lần | ✅ (đã có trong V4) | — |
| G-6 | Thước thành công vòng 1: (1) quy chuẩn + đồng thuận đạt · (2) từ điển scratch có vùng đo + trạng thái rõ · (3) V14 giảm công — ít nhất không tăng | ✅ | §2.5 mới |
**Tổng:** 12 điểm — nhận 11, nhận một phần 1 (G-P0-5: nhận trọng tâm tuần 1, không nhận "chặn tạm"). Không điểm nào sai. Bản kế hoạch → **v1.1**.

### 3.5 Audit lần cuối bản v1.0 — GPT (Andy Tin #1384) → hiệu chỉnh v1.2
Nguyên văn: [gpt_audit_v1.0_20261113.md](gpt_audit_v1.0_20261113.md) (sha256 `EED78EABDBD7…`, 341 dòng, không sửa). GPT audit bản **v1.0** (trước khi có v1.1 của Grok) — một số điểm trùng Grok đã sửa ở v1.1. **Kết luận GPT: duyệt hướng + cấu trúc 5 giai đoạn + danh mục V1–V19; "duyệt có điều kiện" — chưa duyệt chạy nguyên trạng, chưa duyệt README V14.**
| # | GPT audit | Claude đánh giá | Sửa ở v1.2 |
|---|---|---|---|
| A1 | §1 Giữ nguyên: 3 quy chuẩn · instance / tight_box / review_roi · Hydro không chuẩn hình học · đo chung ≠ ngưỡng chung · đặc tính chỉ hỗ trợ RF sau kiểm chứng · V14 lấy công người | ✅ | — |
| A2 | §2.1 V4: **dài ≥ 1 sợi không được dùng để loại vết** → 3 kết quả CONFIRMED / UNCERTAIN / NON_DEFECT | ✅ **Bắt lỗi của Claude** — v1.0 viết "dài tối thiểu ≥ 1 sợi" như điều kiện vẽ | V4 (1) |
| A3 | V4: định nghĩa hình học (xyxy · làm tròn · inclusive · clip · cỡ mask · che / đứt · tight_box ôm vùng nào · review_roi không dùng đo) | ✅ — thiếu thì IoU người–người thấp vì quy ước, không vì nhận diện | V4 (2) |
| A4 | V4: báo riêng 5 phần đồng thuận; ghép cặp **1–1** + box không ghép | ✅ (FID-000 đã có ghép 1–1 Hungarian) | V4 đánh giá |
| A5 | V4: 30 ROI chỉ là pilot; 100 ROI từ video khác; **Andy vẽ 2 lần = intra-rater, không phải inter-rater** | ✅ **Bắt lỗi của Claude** — v1.0 / CONS-066 D9 coi Andy 2 lần là phương án thay người thứ 2 | V4 (5) + đánh giá |
| A6 | §2.2 V5: không ép quota; báo n thật; **box RF là ứng viên**; nền khó có chủ đích; `sampling_stratum` | ✅ | V5 |
| A7 | V6: chia calibration / validation / test | ✅ — v1.0 dùng cùng 100 vùng vừa chọn vừa báo → lạc quan | V6 |
| A8 | §2.3 V7: 3 nhóm đặc tính; đặc tả 14 trường; `background_unreliable`; tham số Gabor; **"chạy lại giống hệt" chỉ là tính xác định code, không phải độ ổn định đo** | ✅ **Bắt lỗi của Claude** — v1.0 lấy "giống hệt" làm tiêu chí chính | V7 |
| A9 | §2.4 V8: AUC trên lỗi + nền, n, KTC · bootstrap video · từng cáp · COMMON chặt · **3 cáp LOCO = độ nhạy, không chứng minh tổng quát** · kiểm tương đương vùng đo trước | ✅ | V8 |
| A10 | §2.5 V9: khảo sát, chưa tự động; lớp cha / con / UNCERTAIN; crush cần biến dạng; gouge bằng thẻ ảnh; chấm đen tách nguyên nhân | ✅ | V9 |
| A11 | §2.6 V10: **lỗi thiết kế** — thuật toán tạo hình học rồi người chỉnh rồi so thuật toán với chính nó; sửa: người vẽ trước, thuật toán đề xuất riêng, so thuật toán với người; kiểm kê lớp × cáp, `NOT_AVAILABLE`; 142 mask không vừa tối ưu vừa báo | ✅ **Bắt lỗi của Claude** (v1.0 / v1.1 V10 "máy đề xuất mask → người chỉnh" → thiên lệch neo) | V10 |
| A12 | §2.7 V11: mật độ theo **instance người**, không theo box RF; 3 loại lỗi; ghi thông số ô; tăng query = đổi cấu hình mô hình; M3 đặc tả chạy lại được | ✅ — phân tầng theo box RF làm tập kiểm phụ thuộc chính hệ đang đo | V11 |
| A13 | §2.8 V12: tập phát triển prompt ≠ tập đánh giá; lưu model / lượng tử / prompt / output; thứ tự cân bằng; VLM không tạo GT | ✅ | V12 |
| A14 | §2.9 V13: 10 ảnh chưa đủ; tách thời gian người / máy / chờ / gián đoạn; ≥ 30 ảnh | ✅ | V13 |
| A15 | §2.10 V14: **chưa duyệt README** — bật mọi nhánh cùng lúc thì không biết thành phần nào có tác dụng → **A/B 2 tầng** (lookup cơ bản trước, ablation sau), cùng lô · người · quy chuẩn, crossover; median + P25 / P75; 15 % là mục tiêu sơ bộ | ✅ **Bắt lỗi thiết kế V14** | V14 |
| A16 | §2.11 V15–V19: PROVISIONAL không VALIDATED · Hydro tỉ lệ là nhánh thử + nhiều seed · 80–300 vết là mốc · không chép ngưỡng scratch · **khoá mọi phiên bản trước khi mở E3, chạy 1 lần** | ✅ | V15–V19 |
| A17 | §3 điểm kiểm **G1–G5** · "Tuần 4 chỉ chạy V14 nếu G1–G4 đạt; chưa thì lùi, không bỏ qua cổng" | ✅ / ⚠️ — nhận làm **điểm kiểm Claude báo Andy**; không gọi "rào" (QĐ 275). Thực tế V14 là thử nghiệm nên vẫn cần Andy duyệt README (QĐ 109) — Andy quyết khi xem kết quả G1–G4 | §2.6 |
| A18 | §4 lịch theo mốc điều kiện; 4 tuần là mục tiêu, không cam kết; không giảm kiểm chứng để khớp lịch | ✅ | §2.2 · §2.3 |
| A19 | §5 mẫu README chung 10 trường + 7 quy tắc | ✅ | §2.7 |
| A20 | §6 dự thảo quyết định duyệt (phạm vi · 9 điều kiện trước khi chạy · nguyên tắc nghiệm thu · không duyệt chạy hết / đổi pipeline / train lại RF) | ✅ — đưa thành **§5B dự thảo QĐ** cho Andy | §5B |
**Tổng:** 20 điểm — nhận 19, nhận một phần 1 (A17: điểm kiểm, không rào). **GPT bắt 5 lỗi thật của Claude ở v1.0 / v1.1** (A2 dài ≥ 1 sợi loại vết · A5 Andy 2 lần ≠ 2 người · A8 "giống hệt" ≠ ổn định đo · A11 V10 thiên lệch neo · A15 V14 gộp nhánh) — đã sửa hết ở v1.2.

## 4. Kết luận
1. **Hướng đúng và đã được 3 AI × 2 đợt + đánh giá chéo + audit xác nhận:** đặc tính kỹ thuật để **tra cứu sau khi RF tìm vùng**, không thay detector, không ép ngưỡng chung (EXP-095 0 / 8).
2. **Chỗ yếu hiện tại không phải thiếu phép đo** mà thiếu **quy chuẩn vẽ** (thước người), **hồ sơ đo đáng tin** (REF-018 V2: 0 / 61 dòng duyệt) và **thước công người** → làm V4 + V2 + V13 trước, rồi đo trên lô mới.
3. **19 việc, mục tiêu ~4 tuần cho V1–V14, 0 USD, Andy ~7–12 giờ** (§2.3). Câu trả lời cuối nằm ở **V14**: tra cứu đặc tính **có giảm công người / ảnh** không. Nếu không giảm → dừng dùng tra cứu cho tự động, giữ bảng làm tài liệu hỗ trợ người gán nhãn.
4. Mọi ngưỡng / cỡ mẫu trong kế hoạch là **giả thuyết thiết kế** — chốt bằng kết quả thí nghiệm, không bằng lời tư vấn.

## 5. Quyết định trình Andy (bản cuối)
**QUYẾT ĐỊNH DUYỆT KẾ HOẠCH ALN-RPT-046 v1.3** — phạm vi: kế hoạch triển khai sau tư vấn CONS-066 + CONS-067 (đã qua đánh giá chéo Grok + audit GPT).
1. **Duyệt** hướng kiến trúc, 5 giai đoạn, danh mục V1–V19 (§2.1), lịch theo mốc (§2.2), điểm kiểm G1–G5 (§2.6), mẫu README chung (§2.7); **D1–D11** (§5.1) + **E1–E9** (§5.2) theo cột "Claude khuyên".
2. **Làm ngay:** V1–V3 (không phải thử nghiệm). **V4–V14:** mỗi thử nghiệm viết README theo §2.7, Andy duyệt rồi chạy (QĐ 109). **V15–V19:** backlog nghiên cứu / nghiệm thu, ngoài 4 tuần.
3. **Điều kiện kỹ thuật** đã ghi trong từng dòng V (§2.1): V4 định nghĩa hình học + phân biệt intra / inter-rater · V5–V6 tách calibration / validation / test · V7–V8 ghi vùng đo · version · n · video · cáp · độ không chắc · V10 không lấy kết quả thuật toán làm GT để tự kiểm · V11 phân tầng theo instance người + 3 loại lỗi · V12 tách tập phát triển prompt · V13 kiểm log trước V14 · V14 A/B 2 tầng cùng lô / người / quy chuẩn · E3 chỉ nghiệm thu 1 lần sau khi khoá mọi phiên bản.
4. **Nghiệm thu:** thước chính = công người / ảnh; chất lượng = bỏ sót · loại nhầm · báo người đúng theo video / cáp / lớp; P / R, IoU = chẩn đoán; thiếu mẫu / video → INCONCLUSIVE / PILOT.
5. **Ngoài phạm vi:** chạy tất cả V1–V19 cùng lúc · đổi pipeline vận hành · train lại RF — cần kết quả + quyết định riêng.
6. Kế hoạch cũ ALN-RPT-045 (sau CONS-065) giữ làm lịch sử; RPT-046 là kế hoạch hiện hành cho đặc tính kỹ thuật.
**Andy trả lời "duyệt"** → Claude ghi QĐ, cập nhật bộ FINAL + pipeline.html + backlog, làm V1–V3 và viết README V4.

### 5.1 D1–D11 (sau CONS-066) — tóm tắt
| Mã | Quyết gì | Claude khuyên | Việc liên quan |
|---|---|---|---|
| D1 | Kiến trúc B (RF chung tìm vùng + tra đặc tính theo cáp) · LineVue trước | Đồng ý | V1–V14 |
| D2 | Cùng cách đo, không bắt cùng ngưỡng | Đồng ý | V2 · V7 · V8 |
| D3 | LineVue là hồ sơ dùng thật; Hydro hồ sơ riêng + khởi tạo RF | Đồng ý | V8 · V10 · V16 |
| D4 | Cây lớp nhiều tầng; tách lớp · thuộc tính · trạng thái | Đồng ý | V1 |
| D5 | Scratch là vòng đầy đủ đầu tiên; lớp khác khảo sát song song | Đồng ý | V7–V9 · V18 |
| D6 | Đặc tính vào train RF chỉ khi FINAL + kiểm chứng (khuyến nghị, không khoá) | Đồng ý | V17 |
| D7 | Thước cuối = công người / ảnh + giới hạn bỏ sót | Đồng ý | V13 · V14 |
| D8 | Chấm đen · bóng · loá · đổi màu: 3 cách (Copilot cờ · GPT tách · Grok lớp riêng nguồn) | Tách từng loại: bóng / loá / đổi màu = cờ; chấm đen đo tách deposit / cảnh báo | V1 · V5 · V9 |
| D9 | Đo độ nhất quán người chấm | Đồng ý — người 2 độc lập; Andy 2 lần chỉ là intra-rater | V4 |
| D10 | REF-018 V2 ngừng thêm ngưỡng; dựng V3 3 phần, không xoá số cũ | Đồng ý | V2 |
| D11 | Gửi tiếp Grok vòng 2? | Không cần (đã có CONS-067 + đánh giá chéo) | — |
Chi tiết từng điểm (câu hỏi · tư vấn · bằng chứng · nếu duyệt / không): Phụ lục C.

### 5.2 E1–E9 (sau CONS-067)
| Mã | Đề xuất | Claude khuyên |
|---|---|---|
| E1 | Không dùng box cũ của Andy / Hydro làm ground truth hình học tuyệt đối | Đồng ý |
| E2 | Quy chuẩn vẽ = số đo + ảnh mẫu + mục đích sử dụng | Đồng ý |
| E3 | Tách tight_box · review_roi · defect_instance | Đồng ý |
| E4 | Không giữ 0,5 sợi (QĐ 164) làm luật bắt buộc cho người hay luật nối duy nhất của máy | Đồng ý (thay phần QĐ 164) |
| E5 | Kiểm riêng vùng dày đặc trước khi tăng query / đổi kiến trúc | Đồng ý |
| E6 | Hydro dùng cho detector / ngữ nghĩa; hình học chỉ sau audit | Đồng ý |
| E7 | Giữ lớp con + thuộc tính, cho phép lớp cha / uncertain | Đồng ý |
| E8 | VLM chỉ gợi ý mô tả + nhãn, không tạo GT | Đồng ý |
| E9 | Có người chấm thứ 2 cho vòng xác nhận quy chuẩn | Đồng ý (Kinectrics nếu có; không có thì Andy 2 lần — không chặn) |

## Phụ lục A — Bảng hạng mục bản v0.7 (H0–H17, giữ làm lịch sử — **không dùng**, xem §2 V1–V19)
### 2. Kế hoạch triển khai — bảng hạng mục
Thời gian = **ước của Claude** (phiên Claude ≈ một buổi làm việc; giờ Andy là công người). Mọi tiêu chí số ở cột "Đánh giá" là **đề xuất ban đầu** — chốt trong README từng thử nghiệm khi Andy duyệt. Số EXP lấy từ **110** (103 / 105 / 107 đã giữ chỗ trong RPT-045).

#### Giai đoạn 0 — Quyết định hướng (không chặn — QĐ 275; việc chuẩn bị chạy song song)
| # | Hạng mục | Chi tiết làm gì | Đầu vào | Đầu ra mong đợi | Đánh giá thế nào | Thời gian | Ai |
|---|---|---|---|---|---|---|---|
| **H0** | **Quyết D1–D9** (ALN-298) | Andy chọn đồng ý / sửa từng điểm D1–D9 CONS-066 §6; Claude ghi QĐ, cập nhật bộ FINAL (CONS-040 · lưu đồ) + pipeline.html cùng lượt | CONS-066 §6 + bảng §3 dưới | QĐ mới (D1–D9) · REF-018 V2 **ngừng thêm ngưỡng** | Đủ 9 điểm có câu trả lời; bộ FINAL + test `test_bo_chot` xanh | Andy ~15 phút · Claude 0,5 phiên | Andy → Claude |

#### Giai đoạn 1 — Khoá khung đo (tuần 1)
| # | Hạng mục | Chi tiết làm gì | Đầu vào | Đầu ra mong đợi | Đánh giá thế nào | Thời gian | Ai |
|---|---|---|---|---|---|---|---|
| **H1** | **Cây lớp (taxonomy) + bảng ánh xạ** | Dựng L0 (LỖI / KHÔNG LỖI / KHÔNG CHẮC) · L1 nhóm · L2 lớp · L3 biến thể; tách **lớp · thuộc tính** (tối, mảnh, xiên, dày đặc) **· trạng thái** (cảnh báo, không chắc); bảng `nhãn nguồn → lớp chuẩn → độ tin cậy → mapping_rule_version` (GPT L11) cho Hydro 7 lớp + LineVue; xếp chấm đen / bóng / loá / đổi màu theo D8 · **v0.4:** L1 dùng cây Copilot (Material Removal · Deformation · Strand Separation · Fusion · Surface Deposit · Non-defect) + subtype **abrasion / gouge-nick** · chiều ánh xạ: LineVue không đổi định nghĩa Hydro khi chưa có chuyên gia (Copilot C11) | QĐ H0 · QĐ 18 / 84 / 215 · danh sách lớp Hydro + LineVue | `CANONICAL_CLASSES v0.1` · `SOURCE_CLASS_MAPPING v0.1` (YAML + sheet duyệt) | Mọi nhãn Hydro / LineVue đang dùng ánh xạ được, không nhãn mồ côi (test máy); Andy duyệt | 0,5 phiên + Andy duyệt ~20 phút | Claude · Andy duyệt |
| **H2** | **EXP-110 (EXP-FEATURE-01) — Từ điển đặc tính scratch + kiểm đo lặp lại** | Chọn ~10–15 đặc tính scratch **đã có code đo** (góc trục so sợi, thuôn, bề rộng theo sợi, tương phản L* có dấu, nhám, mật độ cạnh, coherence hướng, số mảnh, khoảng cách tới lỗi gần nhất — mới từ Grok); mỗi đặc tính ghi **định nghĩa · đơn vị · công thức · vùng đo (mask / vùng lệch nền) · phiên bản code**; đổi "độ sâu" thành `depth_visual_proxy`; thêm **nền 3 vòng** (2 bên vết · cùng loại sợi · toàn vùng cáp lành) + cờ `background_unreliable`; chạy đo 2 lần + đo trên mask người vs mask SAM | Hydro 142 mask scratch · LineVue 30 + 171 box scratch · code đo EXP-095 / 096 / 097 / 101 · `tieu_chuan.py` | `FEATURE_DICTIONARY v0.1` (scratch) · module đo có version + test · báo cáo chất lượng đo | (1) chạy lại cùng đầu vào → **giống hệt** (máy kiểm); (2) đổi mask người ↔ SAM: ghi độ lệch từng đặc tính, đặc tính lệch lớn gắn cờ "nhạy vùng đo"; (3) 100 % đặc tính có đủ 5 trường định nghĩa | README 0,5 phiên · chạy + báo cáo 1 phiên | Claude (máy, 0 USD) |
| **H3** | **REF-018 V3 — sổ đặc tính có trạng thái** | Excel = giao diện duyệt; logic = code có test; mỗi dòng có `vung_do · phep_do + version · n · so_video · AUC · transfer_status · decision_eligibility` + thang 7 bậc MEASURED → … → FINAL; **chuyển 61 dòng V2 sang V3 với trạng thái thật** (đa số UNVALIDATED), **không xoá số cũ** | REF-018 V2 BANG_CHINH · H1 · H2 | `ALN-REF-018 V3` + `tieu_chuan.py` đọc V3 + test | Test: dòng thiếu n / vùng đo / version **không** được gắn trạng thái ≥ MEASURED; dòng chưa VALIDATED **không** được phép ra quyết định tự động | 1 phiên | Claude · Andy duyệt mẫu |
| **H4** | **Andy chấm mù — độ nhất quán (D9)** | ~30 vùng scratch / không-scratch (gồm ca khó: bóng, chấm đen, khe sợi) trộn ngẫu nhiên, Andy chấm 2 lần cách ≥ 48 giờ, không thấy kết quả lần trước | 30 vùng chọn từ RF nháp ALN-282 + pilot | Tỉ lệ đồng ý với chính mình theo lớp + danh sách ca hay đổi ý | Biết **trần** của thước người: nếu Andy tự đồng ý < ~80 % ở lớp nào → lớp đó cần định nghĩa lại (H1) trước khi đo; mốc 80 % là đề xuất | Claude 0,3 phiên dựng · Andy ~20 phút × 2 lần · **v0.5 (GPT L2):** thêm **người thứ 2 độc lập** (người gán nhãn Kinectrics / người Andy chọn) chấm cùng 30 vùng **khi có** → mức đồng thuận 2 người; mẫu lệch → người thứ 3 / Andy quyết; không chặn nếu chưa có | Andy · Claude |

#### Giai đoạn 2 — Hồ sơ đặc tính LineVue scratch (tuần 2)
| # | Hạng mục | Chi tiết làm gì | Đầu vào | Đầu ra mong đợi | Đánh giá thế nào | Thời gian | Ai |
|---|---|---|---|---|---|---|---|
| **H5** | **Người xác nhận mẫu (kho dương + âm khó + nền lành)** | Trang review ALN-282 thêm nút: scratch · lỗi khác (lớp) · không lỗi + lý do (bụi · mốc · bóng · loá · mép cáp · khe sợi) · không chắc; chọn mẫu **phân tầng** theo điểm RF × loại cáp × video; mục tiêu ~30–50 scratch dương / loại cáp + ~50–100 nền khó / loại cáp (mốc GPT) | 10.249 box RF / 1.408 ảnh LineVue (Andy1011) · H1 | Kho có nhãn người: dương · âm khó · nền lành · không chắc (JSON, có phiên bản, chia **theo video**) | Đủ cỡ mẫu tối thiểu mỗi loại cáp; 0 ảnh của E3 trong kho (máy kiểm chống rò); tỉ lệ "không chắc" báo riêng | Claude 0,5 phiên sửa trang · **người 2–4 giờ** | Người xác nhận (Andy hoặc người gán nhãn) · Claude |
| **H6** | **EXP-111 (EXP-FEATURE-02) — Đặc tính chung hay riêng theo cáp / nguồn** | Đo H2 trên kho H5 + Hydro; mỗi đặc tính chạy 6 bước kiểm GPT (ổn định đo · chiều · phân biệt · bỏ-1-cáp / bỏ-1-nguồn · ổn định ngưỡng · tác động công); gắn 1 trong 4 trạng thái **COMMON · COMMON_MEASURE_DOMAIN_THRESHOLD · DOMAIN_SPECIFIC · UNVALIDATED**; ngưỡng đặt trên **cả** phân bố lỗi **và** nền (không chỉ p10–p15 phía lỗi — sửa Grok G14) · **v0.4:** kiểm chuyển nguồn **2 chiều** (Hydro → LineVue và LineVue → Hydro) + balanced accuracy + confusion matrix, không trộn trước khi kiểm (Copilot C15); hồ sơ theo **cáp × camera × ánh sáng** (C21) | H2 · H3 · H5 · Hydro 142 mask | `LINEVUE_SCRATCH_PROFILE v0.1` (trạng thái PROVISIONAL) · cập nhật dòng scratch REF-018 V3 | Mỗi đặc tính báo AUC trong nguồn, AUC bỏ-1-cáp, chiều, chênh ngưỡng, khoảng tin cậy; mốc đề xuất (GPT, sẽ chốt trong README): AUC nội miền ≥ 0,80 · bỏ-1-cáp ≥ 0,75 · không đảo chiều | README 0,5 phiên · chạy 1 phiên | Claude (máy) |

#### Giai đoạn 3 — Tra cứu sau RF + đo công người (tuần 3)
| # | Hạng mục | Chi tiết làm gì | Đầu vào | Đầu ra mong đợi | Đánh giá thế nào | Thời gian | Ai |
|---|---|---|---|---|---|---|---|
| **H7** | **Log công người theo lô** (W2 RPT-045) | Kiểm FID-009 log ghi đủ giữ / chỉnh / xoá / vẽ + thời gian + `khong_chac`; dùng cho H8 | FID-009 (APPROVED) | Bảng thời gian / thao tác theo ảnh, theo loại box | Log ↔ CVAT lệch ≤ ~6 % như thử 10 ảnh (RPT-020: −5,7 %) | 0,3 phiên | Claude |
| **H8** | **EXP-112 (EXP-FEATURE-03) — Tra cứu sau RF: có giảm công không** | Luồng: ảnh → nhận dạng cáp (+ độ tin cậy, nếu không chắc → hồ sơ bảo thủ) → RF Hạng 1 → đo H2 trên vùng vết → tra hồ sơ H6 → mỗi box: **giữ + gợi lớp · loại (rác) · báo người · ngoài phân phối**; so 2 nhánh trên **lô Stage 1 mới** (không pilot / Q4 / E3): (A) Hạng 1 hiện tại · (B) Hạng 1 + tra cứu | RF `p23_hydro1` · H6 · lô LineVue mới chưa dùng · người xác nhận | Báo cáo: công người / ảnh A vs B · số vết thật bị loại nhầm · **tỉ lệ "báo người" đúng** (Grok) · danh sách đặc tính dùng tự động / chỉ hỗ trợ | **Giữ B khi:** công / ảnh giảm (mốc đề xuất ≥ 15 % — GPT) **và** vết thật bị loại nhầm không tăng; thước = công người, kèm P / R theo **nhãn người đã duyệt của chính lô** | README 0,5 phiên · chạy 1 phiên · **người xác nhận lô 2–4 giờ** | Claude · người gán nhãn |

#### Song song từ tuần 2 (v0.4 — đưa lại ý Copilot / Grok bị mất, CONS-066 §2.1c / §2.3c; QĐ 275 không chặn)
| # | Hạng mục | Chi tiết làm gì | Đầu vào | Đầu ra mong đợi | Đánh giá thế nào | Thời gian | Nguồn ý |
|---|---|---|---|---|---|---|---|
| **H5b** | **Khảo sát deposit · abrasion · chấm đen LineVue cùng lúc scratch** | Đo bộ đặc tính §1A.5 trên vết người xác nhận ở H5 (cùng trang, thêm nút lớp); abrasion đo riêng, **không coi là scratch**; chấm đen tách 5 nhóm (bụi · mốc · deposit thật · chấm tối khe sợi · bóng) bằng `circularity` + `vi_tri_so_soi` + tương phản + độ sắc mép | kho H5 · bộ deposit mới Andy chọn từ `00_LINEVUE_CHUA_PHAN_NHOM` (bộ cũ không dùng — QĐ 261) | hồ sơ đặc tính v0.1 deposit / abrasion / chấm đen (trạng thái MEASURED / UNVALIDATED) | AUC trong nguồn + bỏ-1-video mỗi đặc tính; abrasion vs scratch tách được không (AUC, confusion matrix) | 1–2 phiên Claude · người: chung H5 | Copilot C27 / C28 / C52 · Grok G32 |
| **H10** | **Hydro song song nghiên cứu** (GPT H0–H3 + Grok tỉ lệ) | H0 LineVue hiện hành · H1 thêm Hydro cùng lớp **20 % / 40 % batch** · H2 Hydro lớp mới · H3 trộn cân bằng · nhánh **đầu ra riêng theo nguồn trên cùng RF** · **v0.5:** nhánh **hard negative + trọng số mẫu** (GPT L5 "nên thử sớm" · Grok G42; chỉ mẫu người xác nhận ở H5) · nhánh RF **đầu ra nhóm L1** thay 1 lớp (GPT L6); tập kiểm LineVue cố định, tụt → về H0 | `p23_hydro1` · Hydro train · tập kiểm LineVue người xác nhận (H5) | báo cáo chọn cách thêm Hydro | R / P LineVue không tụt (KTC bootstrap) + công người lô mới | 1–2 phiên / nhánh, máy Andy (QĐ 201) — chạy máy, không cần người | Copilot C49 · Grok K5 / G37 · GPT P63 / L5 / L6 |
| **H13** | **Hiệu chỉnh khách / cáp mới ít ảnh** (v0.5, GPT L4 · QĐ 259) | Giả lập khách mới bằng **bỏ-1-cáp** (Hydro C1 / C2 / C3 · LineVue A / B / C): dùng K = 1 / 3 / 5 / 10 vết + ảnh **cáp lành** của cáp bị bỏ → ước nền cục bộ → dịch / chỉnh **chỉ đặc tính đã chứng minh cần** → kiểm trên ảnh / video không dùng; trạng thái profile COLD_START → PROVISIONAL → VALIDATED; so 1 nhánh Grok "dịch toàn bộ ngưỡng z" làm đối chứng | đặc tính H2 · hồ sơ H6 · Hydro 142 mask + LineVue kho H5 | đường cong "K → độ chính xác / báo nhầm" mỗi đặc tính; K tối thiểu cho PROVISIONAL | P / R + tỉ lệ báo nhầm trên nền lành ở cáp bị bỏ; so không hiệu chỉnh | 1–2 phiên (máy, sau H6) | GPT Q9 · Copilot Q9 · Grok Q9 · = ALN-277 |
| **H8+** | **Nhánh thêm trong H8** | (a) **DINOv2-kNN verifier** (bỏ ở EXP-106 vì đo trên box vẽ tay **[làm rõ CA-051: thước box Andy chưa chuẩn; box xếp = box RF; trên thước đó DINOv2 không thêm gì, −0,012 precision@7]**) · (b) **vùng dày đặc**: luật "cùng loại, khe < 0,5 sợi → 1 vùng" + Review ROI → đo **công người theo vùng** · (c) đầu ra người thấy **KEEP / REVIEW / REJECT** + **tên lớp + mức** · **(d) v0.5 (GPT L1): sửa hình box / mask theo đặc tính** — pixel quyết hình học (T27): ôm vết theo vùng lệch nền / SAM mask (đạt L1 4 lớp mảng, QĐ 266), cắt box loãng, nối mảnh cùng hướng · **(e) xếp thứ tự review** theo độ chắc (vùng KHÔNG CHẮC / mâu thuẫn lên trước) | như H8 + SAM 3 mask từ box | 5 nhánh so Hạng 1 trên cùng lô mới | công người / ảnh + vết thật bị loại nhầm (thước D7, không IoU box vẽ tay) | +2 phiên | Copilot C40 / C52 · Grok K2 / G41 · GPT L1 |

#### Sau vòng scratch — làm khi có dữ liệu / kết quả cần thiết (không cấm làm sớm)
| # | Hạng mục | Chi tiết làm gì | Điều kiện mở | Đầu ra | Thời gian |
|---|---|---|---|---|---|
| H9 | Lặp H6 → H8 cho **deposit**, rồi **crush / abrasion** (khảo sát đã làm ở H5b) | dùng lại khung đã khoá | H8 có kết quả | hồ sơ deposit / crush v0.1 PROVISIONAL | ~1 tuần / lớp (ước) |
| H11 | **Chuẩn hoá nhãn + mẫu âm khó (+ trọng số mẫu theo đặc tính) → fine-tune RF** | **tách 2 phần (Grok K4):** (1) chuẩn hoá **một phần nhãn pilot** theo Specification (sửa lớp + box theo protocol, gắn thuộc tính + mức) — **làm được ngay sau H2**, chỉ trên mẫu người xác nhận; (2) train RF — Andy quyết khi đủ vết | (1): H1 + H2 · (2): đặc tính FINAL (D6) + ~80–300 vết / lớp (mốc Grok / GPT) | (1) nhãn pilot v-mới · (2) RF mới so `p23` trên lô mới | (1) 1 phiên · (2) ≥ 2 phiên (ước) |
| H12 | **Nghiệm thu E3** (ALN-030 / W4 RPT-045) | chấm cấu hình đã chọn **một lần**, khoá sha | Andy nói "nghiệm thu"; lưu ý E3 cũng vẽ theo mắt (T26) → chỉ là số tương đối | báo cáo nghiệm thu | 1 phiên |

#### Lịch gộp
```
Tuần 1  H0 (Andy) ──► H1 ─┬─► H2 EXP-110 ──► H3 REF-018 V3
                          └─► H4 chấm mù lần 1 ······ (≥ 48 giờ) ······ lần 2
Tuần 2  H5 xác nhận mẫu (người 2–4 giờ) ──► H6 EXP-111 hồ sơ scratch LineVue
        ├─► H5b deposit · abrasion · chấm đen (song song, cùng trang review)
        ├─► H10 Hydro H0–H3 (máy, song song)
        ├─► H11(1) chuẩn hoá một phần nhãn pilot theo Specification
        └─► H13 hiệu chỉnh khách mới bỏ-1-cáp (máy, sau H6)
Tuần 3  H7 log ──► H8 EXP-112 tra cứu sau RF + nhánh H8+ (DINOv2 · vùng dày đặc · KEEP / REVIEW / REJECT) ──► kết luận
Sau     H9 hồ sơ deposit → crush  ·  H11(2) train lại RF (Andy quyết khi đủ vết)  ·  H12 E3
v0.6    Tuần 1: H14 EXP-A quy chuẩn vẽ (song song H1–H4) ──► H14b ngưỡng nhìn thấy
        Tuần 2–3: H15 EXP-B RF vùng dày + nối M0–M3 · H16 EXP-C audit Hydro · H17 EXP-D ranh giới lớp + VLM
```
**Phụ thuộc dữ liệu (không phải rào):** H1 / H3 / H14 bắt đầu được ngay (H0 chỉ chỉnh hướng nếu Andy khác ý) · H6 cần H2 + H3 + H5 · H8 cần H6 + H7 + lô mới. **Chạy song song được:** H2 với H4; H5 bắt đầu được ngay khi có H1 (không cần chờ H2).
**Tổng ước vòng scratch:** Claude ~8–9 phiên · người ~5–9 giờ (H0 · H4 · H5 · H8) · 0 USD. **+ v0.4 song song (H5b · H10 · H11(1) · H8+):** Claude thêm ~5–7 phiên (ước), người không thêm giờ riêng (dùng chung H5 / H8). Phụ thuộc thêm: H5b cần H5 + bộ deposit Andy chọn · H11(1) cần H1 + H2.

#### 2B. Đưa lại 31 ý tư vấn bị mất (CONS-066 v0.9 §2.1c / §2.2d / §2.3c: Copilot + Grok 20 · GPT 11) — đặt vào đâu
| # | Ý | AI | Vì sao từng mất | Vào hạng mục |
|---|---|---|---|---|
| 1 | Bảng đặc tính **7 lớp** làm khung Specification v1 | Copilot C25 | D5 / QĐ 259 / 261 như rào | §1A.5 + H1 / H3 (UNVALIDATED) |
| 2 | Cây ontology cụ thể + subtype **abrasion / gouge-nick** | Copilot C35 / C27 | QĐ 18 như rào · chọn GPT | H1 (L1 theo Copilot trong khung L0–L3 GPT) |
| 3 | Abrasion: 7 đặc tính, không = scratch | Copilot C27 | D5 | §1A.5 · H5b |
| 4 | Chấm đen 5 nhóm + `circularity` + `vi_tri_so_soi` | Copilot C28 | QĐ 18 | §1A.5 · H5 nút lý do · H5b |
| 5 | Trường **mức độ** + **thuộc tính loại trừ** | Copilot C24 · Grok G41 | D5 | H2 dictionary · H8+ (c) |
| 6 | Hồ sơ **cáp × camera × ánh sáng** | Copilot C21 | chọn GPT | H2 / H6 (khoá tạm = video) |
| 7 | Kiểm chuyển nguồn **2 chiều** + confusion matrix | Copilot C15 | chọn GPT | H6 |
| 8 | LineVue không đổi định nghĩa Hydro khi chưa có chuyên gia | Copilot C11 | chọn GPT | H1 bảng ánh xạ |
| 9 | Model / hồ sơ riêng khi cáp / camera khác quá lớn | Copilot C6 | chọn GPT | H8 fallback |
| 10 | Người **xác nhận** vùng nghi ngờ (Claude đọc sai) | Copilot C32 | đọc sai | H5 / H8 (đã đúng hướng) |
| 11 | Khảo sát **deposit** LineVue song song | Copilot C52 · Grok G32 | QĐ 259 / 261 · D5 | H5b |
| 12 | **Hydro song song nghiên cứu** | Copilot C49 | thứ tự Claude đặt | H10 (tuần 2) |
| 13 | **DINOv2-kNN** verifier | Copilot C52 | EXP-106 trên box vẽ tay **[làm rõ CA-051: thước box Andy; box xếp = box RF]** | H8+ (a) |
| 14 | **Vùng dày đặc** đo công người · luật "khe < 0,5 sợi → 1 vùng" | Copilot C52 · Grok K2 | QĐ 238 · EXP-109 trên box vẽ tay | H8+ (b) |
| 15 | Chấm đen / bóng / đổi màu = **lớp riêng nguồn** (1 trong 3 cách) | Grok K1 | QĐ 215 như rào | D8 (§5A) |
| 16 | **Chuẩn hoá một phần nhãn pilot** (tách khỏi train RF) | Grok K4 | gạch quá tay | H11(1) |
| 17 | Hydro **20 / 40 % batch** · đầu ra riêng theo nguồn trên cùng RF | Grok K5 / G37 | chọn GPT | H10 |
| 18 | Đặc tính **khoảng cách tới mép cáp** | Grok G40 | chọn GPT | §1A.3 · H2 |
| 19 | **Trọng số mẫu theo đặc tính** khi train | Grok G42 | chọn GPT | H11 |
| 20 | Cân bằng màu **theo vùng kim loại** (đối chứng) | Grok G39 | chọn GPT | H2 (đối chứng gray-world) |
| 21 | Đặc tính **hỗ trợ hình học box / mask** (pixel quyết hình học) | GPT L1 | "dừng hậu xử lý box" như rào | H8+ (d) |
| 22 | **Xếp thứ tự review** theo độ chắc | GPT L1 | như trên | H8+ (e) |
| 23 | **Người thứ 2 độc lập** + người thứ 3 | GPT L2 | QĐ 192 như rào | H4 |
| 24 | `gabor_response` đo ngay trong dictionary | GPT L3 | buộc vào EXP-101 | §1A.3 · H2 |
| 25 | **Hiệu chỉnh khách mới** K = 1 / 3 / 5 / 10, cần nền lành | GPT L4 | thứ tự D / D5 (trái QĐ 259) | **H13** |
| 26 | Hard negative + **trọng số mẫu** thử sớm | GPT L5 (+ Grok G42) | gộp vào "chưa train RF" | H10 nhánh |
| 27 | RF đầu ra **nhóm L1** | GPT L6 | sót | H10 nhánh |
| 28 | 5 trường nền + **Retinex** đối chứng | GPT L7 | sót | §1A.3 · H2 |
| 29 | `physical_depth` · `depth_status` | GPT L8 | sót | §1A.3 · H3 |
| 30 | Phân nhánh · box–mask overlap · box / sợi | GPT L9 | sót | §1A.3 · H2 |
| 31 | Dòng **bóng** · `mapping_rule_version` | GPT L10 / L11 | sót | §1A.5 · H1 |
Gabor / Structure Tensor dùng **tách vết** (EXP-101, Copilot C52) giữ điều kiện **Andy duyệt README EXP-101** (QĐ 109); còn `gabor_response` làm **đặc tính đo** thì vào H2 ngay (GPT L3).

#### 2C. Bổ sung sau tư vấn CONS-067 (quy chuẩn vẽ box — GPT · Copilot · Grok, v0.6)
Nguồn: [CONS-067 REPORT v0.3](../../consultations/ALN-CONS-067_20261113_CONSULTATION_REPORT_TONG_HOP_TU_VAN_QUY_CHUAN_VE_BOX.md) §3 (Claude chốt đủ 3 AI) · GPT P74 (EXP-A → D theo phụ thuộc). **EXP-A đi trước** vì H5 / H6 / H8 / H13 đều cần nhãn người theo một quy chuẩn chung — làm EXP-A song song tuần 1 (cùng H1–H4). Số EXP thật đặt khi viết README (dự kiến EXP-113…116).

**Bảng hạng mục mới**
| # | Hạng mục | Chi tiết làm gì | Đầu vào | Đầu ra mong đợi | Đánh giá thế nào | Thời gian | Nguồn ý |
|---|---|---|---|---|---|---|---|
| **H14** | **EXP-A — Quy chuẩn vẽ box v0.1 + đồng thuận 2 người** | Viết quy chuẩn v0.1: trạng thái **defect_instance / defect_candidate / uncertain** · **tight_box** (ôm sát, lề 0; thử 0,25 sợi) + **review_roi** (lề 1–2 sợi) · dài tối thiểu **≥ 1 sợi** (nháp, 2 / 3 AI) · tương phản 0,30 chỉ **hỗ trợ** vết tối, vết sáng đo riêng · dưới ngưỡng → UNCERTAIN / LOW_VISIBILITY (không coi là nền) · vết vỡ mảnh theo **vết vật lý** + `fragment_ids` / NEEDS_INSTANCE_SPLIT_REVIEW · mức nhẹ / rõ / nặng **riêng theo lớp** (lưu `severity_label` người + `severity_features` máy) · 30–50 **thẻ ảnh mẫu** (có mẫu "không vẽ"); rồi Andy + người thứ 2 vẽ mù **30 vùng** (≥ 10 dày đặc) → phân tích bất đồng → v0.2 | 30 vùng LineVue chọn phân tầng (RF nháp ALN-282, 3 loại cáp, nhiều video) · H1 cây lớp | Quy chuẩn v0.1 (md + thẻ mẫu) · bảng bất đồng theo loại (định nghĩa · mức · ranh giới · tách / liền) · v0.2 | Đồng thuận có / không lỗi · **số instance (≥ 85 % nháp)** · IoU box (median ≥ 0,70 nháp, đọc cùng số instance) · **kappa lớp ≥ 0,70 · weighted kappa mức ≥ 0,60** (nháp GPT, không chuẩn ngành) · giây / vùng | README 0,5 phiên · thẻ mẫu 1 phiên · người: Andy ~1 giờ + người 2 ~1 giờ | GPT P5–P25, P68–P72 · Copilot K5, K10–K12 · Grok R4–R9 |
| **H14b** | **Ngưỡng nhìn thấy bằng số đo** (sau H14) | ≥ **100 vùng** (rõ · nhẹ · nền khó; 3 cáp, nhiều video) → 2 người DEFECT / NON_DEFECT / UNCERTAIN → đo tương phản · dài · rộng (sợi) · diện tích · liên tục → **đường P–R / ROC theo lớp × cáp** → chọn điểm theo **công người / ảnh** với ràng buộc recall lỗi quan trọng; **không** chọn theo tối đa AUC | kho H5 + quy chuẩn v0.1 | ngưỡng nhìn thấy v0.1 theo lớp × cáp (PROVISIONAL) → REF-018 V3 | P / R theo lớp × cáp, bootstrap theo video | 1 phiên + người chung H5 | GPT P12–P13 |
| **H15** | **EXP-B — RF vùng dày đặc + luật nối mảnh M0–M3** | (1) **Đếm video LineVue chưa dùng train** trước; lập tập kiểm vùng dày (mục tiêu ≥ 8 video · 200–300 Review ROI · tầng 1–2 / 3–5 / ≥ 6 vết + "không đếm được"; thiếu → gọi pilot) · (2) kiểm **số proposal thực tế mỗi ô** (RF đã cài `num_queries = 300`) · (3) thử lần lượt, **mỗi lượt đổi 1 yếu tố**: ô 512 / chồng 0,10 (đối chứng) → **384** → **256 chỉ vùng dày** → tăng độ phân giải → query 450 / 600 + fine-tune → RF tạo Review ROI + pixel tách · (4) nối mảnh, giữ nguyên dự đoán RF: **M0** QĐ 164 · **M1** khe **theo trục vết** 0,25 / 0,5 / 0,75 sợi · **M2** + lệch hướng ≤ 15° / 30° · **M3** + skeleton / ridge + tương phản nối; vùng mơ hồ → người | dự đoán RF đã lưu · ảnh video độc lập · quy chuẩn H14 | báo 3 loại lỗi RF riêng (không proposal · IoU thấp · nhập / chia) · cấu hình ô tốt nhất · luật nối tốt nhất | recall **instance @0,3 / 0,5** + recall **vùng** · tỉ lệ **nhập** / **chia** · proposal trùng · **thao tác + giây người / ROI** · vết dài khôi phục đúng · 2 vết bị nối nhầm; bootstrap theo video | README 0,5 · chạy 2–3 phiên (máy RTX 2060) · người xác nhận ROI (chung H5) | GPT P29–P42 · Copilot K14, K22–K24 · Grok R13, R15–R19 · thay H8+ (b) |
| **H16** | **EXP-C — Audit nhãn Hydro** | Box + lớp chuyên gia giữ cho detector / ngữ nghĩa; **audit 142 mask scratch** (BANG_CHINH scratch Hydro đo trên chính các mask này); vẽ lại **150–200 mẫu** phân tầng 7 lớp × 3 cáp × cỡ × chất lượng: người xác nhận vùng + lớp **trước, không nhìn box máy** → máy đề xuất mask / biên theo lớp → người chỉnh theo quy chuẩn H14 → người 2 kiểm 20–30 % → lưu `expert_original_box · pixel_proposed_mask · human_corrected_mask · final_box` + nguồn; kiểm thêm: Hydro có trường **mức độ** không · **hướng cáp** Hydro | Hydro 4.798 khung · 142 mask scratch · quy chuẩn H14 | bảng "phần nhãn Hydro đáng tin cho việc nào" theo lớp · ghi giới hạn vào REF-018 V3 | IoU mask / box người–người và máy–người · **boundary F-score** · lệch diện tích · số sửa + thời gian | README 0,5 · 1–2 phiên · người: máy đề xuất, Andy / Kinectrics duyệt (QĐ 192: không CVAT cho Andy) | GPT P43–P49 · Copilot K26–K28 · Grok R21–R24 · thay "Hydro vẽ lại tập con" |
| **H17** | **EXP-D — Ranh giới crush / abrasion / gouge + VLM chạy máy** | (a) **120–180 vùng**, ≥ 5 video, mỗi nhóm 30–50; 2 người có lớp cha **SURFACE_DAMAGE** + UNCERTAIN; đo 5 nhóm đặc tính (hình học · phá vân · tương phản giữ dấu · mép · cấu trúc sợi; coh theo từng cáp); so 3 cách: lớp riêng · lớp cha + thuộc tính · lớp riêng có quyền "không chắc"; **giữ lớp riêng trong dữ liệu, gộp ở bước quyết định** nếu LOVO không ổn · (b) VLM: đo **VRAM / giây thật** Qwen2.5-VL-3B lượng tử trên RTX 2060 (không 7B) → **prompt 2 lượt** (mô tả không ép lớp → chọn trong taxonomy + uncertain, ≤ 3 nhãn) · đầu vào crop RF + crop rộng + ảnh mẫu + ảnh đối chứng bóng / loá · 100–150 crop, video không dùng phát triển prompt · so CV · VLM · CV + VLM · mâu thuẫn **không bỏ phiếu**: CONFLICT_REVIEW / UNCERTAIN | kho H5 / H5b · mô hình VLM tải về (miễn phí) | taxonomy lớp cha / con có số · quyết định VLM có giúp không | confusion matrix · macro-F1 · balanced accuracy · LOVO · (VLM) precision theo nhãn · tỉ lệ uncertain · **giây người tăng / giảm** · VRAM | README 0,5 · 2 phiên · người chung H5 | GPT P50–P67 · Copilot K30–K39 · Grok R25–R34 · gộp H5b (abrasion / chấm đen) |

**Quyết định mới cần Andy (GPT CONS-067 D1–D9 — đánh mã E1–E9 để không trùng §5A)**
| Mã | Đề xuất | Claude khuyên |
|---|---|---|
| E1 | Không dùng box cũ của Andy / Hydro làm ground truth hình học tuyệt đối | Đồng ý |
| E2 | Quy chuẩn vẽ = số đo + ảnh mẫu + mục đích sử dụng | Đồng ý |
| E3 | Tách tight_box · review_roi · defect_instance | Đồng ý |
| E4 | Không giữ 0,5 sợi (QĐ 164) làm luật bắt buộc cho người hay luật nối duy nhất của máy | Đồng ý (thay phần QĐ 164) |
| E5 | Kiểm riêng vùng dày đặc trước khi tăng query / đổi kiến trúc | Đồng ý |
| E6 | Hydro dùng cho detector / ngữ nghĩa; hình học chỉ sau audit | Đồng ý |
| E7 | Giữ lớp con + thuộc tính, cho phép lớp cha / uncertain | Đồng ý |
| E8 | VLM chỉ gợi ý mô tả + nhãn, không tạo GT | Đồng ý |
| E9 | Có người chấm thứ 2 cho vòng xác nhận quy chuẩn | Đồng ý (Kinectrics nếu có; không có thì Andy 2 lần — không chặn) |

## Phụ lục B — Phân tích tối ưu §3.1–3.3 + đề xuất §5 bản v0.1–v1.2 (mã H cũ — tra mã V ở §2.4; giữ lịch sử)
### 3. Phân tích tối ưu của Claude
#### 3.1 So lịch 3 tuần của GPT — Claude đổi gì, vì sao
| # | GPT / tư vấn đề xuất | Claude tối ưu | Lý do / bằng chứng | Lợi |
|---|---|---|---|---|
| T1 | Tuần 1 khoá khung đo từ đầu | **Dùng lại code đo đã có** (EXP-095 / 096 / 097 / 101, `tieu_chuan.py`): H2 chủ yếu là ghi định nghĩa + version + test, không viết phép đo mới | Các đặc tính scratch đã đo ở 4 thử nghiệm; thiếu là **hồ sơ** (n · vùng đo · version), không thiếu code (§2.2c) | Tuần 1 ngắn, ít rủi ro |
| T2 | 2 người độc lập + người thứ 3 cho mẫu khó (GPT P32) | **Thay bằng Andy chấm mù 2 lần (H4)**, gộp vào cùng trang review H5 | Hiện chỉ có Andy; QĐ 192 không giao CVAT cho Andy; trang review ALN-282 đã có, chỉ thêm chế độ "mù" | Không cần người thứ 2; vẫn đo được độ tin của thước |
| T3 | Kho mẫu người xác nhận (GPT Q5, Copilot) | **Nguồn = 10.249 box RF đã nháp** (ALN-282), chọn mẫu phân tầng — người chỉ bấm, không vẽ | Đúng chủ trương "máy đề xuất, người xác nhận" (QĐ 119); RF phủ 95–97 % vết | Công người thấp nhất cho cùng số mẫu |
| T4 | Ngưỡng ở p10–p15 phía lỗi (Grok G14) | **Ngưỡng trên cả 2 phân bố** lỗi + nền lành / âm khó | Chỉ nhìn phía lỗi không biết báo nhầm bao nhiêu | Tránh bảng "giữ hết" |
| T5 | Thước Q4 / E3 làm tập kiểm (Grok G26) | **Chỉ lô Stage 1 mới + người xác nhận** cho H8; E3 để riêng nghiệm thu một lần (H12) | Q4 chung 9 / 10 video với pilot (T24); E3 vẽ theo mắt (T26) | Số không bị rò |
| T6 | Train RF 1 lần trong 2–3 tuần (Grok G33) | **Train RF là quyết định của Andy** — Claude khuyên chờ đủ vết (H11(2)); chuẩn hoá nhãn (H11(1)) làm ngay | Pilot 76 vết / mọi lớp < mức tối thiểu chính Grok nêu; EXP-049–051 / 063 train lại chưa thắng `p23` | Không tốn phiên vào hướng đã thua 4 lần |
| T7 | Khe < 0,5 sợi → gộp 1 vùng (Grok G18) · dịch toàn bộ ngưỡng z (G23) | ~~Không dùng~~ **v0.7:** G18 **đo lại** trong H15 (M1 khe theo trục vết 0,25 / 0,5 / 0,75) vì EXP-109 đo trên box vẽ tay · G23 giữ làm **nhánh đối chứng** trong H13 | EXP-095: 0 / 8 chuyển (lý do số cho G23 vẫn đứng) | không lặp thử nghiệm cũ, nhưng không bỏ ý chưa kiểm đúng thước |
| T8 | 9 lớp / nhiều lớp cùng lúc | **Scratch trước** (D5), lớp sau dùng lại khung (H9) | Scratch có nhiều dữ liệu nhất (Hydro 142 mask + LineVue 201 box) | Một lớp xong trọn vẹn, có cách làm cho lớp sau |

#### 3.2 Ánh xạ với kế hoạch cũ RPT-045 (sau CONS-065) — tránh làm trùng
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

#### 3.3 Rủi ro và cách giảm
| Rủi ro | Dấu hiệu | Cách giảm rủi ro |
|---|---|---|
| Vòng lặp tự xác nhận (bảng tự quyết nhãn rồi tự chấm) | Số tốt trên kho, xấu trên lô mới | Kho H5 chia theo video; H8 chỉ dùng lô mới; bảng không gắn nhãn tập kiểm (GPT P59) |
| Thước người không ổn | H4 Andy tự đồng ý thấp | Sửa định nghĩa lớp (H1) trước khi đo H6 |
| Đo phụ thuộc vùng (mask người ≠ SAM) | H2 độ lệch lớn | Gắn cờ đặc tính, không dùng tự động |
| Không đủ mẫu một loại cáp | H5 thiếu cỡ mẫu | Hồ sơ cáp đó giữ COLD_START → mọi box "báo người" |
| Lại thành "nhiều số không kiểm" (GPT §19) | REF-018 V3 thêm dòng không có n / vùng đo | Test H3 **cảnh báo** (dòng thiếu n / vùng đo / version không được ghi MEASURED) — ghi trạng thái thật, không chặn làm việc |

### 5. Đề xuất — Andy quyết
| # | Đề xuất | Claude khuyên |
|---|---|---|
| P1 | Duyệt **D1–D9** (CONS-066 §6) — D8 theo đề xuất Claude: bóng / loá / đổi màu = cờ, chấm đen đo tách deposit / cảnh báo | Duyệt cả gói |
| P2 | Duyệt **kế hoạch này (RPT-046)** làm kế hoạch hiện hành cho đặc tính kỹ thuật; RPT-045 W5–W10 thay theo §3.2 | Duyệt |
| P3 | Cho Claude viết **H1 + README EXP-110 (H2)** ngay sau QĐ | Có |
| P4 | Người xác nhận H5 / H8: **Andy** hay người gán nhãn Kinectrics? | Andy làm H4 (20 phút × 2); H5 / H8 nên là người gán nhãn nếu có — nếu không, Andy làm theo trang review (chỉ bấm, không vẽ) |

## Phụ lục C — Phiếu D1–D11 chi tiết (bản v0.2–v1.2, mã H cũ — tra mã V ở §2.4)
Lưu ý bản cuối: D9 "Andy chấm mù 2 lần" chỉ đo độ lặp một người (intra-rater), không thay người thứ 2 (GPT audit A5).
### 5A. ALN-298 — Phiếu quyết định D1–D9 (Andy Tin #1357 "viết lại bài bản chi tiết đầy đủ")
Cách dùng: mỗi dòng Andy ghi **Đồng ý / Sửa (ghi sửa gì) / Không**. Gõ "ok D1–D9" = đồng ý toàn bộ cột "Claude khuyên". Có QĐ → Claude ghi QĐ + cập nhật bộ FINAL + pipeline.html cùng lượt (H0), rồi làm H1 / H2.

#### 5A.1 Bảng tóm tắt
| Mã | Quyết gì (lời thường) | Claude khuyên | Mở việc nào | Andy chọn |
|---|---|---|---|---|
| D1 | Kiến trúc: **một RF chung tìm vùng + bảng đặc tính tra cứu sau**, đo chung, ngưỡng riêng theo nguồn / cáp (B); làm **LineVue trước** (D) | Đồng ý | H1–H8 | |
| D2 | **Cùng cách đo** cho Hydro + LineVue, **không bắt cùng ngưỡng** | Đồng ý | H2 · H3 · H6 | |
| D3 | LineVue = hồ sơ dùng thật ưu tiên; Hydro = hồ sơ riêng + dùng **khởi tạo RF** (giữ `p23_hydro1`) | Đồng ý | H6 · H10 | |
| D4 | Cây lớp nhiều tầng; tách **lớp lỗi · thuộc tính · trạng thái cảnh báo** | Đồng ý | H1 | |
| D5 | Làm **scratch trước** — **v0.4 (QĐ 275):** scratch là vòng đầy đủ; deposit · abrasion · chấm đen **khảo sát song song** (H5b), không chờ | Đồng ý | H2–H8 · H5b · H9 | |
| D6 | Chỉ đưa đặc tính vào RF (train) khi đã **FINAL + kiểm chứng độc lập** | Đồng ý — là khuyến nghị, không khoá (QĐ 275) | H11(2) | |
| D7 | Thước quyết định cuối = **công người / ảnh** + giới hạn bỏ sót; IoU box vẽ tay chỉ tham khảo | Đồng ý | H7 · H8 · FID-000 | |
| D8 | Chấm đen · bóng · loá · đổi màu: lỗi hay không? **3 cách:** Copilot cờ / tình trạng bề mặt · GPT tách từng loại · **Grok lớp riêng nguồn LineVue** (v0.4: không gạch) | Tách từng loại (5A.2 D8) | H1 · H5 · H5b | |
| D9 | Andy chấm mù ~30 vùng 2 lần cách ≥ 48 giờ để biết độ ổn của thước người | Đồng ý | H4 | |
| D10 | REF-018 V2 **ngừng thêm ngưỡng**; dựng **V3** có trạng thái thật, không xoá số cũ | Đồng ý | H3 | |
| D11 | Gửi tiếp Grok vòng 2, hay quyết theo 3 bản đã có? | **Không gửi** — 3 / 3 đã đồng thuận phần chính; Grok sai 4 chỗ chi tiết đã ghi §5 CONS-066 | — | |

#### 5A.1b Quyết định thêm sau tư vấn CONS-067 (E1–E9)
| Mã | Đề xuất | Claude khuyên |
|---|---|---|
| E1 | Không dùng box cũ của Andy / Hydro làm ground truth hình học tuyệt đối | Đồng ý |
| E2 | Quy chuẩn vẽ = số đo + ảnh mẫu + mục đích sử dụng | Đồng ý |
| E3 | Tách tight_box · review_roi · defect_instance | Đồng ý |
| E4 | Không giữ 0,5 sợi (QĐ 164) làm luật bắt buộc cho người hay luật nối duy nhất của máy | Đồng ý (thay phần QĐ 164) |
| E5 | Kiểm riêng vùng dày đặc trước khi tăng query / đổi kiến trúc | Đồng ý |
| E6 | Hydro dùng cho detector / ngữ nghĩa; hình học chỉ sau audit | Đồng ý |
| E7 | Giữ lớp con + thuộc tính, cho phép lớp cha / uncertain | Đồng ý |
| E8 | VLM chỉ gợi ý mô tả + nhãn, không tạo GT | Đồng ý |
| E9 | Có người chấm thứ 2 cho vòng xác nhận quy chuẩn | Đồng ý (Kinectrics nếu có; không có thì Andy 2 lần — không chặn) |

#### 5A.2 Chi tiết từng điểm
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
| Nếu duyệt | H11(2) train RF: Claude khuyên chờ đủ vết, Andy quyết lúc nào train (không khoá) |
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

**D11 — Gửi tiếp Grok?**  Claude khuyên **không**: phần chính 3 / 3 đã đồng thuận; ~~4 chỗ Grok sai (G9 · G18 · G23 · G33)~~ **v0.7:** chỉ 2 chỗ còn sai có số (G9 · G23); G18 đo lại ở H15, G33 tách — chuẩn hoá nhãn nhận (H11(1)) (CONS-066 v0.8 §2.3c). Gửi tiếp chỉ khi Andy muốn hỏi riêng D8.

## 6. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.3 | 2026-11-13 | **Bản cuối trình duyệt** (QĐ 276, Andy Tin #1385 "đồng ý cập nhật theo tư vấn và đề xuất claude. cập nhật trình tôi bản cuối cùng"): §0 viết lại · §3 viết lại (3.1 tối ưu T1–T9 · 3.2 lỗi được bắt + đã sửa · 3.3 rủi ro, mã V) · §4 kết luận mới · §5 = quyết định trình duyệt + D1–D11 tóm tắt (mã V; D9 sửa intra / inter) + E1–E9 · §3.1–3.3 / §5 cũ → Phụ lục B · §5A chi tiết → Phụ lục C · truy vết CONS-066 v0.9 / CONS-067 v0.3 / Grok / GPT audit |
| v1.2 | 2026-11-13 | Hiệu chỉnh theo **GPT audit** bản v1.0 (Andy Tin #1384, §3.5): viết lại 15 dòng V4–V17, V19 (+ V18) — V4 3 kết quả ngữ nghĩa + định nghĩa hình học + đồng thuận 5 phần, intra ≠ inter-rater · V5 box RF là ứng viên, sampling_stratum · V6 calibration / validation / test · V7 đặc tả 14 trường + độ ổn định đo · V8 tương đương vùng đo, LOCO 3 cáp chỉ là độ nhạy · V9 khảo sát, crush cần biến dạng · **V10 sửa lỗi thiết kế (người vẽ trước, thuật toán so với người)** · V11 mật độ theo instance người, 3 loại lỗi, ghi tile, M3 đặc tả · V12 prompt dev ≠ test · V13 kiểm log ≥ 30 ảnh · **V14 A/B 2 tầng** · V15–V19 vai trò; §2.2 mốc theo điều kiện; §2.3 tính lại; **§2.6 điểm kiểm G1–G5** · **§2.7 mẫu README chung**; §5B dự thảo QĐ |
| v1.1 | 2026-11-13 | Hiệu chỉnh theo **Grok đánh giá chéo** (Andy Tin #1383, §3.4): V2 vùng đo bắt buộc 1 / 4 loại + không so khác vùng · V3 tiêu chí video độc lập + tỉ lệ box trùng · V4 thẻ mẫu 4 loại + phiên bản + IoU trên cặp cùng số vết · V6 điều khoản P–R · V10 142 mask trước · V11 tăng query có điều kiện · V12 ≤ 3B + CONFLICT_REVIEW · **V17(1) không dùng đặc tính máy tạo nhãn** · lịch tuần 1 trọng tâm V1 / V2 / V4 · §2.5 thước thành công · không nhận "chặn tạm" (QĐ 275) |
| v1.0 | 2026-11-13 | **Viết lại §2 rõ ràng (Andy Tin #1382):** một bảng 19 việc V1–V19 theo thứ tự làm, 5 giai đoạn, bỏ trùng (H4 + H14 → V4 · H5b + H17a → V9 · H8+b + H15 → V11 · H8 + H8+ → V14 · H16 + Hydro vẽ lại → V10), thêm V3 kiểm dữ liệu, lịch 4 tuần, tổng công tính lại (§2.3), bảng đối chiếu cũ → mới (§2.4); E1–E9 chuyển §5A.1b; bảng H0–H17 cũ → Phụ lục A; §0 / §4 cập nhật số |
| v0.7 | 2026-11-13 | Rà QĐ 275 (Andy Tin #1380): bỏ 12 chỗ còn chữ chặn / khoá (+ §0 dòng 11 · §1A.4) (§0 · Giai đoạn 0 · phụ thuộc · H9 · T6 · T7 · §3.3 · D6 · H11 · D11) · sửa T7 / D11 còn gạch Grok G18 / G33 đã được đưa lại |
| v0.6 | 2026-11-13 | **§2C bổ sung tư vấn CONS-067** (GPT + Copilot + Grok, CONS-067 REPORT v0.3): H14 EXP-A quy chuẩn vẽ box v0.1 + đồng thuận 2 người · H14b ngưỡng nhìn thấy bằng P–R · H15 EXP-B RF vùng dày + nối mảnh M0–M3 · H16 EXP-C audit Hydro (gồm 142 mask) · H17 EXP-D crush / abrasion / gouge + VLM 2 lượt · quyết định E1–E9 · lịch (Andy Tin #1379) |
| v0.5 | 2026-11-13 | + 11 ý GPT (CONS-066 v0.9 §2.2d L1–L11): §1A.3 +5 dòng (gabor_response đo ngay · phân nhánh · box–mask · 5 trường nền + Retinex · physical_depth) · §1A.5 dòng bóng · H1 mapping_rule_version · H4 người thứ 2 · **H8+ (d) sửa hình box / mask · (e) xếp thứ tự review** · H10 hard negative / trọng số + RF nhóm L1 · **H13 mới hiệu chỉnh khách mới** · §2B 31 ý · lịch (Andy Tin #1371) |
| v0.4 | 2026-11-13 | Đưa lại 20 ý Copilot / Grok bị mất (CONS-066 v0.8 §2.1c / §2.3c): §1A.3 +3 đặc tính · **§1A.5 bảng đặc tính 7 lớp + abrasion / chấm đen / đổi màu** · H1 cây Copilot + subtype · H6 kiểm 2 chiều + camera / ánh sáng · **mới H5b · H8+** · H10 song song tuần 2 + 20 / 40 % · H11 tách chuẩn hoá nhãn / train · §2B bảng 20 ý · D5 / D8 (Andy Tin #1367) |
| v0.3 | 2026-11-13 | + §1A bảng đặc tính kỹ thuật: 61 dòng V2 theo lớp · 12 dòng scratch (Hydro mask / LineVue box, chiều, xếp sơ bộ V3) · 5 đặc tính đề xuất thêm · trường V3 (Andy Tin #1359) |
| v0.2 | 2026-11-13 | + §5A phiếu quyết định ALN-298 D1–D11 (tóm tắt + chi tiết: câu hỏi · nghĩa đơn giản · tư vấn · bằng chứng · nếu duyệt / không) (Andy Tin #1357) |
| v0.1 | 2026-11-13 | Bản đầu từ CONS-066 REPORT v0.6 (Andy Tin #1356): 12 hạng mục H0–H12, 4 giai đoạn, phân tích tối ưu 8 điểm, ánh xạ RPT-045, rủi ro, kết luận, 4 đề xuất |
