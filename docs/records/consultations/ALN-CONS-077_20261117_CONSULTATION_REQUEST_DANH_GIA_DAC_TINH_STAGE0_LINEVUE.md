# ALN-CONS-077 — Phiếu yêu cầu tư vấn: thiết kế thử nghiệm đánh giá "đặc tính kỹ thuật" có giúp máy tìm + gọi tên lỗi trên LineVue qua toàn chuỗi Stage 0
ID: ALN-CONS-077 | Version: v0.3 | Status: DRAFT — chờ Andy xem trước khi gửi | Date: 2026-11-17
Loại: PHIẾU YÊU CẦU
Liên quan: ALN-EXP-141 v0.1 DRAFT (T52) · TASK v0.2 §8 (QĐ 375) · QĐ 372 · QĐ 374 · QĐ 376 · EXP-134 · EXP-138 · EXP-140 · ALN-RPT-049 · ALN-RPT-050 · ALN-RPT-052
Nguồn được hỏi: GPT · Grok · Copilot — nguyên văn trả lời lưu ở `ALN-CONS-077/` (không sửa)
Dự án: AutoLine (project_id: autoline)
Hai bảng: dữ liệu = [DATASET_TABLE](../../../data/DATASET_TABLE.xlsx) (ALN-DS-003 LineVue · CA-LV-x113 · X140F) · đặc tả = [Sổ đặc tính REF-018 V3](../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) (sheet A định nghĩa lớp LineVue · C / E đặc tính `feature_id` · DT15 ngưỡng "là lỗi")
**BẢN GỬI (Andy Tin #2279 / #2292):** bản gửi **không phải bản bổ sung** — là **cùng nội dung chính** của phiếu này, viết gọn để dán cho AI (phiếu này ~7.000 từ có phần lặp, Copilot dễ bị cắt). Hai bản giữ đồng bộ: sửa nội dung → sửa cả hai cùng lượt. Gửi AI tư vấn **[`ALN-CONS-077/BAN_GUI_CONS077_v0.3.md`](ALN-CONS-077/BAN_GUI_CONS077_v0.3.md)** (~3.200 từ, đủ nội dung chính, bỏ phần lặp) + `so_do_thu_nghiem.png` + README EXP-141. Phiếu đầy đủ này giữ làm hồ sơ; danh sách đính kèm đầy đủ dưới chỉ dùng khi AI hỏi thêm.
Đính kèm khi gửi (bản đầy đủ): (0) **`ALN-CONS-077/so_do_thu_nghiem.png`** (sơ đồ thử nghiệm — AI không xem được ảnh thì dán `so_do_thu_nghiem.mmd`) · (0b) `docs/records/Andy_Note/KIEN_TRUC_DICH_QD319_final.png` (lưu đồ kiến trúc chính — để thấy thử nghiệm nằm ở đâu trong hệ thống) · (1) `experiments/ALN-EXP-141_20261117_STAGE0_LUOT3_CHUAN_QD372/README.md` (bản v0.1 — bản thiết kế hiện có, phiếu này hỏi cách sửa nó) · (2) `docs/records/reports/ALN-RPT-053_20261117_TONG_HOP_TECHNICAL_SPECIFICATION/README.md` (v1.0 — tổng hợp Technical Specification: 5 phần, cũ / mới, lệch L1–L4, 16 thử nghiệm) · (3) AI chưa tư vấn dự án này → thêm `docs/records/references/ALN-REF-013_20261101_BOI_CANH_DU_AN_CHO_AI_TU_VAN.md` (quy định Tin #386). Nếu tệp đính kèm không đúng phiên bản → nói rõ, không đoán.

Ký hiệu độ chắc: **V0** đã kiểm trên tệp / số đo dự án · **V1** suy từ số đo · **V2** số cũ chưa đo lại · **V3** ý kiến / ước lượng của Claude.

---

## 1. Phiếu yêu cầu tư vấn (dán nguyên phần này cho AI / dev)
Ai soạn: Claude AutoLine, theo Andy Tin #2259 — câu gốc: *"viết consultation request. phải mô tả context của dự án thế nào vì sao có thử nghiệm này … 1. dự án đã thử hydro và linevue trước đây … 2. nay dự án sẽ chạy linevue only cả dataset và 'đặc tính kỹ thuật' cùng qua các công đoạn trong thiết kế stage 0. Nhằm mục đích đánh giá 'đặc tính kỹ thuật' mà đã khảo sát từ toàn bộ đặc tính defect và đặc tính dữ liệu có giúp quá trình model detect và name tên loại. Có giúp GPT, RF-DETR hay SAM 3 hoàn thành tốt nhiệm vụ … với mong đợi là hệ thống sau thử nghiệm sẽ giúp người có thể detect lỗi, vẽ được box hay nhắc nhở review, tiết kiệm công dán nhãn. viết chi tiết đề xuất cần là gì"*

### 1.0 Thử nghiệm trong 5 điểm (đọc trước — chi tiết ở 1.1–1.5)

**Sơ đồ toàn bộ thử nghiệm** (số ①–⑤ trên hình = 5 điểm ở bảng dưới; màu: xanh dương = dữ liệu · xám = làm sạch · cam = model · xanh lá = Technical Specification · nét đứt = đang tắt · hồng = người · tím = chỉ số mong đợi):

![Sơ đồ thử nghiệm](ALN-CONS-077/so_do_thu_nghiem.png)

*Đọc hình từ trên xuống:* ảnh LineVue → làm sạch → 917 ảnh máy chạy, 20 ảnh người chấm → tách dải cáp + đổi đơn vị sang sợi (không cắt ảnh) → RF-DETR tìm box → SAM 3 tách vết → **chia 2 nhánh trên cùng box**: N0 không dùng đặc tính, N1 dùng đặc tính từ Sổ → người chấm **gộp đề xuất 2 nhánh mà không biết box của nhánh nào** → so N1 với N0 theo 4 chỉ số a–d. Bản chữ của sơ đồ (mermaid): `ALN-CONS-077/so_do_thu_nghiem.mmd`.

**Quan hệ với lưu đồ kiến trúc chính:** lưu đồ chính của hệ thống là `docs/records/Andy_Note/KIEN_TRUC_DICH_QD319_final.png` (v1.6b, ô 01–54: tiếp nhận → cold start → good enough → Stage 1 → Stage 2). Sơ đồ thử nghiệm này **chỉ là một lát cắt** của lưu đồ đó — phần cold start ô 01–17 + ô 25 — vẽ lại gọn để thấy phép so N0 / N1. Mỗi hộp ghi **số ô** của lưu đồ chính. Ô trong lưu đồ chính **chưa chạy** ở thử nghiệm này: ô 12 / 16 GPT (tắt) · ô 15 Feature Card cho GPT · ô 17 phần gộp ý kiến GPT ↔ máy (Decision Policy) · ô 18–24 mức tự động L1 / L2 / L3 · ô 26 trở đi (Gold, Stage 1, Stage 2).

| # | Điểm | Nội dung |
|---|---|---|
| 1 | **Dataset đầu vào + điểm đặc biệt** | LineVue (khách): 2.241 ảnh 1920 × 1080 (1,05 GB) trích từ 17 video robot quay dọc cáp + 1 thư mục ảnh lỗi cũ; **5 video chỉ có anomaly, 4 video cũ chỉ có good** (thư mục trùng với video — xem 1.2g0) → lọc trùng thành **917 ảnh đại diện** (`X140F`: good 590 · anomaly 327) cho máy chạy; **20 ảnh mới** (`X141`, 2 ảnh / video × 10 video, khoá sha trước khi ai xem) cho người chấm. **Đặc biệt:** (a) **không có box / mask nào** — khách chỉ chia thư mục cả ảnh good / anomaly, và thư mục này chỉ tách được DEPOSIT, không tách SCRATCH / ABRASION ở mức vết; (b) **khung liền nhau trong video gần trùng** → phải lọc trùng + chia theo video, không chia ngẫu nhiên theo ảnh; (c) **3 loại cáp** (A / B / C, bề rộng 1 sợi 69 / 56 / 44 px) và 8 / 10 video mẫu là cáp A → lệch; (d) vết LineVue **rất mảnh** (scratch trung vị 0,35 sợi ≈ 15–24 px); có **loá sáng, mép cáp, bụi** dễ nhầm lỗi; (e) 917 ảnh **đã được đo** ở thử nghiệm trước (EXP-140) → không độc lập như video mới. Chi tiết: 1.2a · 1.2g |
| 2 | **Technical Specification + đã thử gì** | Sổ đặc tính V3 (5 phần: định nghĩa lớp · quy ước vẽ box · 70 đặc tính đo · đặc tính dùng vào việc gì · công thức) + ngưỡng "là lỗi" khoá tạm (QĐ 372). Đã thử: gọi lớp bằng đặc tính 0,699 > DINOv2 0,669 > GPT 0,46 (bỏ-1-video) · GPT + số đo từng box +0,084 (vẫn yếu) · luật "là lỗi" cạnh ≥ 88 bắt 84 % / nhầm 27 % (lạc quan) · cờ cũ sai 19 / 22 · cờ "nghi nặng" 40 % vs 25 % · ABRASION theo vùng 1 / 2 đúng. **Chưa có lần chạy đủ chuỗi trên ảnh mới.** Sổ còn 4 chỗ lệch với code (L1–L4). Chi tiết: 1.2c · 1.2e · 1.2h · RPT-053 đính kèm |
| 3 | **Pipeline thử nghiệm** | **Làm sạch / EDA (đã làm trước, dùng lại):** lọc khung gần trùng (dHash ≤ 20) + gom cụm khung · loại ảnh dành cho Gold / tập đo công / tập kiểm định và cả cụm khung của chúng · khoá sha. **Chuẩn hoá:** **không cắt / xoay / đổi cỡ cả ảnh** (RF-DETR chạy ảnh gốc); chỉ tách **dải cáp** (Qwen tìm box cáp → SAM 3 mask) để (i) giữ box có tâm trong dải cáp, (ii) đo bề rộng → loại cáp → quy mọi số đo về **đơn vị sợi**; SAM 3 tách vết bằng **crop + zoom trong box ∩ dải cáp**. **Model:** Qwen (tìm cáp) → SAM 3 (dải cáp, tách vết) → RF-DETR 1 lớp (tìm box) → đo 17 đặc tính → DINOv2-small + logistic (gọi lớp) → luật Sổ (là lỗi / ABRASION vùng / cờ) → [GPT: tắt; chỉ bật nếu đổi cách đưa đặc tính, cần duyệt chi tiền] → người chấm. Nhánh đối chứng N0 (bỏ phần đặc tính) chạy song song trên cùng ảnh. Chi tiết: 1.2d · 1.4 · 1.5 |
| 4 | **Đánh giá: công cụ · chỉ số · Gold** | **Thước = người chấm từng đề xuất** trên trang verify (công cụ FID-022: giữ / bỏ / đổi lớp / sửa box / vẽ thêm vết sót, tự đếm giây hoạt động); người **không thấy** nhánh nào sinh box và không thấy cờ. Nhãn ra `CA-LV-x141` (chặn train). **Chỉ số:** box khớp vết người theo IoU 0,3 (kèm 0,5) → recall · precision · số vết sót; gọi lớp: % đúng + ma trận nhầm; "là lỗi": bắt / nhầm so **mức đoán bừa**; nhắc review: tỉ lệ lỗi thật trong box có cờ vs không cờ; công: giây / ảnh + thao tác / ảnh. **KTC bootstrap theo video.** **Gold: KHÔNG có** — Gold sạch LineVue cần video mới khách chưa gửi; Gold `_14` đang hoãn → mọi kết luận là **thăm dò (EXPLORATORY)**, không tuyên bố nghiệm thu. Chi tiết: 1.5 |
| 5 | **Chỉ số mong đợi của dự án** | Mục tiêu cuối = **giảm công người gán nhãn**. Đề xuất (V3 — xin tư vấn, Q11): **(a) công** N1 ít hơn N0 ≥ 20 % giây / ảnh (mốc cũ: 47 → 34,9 s / ảnh); **(b) nhắc review** — box có cờ chứa ≥ 75 % lỗi người giữ trong khi cờ ≤ 50 % số box (người xem box có cờ trước là đủ phần lớn); **(c) detect** — recall đề xuất (RF + nguồn pixel theo đặc tính) từ ~0,52 lên ≥ 0,65 mà precision không giảm > 0,10; **(d) đặt tên** — giữ ≥ 0,70 đúng lớp trên ảnh mới (bằng mức đã đo bỏ-1-video). Đạt (a) hoặc (b) là đủ để giữ đặc tính trong chuỗi; (c) / (d) là phụ |

### 1.1 Mục đích — chúng tôi muốn gì
**Dự án:** AutoLine là hệ thống **tự gán nhãn trước** cho ảnh lỗi dây cáp điện cao thế (ảnh do robot quay dọc cáp). Máy điền sẵn box + tên lỗi, người chỉ xác nhận / sửa. **Thước đo cuối cùng = công người gán nhãn giảm được bao nhiêu** (giây / ảnh, số thao tác), không phải điểm model đẹp. Một người làm (chủ dự án, không phải chuyên gia lỗi cáp) + trợ lý AI; GPU cục bộ RTX 2060; không thuê GPU đám mây.

**Thử nghiệm này muốn trả lời một câu:** bộ **"đặc tính kỹ thuật"** mà dự án đã khảo sát và ghi thành sổ (định nghĩa từng lớp lỗi + các số đo pixel của vết + đặc tính dữ liệu từng cáp / video) **có thực sự làm máy tốt hơn** ở ba việc không:
1. **Tìm lỗi** (detect, vẽ box) — có giúp RF-DETR / nguồn đề xuất bắt đúng hơn, ít box rác hơn?
2. **Gọi tên lỗi** (name the class) — có giúp GPT (VLM) hoặc bộ gọi lớp gọi đúng hơn?
3. **Tách vết** (mask) — có giúp SAM 3 khoanh đúng vùng vết hơn?
… và tổng lại: **người gán nhãn có tiết kiệm công không** — nhờ box máy vẽ sẵn, tên lớp đúng sẵn, và **cờ nhắc "box này cần xem kỹ"** (xếp hạng review).

Nếu câu trả lời là "không giúp" ở việc nào thì bỏ đặc tính ở việc đó, không tốn thêm công.

### 1.2 Hiện trạng — đã có gì

**a) Hai nguồn dữ liệu đã thử trước đây**
| Nguồn | Mô tả | Nhãn có sẵn |
|---|---|---|
| **Hydro** (CableInspect-AD, công khai) | 18 video = 3 cáp × 2 mặt × 3 lượt (V0) | 3.864 box chuyên gia, 976 mask chuyên gia (V0) |
| **LineVue** (khách, riêng) | 2.241 ảnh, 17 video robot quay; bề rộng 1 sợi cáp 44–69 px tuỳ cáp (V0) | **Không có box / mask.** Khách chỉ chia **thư mục cả ảnh**: `good` (khách chấp nhận) / `anomaly` (khách coi là lỗi) |

**Đã thử với cả hai nguồn (V0, ALN-RPT-050):** ngưỡng "là lỗi" lấy từ LineVue không dùng được cho Hydro (7 / 70 box vượt); thử pipeline chung 2 nguồn → nhận đúng loại cáp 10 / 10 nhưng gọi 69 / 70 box là lỗi (quá nhạy — nguyên nhân: nền lấy trong cùng ảnh nên độ lệch nền hẹp, và lấy p90 nền làm mốc; không phải do cách chuẩn hoá z). Vết Hydro khác vết LineVue (bề rộng scratch trung vị 2,11 sợi vs 0,35 sợi). **Quyết định hiện hành (giai đoạn 1): chỉ làm LineVue** — chuẩn, ngưỡng, model đều chỉ từ dữ liệu LineVue; Hydro = giai đoạn 2, kết quả Hydro chỉ để tham khảo. **Câu hỏi trong phiếu này chỉ về LineVue.**

**b) Lớp lỗi LineVue giai đoạn 1** (lấy từ khảo sát LineVue): **LONG_SCRATCH** (vết xước dài) · **ABRASION** (vùng mài mòn sáng, phá vân) · **DEPOSIT** (bám bẩn / đốm tối) + **OTHER** ("khác → người xem"). Ranh giới lỗi ↔ chấp nhận: thư mục good / anomaly của khách **chỉ tách được DEPOSIT** (AUC 0,74); với SCRATCH / ABRASION thư mục **không tách** ở mức vết (AUC 0,58 / 0,49 — ảnh good vẫn có vết to ngang ảnh anomaly) → ranh giới phải lấy từ **người chấm từng box** theo chuẩn khách.

**c) "Đặc tính kỹ thuật" là gì** (Sổ đặc tính, V0)
- **Định nghĩa lớp** bằng lời + dấu hiệu nhìn (vd ABRASION = sáng hơn nền + phá vân sợi, thành cụm → 1 box lớn).
- **Đặc tính dữ liệu:** hồ sơ cáp (loại A / B / C theo bề rộng dải cáp → px / sợi 69,3 · 56 · 43,6) — mọi số đo quy về **đơn vị sợi** để so được giữa video.
- **Sổ có 70 đặc tính** (48 đã đo, 22 mới là ứng viên); chuỗi hiện dùng **17 số đo pixel cho mỗi vết** (vết so với vành 1 sợi quanh nó): chênh sáng ΔL* (trung bình / p10 / p90) · tỉ lệ pixel tối / sáng · màu a* b* C* · độ nhám · **năng lượng cạnh** · hướng vân (structure tensor: độ nhất quán + lệch hướng so trục sợi) · chấm · dải tối · rộng / dài / diện tích (theo sợi).
- **Luật quyết định khoá tạm (QĐ 372):** (1) là lỗi nếu năng lượng cạnh vết − vành ≥ 88; (2) gọi lớp bằng bộ logistic (DINOv2-small + 17 số đo) + chặn ABRASION (box gọi ABRASION mà không sáng: ΔL* ≤ −8 → DEPOSIT, còn lại → SCRATCH); (3) ABRASION tìm theo **vùng sáng** (mật độ pixel sáng ≥ 0,13 trong cửa sổ 3 × 3 sợi, vùng ≥ 2 sợi²) chứ không theo box vạch.
- **Class Card** = mô tả từng lớp (định nghĩa + dấu hiệu), máy sinh từ Sổ, đưa vào prompt GPT. **Feature Card** = **số đo của từng box** (các số đo trên của chính box đó), đưa cho GPT hoặc người xem.
- **Chỗ lệch đã biết giữa Sổ và cái máy đang chạy** (ALN-RPT-053 §4): **L1** — ngưỡng thật (88 · 0,13 · 0,35) đang **viết cứng trong code thử nghiệm**, không đọc từ Sổ → sửa Sổ thì máy không đổi; **L2** — bảng đặc tả cũ (V2, đã đóng băng) vẫn được một cờ đọc (cờ dùng ở lượt 1, sai 19 / 22); **L3** — phần "đặc tính dùng vào hành động nào (vẽ / gắn cờ / ẩn)" mới là khung, chưa có số; **L4** — kết quả thử nghiệm chỉ nằm trong báo cáo. **L1b** (máy đối chiếu Sổ ↔ code, Sổ sheet DT00b, Tin #2283) — 3 tham số ẨN trong code đã ra kết quả khoá: px / sợi cố định 69,3 cho mọi cáp ở luật ABRASION vùng · coh = 1,0 (lọc phá vân tắt) · co mask dải cáp 15 px. **Sinh box không dùng đặc tính** (RF-DETR + NMS + dải cáp + top 7, cấu hình nháp); đặc tính chỉ gắn cờ / đổi lớp / tạo box vùng ABRASION; structure tensor không là ngưỡng, chỉ là đầu vào bộ gọi lớp (Tin #2289). → Thử nghiệm này phải chạy nhánh "có đặc tính" bằng **module đọc ngưỡng từ Sổ** (EXP-141 B7 `ap_chuan`), nếu không thì không phải đang kiểm Sổ.

**d) Chuỗi Stage 0 hiện có (cold start)** — ảnh đi qua:
| # | Công đoạn | Model / công cụ | Đặc tính dùng ở đâu |
|---|---|---|---|
| B1 | Chuẩn hoá: tìm dải cáp | Qwen tìm box cáp → **SAM 3** mask dải cáp | — |
| B2 | Hồ sơ cáp | đo bề rộng dải | đặc tính dữ liệu (px / sợi) |
| B3 | Tìm box | **RF-DETR 1 lớp** (khởi tạo trọng số Hydro, train trên nhãn pilot LineVue, không gộp nguồn) → NMS → giữ tâm trong dải cáp → hiện top 7 / ảnh, phần còn lại lưu không xoá | **chưa dùng** đặc tính |
| B4 | Tách vết trong box | **SAM 3** (crop + zoom trong box ∩ dải cáp) | vùng nhìn = dải cáp |
| B5 | Đo vết | code pixel | 17 số đo |
| B6 | Gọi lớp | logistic DINOv2 + 17 số đo (+ luật chặn ABRASION) | định nghĩa lớp + số đo |
| B7 | Là lỗi? | luật cạnh ≥ 88 → **chỉ gắn cờ / xếp hạng, không ẩn, không xoá** | ngưỡng Sổ |
| B8 | ABRASION theo vùng | luật pixel | định nghĩa ABRASION |
| B9 | GPT tìm thêm + gọi tên | **GPT** — hiện **TẮT** (xem kết quả cũ) | Feature Card |
| B10 | Người chấm | trang verify: giữ / bỏ / đổi lớp / sửa box / đánh dấu "máy sót", đo giây | định nghĩa lớp hiện trên trang |

**d2) Tên gọi trong hệ thống + quy trình đang chạy thật vs thiết kế đích** (phiên 60 Tin #2242 / #2243 — chép đồng bộ với bản gửi ② / ③, Tin #2291 / #2292)
| Tên | Là gì |
|---|---|
| A · Defect Specification | định nghĩa lớp + dấu hiệu + không nhầm với |
| B · Annotation Specification | quy ước vẽ box |
| C · Machine Specification | 70 đặc tính máy đo theo `feature_id` — "mắt của máy" |
| D · Decision Specification | đặc tính dùng vào hành động nào (khung) |
| E · Feature Dictionary | công thức đo |
| Feature Engine | phần chạy đo (code) |
| Class Card · Feature Card | mô tả lớp (chung) · số đo từng box |

| Ô | Việc | Phần đặc tả | Đang chạy thật? |
|---|---|---|---|
| 01–03 | kho, sha, vai trò theo video | — | ✅ |
| 02a · 04–07 | chọn lô, lọc trùng, khoá sha | — | ✅ |
| 02b | Qwen → SAM 3 dải cáp | DT02 | ✅ |
| 09 | hồ sơ cáp | Machine Spec | ⚠️ bản đơn giản (chưa so hồ sơ nền) |
| 10 · 13 | RF-DETR, top 7, không xoá | — | ✅ |
| 11 | pixel tìm chỗ RF sót | Machine Spec | ❌ chưa (chỉ ABRASION vùng) |
| 12 | GPT Discovery | Class Card | ❌ tắt |
| 14 | SAM 3 tách vết + đo đặc tính | Machine Spec + Feature Dictionary | ⚠️ script tay |
| 15 · 16 | GPT gọi tên + Feature Card | Feature / Class Card | ❌ tắt (đã thử, không đạt) |
| 17 | gọi lớp máy + cờ "là lỗi" · Decision Policy | Machine + Defect + Decision Spec + QĐ 372 | ⚠️ script tay; Decision Policy chưa code |
| 18–24 | mức tự động L1 / L2 / L3 | Decision Spec | ❌ |
| 25 | người xác nhận, đo giây | Defect + Annotation Spec | ✅ |
Đặc tả dùng ở ô 09 · 14 · 17 · 25; ô 11 · 12 · 15 · 16 · 19 chưa. T52 nối ô 14 → 17 vào pipeline bằng module đọc Sổ + nhánh đối chứng N0. Quy trình chuẩn cold start = 7 bước (QĐ 315): bước so hồ sơ nền + pixel tìm vùng làm một phần, cổng Gold chưa chạy.

**e) Kết quả đã đo (V0 — không cần chạy lại)**
| Đã đo | Số | Giới hạn |
|---|---|---|
| Stage 0 lượt 1 (20 ảnh, người chấm) | đề xuất máy được giữ **83 %** · 47 s / ảnh · đổi lớp 28 / 95 · **2 cờ đặc tả cũ ("không thấy vết", "mốc bụi") sai 19 / 22** | chấm theo "có vết thật"; gọi lớp chỉ DINOv2; chưa dùng đặc tả hiện hành |
| Stage 0 lượt 2 (20 ảnh mới) | giữ **27 %** · 34,9 s / ảnh · cờ "nghi nặng" (theo cỡ, bản v0.4): box có cờ đúng **40 %** vs không cờ **25 %** | chấm theo **chuẩn khách** (lỗi khách không chấp nhận) — không so thẳng với lượt 1 |
| Recall của nháp RF-DETR so vết người vẽ (EXP-119) | R @ IoU 0,3 = **0,53** (tập pilot) · **0,52** (tập Q4) | gần một nửa vết bị sót → nguồn đề xuất bổ sung (pixel) có chỗ để giúp |
| Đo từng vết trên 917 ảnh đại diện (6.166 box) so thư mục good / anomaly | DEPOSIT tách AUC 0,74 · SCRATCH 0,58 · ABRASION 0,49 | thư mục là nhãn **cả ảnh**; ảnh good vẫn có vết to ngang ảnh anomaly |
| Luật cạnh ≥ 88 trên lượt 2 (118 box người chấm) | bắt 27 / 32 (84 %) · nhầm 23 / 86 (27 %) · AUC 0,85 · khớp 76 % — nhưng **mức đoán bừa (gọi hết là "không lỗi") đã 73 %** | **ngưỡng chọn và chấm trên cùng lô → lạc quan** |
| Luật cạnh ≥ 88 ở mức cả ảnh (theo video) | không tách good ↔ anomaly (AUC 0,54) | luật chỉ có nghĩa ở mức box |
| ABRASION theo vùng (lượt 2) | 1 / 2 vùng đúng · 0 / 6 vùng sai | mẫu rất nhỏ |
| **Gọi lớp có / không đặc tính — ĐÃ ĐỐI CHỨNG** (EXP-138, LineVue, kiểm bỏ-1-video) | macro-F1: chỉ DINOv2 (không đặc tính) **0,669** [0,58–0,71] · DINOv2 + 17 chỉ tiêu **0,696** · **chỉ 17 chỉ tiêu 0,699** [0,63–0,74] · GPT 0,46–0,47 | đặc tính **ngang / hơn nhẹ** DINOv2 (+0,03, KTC chồng nhau), hơn GPT rõ; 1 người chấm. (Bản trước EXP-118: 0,677, không đạt cổng) |
| GPT gọi tên: Class Card vs Class Card + Feature Card (số đo từng box) (EXP-134, 222 box) | Feature Card **+0,084 macro-F1** (0,36 → 0,45; KTC theo video [0,001–0,211]) · GPT gọi "không phải lỗi" **47–57 %** box lỗi thật | đã thử đưa số đo từng box; thăm dò; GPT hiện tắt |
| SAM 3 vẽ mask từ box chuyên gia (EXP-099, Hydro) | IoU trung vị **0,17–0,59** theo lớp (scratch 0,22 · spaced 0,17 · welded 0,59) | Hydro, không phải LineVue; LineVue không có mask chuẩn |

**f) Kế hoạch gốc hiện hành:** nháp B (RF-DETR + SAM 3 + đo, GPT tắt) là nguồn đề xuất chính; GPT Discovery / gọi tên là nhánh có thể bật lại nếu có bằng chứng. **Gold sạch LineVue chưa có** (cần video mới của khách) → mọi kết quả thử nghiệm này là **thăm dò (EXPLORATORY)**, không dùng để tuyên bố nghiệm thu.

**g0) Hồ sơ dataset LineVue** (V0 — đếm trực tiếp trên kho `data/raw/linevue`, 17/11)
| Mục | Giá trị |
|---|---|
| Nguồn | khách LineVue (riêng); ảnh JPG trích từ video robot bò dọc cáp điện cao thế |
| Số ảnh · dung lượng · cỡ | **2.241 ảnh** · 1,05 GB · đa số **1920 × 1080** (vài ảnh đã cắt sẵn ~1670 × 940) |
| Nhãn khách | chỉ **thư mục cả ảnh**: `anomaly` **1.250** · `good` **991** — không box, không mask, không tên lớp |
| Nguồn ảnh | **18 nhóm**: 13 video `new_inspection_*` · 4 video `old_old_video_1–4` · 1 thư mục ảnh lỗi cũ (39 ảnh, không rõ video) |
| Loại cáp | A / B / C theo bề rộng 1 sợi 69 / 56 / 44 px — phần lớn video là cáp A |

**Ảnh theo video × thư mục** (đây là điểm đặc biệt quan trọng nhất):
| Video | anomaly | good | Ghi chú |
|---|---|---|---|
| new_inspection_04 · 05 · 15 · 19 · 29 · 40 | 79 · 38 · 9 · 198 · 138 · 61 | 94 · 110 · 110 · 86 · 117 · 77 | có cả hai thư mục |
| new_inspection_20 · 22 · 46 · 47 · 49 | 252 · 107 · 11 · 73 · 22 | 0 | **chỉ anomaly** |
| old_old_video_1 · 2 · 3 · 4 | 0 | 73 · 65 · 40 · 22 | **chỉ good** (gồm cáp B / C) |
| thư mục ảnh lỗi cũ | 39 | 0 | không rõ video |
| new_inspection_09 | 103 | 91 | **dành đo công người** — loại khỏi thử nghiệm |
| new_inspection_14 | 120 | 106 | **dành Gold** — loại khỏi thử nghiệm |

**Đặc biệt của dataset này (ảnh hưởng thiết kế):**
1. **Không có nhãn vết** → mọi số đo vết phải lấy từ người chấm trong thử nghiệm; thư mục chỉ là nhãn cả ảnh.
2. **Thư mục good / anomaly trùng với video:** 5 video chỉ có anomaly, 4 video cũ chỉ có good. Máy học / so theo thư mục dễ học nhầm "video nào" thay vì "có lỗi không" → mọi so sánh phải **chia / bootstrap theo video**.
3. **Cáp B / C chỉ có trong video toàn good** (old_old_video) → không tách được ảnh hưởng của loại cáp với good / anomaly.
4. **Khung liền nhau gần trùng** → 2.241 ảnh lọc còn 917 ảnh đại diện; không chia ngẫu nhiên theo ảnh.
5. **Vết rất mảnh** (scratch trung vị 0,35 sợi ≈ 15–24 px trên ảnh 1920 px) · nhiều **loá sáng, bụi, mép cáp** dễ nhầm lỗi.
6. **Ảnh good vẫn có vết** to ngang ảnh anomaly (scratch / abrasion) — khách chấp nhận vết đó → "có vết" ≠ "là lỗi".
7. 917 ảnh đã được **đo** ở thử nghiệm trước (EXP-140), một phần đã được người xem ở lượt 1 / 2 (loại ra) → mẫu chấm không độc lập như video mới.

**g) Dữ liệu dùng cho thử nghiệm** (theo README EXP-141 §2 + bảng dữ liệu dự án, V0)
| Bộ | Vai trò trong thử nghiệm | Số |
|---|---|---|
| LineVue gốc (mã ALN-DS-003) | nguồn ảnh duy nhất; đọc qua sổ đăng ký dữ liệu, kiểm sha từng ảnh | 2.241 ảnh · 17 video |
| Lô đại diện `X140F` | tập máy chạy "cả dataset": đã lọc trùng khung, đã loại ảnh dành cho Gold (`_14`), tập đo công (`_09`), tập kiểm định (E3 / Q4) | 917 ảnh (good 590 · anomaly 327) · 6.166 box nháp đã đo đặc tính |
| Mẫu người chấm `X141` (mới) | chọn từ X140F, seed 20261141: 2 ảnh / video × 10 video (8 video cáp A · 1 cáp B · 1 cáp C), ≈ 11 good · 9 anomaly; ảnh gần trùng (dHash ≤ 20) ảnh đã dùng → đổi | 20 ảnh (~140 đề xuất) |
| Loại khỏi mẫu | lượt 1 / 2 cũ (`CA-LV-x113`, cùng cụm khung) · 120 ảnh mốc đã xem · 185 ảnh đã học bộ gọi lớp · các lô thử khác | — |
| Nhãn ra | `CA-LV-x141` — vai trò hiệu chỉnh, **chặn train**, không phải Gold | — |

**Giới hạn đã biết:** ảnh X141 thuộc tập đã được đo ở EXP-140 (số đo theo thư mục đã ảnh hưởng việc chọn chỉ tiêu, dù không chọn số 88) → kết quả không độc lập như video mới.

**h) Đặc tính kỹ thuật cụ thể sẽ đi qua chuỗi** (Sổ đặc tính, mã `feature_id`; chỉ cột LineVue, 3 lớp)
| Mã sheet Sổ | Nội dung | Công đoạn dùng |
|---|---|---|
| DT01 hồ sơ cáp · DT02 chuẩn ảnh | loại cáp A / B / C → px / sợi; dải cáp làm vùng nhìn | B1 · B2 (mọi số đo sau tính theo sợi) |
| DT10 quy ước box | box ↔ vết (vết lớn nhất trong box đại diện box) | B4 |
| DT20 Machine Spec · DT06 / DT06b công thức | công thức 17 số đo (vết − vành 1 sợi) | B5 |
| LONG_SCRATCH | `L_tb` · `L_p10` · `L_p90` · `ti_sang` · `b` · `nham` · `canh` · `coh` · `lech_huong` · `goc_truc` · `dai_rong_mask` | B5 → B6 · B7 |
| ABRASION | `sang_noi` · `bong_min` · `rong` · `canh` · `coh` (+ dạng z so nền: `z_canh` · `z_nham` · `z_coh`) | B5 → B6 · B8 (vùng sáng) |
| DEPOSIT | `dL` · `dien_tich_toi` · `bong_min` · `rong` · `coh` (+ `z_C` · `z_C_p90` · `z_L_p10` · `z_canh` · `z_nham` · `z_coh`) | B5 → B6 · B7 |
| DT21 / DT03 định nghĩa lớp LineVue | lời định nghĩa 3 lớp + OTHER (hiện trên trang chấm; nguồn cho Feature Card GPT) | B6 · B9 · B10 |
| **DT15 ngưỡng "là lỗi"** | cạnh − vành ≥ 88 · chặn ABRASION ΔL* ≤ −8 · luật vùng ABRASION (mật độ ≥ 0,13 / 3 × 3 sợi, ≥ 2 sợi², bỏ sáng chung > +5 L*, bỏ sát mép ≤ 0,15 sợi) — đọc từ tệp cấu hình khoá, không viết cứng | B6 · B7 · B8 |
| DT09 Decision Spec | hành động được phép ở mức tin cậy hiện tại = **chỉ gắn cờ**, chưa đủ quyền ẩn / xoá box | B7 |
| DT14 Feature Card | thẻ đặc tính cho GPT | B9 (nếu bật) |

Ghi chú: bảng trên là **cái Sổ có**; **cái chuỗi đang dùng** = 17 số đo thô ở B5 (không gồm `goc_truc` và các mã `z_…`). Mã z (chuẩn hoá theo nền) đã thử ở pipeline 2 nguồn và ra quá nhạy, nhưng nguyên nhân là cách lấy nền (cùng ảnh, mốc p90), không phải bản thân z. Lượt này luật "là lỗi" dùng số thô theo QĐ 372.

### 1.3 Vấn đề — đang phân vân gì, cần tư vấn gì
**Đã biết, không cần thiết kế đo lại từ đầu:** đặc tính giúp **gọi lớp** ngang / hơn nhẹ DINOv2 và hơn GPT (EXP-138); Feature Card giúp GPT ít (EXP-134). **Chưa biết:** đặc tính có giúp **quyết "là lỗi" / nhắc review** trên ảnh mới không · có giúp **tìm thêm vết RF-DETR sót** (recall nháp chỉ ~0,52) không · có giúp **SAM 3** trên LineVue không · và tổng lại **công người** có giảm không.

Bản thiết kế hiện có (EXP-141 v0.1, đính kèm) chạy **toàn chuỗi có đặc tính** trên **20 ảnh** rồi người chấm từng box. Nó đo "chuỗi có đặc tính đúng bao nhiêu", nhưng **không trả lời được "đặc tính có giúp không"**, vì:
- **Không có nhánh đối chứng không-đặc tính** — không biết phần đúng là nhờ đặc tính hay nhờ RF-DETR / SAM 3 sẵn có.
- **GPT tắt** → không đo được đặc tính có giúp GPT.
- **RF-DETR không nhận đặc tính** — đặc tính chỉ tác động sau nó (lọc / xếp hạng / gọi lớp). Chưa rõ "giúp RF-DETR" nên đo là giúp gì (bớt box rác? bắt thêm vết bị sót nhờ nguồn đề xuất pixel?).
- **SAM 3 trên LineVue không có mask chuẩn** → khó đo trực tiếp đặc tính có giúp SAM 3.
- **Chỉ 20 ảnh**, trong khi chủ dự án muốn chạy **cả dataset** LineVue. Máy chạy được cả 917 ảnh đại diện (0 USD), nhưng người chỉ chấm được ~20–40 ảnh / lượt; nhãn thư mục khách thì yếu ở mức vết.
- Người chấm thấy box + lớp máy → có thể bị **neo**.

**Cần tư vấn cụ thể:** cách thiết kế thử nghiệm đối chứng (có / không đặc tính) cho **từng model**, cỡ mẫu + cách chọn ảnh, chỉ số + tiêu chí chốt trước, và cách đo công người, sao cho một người làm trong ~1–2 giờ chấm vẫn ra kết luận dùng được.

**Ngoài phạm vi (không cần góp ý):** Hydro / dữ liệu khác (giai đoạn 2) · train lại RF-DETR / fine-tune model lớn · thuê GPU đám mây · Gold nghiệm thu (chờ video mới).

### 1.4 Hướng chúng tôi đề xuất + chỗ cần chi tiết hơn
| Phương án | Mô tả | Ưu | Nhược |
|---|---|---|---|
| **A** — giữ EXP-141 như hiện tại | 20 ảnh, chỉ chuỗi có đặc tính, GPT tắt, người chấm từng box | rẻ (0 USD, ~1 giờ người), có sẵn code phần lớn | không trả lời "đặc tính có giúp không"; không đo GPT |
| **B** — đối chứng có / không đặc tính trên cùng ảnh, **chấm người một lần** | Máy chạy 2 nhánh trên cùng ảnh: **N0** (không đặc tính: RF-DETR top-7 thô + lớp DINOv2 không số đo + GPT chỉ Class Card) và **N1** (có đặc tính: + lọc / xếp hạng cạnh ≥ 88 + nguồn đề xuất pixel / vùng ABRASION + bộ gọi lớp có 17 số đo + GPT có Feature Card). Người chấm **hợp của mọi đề xuất** (không biết nhánh nào), đánh dấu vết sót → mỗi nhánh được chấm trên cùng sự thật | trả lời đúng câu hỏi cho từng việc (tìm · gọi tên · nhắc review); 1 lần chấm phục vụ cả hai nhánh | GPT tốn tiền (ước vài USD, cần duyệt); trang chấm phức tạp hơn; nhiều đề xuất hơn → công chấm tăng |
| **C** — B + chạy máy toàn bộ 917 ảnh | Như B trên mẫu người chấm; thêm chạy máy cả 917 ảnh để báo phân bố (số box / ảnh, tỉ lệ cờ, theo video / cáp, so thư mục khách ở mức ảnh) | đáp ứng "cả dataset"; thấy hành vi ở quy mô thật | phần không người chấm chỉ là mô tả, không cho P / R đáng tin |
| **D** — đo công người bằng A / B trực tiếp | Một nửa ảnh người sửa nháp N0, nửa kia sửa nháp N1 (chia theo video), đo giây / thao tác | đo đúng mục đích cuối (công người) | mẫu nhỏ, phương sai lớn; người học dần → lệch thứ tự |

Đang nghiêng về: **C** (B trên mẫu người chấm + chạy máy cả dataset), có thể kèm D ở mức nhỏ — vì câu hỏi là "đặc tính có giúp không", cần đối chứng; và chủ dự án muốn thấy cả dataset. (V3)
Cần người tư vấn làm rõ / chi tiết hơn: cách chấm hợp đề xuất không lộ nhánh; cỡ mẫu tối thiểu; cách đo "giúp SAM 3" khi không có mask chuẩn; có nên bật GPT không.

### 1.5 Kế hoạch thử nghiệm đề xuất — nhờ tư vấn kế hoạch này
**Mục tiêu (câu hỏi cần số trả lời):**
| # | Câu | Đo bằng |
|---|---|---|
| Q1 | Đặc tính có giúp **tìm lỗi** (RF-DETR + lọc / xếp hạng + nguồn pixel)? | recall box (vết người giữ được máy đề xuất) · precision (đề xuất người giữ / đề xuất) · số vết sót · **xếp hạng**: tỉ lệ lỗi thật trong top-k theo cờ — N1 so N0 |
| Q2 | Đặc tính có giúp **gọi tên**? | **Đã đo (EXP-138, EXP-134)** → lượt này chỉ **kiểm lại trên ảnh mới**: % box đúng lớp, ma trận nhầm của bộ gọi lớp đang dùng (v0.5) — không dựng nhánh đo mới, trừ khi tư vấn thấy cần |
| Q3 | Đặc tính có giúp **SAM 3 tách vết**? | không có mask chuẩn → đo gián tiếp: % box SAM 3 ra vết hợp lệ · vết có nằm trong dải cáp · người đánh giá "vết khớp / lệch" trên mẫu nhỏ · prompt SAM 3 theo đặc tính (vùng sáng / tối) vs prompt box thô (V3 — cần tư vấn) |
| Q4 | **Nhắc review** có ích? | trong box bị cờ, bao nhiêu % người giữ / sửa vs box không cờ; nếu người chỉ xem box có cờ thì bỏ sót bao nhiêu lỗi |
| Q5 | **Công người** giảm? | giây / ảnh, số thao tác (giữ / bỏ / đổi lớp / sửa box / vẽ thêm) — N1 so N0 (nếu làm D) và so lượt 1 / 2 cũ |

**Các phương án đem so:** N0 (không đặc tính) vs N1 (có đặc tính, **đọc ngưỡng từ Sổ**, không số viết cứng), chung B1–B4 (chuẩn hoá · RF-DETR · SAM 3). GPT: EXP-134 đã so Class Card vs + Feature Card → **chỉ bật lại GPT nếu đổi cách đưa đặc tính** (cần duyệt chi tiền), không lặp lại thử nghiệm cũ.

**Dữ liệu:** 917 ảnh LineVue đại diện (đã lọc trùng khung; đã loại ảnh dành cho Gold / tập đo công / tập kiểm định). **Mẫu người chấm:** 20 ảnh mới (2 ảnh / video × 10 video, cân good / anomaly, seed cố định, khoá sha trước khi ai xem) — có thể tăng lên 30–40 nếu tư vấn thấy cần. Loại ảnh đã dùng ở lượt 1 / 2 và ảnh đã học bộ gọi lớp. **Đơn vị đếm:** box (khớp với vết người bằng IoU 0,3, kèm 0,5) · vùng (ABRASION) · ảnh (công). **KTC:** bootstrap theo video.

**Tiêu chí (chốt trước khi chạy, ước lượng V3 — xin góp ý):**
- Đặc tính **GIÚP** ở một việc nếu N1 hơn N0 ≥ 0,10 ở chỉ số chính của việc đó **và** KTC theo video không chứa 0.
- **KHÔNG GIÚP** nếu chênh ≤ 0 hoặc N1 làm hỏng chỉ số kia (vd tăng precision nhưng recall giảm > 0,10).
- Giữa → **INCONCLUSIVE** (cần thêm lô).
- Luật cạnh ≥ 88 giữ khi bắt ≥ 0,75 và nhầm ≤ 0,35 trên ảnh mới (như EXP-141 v0.1).
- Mọi kết luận gắn **EXPLORATORY** (1 người chấm, không Gold).

**Kiểm rò:** khoá danh sách ảnh + sha trước khi chạy; ngưỡng / luật đọc từ tệp cấu hình đã khoá, không chỉnh sau khi thấy kết quả; Feature Card cho GPT sinh kiểu bỏ-1-video; nhãn người chấm lượt này chặn train.

**Chi phí:** máy 0 USD (GPU cục bộ), ~1–2 giờ máy cho 917 ảnh; GPT (nếu bật) ước vài USD trên ~150–300 box — **cần chủ dự án duyệt**; người chấm ~1–1,5 giờ.

### 1.6 Câu hỏi + khuôn trả lời
- **Q1 — Thiết kế đối chứng:** chấm người một lần trên **hợp** đề xuất N0 ∪ N1 (ẩn nhãn nhánh) có đủ công bằng để so hai nhánh? Rủi ro thiên lệch nào (vd N1 có nhiều đề xuất hơn nên người "thấy" nhiều hơn)? Cách khác tốt hơn?
- **Q2 — "Giúp RF-DETR" nên định nghĩa thế nào** khi detector không nhận đặc tính làm đầu vào: chỉ đo lọc / xếp hạng sau detector, hay nên thêm nguồn đề xuất pixel theo đặc tính (bắt vết RF sót) làm một nhánh riêng? Đo vết sót thế nào khi người chỉ chấm cái máy đưa?
- **Q3 — SAM 3:** không có mask chuẩn LineVue, có cách đo hợp lý nào để biết đặc tính (vd prompt điểm theo vùng sáng / tối, giới hạn trong dải cáp) giúp SAM 3 hơn prompt box thô? Có đáng làm ở lượt này không?
- **Q4 — GPT:** kết quả cũ GPT gọi "không phải lỗi" 47–57 % lỗi thật; đưa số đo từng box (Feature Card) chỉ +0,084 macro-F1 với KTC sát 0; gọi lớp có / không đặc tính đã đối chứng ở bộ gọi lớp máy. Có lý do gì để bật lại GPT trong lượt này (tốn tiền)? Nếu có, nên đổi **cách** đưa đặc tính thế nào cho khác lần đã thử (vd chỉ đưa đặc tính đã kiểm chứng, đưa ảnh crop có tô vùng vết, hỏi GPT xác nhận / bác lớp máy thay vì gọi tên từ đầu)?
- **Q5 — "Cả dataset":** chạy máy 917 ảnh nhưng người chỉ chấm 20–40 ảnh. Phần không chấm nên báo gì để có ích (phân bố, so thư mục khách mức ảnh) mà không bị đọc nhầm thành độ chính xác?
- **Q6 — Cỡ mẫu:** 20 ảnh / 10 video (~140 đề xuất) có đủ để thấy chênh 0,10 giữa N0 và N1 không? Cần bao nhiêu ảnh / video?
- **Q7 — Tiêu chí:** ngưỡng "GIÚP = hơn ≥ 0,10 và KTC không chứa 0" có hợp lý với mẫu này? Nên dùng chỉ số chính nào cho từng việc?
- **Q8 — Công người:** đo công trực tiếp (nửa ảnh sửa nháp N0, nửa ảnh sửa nháp N1, chia theo video) có đáng làm với 20–40 ảnh, hay chỉ suy công từ số thao tác?
- **Q9 — Neo người chấm:** trang hiện box + lớp máy, ẩn cờ. Có nên ẩn luôn lớp máy (người tự chọn lớp) để đo gọi tên sạch hơn, dù tốn công hơn?
- **Q11 — Chỉ số mong đợi (1.0 điểm 5):** các mức (a) công −20 % · (b) cờ chứa ≥ 75 % lỗi với ≤ 50 % box · (c) recall ≥ 0,65 · (d) tên đúng ≥ 0,70 là ước lượng của chúng tôi. Có hợp lý cho một công cụ gán nhãn trước (pre-labeling) không? Có thực hành / tài liệu nào cho mức giảm công thường đạt được? Nên lấy chỉ số nào làm chính?
- **Q12 — Dataset (1.0 điểm 1 · 1.2g0):** với khung video gần trùng, 8 / 10 video cùng một loại cáp, **video cáp B / C trong mẫu (old_old_video_1 / 2) chỉ có ảnh good**, thư mục good / anomaly trùng với video, và 917 ảnh đã được đo trước, cách chọn mẫu người chấm như trên có đủ đại diện không? Nên cân theo cáp / video / good–anomaly thế nào?
- **Q13 — Chạy luật "khoá" bản nào** (tham số ẩn — xem bản gửi ②): tái lập đúng code đã khoá, đúng Sổ (px / sợi theo cáp), hay cả hai + **kiểm tương đương** (module đọc Sổ tái lập 27 / 5 / 23 / 63 trên lô 2 trước khi chạy ảnh mới)?
- **Q14 — Đặc tính trong bộ gọi lớp:** trọng số nằm trong tệp model, không trong Sổ — có nên ghi vào Sổ (chỉ tiêu, hệ số / độ quan trọng, sha) và đo đóng góp từng đặc tính (bỏ-một-đặc-tính)?
- **Q10 — Kế hoạch 1.5 còn thiếu / sai gì? Bạn sẽ làm khác thế nào?** Có việc nào nên **bỏ** cho gọn (một người làm) mà không mất câu trả lời chính "đặc tính có giúp tìm / gọi tên / tiết kiệm công không"?

**Trả lời theo khuôn, mỗi Q:** Quan điểm · Lý do · Nguồn (link, trang) · Độ tin cậy (cao / vừa / thấp). **Bắt buộc:** chỉ ra chỗ chúng tôi có thể đang sai. Không chắc thì nói không chắc; không bịa nguồn. Cuối bài: bảng **P0** (sửa trước khi duyệt) / **P1** (nên sửa) / **P2** (để sau).

## 2. Đã gửi cho ai · trả lời ở đâu
| Gửi cho | Ngày | Báo cáo tổng hợp trả lời (ALN-CONS-…, mẫu CONS_TONG_HOP_TEMPLATE.md) |
|---|---|---|
| Grok | 2026-11-17 | nguyên văn `ALN-CONS-077/grok_20261117.md` · Q1–Q12 (không Q13 / Q14) · [báo cáo tổng hợp](ALN-CONS-077_20261117_CONSULTATION_REPORT_TONG_HOP_DANH_GIA_DAC_TINH_STAGE0.md) |
| GPT | 2026-11-17 | nguyên văn `ALN-CONS-077/gpt_20261117.md` · Q1–Q12 + sơ đồ đề xuất + P0 / P1 / P2 (không Q13 / Q14) · [báo cáo tổng hợp](ALN-CONS-077_20261117_CONSULTATION_REPORT_TONG_HOP_DANH_GIA_DAC_TINH_STAGE0.md) |

## 3. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-17 | Soạn phiếu theo Andy Tin #2259 (phiên 61); đã tra kết quả cũ: RPT-049 · RPT-050 · RPT-052 · EXP-134 · EXP-138 · EXP-140 · EXP-141 v0.1 |
| v0.2 | 2026-11-17 | Theo kiểm chéo Tin #2268 (phiên song song) + ALN-RPT-053, Andy Tin #2270 "đọc và bổ sung": P0 — gọi lớp đã đối chứng ở EXP-138 (0,669 / 0,696 / 0,699), Q2 thu về kiểm lại · recall RF-DETR EXP-119 (0,53 / 0,52) · ranh giới good / anomaly chỉ đúng DEPOSIT · RF-DETR khởi tạo Hydro train pilot LineVue (EXP-027) · tách Class Card / Feature Card. P1 — cờ lô 1 sai 19 / 22, cờ lô 2 40 % vs 25 % · 27 / 32 + mức đoán bừa 73 % · nguyên nhân 69 / 70 không do z · SAM 3 0,17–0,59 (EXP-099) · bỏ chữ "nhân tạo" (chưa có nguồn) · đính kèm RPT-053 + REF-013. P2 — GPT chỉ bật lại khi đổi cách đưa đặc tính · tách "Sổ có" / "chuỗi dùng". Thêm L1–L4 (RPT-053 §4) và yêu cầu nhánh có đặc tính đọc ngưỡng từ Sổ |
| v0.3 | 2026-11-17 | Andy Tin #2271 (5 yêu cầu cho thử nghiệm thành công): thêm **§1.0 bảng 5 điểm** — dataset + điểm đặc biệt · Technical Specification + đã thử · pipeline (làm sạch / EDA · chuẩn hoá: không cắt cả ảnh, chỉ dải cáp + đơn vị sợi · chuỗi model) · đánh giá (công cụ FID-022, chỉ số, không Gold) · chỉ số mong đợi (công · nhắc review · detect · đặt tên, mức V3) · thêm Q11 (chỉ số mong đợi) · Q12 (đại diện dataset) · Andy Tin #2272 "ok" giữ 4 mức a–d · Tin #2273: thêm **sơ đồ thử nghiệm** `ALN-CONS-077/so_do_thu_nghiem.png` (+ `.mmd`) vào §1.0 và danh sách đính kèm · Tin #2274: gắn số ô lưu đồ chính vào sơ đồ + đoạn quan hệ với lưu đồ chính · Tin #2276: thêm **§1.2g0 hồ sơ dataset LineVue** (đếm trên kho: 2.241 ảnh 1920 × 1080, 1,05 GB, anomaly 1.250 / good 991, 18 nhóm nguồn, bảng video × thư mục, 7 điểm đặc biệt) · Q12 thêm điểm cáp B / C chỉ có good · Tin #2290 (sau tranh luận #2281–#2289): thêm **L1b 3 tham số ẩn** · sinh box không dùng đặc tính · structure tensor chỉ vào bộ gọi lớp · **Q13** (chạy luật khoá bản nào + kiểm tương đương) · **Q14** (trọng số bộ gọi lớp vào Sổ, đo đóng góp từng đặc tính) — cả phiếu đầy đủ và bản gửi · Tin #2291: bản gửi ② thêm **bảng tên gọi** (Defect / Annotation / Machine / Decision Specification · Feature Dictionary · Feature Engine · Class / Feature Card — phiên 60 Tin #2243.1) · ③ thêm **bảng "đang chạy thật vs thiết kế đích" theo ô 01–25** (Tin #2242.1 / #2242.2 / #2243.2) + quy trình chuẩn 7 bước (Tin #2253) |
