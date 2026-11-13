# ALN-CONS-066 — Tổng hợp tư vấn: đặc tính kỹ thuật lỗi cáp để tra cứu khi detect — tách riêng hay gộp chung Hydro / LineVue / loại cáp (Copilot + GPT + Grok)
ID: ALN-CONS-066 | Version: v0.6 | Status: DRAFT — Copilot + GPT + Grok xong; chờ Andy quyết (§6) | Date: 2026-11-13
Loại: TỔNG HỢP TƯ VẤN
Liên quan: [phiếu yêu cầu CONS-066 v0.5](ALN-CONS-066_20261113_CONSULTATION_REQUEST_QUY_CHUAN_GT_DAC_TINH_KY_THUAT.md) · CA-048 · tranh luận T24–T28 (ALN-RPT-038 §9b) · BANG_CHINH (ALN-REF-018 V2) · EXP-020 / 027 / 095 / 096 / 097 / 098 / 101 / 106
Nguồn tư vấn: Copilot (Andy dán `Andy_Note/COPILOT.md`, Tin #1342) · GPT (`Andy_Note/GPT.md`, Tin #1343) · Grok (`Andy_Note/GROK.md`, Tin #1345) — nguyên văn lưu [`copilot_20261113.md`](ALN-CONS-066/copilot_20261113.md) · [`gpt_20261113.md`](ALN-CONS-066/gpt_20261113.md) · [`grok_20261113.md`](ALN-CONS-066/grok_20261113.md) (không sửa)
Dự án: AutoLine (project_id: autoline) | Người viết: Claude · Người đọc: Andy

## 0. Tóm tắt (đọc trước)
- **Cả ba AI (3 / 3) cùng kết luận: B làm kiến trúc, D làm thứ tự** — một detector chung tìm vùng nghi lỗi; **một hệ đo lường chung** (định nghĩa, đơn vị, cách đo theo sợi / theo nền cục bộ); **ngưỡng + hiệu chỉnh riêng theo nguồn / cáp**; tầng quyết định được phép **từ chối kết luận** (REVIEW / UNCERTAIN / ngoài phân phối). LineVue trước; Hydro song song làm **nguồn kiến thức + khởi tạo detector**, **không** quyết ngưỡng LineVue. Không A, không C, E chỉ là nhánh thử cho detector.
- **Câu then chốt (GPT):** *"Đặc tính kỹ thuật" ≠ "ngưỡng phân loại"* — tách 3 loại chuẩn: **chuẩn đo lường** (cùng định nghĩa đo) · **chuẩn tham chiếu** (phân phối của lớp trên một cáp) · **ngưỡng quyết định**. AUC cao không có nghĩa ngưỡng chuyển được (EXP-095 là ví dụ).
- **Bước đầu tiên (GPT, Copilot đồng ý):** **khoá Feature Dictionary + taxonomy** (định nghĩa, đơn vị, công thức, vùng đo, lớp phân cấp) — **trước** khi đo thêm hàng trăm mẫu hay train lại RF. Bắt đầu **scratch**, rồi deposit, crush / abrasion; **không** làm 9 lớp cùng lúc.
- **Tích hợp vào RF-DETR:** cả hai: trước hết **giữ RF, tra cứu đặc tính sau detect** (đường cơ sở bắt buộc, đo bằng **công người / ảnh**) → **chuẩn hoá nhãn train** chỉ trên mẫu người đã duyệt theo quy tắc khoá → mẫu âm khó (song song) → đầu ra phụ (multi-task) khi đủ nhãn thuộc tính; **chưa** đưa đặc tính thành đầu vào RF. Chống **vòng lặp tự xác nhận**: nhãn train có người xác nhận độc lập, tách theo video, bảng đặc tính không được tự quyết nhãn tập kiểm.
- **"Độ sâu"**: GPT phản biện mạnh — ảnh RGB 2D **không đo được độ sâu vật lý**; chỉ có tín hiệu gián tiếp (tối, bóng, cạnh) → đổi tên `depth_visual_proxy`, không ghi `depth_mm`.
- **Grok** đồng thuận B + D, ngắn hơn; khác ở 3 điểm: (1) chấm đen · bóng · đổi màu = **lớp riêng nguồn LineVue**, còn mốc nhẹ / dưới ngưỡng = nhóm cảnh báo; (2) hiệu chỉnh khách mới bằng **dịch toàn bộ ngưỡng z theo độ lệch nền** (GPT phản đối một hệ số chung); (3) đưa **train lại RF một lần có kiểm soát** vào 2–3 tuần (GPT: không train RF trong 3 EXP đầu). Grok nhấn: đặc tính **không thay hoàn toàn GT** — chỉ thay phần ngưỡng + hình học + đặt tên; vị trí + quyết định cuối vẫn cần người.
- **Claude đánh giá:** ba tư vấn đồng thuận cao, khớp bằng chứng dự án và chủ trương Andy. **Cần Andy quyết 7 điểm D1–D7 (GPT) + 2 điểm riêng** (§6) — trong đó **chấm đen / bóng / đổi màu là lỗi hay tình trạng bề mặt** (cả hai AI nghiêng "không tự động là lỗi", khác cách Andy gọi "defect phụ").

## 1. Nguồn tư vấn
| AI | Đợt | Gửi gì | Trả lời | Tệp nguyên văn |
|---|---|---|---|---|
| Copilot | 1 | phiếu CONS-066 v0.5 | Q1–Q12 + kiến trúc cuối + 3 phản biện | [copilot_20261113.md](ALN-CONS-066/copilot_20261113.md) |
| GPT | 1 | phiếu CONS-066 v0.5 | Q1–Q12 đủ + "nhóm hiểu chưa chính xác" (6 điểm) + REF-018 V3 + 7 quyết định D1–D7 + 3 EXP + tài liệu tham chiếu | [gpt_20261113.md](ALN-CONS-066/gpt_20261113.md) |
| Grok | 1 | phiếu CONS-066 v0.5 | Q1–Q12 ngắn + "chỗ đang hiểu sai" | [grok_20261113.md](ALN-CONS-066/grok_20261113.md) |
⚠️ `Andy_Note/GPT.md` trước đó chứa phản biện GPT cho README EXP-102 (Tin #1308) — nay đã bị ghi đè bằng câu trả lời CONS-066; nội dung phản biện cũ chỉ còn tóm tắt trong bảng Tin #1308 và lịch sử README EXP-102 v0.2.

## 2. Phân tích từng báo cáo — từng câu, đối chiếu bằng chứng dự án
### 2.1 Copilot
| Câu | Copilot | Claude đánh giá |
|---|---|---|
| Q1 | **B+ 3 tầng** (ontology vật lý chung · đặc tính theo cáp · tầng quyết định KEEP / REVIEW / REJECT); D / E là thứ tự, không phải kiến trúc | Đồng ý |
| Q2 | 4 điều kiện chung / riêng; cùng chiều + AUC chéo ≥ 0,75 → chung; cùng chiều AUC chéo thấp → đặc tính chung, ngưỡng riêng; ngược chiều → riêng | Đồng ý; áp được ngay lên 61 dòng BANG_CHINH |
| Q3 | theo sợi + nền cục bộ (median / MAD) + hồ sơ cáp / camera | Đồng ý |
| Q4 | 9 nhóm trường; bảng 7 lớp; abrasion ≠ scratch; chấm đen / mốc; đổi màu = tình trạng bề mặt | Đồng ý; **không trả lời độ sâu** |
| Q5 | người xác nhận bản chất + vị trí, máy đo; dương · âm · âm khó · bất định; **đo nhất quán Andy: chấm mù 2 lần cách ≥ 48 giờ** | Đồng ý — việc mới, rẻ |
| Q6 | ontology phân cấp; shadow / glare / discoloration / dirt / mold-like = **Non-defect / surface condition** | Khung đúng; **mâu thuẫn cách Andy gọi** → §6 |
| Q7 | damage region → instances; không tách được → `region_mixed` | Đồng ý |
| Q8 | RF → đo → nhận dạng cáp → tầng chung → tầng cáp → DINOv2-kNN → KEEP / REVIEW / REJECT; mâu thuẫn / OOD → REVIEW | Đồng ý |
| Q9 | cáp 3–5 ảnh sạch · nền 5–10 · 5 dương + 5 âm / lớp · video độc lập | Đồng ý (khung ALN-277) |
| Q11 | 3 giai đoạn: sau detector → chuẩn hoá nhãn → multi-task; ưu tiên a, d, b; chưa c | Đồng ý |
| Q12 | D trước, E song song nghiên cứu; Hydro = kiến thức chuyên gia | Đồng ý; giữ Hydro làm khởi tạo RF (EXP-027) |
| Phản biện | không ngưỡng chung · không đo scratch trên box (mask AUC 0,89 vs box 0,73 — số ở EXP-101 §1, Copilot gán EXP-098) · chưa tích hợp ngay vào RF | Đồng ý |

### 2.2 GPT
| Câu | GPT | Bằng chứng dự án | Claude đánh giá |
|---|---|---|---|
| **Q1** | **B kiến trúc, D lộ trình**; detector chung chỉ tìm vùng, không buộc chốt lớp; không A / C; E chỉ là nhánh thử detector. Bổ sung: nhận dạng cáp 9 / 9 **không đủ** để chọn profile — cần `cable_type_confidence`, `profile_version`, `fallback_policy`; không chắc → profile bảo thủ / hỏi người | EXP-096 9 / 9 chỉ trên Hydro 3 cáp | **Đồng ý**; điểm `fallback` là mới, quan trọng cho khách mới |
| **Q2** | 4 trạng thái **COMMON · COMMON_MEASURE_DOMAIN_THRESHOLD · DOMAIN_SPECIFIC · UNVALIDATED**; 6 bước kiểm (ổn định đo · chiều · phân biệt · bỏ-1-cáp / bỏ-1-nguồn · ổn định ngưỡng · tác động vận hành); mốc nghiên cứu: AUC nội miền ≥ 0,80 · bỏ-1-cáp ≥ 0,75 · chênh ≤ 0,10 · không đảo chiều · chênh ngưỡng ≤ 0,5 SD gộp · ≥ 80 % cáp đạt; **phân biệt discrimination với threshold transfer**; thêm cột `feature_scope · measurement_version · domain_profile · transfer_status · validation_n · uncertainty · decision_eligibility` | BANG_CHINH: độ sáng scratch ngược chiều 2 nguồn; nhám / cạnh cùng chiều | **Đồng ý — chi tiết hơn Copilot**; dùng 4 trạng thái GPT làm chuẩn |
| **Q3** | chính: **nền cục bộ cùng ảnh có điều kiện vị trí + hướng sợi** + hình học theo sợi; robust z nên thử; Retinex đối chứng; **không** histogram toàn ảnh; giữ dấu z; nền 3 vòng (2 bên vết · cùng loại sợi · toàn vùng cáp lành), mâu thuẫn → `background_unreliable`; giá trị gốc giữ, chuẩn hoá chỉ thêm cột | BANG_CHINH: 6 cửa sổ nền cùng ảnh; EXP-106 phải dùng 40 cửa sổ chung | **Đồng ý**; nền 3 vòng sửa đúng điểm yếu hiện tại (chưa loại nền dính lỗi khác) |
| **Q4** | bảng ~20 đặc trưng (hình học skeleton / distance transform · tương phản · CIELAB · texture: nhám, cạnh, Gabor, hướng vân, coherence · cấu trúc: liên tục, phân mảnh · quan hệ: khoảng cách, mật độ · box: phủ cáp) có đơn vị; **độ sâu: RGB 2D không đo được độ sâu vật lý** → `depth_visual_proxy` · `depth_status` (NOT_MEASURED / VISUAL_PROXY / 3D_MEASURED); feature ưu tiên theo 11 lớp (gồm black spot · shadow · discoloration) | Andy yêu cầu "độ sâu" (Tin #1338) | **Đồng ý**; trả lời đúng câu Copilot bỏ trống |
| **Q5** | 3 loại GT: **semantic** (có lỗi / lớp — người) · **geometry** (vùng tương đối) · **measurement** (giá trị đo theo code cố định); quy trình: người xác nhận vùng + lớp → quy tắc hình học tạo ROI → máy đo → 2 người độc lập mẫu khó + người thứ 3 → lưu đồng thuận; chia dev / validation / evaluation theo video; **không đưa E3 vào chọn ngưỡng**; mẫu khởi đầu 30–50 dương / lớp / cáp + 50–100 nền khó / cáp; trạng thái REVIEW ≠ ngưỡng đã duyệt | T27 (người quyết vị trí + lớp · pixel quyết hình học) | **Đồng ý — khớp hướng T27**; cỡ mẫu là mốc thiết kế |
| **Q6** | taxonomy **L0** DEFECT / NON_DEFECT / UNCERTAIN · **L1** nhóm · **L2** lớp · **L3** biến thể; bảng `source_class → canonical_class → mapping_confidence`; **tách lớp khỏi thuộc tính** (dark, thin, dense, oblique là thuộc tính; uncertain là trạng thái); shadow không tự động là lỗi; discoloration chưa chắc là hư hỏng cơ học; black spot phải tách deposit / bóng / lỗi màu; giữ nhãn Hydro gốc | QĐ 18 / 84 / 215 | **Đồng ý**; mềm hơn Copilot (đổi màu có thể là "bất thường bề mặt") → §6 |
| **Q7** | 3 khái niệm **Review ROI · Defect instance · Defect cluster**; luật tách / gộp / cluster bằng lời (khe nền rõ · hướng độc lập · trục riêng / liên tục cấu trúc); đo: số component, khoảng cách skeleton, hướng, mật độ, giao nhau, junction; `DENSE_MIXED_REGION` có `members` + `instance_count` — **không tạo lớp tổ hợp** | CONS-065 W6 `review_region` | **Đồng ý — chi tiết hơn Copilot** |
| **Q8** | REF-018 → **bộ profile có schema + version**; Excel chỉ để quản lý / duyệt, **logic trong code có test**; 8 bảng (FEATURE_DICTIONARY · CANONICAL_CLASSES · SOURCE_CLASS_MAPPING · CABLE_PROFILES · CLASS_FEATURE_RULES · DECISION_RULES · VALIDATION_RECORDS · PROFILE_HISTORY); mỗi rule ~17 trường; mâu thuẫn → `UNCERTAIN` + `candidate_classes` + `conflict_features`; 4 kiểu OOD; **profile chưa kiểm chứng không được phát cảnh báo kết luận** | QĐ 262 (BANG_CHINH + `tieu_chuan.py`), CONS-065 W10 (luật sang code) | **Đồng ý**; trùng W10 CONS-065 |
| **Q9** | không có k-shot bảo đảm; K = 1 / 3 / 5 / 10–20 chỉ là các mức thiết kế khảo sát; cần **nền lành** để ước báo nhầm; chỉ hiệu chỉnh feature đã chứng minh cần; trạng thái profile **COLD_START · PROVISIONAL · VALIDATED · PRODUCTION_APPROVED · SUSPENDED** | ALN-277 | **Đồng ý** |
| **Q11** | (e) giữ RF + tra cứu sau = **đường cơ sở bắt buộc**, đo công người; (a) chuẩn hoá nhãn có điều kiện (chỉ mẫu người đã duyệt theo quy tắc khoá, không tự sửa nhãn cũ); (d) mẫu âm khó sớm (chỉ mẫu người xác nhận; chưa rõ → ignore); (b) đầu ra phụ khi đủ nhãn; (c) chưa ưu tiên; 6 cách chống tự xác nhận; mốc: < 30 instance / lớp nghiên cứu · 30–100 thử · 100–300 fine-tune · > 300 thuộc tính | EXP-049–051 / 063 train lại chưa thắng `p23` | **Đồng ý** |
| **Q12** | D; "ổn định" = đồng thời ≥ 3 lô liên tiếp · nhiều video · công người không dao động lớn · recall lỗi quan trọng không tụt · phân phối feature trọng yếu ổn; đề xuất công người giảm ≥ 15 %; thêm Hydro qua 4 thử nghiệm **H0** (LineVue hiện hành) · **H1** Hydro cùng lớp · **H2** Hydro lớp mới · **H3** trộn cân bằng; tập kiểm LineVue cố định; quay về H0 nếu tụt; đặc tính Hydro đo song song, lưu profile riêng | EXP-020 / 027 | **Đồng ý**; H0–H3 dùng làm khung README sau |
| **Q10** | Tuần 1 khoá khung đo (taxonomy + mapping · FEATURE_DICTIONARY · feature scratch · kiểm code đo · gắn trạng thái chung / riêng) · Tuần 2 profile LineVue scratch · Tuần 3 detector → đo → tra profile → **so công người** | ALN-278 / 282 / 289 | **Đồng ý thứ tự** |
| **§15 nhóm hiểu chưa chính xác** | (1) đặc tính ≠ ngưỡng · (2) ngưỡng chung không bắt buộc · (3) bảng đặc tính **không thay hoàn toàn GT** — cần dữ liệu tham chiếu + định nghĩa lớp được xác nhận · (4) detector chung ≠ một model làm tất cả · (5) đưa đặc tính vào RF không nhất thiết là đầu vào · (6) **công người / ảnh là tiêu chí quyết định** | CA-048 | **Đồng ý cả 6**; (3) bổ sung cho T26–T27: vẫn cần người xác nhận lớp |
| **§16 REF-018 V3** | "Technical Feature Registry" 9 phần (A dictionary · B taxonomy · C Hydro · D LineVue · E theo cáp · F ngưỡng · G kiểm chứng · H OOD · I tích hợp model); **thang trạng thái**: MEASURED → MEASUREMENT_REVIEWED → SEMANTIC_VALIDATED → THRESHOLD_VALIDATED → TRANSFER_VALIDATED → OPERATIONAL_VALIDATED → FINAL | BANG_CHINH trạng thái REVIEW / TẠM / CHỜ REVIEW / CHƯA | **Đồng ý** — thay thang trạng thái hiện tại |
| **§18 EXP** | gom 3 nhánh: **EXP-FEATURE-01** khoá phép đo + dictionary scratch · **02** chung / riêng theo cáp + nguồn · **03** tra cứu sau RF + công người; **không train RF trong 3 EXP đầu** | — | **Đồng ý** |
| Tài liệu | ISO 25178-2:2021 (thông số texture bề mặt đo diện) · ISO 25178-700:2022 (hiệu chuẩn thiết bị đo địa hình) · khảo sát phát hiện lỗi bề mặt công nghiệp (J. Manufacturing Systems, 2026) · FastRef (CVPR 2026) | — | 2 chuẩn ISO có thật (Claude biết); 2 bài 2026 **Claude chưa kiểm** |

### 2.2b GPT — phân tích từng dòng (Andy Tin #1348 "chi tiết từng dòng")
Ký hiệu: ✅ đúng / khớp bằng chứng · ⚠️ đúng một phần / cần sửa · ❌ sai · 💬 ý kiến / mốc thiết kế, GPT tự ghi hoặc chưa có bằng chứng · 🔎 tài liệu ngoài Claude chưa kiểm.
| # | Dòng GPT (rút gọn đúng ý) | Kiểm | Bằng chứng / lý do |
|---|---|---|---|
| P1 | Kết luận: **B kiến trúc, D thứ tự**; detector chung tìm vùng, đặc tính chung, ngưỡng riêng theo cáp, tầng quyết định có thể từ chối | ✅ | 3 / 3 AI đồng thuận |
| P2 | Không A (chi phí duy trì, khó tiếp nhận cáp mới) | ✅ | QĐ 259 (khách mới ít ảnh) |
| P3 | Không C — bằng chứng chống gộp mọi ngưỡng | ✅ | EXP-095 0 / 8 |
| P4 | E chỉ là nhánh thử detector: Hydro giúp khởi tạo (EXP-027) nhưng đặc tính Hydro không chuyển thẳng | ✅ | EXP-027 R tâm 0,567 vs COCO 0,433 · EXP-020 · EXP-095 |
| P5 | B cần **3 tầng**: ngữ nghĩa chung · miền / cáp · quyết định | ✅ | Trùng Copilot B+ |
| P6 | **3 loại chuẩn: đo lường · tham chiếu · ngưỡng quyết định**; không gọi phân phối thống kê là "tiêu chuẩn kỹ thuật" | ✅ | **Điểm quan trọng nhất** — kiểm BANG_CHINH §2.2c: đa số dòng đang là phân phối (AUC, p95 nền) nhưng ghi ở cột "ngưỡng" |
| P7 | Q1: detector **không buộc chốt lớp** khi chưa đủ bằng chứng | ✅ | RF hiện hành `p23_hydro1` là model **1 lớp** — đã đúng tinh thần này |
| P8 | Q1: 3 điều đã thấy (khác miền · phân biệt trong nguồn ≠ chuyển nguồn · Hydro giúp khởi tạo ≠ ngưỡng dùng được) | ✅ | EXP-095 / 096 / 097 / 027 |
| P9 | Kiến trúc A–E (detector · đo · hiệu chuẩn miền · quyết định · hỗ trợ gán nhãn) | ✅ | Khớp CONS-065 §0A.3 kiến trúc đích |
| P10 | **Nhận dạng cáp 9 / 9 không đủ** để chọn profile; cần `cable_type_confidence · profile_version · profile_applicability · fallback_policy`; không chắc → profile bảo thủ / hỏi người | ✅ | EXP-096 9 / 9 chỉ trên **Hydro 3 cáp**; LineVue hiện chọn loại cáp theo **bề rộng dải** (`stage1_nhap.yaml` A / B / C) — chưa có độ tin cậy |
| P11 | Tiền lệ: domain adaptation · few-shot calibration · open-set / OOD · anomaly detection; **không có chuẩn ngành cho ngưỡng scratch / deposit cáp** | ✅ | Trung thực — không bịa chuẩn ngành |
| P12 | Q2: **định nghĩa + phép đo chung; phân phối tham chiếu + ngưỡng được phép riêng**; không dùng một AUC duy nhất | ✅ | EXP-095 |
| P13 | Q2: 4 trạng thái COMMON · COMMON_MEASURE_DOMAIN_THRESHOLD · DOMAIN_SPECIFIC · UNVALIDATED | ✅ | Áp được ngay lên BANG_CHINH |
| P14 | Q2: 6 bước kiểm (ổn định đo · chiều · phân biệt · bỏ-1-cáp / nguồn · ổn định ngưỡng · tác động vận hành) | ✅ | Bước 6 "tác động công người" là điều BANG_CHINH chưa có |
| P15 | Q2 mốc: AUC nội miền ≥ 0,80 · bỏ-1-cáp ≥ 0,75 · chênh ≤ 0,10 · không đảo chiều · chênh ngưỡng ≤ 0,5 SD · ≥ 80 % cáp | 💬 | GPT tự ghi "mốc nghiên cứu ban đầu"; Grok chặt hơn ~2,5 lần (0,25–0,30 MAD) → chưa dùng làm luật |
| P16 | Q2: phải báo số cáp, video, vết, khoảng bất định — không kết luận "chung" trên 2–3 cáp | ✅ | Hydro 3 cáp, LineVue 3 loại theo bề rộng → hiện **chưa đủ** để tuyên bố chỉ tiêu nào "chung" |
| P17 | Q2: **AUC cao ≠ ngưỡng chuyển được** (discrimination ≠ calibration) | ✅ | EXP-095: AUC 0,85–1,00 trong nguồn, 0 / 8 chuyển |
| P18 | Q2: thêm cột `feature_scope · measurement_version · domain_profile · transfer_status · validation_n · uncertainty · decision_eligibility` | ✅ | §2.2c: các thông tin này **đang thiếu** trong BANG_CHINH |
| P19 | Q3: nền **cục bộ cùng ảnh có điều kiện vị trí + hướng sợi** + hình học theo sợi; không histogram toàn ảnh | ✅ | Đúng hướng; EXP-095 dùng nền cùng khung + cùng khoảng cách mép — chưa có điều kiện **hướng sợi** |
| P20 | Q3: robust z (median / MAD) nên thử · Retinex đối chứng · màu phụ | ✅ / 💬 | Robust z đang dùng; Retinex chưa thử |
| P21 | Q3: **giữ dấu z** (vết sáng ở cáp này, tối ở cáp khác) | ✅ | BANG_CHINH scratch: độ sáng **ngược chiều** giữa 2 nguồn |
| P22 | Q3: 6 cửa sổ nền — chưa chắc; kiểm cùng sợi / cùng vị trí / cùng phản xạ / quá gần vết / dính lỗi khác | ✅ | Đúng điểm yếu: chưa loại cửa sổ dính lỗi khác (EXP-106 đổi sang 40 cửa sổ chung) |
| P23 | Q3: nền 3 vòng (2 bên vết · cùng loại sợi · toàn vùng lành); mâu thuẫn → `background_unreliable` | ✅ | Mới, nên làm |
| P24 | Q3: giữ màu / sáng gốc, chuẩn hoá chỉ là cột thêm | ✅ | |
| P25 | Q4: bộ đặc trưng chung theo nhóm, chọn subset theo lớp; không đo mọi feature cho mọi lớp ngay | ✅ | Tránh dàn trải (9 lớp) |
| P26 | Q4: bảng ~20 đặc trưng có **phép đo + đơn vị** (skeleton length, distance transform, CIELAB, Gabor, structure tensor, nearest-neighbor…) | ✅ | BANG_CHINH có cột Đơn vị 60 / 61 nhưng **không có cột phép đo / thuật toán + version** |
| P27 | Q4: "mật độ lỗi defects / mm² **chỉ khi có scale vật lý**" | ✅ | Trung thực — ảnh LineVue không có scale mm, chỉ có sợi |
| P28 | Q4: **RGB 2D không đo được độ sâu vật lý** → `depth_visual_proxy` · `physical_depth` · `depth_status` | ✅ | Trùng Grok |
| P29 | Q4: tham chiếu ISO 25178-2:2021 — chuẩn thông số texture bề mặt đo diện, không biến ảnh RGB thành phép đo sâu | ✅ | Chuẩn có thật (Claude biết); GPT dùng đúng phạm vi |
| P30 | Q4: feature ưu tiên cho 11 lớp (gồm black spot · shadow · discoloration) — "đề xuất, chưa phải định nghĩa chuyên gia" | ✅ / 💬 | Danh mục tham khảo |
| P31 | Q5: **3 loại GT — semantic · geometry · measurement** | ✅ | Khớp T27 |
| P32 | Q5: quy trình 6 bước: người xác nhận vùng + lớp → quy tắc hình học tạo ROI → máy đo (code / version cố định) → **2 người độc lập** mẫu khó → người thứ 3 → lưu đồng thuận | ⚠️ | Đúng phương pháp; **nguồn lực**: hiện chỉ có Andy (và QĐ 192 không giao CVAT cho Andy) → cần người gán nhãn khách; trước mắt dùng thay bằng Andy chấm mù 2 lần (Copilot) |
| P33 | Q5: chia dev / validation / evaluation **theo video**; không chọn ngưỡng rồi báo AUC trên chính mẫu đó | ✅ | Bài học EXP-102 → 109 |
| P34 | Q5: pilot đã dùng phát triển, Q4 xem nhiều, **E3 được bảo vệ — không dùng chọn ngưỡng** | ⚠️ | Đúng về không chọn ngưỡng; nhưng E3 cũng **Andy vẽ cảm tính** (T26) → kể cả để đánh giá cũng chỉ tương đối |
| P35 | Q5: 30–50 dương / lớp / cáp + 50–100 nền khó / cáp | 💬 | Mốc thiết kế |
| P36 | Q5: **REVIEW ≠ đủ làm ngưỡng**; tách `measurement_reviewed · semantic_validated · threshold_validated · operational_validated`; **61 dòng, 0 duyệt → không gọi bảng là tiêu chuẩn final** | ✅ | Xác nhận bằng kiểm §2.2c |
| P37 | Q6: taxonomy L0 (DEFECT / NON_DEFECT / UNCERTAIN) · L1 nhóm · L2 lớp · L3 biến thể; bảng mapping nguồn → chuẩn + độ tin cậy | ✅ | QĐ 84 (bộ lớp 3 tầng) cùng tinh thần |
| P38 | Q6: **tách lớp · thuộc tính · trạng thái** (dark / thin / dense / oblique = thuộc tính; uncertain = trạng thái) | ✅ | |
| P39 | Q6: L1 ví dụ có `DISCOLORATION` là nhóm lỗi, nhưng cùng câu nói "đổi màu chưa chắc là hư hỏng cơ học" | ⚠️ | Hơi tự mâu thuẫn — phải quyết D8 trước khi đặt đổi màu vào L1 |
| P40 | Q6: giữ nhãn Hydro gốc; LineVue có nhãn riêng chưa ánh xạ cho tới khi đủ bằng chứng | ✅ | QĐ 18 |
| P41 | Q7: 3 khái niệm **Review ROI · Defect instance · Defect cluster** | ✅ | Chi tiết nhất trong 3 AI |
| P42 | Q7: luật tách / gộp / cluster bằng lời (khe nền rõ · hướng độc lập · trục riêng / liên tục cấu trúc) | ⚠️ | **Chưa có số** — Andy hỏi "khe bao nhiêu sợi thì tách / liền"; GPT không đưa số → phải đo trong EXP-FEATURE-01 |
| P43 | Q7: đặc trưng vùng dày đặc (component · khoảng cách skeleton · hướng · phủ · mật độ · giao nhau · junction · độ tin cậy tách) | ✅ | Đo được |
| P44 | Q7: `DENSE_MIXED_REGION` có members + instance_count; **không tạo lớp tổ hợp** | ✅ | |
| P45 | Q8: REF-018 → **bộ profile có schema + version; Excel chỉ giao diện duyệt, logic trong code có test** | ✅ | QĐ 262 đã có `tieu_chuan.py` đọc bảng — mới đọc ngưỡng, chưa có schema / version / test logic |
| P46 | Q8: 8 bảng + rule 17 trường (rule_id · class · feature · cable_profile · measurement_version · bounds · direction · confidence · status · source · n+ · n− · video_count · version…) | ✅ | §2.2c: BANG_CHINH thiếu phần lớn các trường này |
| P47 | Q8: mâu thuẫn → `UNCERTAIN` + candidate_classes + conflict_features; không cộng điểm ép chọn | ✅ | |
| P48 | Q8: 4 kiểu OOD (cáp chưa có profile · feature ngoài miền · tổ hợp chưa gặp · hình thái ngoài taxonomy) | ✅ | |
| P49 | Q8: **profile chưa kiểm chứng không được phát cảnh báo kết luận**, chỉ gợi ý + yêu cầu người | ✅ | Quy tắc an toàn quan trọng |
| P50 | Q8: trích khảo sát close-set / open-set (ScienceDirect, J. Manufacturing Systems 2026) | 🔎 | Claude chưa kiểm bài này |
| P51 | Q9: không có k-shot bảo đảm; cần **nền lành** để ước báo nhầm; chỉ hiệu chỉnh feature đã chứng minh cần; không một hệ số cho mọi ngưỡng | ✅ | Đúng hơn Grok G23 |
| P52 | Q9: K = 1 / 3 / 5 / 10–20 là mức khảo sát; 10 vết cùng video < 5 vết nhiều video | ✅ / 💬 | |
| P53 | Q9: trạng thái profile COLD_START · PROVISIONAL · VALIDATED · PRODUCTION_APPROVED · SUSPENDED | ✅ | |
| P54 | Q9: trích FastRef (CVPR 2026) 1 / 2 / 4-shot — không phải bằng chứng đủ mẫu | 🔎 | Claude chưa kiểm; GPT dùng đúng phạm vi (không suy rộng) |
| P55 | Q11: **(e) giữ RF + tra cứu sau = đường cơ sở bắt buộc**, đo công người | ✅ | |
| P56 | Q11: (a) chuẩn hoá nhãn **chỉ trên mẫu người đã duyệt theo quy tắc khoá; không tự sửa nhãn cũ bằng bảng rồi train** | ✅ | Chống tự xác nhận — đúng ý Andy Tin #1339 nhưng an toàn hơn |
| P57 | Q11: (d) mẫu âm khó sớm, chỉ mẫu người xác nhận, chưa rõ → ignore | ✅ | EXP-045: ≈ 22 % "rác" là vết thật chưa vẽ → bắt buộc người xác nhận |
| P58 | Q11: (b) đầu ra phụ khi đủ nhãn thuộc tính · (c) chưa ưu tiên | ✅ | |
| P59 | Q11: 6 cách tránh vòng lặp tự xác nhận (người xác nhận độc lập · tập kiểm không tham gia tạo luật · tách video · bảng không quyết nhãn tập kiểm · báo detector và tra cứu riêng · chỉ nhận khi công giảm mà bỏ sót không tăng) | ✅ | |
| P60 | Q11 mốc: < 30 instance / lớp nghiên cứu · 30–100 thử · 100–300 fine-tune · > 300 thuộc tính | 💬 | Pilot 76 vết / mọi lớp → giai đoạn "nghiên cứu" |
| P61 | Q12: "ổn định" = đồng thời ≥ 3 lô · nhiều video · công người ổn · recall lỗi quan trọng không tụt · phân phối feature ổn | ✅ | |
| P62 | Q12: công người giảm ≥ 15 %; 5 % chỉ là mốc cảnh báo | 💬 | Chờ đo W2 |
| P63 | Q12: thêm Hydro qua **H0 · H1 cùng lớp · H2 lớp mới · H3 trộn cân bằng**; tập kiểm LineVue cố định, quay về H0 nếu tụt; Hydro chỉ vào lớp khi mapping rõ | ✅ | Rõ hơn Grok (20–40 % batch) |
| P64 | Q12: đặc tính Hydro đo song song, profile riêng, không thay ngưỡng LineVue | ✅ | |
| P65 | Q10: tuần 1 khoá khung đo · tuần 2 profile LineVue scratch · tuần 3 tra cứu sau RF + công người | ✅ | |
| P66 | Q10 **không làm**: gộp ngưỡng · 9 lớp cùng lúc · `depth_mm` · box vẽ tay làm chuẩn pixel · ML mọi feature ngay · train RF ngay · feature thành input RF · 1/3/5-shot tuyên bố ổn định · cảnh báo tự động lớp chưa xác thực | ✅ | Khớp bài học CA-048 |
| P67 | §15 sáu điểm hiểu chưa chính xác (đặc tính ≠ ngưỡng · ngưỡng chung không bắt buộc · bảng không thay hoàn toàn GT · detector chung ≠ một model làm tất cả · đặc tính vào RF không nhất thiết là input · **công người / ảnh là tiêu chí quyết định**) | ✅ | |
| P68 | §16 REF-018 V3 "Technical Feature Registry" 9 phần + thang **MEASURED → MEASUREMENT_REVIEWED → SEMANTIC_VALIDATED → THRESHOLD_VALIDATED → TRANSFER_VALIDATED → OPERATIONAL_VALIDATED → FINAL** | ✅ | §2.2c xếp bảng hiện tại vào thang này |
| P69 | §17 D1–D7 | ✅ | §6 |
| P70 | §18 3 EXP-FEATURE (khoá đo · chung / riêng · tra cứu sau RF + công người); **không train RF trong 3 EXP đầu** | ✅ | |
| P71 | §19 **"Điều tôi muốn Andy tránh nhất: biến REF-018 thành một bảng chứa thật nhiều con số và ngưỡng nhưng không biết con số đó đã được đo đúng, có chuyển được giữa cáp hay có làm giảm công người hay chưa. Một bảng nhỏ, có định nghĩa rõ, đo lặp lại được và có kiểm chứng độc lập sẽ có giá trị hơn một bảng rất lớn nhưng tất cả vẫn ở trạng thái REVIEW / TẠM."** | ✅ | **Xác nhận bằng số §2.2c** |
| P72 | Bước đầu: **khoá Feature Dictionary + taxonomy**, không đo thêm hàng trăm mẫu hay train RF | ✅ | |
| P73 | ISO 25178-700:2022 (hiệu chuẩn thiết bị đo địa hình) | ✅ | Chuẩn có thật; chỉ liên quan nếu sau này có đo 3D |
| P74 | Giới hạn: số EXP là trích phiếu, không chạy lại; ngưỡng / cỡ mẫu là mốc thiết kế | ✅ | Trung thực |
**Tổng (74 dòng):** ✅ 61 · ✅/💬 3 (P20, P30, P52) · ⚠️ 4 (P32 nguồn lực 2 người · P34 E3 cũng vẽ cảm tính · P39 đổi màu tự mâu thuẫn · P42 luật tách / gộp chưa có số) · ❌ 0 · 💬 4 (P15, P35, P60, P62) · 🔎 2 (P50, P54). **GPT là tư vấn chặt nhất trong 3: không có dòng sai; chỗ yếu duy nhất là chưa cho số cho luật tách / liền box — đúng câu Andy cần.**

### 2.2c Kiểm REF-018 V2 (BANG_CHINH) theo cảnh báo GPT §19 — số đọc thẳng từ file
Cảnh báo GPT: *"tránh biến REF-018 thành một bảng chứa thật nhiều con số và ngưỡng nhưng không biết con số đó đã được đo đúng…"*. Claude đọc `ALN-REF-018_TIEU_CHUAN_KY_THUAT_V2.xlsx` sheet `BANG_CHINH` (qua `src/autoline/tieu_chuan.py`, Tin #1348):
| Kiểm | Số | Nghĩa |
|---|---|---|
| Tổng dòng | **61** (9 lớp) | — |
| Có **ngưỡng Hydro** | **61 / 61** | mọi dòng có con số "ngưỡng" … |
| Có **số mẫu Hydro (n)** | **12 / 61** | … nhưng chỉ 12 dòng ghi đo trên bao nhiêu mẫu |
| Có **AUC Hydro** | **10 / 61** | chỉ 10 dòng ghi mức phân biệt |
| Có ngưỡng / AUC / n LineVue | **12 / 9 / 10** | toàn bộ là scratch |
| **Ghi rõ vùng đo** (mask / box) trong dòng | **10 / 61** (mask 9 · box 1) | **51 dòng không ghi đo trên vùng nào** |
| Tầng | z (sơ bộ) 27 · tầng 1: 19 · tầng 2: 12 · LOẠI 2 · QUYẾT 1 | 27 dòng ghi rõ là sơ bộ |
| Trạng thái | REVIEW 27 · TẠM 21 · CHỜ ANDY REVIEW 12 · CHƯA 1 · **APPROVED 0** | không dòng nào đã duyệt |
| Có **phiên bản phép đo / thuật toán** | **0** cột | không biết số đo bằng code nào, bản nào |
| Có **trạng thái chuyển nguồn / cáp** | **0** cột | không biết ngưỡng có dùng được cáp khác không (EXP-095: 0 / 8) |
| Có **tác động công người** | **0** cột | không biết dòng nào giúp giảm công |
**Xếp vào thang GPT (P68):** tối đa **MEASURED** cho ~10–12 dòng có n + AUC + vùng đo (đa số scratch); **~49 dòng chưa đủ để gọi là MEASURED** (có số nhưng không có n / vùng đo / phép đo); **0 dòng** đạt SEMANTIC / THRESHOLD / TRANSFER / OPERATIONAL_VALIDATED.
**Kết luận:** cảnh báo GPT §19 **đúng với bảng hiện tại** — BANG_CHINH đang là "nhiều con số ở cột ngưỡng" mà phần lớn không truy được phép đo, cỡ mẫu, vùng đo hay khả năng chuyển cáp. **Đề xuất (chờ Andy):** (1) **ngừng thêm ngưỡng mới** vào V2; (2) dựng REF-018 V3 theo P45–P46 + P68: mỗi dòng có `vung_do · phep_do + version · n · video_count · AUC · transfer_status · decision_eligibility · trạng thái 7 bậc`; (3) chuyển 61 dòng cũ sang V3 với trạng thái thật (đa số `UNVALIDATED`), **không xoá** số cũ; (4) bắt đầu lại từ **scratch** với bảng nhỏ đo lặp lại được (EXP-FEATURE-01).

### 2.3 Grok
| Câu | Grok | Claude đánh giá |
|---|---|---|
| Q1 | **B + tinh thần D**; tiền lệ: backbone / detector chung + đầu riêng theo miền hoặc hiệu chỉnh few-shot / domain adaptation | Đồng ý (3 / 3) |
| Q2 | chung khi: cùng chiều ≥ 80 % cáp / nguồn · chênh ngưỡng sau chuẩn hoá < 0,25–0,30 MAD · AUC bỏ-1-cáp / nguồn giảm < 0,10; p10–p90 + dấu trên từng cáp | Đồng ý hướng; mốc **chặt hơn GPT nhiều**: 0,25–0,30 MAD ≈ 0,17–0,20 SD (1 SD ≈ 1,48 MAD) so GPT ≤ 0,5 SD — xem §2.3b dòng G5 |
| Q3 | z theo nền cáp lành cục bộ (vành quanh / cùng ảnh) + theo sợi + cân bằng màu nhẹ (gray-world) nếu dùng b* / C* | Đồng ý; gray-world là đối chứng |
| Q4 | hình dạng (góc, thuôn, số mảnh) · kích thước theo sợi · đậm nhạt (tương phản L*, z-L*, tỉ lệ tối / sáng) · texture (Laplace, cạnh, coh, phá vân) · màu (b*, C*) · quan hệ (khoảng cách lỗi gần nhất, tới mép cáp); **độ sâu thật từ 2D gần như không đo được** — chỉ gián tiếp | Đồng ý; trùng GPT về độ sâu |
| Q5 | người xác nhận có lỗi / loại / khoảng đâu; máy đo trên **vùng pixel lệch nền / mask thô, không trên box loãng**; ngưỡng ở **p10–p15 phân bố lỗi đã xác nhận**; 30–50 vùng biên / loại; thẻ ảnh mẫu là / không phải lỗi | Đồng ý; cách đặt ngưỡng p10–p15 cụ thể, dùng được |
| Q6 | 3 nhóm: **lớp lõi chung** (scratch, deposit, crushed / abrasion, welded…) · **lớp riêng nguồn** (LineVue: **chấm đen, bóng, discoloration**) · **nhóm cảnh báo / không tính lỗi** (dưới ngưỡng, bề mặt thô, mốc nhẹ); định nghĩa lõi theo Hydro, thêm biến thể LineVue | **Khác Copilot / GPT** về chấm đen / bóng / đổi màu → §6 D8 |
| Q7 | cùng loại + khe < 0,5 sợi → 1 box / vùng; khác loại hoặc rõ từng cái → tách, hoặc 1 vùng + danh sách lớp gợi ý; tên "vùng hỗn hợp" hoặc lớp chiếm ưu thế + cờ trộn | Một phần — luật khe < 0,5 sợi chính là luật gộp QĐ 164 mà EXP-109 cho thấy thực chất là bỏ box trùng; ưu tiên 3 khái niệm của GPT |
| Q8 | tầng chung → tầng cáp → trong phân phối: đặt tên + mức · sát ngưỡng / mâu thuẫn: báo người · ngoài phân phối: "lạ"; mâu thuẫn → ưu tiên tầng 1, vẫn xung đột → báo người | Đồng ý |
| Q9 | 3–5 ảnh có nhãn (8–15 vết / lớp chính); ước độ lệch nền mới → **dịch toàn bộ ngưỡng z** → kiểm 1–2 ảnh giữ lại; DINOv2 chỉ hỗ trợ | Một phần — GPT phản đối dịch mọi ngưỡng bằng một hệ số; dùng làm 1 nhánh thử ALN-277 |
| Q11 | thứ tự e → a (quan trọng nhất cho hình học) → d → b → c; tập kiểm chỉ nhãn người; ≥ 80–120 vết / lớp đã chuẩn hoá mới kỳ vọng thắng rõ, < 40–50 thường không đủ | Đồng ý thứ tự; số mẫu gần GPT (100–300) |
| Q12 | D nhưng **khởi tạo từ Hydro** (như `p23_hydro1`, EXP-027); ổn định = ≥ 2–3 lô, công người đổi < 5 % giữa 2 lô, R / P trong KTC bootstrap; thêm Hydro: tập kiểm LineVue cố định · 20–40 % batch đầu · fine-tune tiếp; đặc tính Hydro song song | Đồng ý; số cụ thể hơn GPT |
| Q10 | trước: chốt danh mục + chuẩn hoá · khảo sát scratch + deposit + abrasion / chấm đen LineVue · bảng 2 tầng + nhận dạng cáp + tra cứu · **chuẩn hoá một phần nhãn pilot → train RF 1 lần**; không: gộp ngưỡng · 9 lớp Hydro trước · đặc tính vào loss ngay · **chỉnh luật box theo IoU box vẽ tay cũ** | Đồng ý trừ train RF trong 2–3 tuần (theo GPT: sau khi kiểm chứng) |
| Hiểu sai | **đặc tính thay hoàn toàn GT là quá tham vọng** — chỉ thay được ngưỡng + hình học + đặt tên; vị trí + quyết định cuối vẫn cần người | Đồng ý (trùng GPT §15.3) |

### 2.3b Grok — phân tích từng dòng (Andy Tin #1346 "phân tích từng dòng Grok, đọc kỹ")
Ký hiệu: ✅ đúng / khớp bằng chứng · ⚠️ đúng một phần / cần sửa · ❌ sai với bằng chứng dự án · 💬 ý kiến, chưa có bằng chứng (Grok tự ghi hoặc không trích nguồn).
| # | Dòng Grok (rút gọn đúng ý) | Kiểm | Bằng chứng / lý do |
|---|---|---|---|
| G1 | Q1: chọn B + tinh thần D | ✅ | 3 / 3 AI cùng chọn |
| G2 | "EXP-095 0 / 8 lớp có ngưỡng z dùng chung" | ✅ | EXP-095 §5 |
| G3 | "EXP-096 / 097 nhận dạng cáp 9 / 9 nhưng chuyển ngưỡng kém" | ✅ | EXP-096 9 / 9, ngưỡng theo cáp P 0,78 · EXP-097 bỏ-1-cáp P 0,25 |
| G4 | Tiền lệ: backbone / detector chung + đầu riêng theo miền hoặc hiệu chỉnh few-shot, không train riêng khi dữ liệu mỗi miền mỏng | 💬 | Hợp lý nhưng **không nêu tài liệu**; GPT nêu hướng domain adaptation / open-set tương tự |
| G5 | Rủi ro: detector chung bị miền chiếm ưu thế kéo lệch | ✅ | Hydro 4.798 khung vs LineVue pilot 23 ảnh — chênh rất lớn; phải cân bằng khi trộn |
| G6 | Q2: chung khi cùng chiều ≥ 80 % cáp · chênh ngưỡng < 0,25–0,30 MAD · AUC bỏ-1 giảm < 0,10 | ⚠️ | Grok tự ghi là gợi ý. Mốc 0,25–0,30 MAD ≈ 0,17–0,20 SD — **chặt hơn GPT (≤ 0,5 SD) ~2,5 lần**; hai AI khác nhau → phải đặt lại sau khi đo trên BANG_CHINH, chưa dùng số nào làm luật |
| G7 | Q2: tính p10–p90 + dấu từng cáp, chạy bỏ-1-cáp / bỏ-1-nguồn | ✅ | Đúng cách EXP-095 / 096 đã làm; nên chuẩn hoá thành bước bắt buộc |
| G8 | Q3: z theo nền cáp lành **cục bộ** + theo sợi; cân bằng màu gray-world nhẹ | ⚠️ | Hướng đúng; gray-world 💬 chưa thử — chỉ làm đối chứng (GPT: không để chuẩn hoá màu xoá tín hiệu, giữ cột gốc) |
| G9 | Q3 lý do: "**z toàn ảnh vẫn thất bại (EXP-095)**" | ❌ | EXP-095 **không** dùng z toàn ảnh — đã dùng **nền cục bộ cùng khung** (cửa sổ cùng cỡ, cách box > 2 sợi, cùng khoảng cách tới mép cáp) mà **vẫn** 0 / 8 chuyển nguồn. → nền cục bộ là cần nhưng **chưa đủ**; Grok hiểu sai nên lạc quan quá về Q3 |
| G10 | Q3 rủi ro: vùng dày đặc / mép cáp làm lệch nền → cần mask dải cáp tốt + loại pixel ngoại lai | ✅ | Đúng (EXP-106 phải đổi nền vì ảnh ~120 box); khớp GPT "nền 3 vòng · background_unreliable" |
| G11 | Q4: hình dạng (góc trục, thuôn, số mảnh) · kích thước theo sợi · đậm nhạt (tương phản L*, z-L*, tỉ lệ tối / sáng) · texture (Laplace, cạnh, coh, phá vân) · màu (b*, C*) · quan hệ (khoảng cách lỗi gần nhất, tới mép cáp) | ✅ | Gần như trùng chỉ tiêu BANG_CHINH đang có; **mới**: khoảng cách tới lỗi gần nhất (chưa đo) |
| G12 | Q4: độ sâu thật từ ảnh 2D gần như không đo được — chỉ gián tiếp qua tương phản + bóng | ✅ | Trùng GPT; → `depth_visual_proxy` |
| G13 | Q5: người xác nhận có lỗi / loại / khoảng đâu; máy đo trên **vùng pixel lệch nền / mask thô, không trên box loãng** | ✅ | Khớp T27 và EXP-101 §1 (đo trên mask AUC 0,89 vs trên box 0,73) |
| G14 | Q5: đặt ngưỡng ở **p10–p15 của phân bố lỗi đã xác nhận** | ⚠️ | Chỉ nhìn phía lỗi → giữ ~85–90 % lỗi đã xác nhận, nhưng **không kiểm phía nền** → không biết bao nhiêu nền vượt ngưỡng (báo nhầm). Phải đặt ngưỡng trên **cả hai phân bố** (lỗi + nền lành / âm khó) |
| G15 | Q5: 30–50 vùng biên / loại · thẻ ảnh mẫu "là / không phải lỗi" | ✅ | Khớp GPT (30–50 dương) + Copilot; thẻ ảnh mẫu = ảnh neo EXP-047 / W8 |
| G16 | Q6: 3 nhóm lớp — lõi chung · **riêng nguồn LineVue: chấm đen, bóng, discoloration** · cảnh báo (dưới ngưỡng, bề mặt thô, mốc nhẹ) | ⚠️ | Đưa **bóng** vào "lớp" là trái QĐ 215 (loá = cờ) và trái Copilot / GPT (bóng không tự động là lỗi); chấm đen phải đo tách deposit / bụi (GPT) → xem D8 |
| G17 | Q6: "crushed / abrasion" cùng ô lớp lõi; định nghĩa lõi theo Hydro | ⚠️ | **Hydro không có lớp abrasion**; abrasion là lớp LineVue (QĐ 215) → không lấy định nghĩa Hydro cho abrasion được |
| G18 | Q7: cùng loại + **khe < 0,5 sợi → 1 box / vùng** | ❌ | Đây chính là luật gộp QĐ 164; EXP-109 đo: luật này thực chất là **bỏ box trùng**, R vết dài ≥ 3 sợi **thấp nhất** (0,39) ở luật này → không dùng làm luật tách / liền |
| G19 | Q7: khác loại hoặc rõ từng cái → tách, hoặc 1 vùng + danh sách lớp gợi ý; tên "vùng hỗn hợp" hoặc lớp ưu thế + cờ trộn | ✅ | Khớp Copilot `region_mixed` · GPT `DENSE_MIXED_REGION`; "lớp ưu thế" GPT khuyên **không** dùng làm nhãn duy nhất |
| G20 | Q7: đặc tính hỗ trợ — mật độ điểm lệch, phương sai hướng, số thành phần liên thông | ✅ | Đo được; GPT liệt kê thêm skeleton / junction |
| G21 | Q8: tầng chung → tầng cáp → tên + mức / báo người / "lạ"; mâu thuẫn → ưu tiên tầng 1, vẫn xung đột → báo người | ✅ | Khớp 2 AI kia; Grok **thiếu**: độ tin cậy nhận dạng cáp + fallback (GPT) |
| G22 | Q9: 3–5 ảnh có nhãn (8–15 vết / lớp chính) | 💬 | Không nêu căn cứ; GPT: không có k-shot bảo đảm, phải có **nền lành** để ước báo nhầm |
| G23 | Q9: ước độ lệch nền mới → **dịch toàn bộ ngưỡng z theo độ lệch đó** | ❌ | EXP-095: ngưỡng z (đã trừ nền cùng khung) vẫn **không** chuyển nguồn → một độ dịch chung chưa có bằng chứng; GPT phản đối "một hệ số cho mọi ngưỡng". Chỉ làm nhánh thử trong ALN-277 |
| G24 | Q9: DINOv2 chỉ hỗ trợ, không thay ngưỡng pixel | ✅ | EXP-106: DINOv2-kNN không thêm cho trúng / rác không lớp |
| G25 | Q11: thứ tự **e → a → d → b → c**; tập kiểm chỉ nhãn người; đo công người + tỉ lệ "báo người đúng" | ✅ | Trùng GPT / Copilot; chỉ số "tỉ lệ báo người đúng" là **mới, đáng thêm** |
| G26 | Q11: tập kiểm "**Q4 / E3** hoặc lô Stage 1 mới" | ⚠️ | Q4 chung 9 / 10 video với pilot (T24); E3 cũng Andy vẽ cảm tính (T26) → chỉ **lô Stage 1 mới, người xác nhận** là tập kiểm đúng |
| G27 | Q11: **≥ 80–120 vết / lớp đã chuẩn hoá** mới kỳ vọng thắng rõ; < 40–50 thường không đủ | 💬 | Không nêu căn cứ; gần mốc GPT (100–300 fine-tune). Hệ quả: **pilot chỉ 76 vết cho mọi lớp** → còn rất xa |
| G28 | Q12: D nhưng **khởi tạo từ Hydro** (`p23_hydro1`, EXP-027) | ✅ | EXP-027: Hydro làm nền R tâm 0,567 > COCO 0,433 |
| G29 | Q12: ổn định = ≥ 2–3 lô · công người đổi < 5 % giữa 2 lô · R tâm và P@0,3 trong KTC bootstrap | ⚠️ | Hợp lý; nhưng R / P cần đáp án → phải tính trên **nhãn người đã duyệt của chính lô**, không phải box vẽ tay cũ; GPT: 5 % chỉ là mốc cảnh báo |
| G30 | Q12: thêm Hydro — tập kiểm LineVue cố định · 20–40 % batch đầu · fine-tune tiếp, không train lại | 💬 | Tỉ lệ 20–40 % không căn cứ; GPT đề xuất 4 nhánh H0–H3 có kiểm soát — rõ hơn |
| G31 | Q12: đặc tính Hydro song song, chỉ vào bảng khi kiểm không làm hỏng ngưỡng LineVue | ✅ | Trùng GPT |
| G32 | Q10 nên làm: chốt danh mục + chuẩn hoá · khảo sát scratch + deposit + abrasion / chấm đen LineVue · bảng 2 tầng + nhận dạng cáp + tra cứu | ✅ | Khớp GPT tuần 1–3 |
| G33 | Q10 nên làm: **chuẩn hoá một phần nhãn pilot theo luật mới → train / fine-tune RF một lần** trong 2–3 tuần | ❌ | **Tự mâu thuẫn với G27**: pilot có 76 vết cho mọi lớp, dưới mức "< 40–50 thường không đủ" của chính Grok; GPT: không train RF trong 3 EXP đầu; và chuẩn hoá nhãn chỉ hợp lệ khi đặc tính đã kiểm chứng (Grok G25) |
| G34 | Q10 không nên: gộp ngưỡng · 9 lớp Hydro trước · đặc tính vào loss ngay · **chỉnh luật box theo IoU box vẽ tay** | ✅ | Đúng bài học CA-048 |
| G35 | "Đặc tính thay hoàn toàn GT là quá tham vọng — chỉ thay ngưỡng + hình học + đặt tên; vị trí + quyết định cuối vẫn cần người" | ✅ | Trùng GPT §15.3; khớp T27 (người quyết vị trí + lớp) |
| G36 | Không nói: schema / version bảng · thang trạng thái · độ tin cậy nhận dạng cáp + fallback · 3 cấp ROI / instance / cluster · rủi ro tự xác nhận khi chuẩn hoá nhãn | — | Các điểm này lấy từ GPT |
**Tổng (36 dòng, 35 chấm + G36 phần thiếu):** ✅ 20 · ⚠️ 7 · ❌ 4 (G9 hiểu sai EXP-095 · G18 luật khe 0,5 sợi đã đo hỏng · G23 dịch toàn bộ ngưỡng z · G33 train RF 1 lần tự mâu thuẫn) · 💬 4. **Grok đúng ở khung lớn (B + D, độ sâu, đo trên vùng pixel, thứ tự tích hợp), nhưng 4 chỗ sai đều rơi vào chi tiết vận hành — không lấy Grok làm nguồn cho luật tách / liền, hiệu chỉnh khách mới và lịch train RF.**

## 3. So sánh Copilot ↔ GPT ↔ Grok
| Chủ đề | Copilot | GPT | Grok | Claude chốt |
|---|---|---|---|---|
| Kiến trúc | B+ 3 tầng | B (3 tầng: ngữ nghĩa · miền / cáp · quyết định) | B + D | **B 3 tầng** — đồng thuận 3 / 3 |
| Thứ tự | D; E song song nghiên cứu | D; E chỉ nhánh thử detector | D, khởi tạo RF từ Hydro | **D**; Hydro = kiến thức + khởi tạo RF |
| Chung / riêng | 4 điều kiện, AUC chéo ≥ 0,75 | 4 trạng thái + 6 bước + 6 mốc số | 3 điều kiện (≥ 80 % cùng chiều · < 0,25–0,30 MAD · AUC giảm < 0,10) | **dùng bộ GPT** (đủ hơn) |
| Chuẩn hoá | sợi + nền cục bộ + hồ sơ cáp | + nền 3 vòng, `background_unreliable`, giữ dấu z | nền cục bộ + sợi + gray-world nhẹ | **dùng bộ GPT** |
| Độ sâu | không trả lời | `depth_visual_proxy`, không `depth_mm` | gần như không đo được, chỉ gián tiếp | **theo GPT** |
| Lớp | ontology; shadow / discoloration = non-defect | taxonomy L0–L3; tách lớp / thuộc tính / trạng thái; discoloration "bất thường bề mặt" | lõi chung · **riêng nguồn (chấm đen, bóng, đổi màu)** · cảnh báo | **taxonomy GPT**; vị trí chấm đen / bóng / đổi màu → **Andy quyết** |
| Vùng dày đặc | region → instances, `region_mixed` | Review ROI · instance · cluster, `DENSE_MIXED_REGION` | khe < 0,5 sợi → 1 vùng; trộn → multi-label + cờ | **theo GPT** |
| Bảng tra cứu | luồng + KEEP / REVIEW / REJECT | 8 bảng schema, rule 17 trường, Excel chỉ để duyệt, logic trong code | tầng chung → tầng cáp → tên / báo người / lạ | **theo GPT** (= W10 CONS-065) |
| Tích hợp RF | 3 giai đoạn; a, d, b; chưa c | e bắt buộc trước; a có điều kiện; d sớm; b sau; c chưa | e → a → d → b → c; ≥ 80–120 vết / lớp | **đồng thuận** |
| Nhất quán người vẽ | chấm mù 2 lần cách ≥ 48 giờ | 2 người độc lập + người thứ 3 cho mẫu khó | thẻ ảnh mẫu là / không phải lỗi; ngưỡng p10–p15 | **làm cả hai** (rẻ) |
| Việc đầu tiên | Specification + khảo sát scratch / deposit + ALN-282 | **khoá Feature Dictionary + taxonomy trước khi đo thêm** | chốt danh mục + chuẩn hoá; có train RF 1 lần trong 2–3 tuần | **theo GPT** |
| Thước cuối | công người, P / R ổn định | **công người / ảnh là tiêu chí quyết định** | công người / ảnh + tỉ lệ báo người đúng | **công người / ảnh** |

## 4. Phương án tốt nhất — Claude đề xuất sau Copilot + GPT + Grok (chưa phải QĐ)
```
KIẾN TRÚC B (3 tầng)                                       THỨ TỰ D
 Tầng 1  ngữ nghĩa chung: taxonomy L0–L3 + FEATURE_DICTIONARY (định nghĩa · đơn vị · công thức · vùng đo · version)
 Tầng 2  profile theo nguồn / cáp: phân phối tham chiếu + ngưỡng + hiệu chỉnh; trạng thái COLD_START → … → PRODUCTION_APPROVED
 Tầng 3  quyết định: tên lớp | các lớp cạnh tranh | cảnh báo | UNCERTAIN | ngoài phân phối → người duyệt
Luồng: ảnh → nhận dạng cáp (+ độ tin cậy, fallback) → RF-DETR (vùng nghi lỗi) → đo đặc trưng (vùng đúng hình vết, nền 3 vòng)
       → tra tầng 1 + 2 (+ DINOv2-kNN) → tầng 3 → người xác nhận → nhãn đã duyệt → (sau) chuẩn hoá nhãn train RF
Thước cuối: công người / ảnh + giới hạn bỏ sót (không IoU box vẽ tay)
REF-018 V3: Excel = giao diện duyệt; logic = code có test; thang trạng thái 7 bậc MEASURED → FINAL
```
**Việc 2–3 tuần (theo GPT, đã khớp quy trình ALN-278):**
| Tuần | Việc | Đầu ra | Ai |
|---|---|---|---|
| 1 | **Khoá khung đo:** taxonomy + mapping Hydro / LineVue (sau QĐ §6.1) · FEATURE_DICTIONARY v0.1 · chọn feature scratch · kiểm code đo (đo lặp lại) · gắn 4 trạng thái chung / riêng cho dòng scratch BANG_CHINH | `FEATURE_DICTIONARY v0.1` · `CANONICAL_CLASSES v0.1` · báo cáo chất lượng đo | Claude (máy) · Andy duyệt taxonomy |
| 1 | **Nhất quán người chấm:** Andy chấm mù ~30 vùng 2 lần cách ≥ 48 giờ | tỉ lệ đồng ý với chính mình | Andy ~20 phút / lần |
| 2 | **Profile LineVue scratch:** người xác nhận mẫu scratch + nền lành (ALN-282 review box RF) · đo lại · kiểm theo từng cáp · nền 3 vòng · chung / riêng | `LINEVUE_SCRATCH_PROFILE v0.1` (PROVISIONAL) | Claude · người xác nhận |
| 3 | **Tra cứu sau RF (đường cơ sở e):** RF → đo → tra profile → gợi ý lớp / cảnh báo → **đo công người / ảnh** so quy trình hiện tại | báo cáo công người · danh sách feature dùng tự động / chỉ hỗ trợ | Claude · người gán nhãn |
→ 3 README: EXP-FEATURE-01 / 02 / 03 (đánh số EXP thật khi viết). **Không train RF** trong 3 EXP này.

**Lấy thêm từ Grok:** chỉ số **tỉ lệ "báo người" đúng** (trong các vùng máy báo người, bao nhiêu thật cần người) đưa vào thước tuần 3 · đặc trưng **khoảng cách tới lỗi gần nhất (theo sợi)** vào FEATURE_DICTIONARY · đo trên **vùng pixel lệch nền / mask thô**, không trên box (G13) · ngưỡng đặt trên **cả** phân bố lỗi lẫn nền (sửa G14) · khởi tạo RF từ Hydro giữ nguyên (`p23_hydro1`, G28).

## 5. Không nhận / để sau — vì sao
| Ý | Vì sao |
|---|---|
| Các mốc số (AUC 0,75 / 0,80, ≥ 15 % công, 30–50 mẫu…) làm luật cứng | Cả hai AI tự ghi là mốc thiết kế nghiên cứu; dùng khởi đầu, đặt lại sau khi đo |
| Đưa đặc tính làm đầu vào RF (c) | Hai AI cùng khuyên chưa làm (rủi ro tự xác nhận, phụ thuộc pipeline đo) |
| Làm đủ 9 lớp cùng lúc | Dàn trải; bắt đầu scratch |
| `depth_mm` từ ảnh RGB | Không có cơ sở đo; dùng `depth_visual_proxy` |
| Grok G18: cùng loại + khe < 0,5 sợi → 1 box | Chính là luật QĐ 164; EXP-109 đo: thực chất bỏ box trùng, R vết dài thấp nhất |
| Grok G23: khách mới dịch toàn bộ ngưỡng z theo độ lệch nền | EXP-095: ngưỡng z (đã trừ nền cục bộ) vẫn 0 / 8 chuyển nguồn; GPT phản đối một hệ số chung — chỉ là nhánh thử ALN-277 |
| Grok G33: chuẩn hoá nhãn pilot rồi train RF 1 lần trong 2–3 tuần | Pilot 76 vết cho mọi lớp < mức tối thiểu chính Grok nêu (40–50 / lớp); GPT: không train RF trong 3 EXP đầu |
| Grok G26: Q4 / E3 làm tập kiểm | Q4 chung video pilot (T24); E3 vẽ cảm tính (T26) — chỉ lô Stage 1 mới, người xác nhận |
| Copilot "người chọn vùng nghi ngờ" | Để máy đề xuất vùng (RF phủ 95–97 % vết vẽ), người chỉ xác nhận — giảm công |

## 6. Việc tiếp theo — cần Andy quyết
**7 quyết định GPT đề nghị (Copilot đồng ý về nội dung):**
| Mã | Đề xuất |
|---|---|
| D1 | Kiến trúc **B**, triển khai theo **D** (LineVue trước) |
| D2 | Chuẩn hoá **định nghĩa / đo lường chung**, **không ép ngưỡng chung** |
| D3 | LineVue là profile vận hành ưu tiên; Hydro là profile riêng + nguồn hỗ trợ detector (khởi tạo RF) |
| D4 | Taxonomy phân cấp; tách **lớp lỗi · thuộc tính · trạng thái cảnh báo** |
| D5 | Bắt đầu **scratch**, rồi deposit, crush / abrasion |
| D6 | Chỉ tích hợp đặc tính **FINAL** vào RF-DETR sau khi có kiểm chứng độc lập |
| D7 | Thước nghiệm thu cuối = **công người / ảnh**, kèm giới hạn chất lượng + tỉ lệ bỏ sót |
**Thêm 2 điểm riêng:**
- **D8 — chấm đen / mốc · bóng · loá · đổi màu** — 3 AI chia 3 cách: Copilot = NON_DEFECT / tình trạng bề mặt · GPT = bóng không tự động là lỗi, đổi màu "bất thường bề mặt" chưa chắc hư hỏng, chấm đen phải tách (deposit / bóng / lỗi màu) · Grok = **lớp riêng nguồn LineVue**, mốc nhẹ / dưới ngưỡng = cảnh báo. **Claude đề xuất tách từng loại:** **bóng · loá** = NON_DEFECT, gắn cờ (như QĐ 215 cho loá) · **chấm đen** = đo để tách: đạt đặc tính deposit → **deposit** (lỗi); bụi / mốc nhẹ / dưới ngưỡng → **cảnh báo, không tính lỗi** · **đổi màu** = thuộc tính / cờ "bất thường bề mặt", **không tính lỗi** cho tới khi có đặc tính đo phân biệt được với ánh sáng.
- **D9 — thử nhất quán Andy** (chấm mù ~30 vùng 2 lần cách ≥ 48 giờ)?
Và: **gửi tiếp Grok** hay quyết theo Copilot + GPT?

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.6 | 2026-11-13 | §2.2b phân tích từng dòng GPT (74 dòng: ✅ 61 · ✅/💬 3 · ⚠️ 4 · ❌ 0 · 💬 4 · 🔎 2) · §2.2c kiểm REF-018 V2 theo cảnh báo GPT §19 (61 dòng: n 12 · AUC 10 · vùng đo 10 · APPROVED 0) (Andy Tin #1348) |
| v0.5 | 2026-11-13 | Ghi Grok vào §3 (3 / 3) · §4 (phần lấy từ Grok) · §5 (4 ý Grok không nhận) (Andy Tin #1347) |
| v0.4 | 2026-11-13 | §2.3b phân tích từng dòng Grok (35 dòng chấm: ✅ 20 · ⚠️ 7 · ❌ 4 · 💬 4), sửa so sánh mốc Q2 (Andy Tin #1346) |
| v0.3 | 2026-11-13 | + Grok (Andy Tin #1345): bảng từng câu §2.3, cột Grok trong so sánh §3, D8 có đề xuất tách từng loại |
| v0.2 | 2026-11-13 | + GPT (Andy Tin #1343): phân tích từng câu, so sánh Copilot ↔ GPT, phương án hợp nhất B + D, kế hoạch 3 tuần, quyết định D1–D9 |
| v0.1 | 2026-11-13 | Đợt 1 — Copilot (Andy Tin #1342) |
