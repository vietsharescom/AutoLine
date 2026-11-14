# ALN-CONS-067 — Tổng hợp tư vấn: quy chuẩn vẽ box có số · khe 0,5 sợi · RF vùng dày đặc · dùng lại Hydro · crush / abrasion / gouge · VLM chạy máy (Copilot · Grok · GPT)
ID: ALN-CONS-067 | Version: v0.3 | Status: DRAFT — đủ 3 AI (Copilot · Grok · GPT); chờ Andy quyết D1–D9 | Date: 2026-11-13
Loại: TỔNG HỢP TƯ VẤN
Liên quan: [phiếu yêu cầu CONS-067 v0.1](ALN-CONS-067_20261113_CONSULTATION_REQUEST_QUY_CHUAN_VE_BOX_VA_CAU_BO_SUNG.md) · [CONS-066 REPORT v0.9](ALN-CONS-066_20261113_CONSULTATION_REPORT_TONG_HOP_TU_VAN_DAC_TINH_KY_THUAT.md) · [ALN-RPT-046 v0.5](../reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/README.md) · QĐ 164 / 192 / 201 / 215 / 217 / 266 / 275 · EXP-021 / 064 / 099 / 101 / 102 / 109
Nguồn tư vấn: Copilot (Andy dán `Andy_Note/COPILOT.md`, Tin #1375) — nguyên văn lưu [`copilot_20261113.md`](ALN-CONS-067/copilot_20261113.md) (427 dòng, sha256 `F88B5E5044F7…`, không sửa) · Grok (`Andy_Note/GROK.md`, Tin #1376) — [`grok_20261113.md`](ALN-CONS-067/grok_20261113.md) (56 dòng, sha256 `A43E6D2D9532…`) · GPT (`Andy_Note/GPT.md`, Tin #1377) — [`gpt_20261113.md`](ALN-CONS-067/gpt_20261113.md) (412 dòng, sha256 `7FCDD91E7DB3…`)
Dự án: AutoLine (project_id: autoline) | Người viết: Claude · Người đọc: Andy

## 0. Tóm tắt (đọc trước)
- **Ý lớn nhất của Copilot: tách 3 loại đặc tả** — *Defect Specification* (lỗi là gì) · *Annotation Specification* (người và máy vẽ box thế nào) · *Machine Specification* (model phát hiện / gọi lớp / mức / từ chối) — và **3 loại box**: detection (bao đủ vùng lỗi) · measurement (ôm pixel thật có vết) · review (bao vùng nhiều vết cho người xem nhanh). Dùng một box cho cả 3 mục đích là một nguyên nhân các thí nghiệm trước cho kết quả lệch nhau.
- **Hai loại ngưỡng:** *nhìn thấy* (người có đủ bằng chứng để xác nhận — khớp QĐ 217 tương phản ≥ 0,30) ≠ *báo cáo khách* (vết thật nhưng dưới mức báo). "Không phải lỗi" ≠ "lỗi nhẹ dưới ngưỡng báo cáo".
- **Khe tách / liền:** chưa biến 0,5 sợi (QĐ 164) thành luật vẽ người; **đo 2 phân bố khe** (hai đoạn cùng một vết · hai vết độc lập), đo **theo trục vết**, rồi mới đặt ngưỡng; luật người và luật máy lưu riêng.
- **RF vùng dày đặc:** đừng đổi model vội; thử theo thứ tự tile nhỏ hơn · tăng chồng (P0) → độ phân giải · RF khoanh vùng + pixel tách (P1) → tăng truy vấn (P2); tập kiểm 30–40 vùng / ≥ 5 video; **báo riêng Region Recall và Instance Recall**.
- **Copilot không cho con số cụ thể** cho cỡ tối thiểu / khe / mức độ — chỉ cho **cách tìm ra số** (đo phân bố). Câu Andy cần nhất (Tin #1334) vẫn cần thí nghiệm đo mới trả lời được.
- **Claude đánh giá:** 47 ý: ✅ 35 · ✅ / 💬 5 · ✅ / ⚠️ 4 · ⚠️ 2 · ✅ / 🔎 1 · ❌ 0. Không bỏ ý nào vì QĐ cũ (QĐ 275). Chờ GPT · Grok.
- **Grok (v0.2): cho con số khởi đầu cho Q1** — cỡ tối thiểu dài ≥ 0,8–1 sợi + tương phản ≥ 0,30 · mức = tương phản × diện tích (phân vị 33 / 67 %) · khe 0,5 sợi **theo hướng vết**, lệch > 25–30° tách · lề ≤ 0,15–0,25 sợi · vết vỡ mảnh 1 box nếu cùng hướng; luật máy nối mảnh v2 (khe + góc < 20–25° + tương phản dọc nối); RF thử ô 256–320 trên ROI dày; crush / abrasion / gouge gộp nếu AUC < 0,75–0,80; VLM 2B / 4B chọn lớp có "không chắc". 38 ý: ✅ 18 · ✅ / 💬 7 · 💬 6 · ⚠️ 2 · ❌ 0. **Ghép Copilot (khung) + Grok (số nháp)** → quy chuẩn vẽ v0.1 đo đồng thuận 2 người / 30 vùng.
- **GPT (v0.3): chặt + chi tiết nhất, 77 ý, 0 sai.** Tách 3 chuẩn (nhận diện · hình học · máy) như Copilot; số có **vùng xám** (khe ≤ 0,25 nối · 0,25–0,75 xám · > 0,75 tách; dài ≥ 1 sợi; 0,30 chỉ hỗ trợ); đặt ngưỡng bằng **≥ 100 vùng · 2 người · P–R theo lớp × cáp · chọn theo công người**, không tối đa AUC; ablation nối mảnh **M0–M3**; RF: kiểm số proposal mỗi ô (V0: RF đã cài `num_queries = 300`) rồi ô 512 → 384 → 256; Hydro audit 6 bước + **kiểm cả 142 mask scratch**; VLM **prompt 2 lượt**; người thứ 2 30 → 100 vùng + kappa; **4 EXP A → D** và **D1–D9**. → **Claude chốt: khung GPT + số nháp 2 / 3 AI, EXP-A (quy chuẩn vẽ) làm trước.**

## 1. Nguồn tư vấn
| AI | Đợt | Gửi gì | Trả lời | Tệp nguyên văn |
|---|---|---|---|---|
| Copilot | 1 | phiếu CONS-067 v0.1 | Q1–Q6 + kết luận chung + Specification DB + thứ tự ưu tiên + 3 quyết định | [copilot_20261113.md](ALN-CONS-067/copilot_20261113.md) |
| GPT | 1 | phiếu CONS-067 v0.1 | Q1–Q6 có số vùng xám + thiết kế thí nghiệm chi tiết + EXP-A → D + D1–D9 | [gpt_20261113.md](ALN-CONS-067/gpt_20261113.md) |
| Grok | 1 | phiếu CONS-067 v0.1 | Q1–Q6 có **con số khởi đầu** + 3 ưu tiên hành động | [grok_20261113.md](ALN-CONS-067/grok_20261113.md) |

## 2. Phân tích từng báo cáo
### 2.1 Copilot — phân tích từng dòng (Andy Tin #1375)
Ký hiệu: ✅ đúng / khớp bằng chứng · ⚠️ đúng một phần / cần sửa · ❌ sai · 💬 ý kiến / mốc thiết kế, chưa có bằng chứng · 🔎 cần kiểm thêm. Cột "Vào đâu" = đề xuất đưa vào kế hoạch RPT-046 (chưa sửa RPT-046).
| # | Dòng Copilot (dòng gốc · rút gọn đúng ý) | Kiểm | Bằng chứng / lý do | Vào đâu |
|---|---|---|---|---|
| K1 | (4) Không thể vẽ box nhất quán nếu chưa có quy chuẩn: vết nào là lỗi, cỡ nào là một vết, khi nào tách / gộp | ✅ | = Andy Tin #1334 | — |
| K2 | (6–10) **3 đặc tả:** Defect · Annotation · Machine Specification | ✅ | REF-018 V2 hiện trộn cả 3 trong một bảng (§2.2c CONS-066) | H1 / H3: REF-018 V3 tách 3 phần |
| K3 | (12–21) 3 đặc tả liên quan nhưng **không nhập làm một**; ví dụ 4 quyết định khác nhau: là lỗi · đủ báo cáo · cách vẽ box · model đủ chắc gọi lớp | ✅ | Khớp GPT CONS-066 "đặc tính ≠ ngưỡng" (P6) | H1 |
| K4 | (28–32) Quy chuẩn = số đo + ảnh mẫu + mục đích box → chọn **H-b + H-a, bổ sung H-c** | ✅ | Kết hợp, không chọn một | quy chuẩn vẽ v0.1 |
| K5 | (33–39) **3 loại box:** detection (bao đủ vùng lỗi) · measurement (ôm pixel thật có vết) · review (bao vùng nhiều vết) — **không dùng một box cho cả 3** | ✅ | EXP-101 §1: cùng chỉ tiêu, đo trên mask AUC 0,89 vs trên box 0,73 → box đo khác box tìm; GPT CONS-066 Q7 Review ROI · instance | **H8+ (d) · quy chuẩn vẽ v0.1** |
| K6 | (41) "Đây là một trong những nguyên nhân khiến các EXP trước có kết quả mâu thuẫn" | ✅ / 💬 | Hợp lý (EXP-104…109 chấm IoU trên box vẽ cho người xem, BANG_CHINH đo trên lõi box); Copilot không chỉ ra EXP cụ thể | — |
| K7 | (45–47) RF cần detection target ổn định · BANG_CHINH cần vùng đo ít nền · CVAT cần box giúp duyệt nhanh | ✅ | | — |
| K8 | (52–59) Lưu **W_n = W_vết / W_sợi**, **L_n = L_vết / W_sợi** — tốt hơn pixel vì cáp A / B / C khác cỡ sợi | ✅ | A 69,3 · B 56,0 · C 43,6 px / sợi (`stage1_nhap.yaml`) | H2 (đã có `be_rong_soi`) |
| K9 | (63) Không lấy ngay một ngưỡng chung cho mọi lớp | ✅ | EXP-095 | — |
| K10 | (65–69) **2 loại ngưỡng:** nhìn thấy (đủ bằng chứng để người xác nhận) · **báo cáo** (đủ mức để vào báo cáo khách) | ✅ | Ngưỡng nhìn thấy = QĐ 217 (tương phản ≥ 0,30, vết tối); **ngưỡng báo cáo chưa có trong dự án** — ý mới | quy chuẩn vẽ v0.1 · H1 (trạng thái) |
| K11 | (73–77) 4 trạng thái: không rõ → không vẽ · thấy chưa chắc → bất định · rõ → vẽ · rõ nhưng dưới ngưỡng báo cáo → giữ nhãn, mức nhẹ | ✅ | Khớp L0 GPT (DEFECT / NON_DEFECT / UNCERTAIN) + thêm "dưới ngưỡng báo cáo" | quy chuẩn vẽ v0.1 |
| K12 | (79–89) **"Không phải lỗi" ≠ "lỗi nhẹ dưới ngưỡng báo cáo"** — quan trọng khi train | ✅ | Nếu gộp, mẫu lỗi nhẹ thành mẫu âm → dạy RF sai; khớp GPT "chưa rõ → ignore, không ép âm" | H5 nút · H11 |
| K13 | (93–95) Chưa tự biến 0,5 sợi (QĐ 164, luật gộp máy) thành luật vẽ người | ✅ | QĐ 164 là luật máy (EXP-109 README) | Q2 → quy chuẩn vẽ |
| K14 | (97–111) Đo **2 phân bố khe**: cùng một vết vs hai vết độc lập; **khe đo theo trục vết, không theo trục ảnh**; rồi mới đặt ngưỡng tách / gộp | ✅ | Cách tìm số đúng cho câu Andy #1334 (c); QĐ 164 hiện đo "khe dọc trục **cáp**" — khác trục vết với scratch xiên (69 % lệch > 10°, EXP-100) | **thí nghiệm mới: đo phân bố khe** |
| K15 | (113) Giữ 0,5 sợi làm **mức khởi đầu để kiểm chứng**, không phải chuẩn vật lý | ✅ / 💬 | | — |
| K16 | (118–135) Người cần: box dễ hiểu · ít trùng · không sót · nhất quán; máy cần: không nối nhầm · không mất vết nhỏ · không box quá lớn · không tăng công | ✅ | | — |
| K17 | (137–149) Lưu **luật vẽ người** và **luật gộp máy** thành 2 phần riêng; cùng đơn vị sợi, không bắt cùng thuật toán | ✅ | | H3 (Annotation vs Machine Spec) |
| K18 | (151) EXP-109: QĐ 164 có thể bỏ box hơn là nối mảnh → không coi 0,5 sợi là lời giải hoàn chỉnh | ✅ | EXP-109; **lưu ý** đo trên box vẽ tay | — |
| K19 | (154) RF vùng dày đặc: không vội đổi model, đo mật độ + giới hạn truy vấn trước | ✅ | | H8+ |
| K20 | (156–162) Giới hạn có thể: truy vấn hữu hạn · vết giống nhau · nhiều vết cùng vùng · độ phân giải không đủ · **NMS / hậu xử lý loại box gần nhau** | ✅ / ⚠️ | Đúng về lý thuyết DETR; nhưng **EXP-102 đo: NMS / U2 / dải cáp làm mất 0 vết**, mất ở top-7 (57–64 %) + gate (13–28 %) — trên pilot / Q4 | — |
| K21 | (164) Không kết luận giới hạn truy vấn là nguyên nhân khi chưa đo | ✅ | | — |
| K22 | (166–172) Thứ tự thử: A tile nhỏ hơn (P0) · B tăng chồng (P0) · C tăng độ phân giải (P1) · D RF khoanh vùng + pixel tách (P1) · E tăng truy vấn (P2) | ✅ / 💬 | Hiện ô 512 px, chồng 0,10 (EXP-021); thứ tự là ý kiến Copilot | **thí nghiệm mới: RF vùng dày đặc** |
| K23 | (176–182) Tập kiểm: 30–40 vùng dày đặc · ≥ 5 video · có thưa / vừa / dày · scratch đơn / song song / trộn abrasion–deposit; "cỡ thăm dò" | ✅ / 💬 | EXP-072 có 40 ảnh cắt vùng dày đặc (chưa chấm RF) — dùng lại được, cần thêm video độc lập | như trên |
| K24 | (184–194) Chỉ số: Region Recall · **Instance Recall** · Precision · vết bị nhập nhầm · vết bị chia vụn · thao tác người / vùng; **báo riêng Region và Instance Recall** | ✅ | Khớp GPT CONS-066 Q7 (ROI vs instance); "phủ 95–97 %" EXP-102 là kiểu region-ish @0,3 — chưa có instance recall | FID-000 (thêm 2 loại recall) · H8+ (b) |
| K25 | (197) Hydro: dùng cho nhiều mục đích, **không làm chuẩn hình học tuyệt đối cho LineVue** | ✅ | Andy #1335 | — |
| K26 | (198–204) Hydro dùng: ảnh → học đặc trưng · lớp → ontology · box chuyên gia → train detector (có giới hạn) · mask → segmentation lớp phù hợp · **severity → học mức độ** · metadata video / cáp → kiểm lệch miền | ✅ / 🔎 | Ảnh / lớp / box / mask / 3 cáp: khớp. **"Severity" Hydro: Claude chưa kiểm** trong `cable_*.json` (phiếu CONS-066 / 067 ghi "+ mức độ" theo mô tả cũ) → phải kiểm trước khi dùng | H10 · kiểm dữ liệu |
| K27 | (207–217) Không vẽ lại toàn bộ 4.798; giữ box gốc → chọn mẫu đại diện theo lớp × cáp → **Andy hoặc chuyên gia** vẽ lại tập con theo quy chuẩn mới → so → định lượng phần nào nhãn Hydro đáng tin cho việc nào | ✅ / ⚠️ | Đúng phương pháp; người vẽ: QĐ 192 không giao CVAT cho Andy — **không chặn** (QĐ 275): thay bằng máy vẽ lại theo luật pixel + Andy duyệt ảnh, hoặc người Kinectrics | **thí nghiệm mới: Hydro vẽ lại tập con** |
| K28 | (219–224) Lớp · vị trí có thể đáng tin; hình học box cần kiểm; mask dùng khi có | ✅ | | như trên |
| K29 | (229) Crushed / abrasion / gouge: không ép vào một ngưỡng | ✅ | | — |
| K30 | (231–235) Bảng 4 loại: scratch (dài, hẹp, có hướng) · abrasion (mảng mòn, phá vân, đổi texture) · **gouge / nick** (hốc, rãnh, cạnh sắc, mất vật liệu cục bộ) · crushed (lõm, bẹt, biến dạng) | ✅ | Abrasion khớp QĐ 215 (sáng nổi + phá vân + bóng mịn) | §1A.5 RPT-046 |
| K31 | (238–247) Andy mô tả scratch → gouge → crushed theo mức hư hại cơ học | ✅ | Ý Andy (CONS-066 Copilot C27) | — |
| K32 | (249–259) **Không phải thang mức tuyến tính** — gouge ngắn có thể nặng hơn scratch dài → lưu **Defect type** và **Severity** là 2 trường riêng; không dùng tên lớp thay mức | ✅ | Khớp CONS-066 C24 / G41 (`muc_do`) | H1 · H2 |
| K33 | (261–267) Đặc tính bổ sung: **độ sắc mép · độ lõm cục bộ (local concavity) · dấu hiệu mất vật liệu · biến dạng sợi · phá vân bề mặt** · dài / rộng | ✅ / ⚠️ | Độ sắc mép + phá vân đo được; "độ lõm" / "mất vật liệu" từ ảnh 2D chỉ là **suy luận qua bóng** (Copilot tự ghi dòng 269) → đặt tên `*_visual_proxy` | §1A.3 · H5b |
| K34 | (269) RGB 2D không đo độ sâu tuyệt đối; độ sâu thật cần stereo · photometric stereo · profilometry · 3D | ✅ | Trùng GPT / Grok CONS-066; thêm **photometric stereo** (nhiều hướng chiếu sáng) — ý mới nhưng cần phần cứng drone khác | ghi chú `physical_depth` |
| K35 | (272) VLM chạy máy: **có**, nhưng chỉ mô tả + gợi ý, không làm trọng tài cuối | ✅ | QĐ 201 (máy Andy) cho phép | **thí nghiệm mới: VLM local** |
| K36 | (276–291) Luồng: RF box → crop + ngữ cảnh → VLM → mô tả hình thái → Specification → DINO / luật → KEEP / REVIEW / UNKNOWN | ✅ | | như trên |
| K37 | (293–307) VLM trả JSON thuộc tính (appearance · shape · orientation · possible_causes) rồi hệ thống tra chuẩn — VLM **mô tả thuộc tính**, không gọi lớp | ✅ | Cách này giảm VLM bịa lớp; khớp tách T1 dấu hiệu / nghĩa nhãn EXP-047 | như trên |
| K38 | (309) Không cho VLM tự quyết lớp khi dấu hiệu mâu thuẫn | ✅ | | — |
| K39 | (313–337) Thử 100–150 crop / 8 nhóm (scratch · deposit · abrasion · chấm đen · bụi / mốc · bóng · texture · unknown); so pixel · VLM · pixel + VLM; đo accuracy thuộc tính · class precision · unknown rate · thời gian · VRAM · **thao tác người giảm** | ✅ / 💬 | Cỡ mẫu là ý kiến; thước công người đúng D7 | như trên |
| K40 | (340–349) **Người thứ 2 từ Kinectrics**, ≥ 30–50 vùng khó (crushed vs gouge · abrasion vs glare · deposit vs dirt · welded vs discoloration); không cần chấm toàn bộ, cần tập đồng thuận độc lập | ✅ | Khớp GPT CONS-066 L2; không chặn nếu chưa có người | H4 |
| K41 | (346–347) Cặp khó **welded vs discoloration** | ⚠️ | Cặp này chưa từng được nêu trong dự án; QĐ 220 welded = kim loại chảy, overheat sém đen chưa chảy = deposit → cặp khó thực tế hơn là **welded vs deposit (overheat)** | H4 danh sách ca khó |
| K42 | (355–374) **Defect Specification Database**: mỗi lớp có Class ID · cơ chế hư hại · **định nghĩa dương** · **định nghĩa âm** · hình thái · hình học · cường độ · texture · quan hệ sợi · mức · ngưỡng theo cáp · độ tin ngưỡng · **ảnh dương / âm** · chính sách review · phiên bản | ✅ | Gần GPT REF-018 V3 (8 bảng); **thêm định nghĩa âm + ảnh âm + chính sách review mỗi lớp** | H3 (REF-018 V3) |
| K43 | (376) Mỗi ngưỡng có nguồn chứng cứ · số mẫu · video · cáp · **phiên bản thước** | ✅ | §2.2c CONS-066: V2 thiếu đúng các trường này | H3 |
| K44 | (380) "Không khảo sát tất cả lớp cùng lúc" | ⚠️ | Mâu thuẫn nhẹ với bảng ngay dưới (P0 có cả scratch + deposit / bụi / mốc) — Copilot thực chất đề xuất 2 nhóm P0 song song | — |
| K45 | (382–389) P0: quy chuẩn vẽ box v0.1 · scratch LineVue · **deposit / bụi / mốc** ("nguồn precision thấp") · P1: crushed / abrasion / gouge · dense-region · P2: lớp Hydro còn lại · VLM local | ✅ / ⚠️ | Thứ tự hợp lý; "deposit / bụi / mốc là nguồn precision thấp" **chưa có số** trong dự án (EXP-078 đo GPT 60–67 % box bị xoá, không tách theo lớp) | lịch RPT-046 |
| K46 | (392–396) 3 quyết định: không lấy Hydro làm chuẩn hình học · không biến mọi đặc tính thành ngưỡng cứng (lớp cần luật / model / người) · không một box cho mọi mục đích | ✅ | | D-mới cho Andy |
| K47 | (400–425) B+: chuẩn vật lý chung + profile ảnh / ngưỡng riêng theo cáp · nguồn · điều kiện; chuỗi Human + Expert → Defect Spec → **Annotation Standard** → GT → đặc tính → RF + verifier → lớp / mức / mask → người duyệt → dữ liệu đã xác nhận → train lại | ✅ | Khớp CONS-066 §4; **thêm bước Annotation Standard trước GT** | H1 / H3 |
**Tổng (47 ý):** ✅ 35 · ✅ / 💬 5 (K6, K15, K22, K23, K39) · ✅ / ⚠️ 4 (K20, K27, K33, K45) · ⚠️ 2 (K41, K44) · ✅ / 🔎 1 (K26 severity Hydro) · ❌ 0.

### 2.2 Grok — phân tích từng dòng (Andy Tin #1376)
Nguyên văn: [grok_20261113.md](ALN-CONS-067/grok_20261113.md) (56 dòng, sha256 `A43E6D2D9532…`, không sửa). **Grok là AI duy nhất (tới giờ) cho con số cụ thể ở Q1** — Grok tự ghi mọi số là "điểm xuất phát (ý kiến)", phải đo đồng thuận người mới thành chuẩn.
| # | Dòng Grok (dòng gốc · rút gọn đúng ý) | Kiểm | Bằng chứng / lý do | Vào đâu |
|---|---|---|---|---|
| R1 | (1) Q1: chọn **H-a + H-b** (số pixel + ảnh mẫu); **không** dùng H-c làm chuẩn chính | ✅ / ⚠️ | Khác Copilot (H-b + H-a **bổ sung H-c**: 3 loại box theo mục đích, K5). Claude: H-c vẫn cần — box đo ≠ box xem (EXP-101 §1 mask 0,89 vs box 0,73) | quy chuẩn vẽ v0.1 |
| R2 | (3) Nhãn vẽ mắt không nhất quán → không làm thước / không dạy máy được | ✅ | = Andy #1334 | — |
| R3 | (3) Quy chuẩn ngành (COCO, Cityscapes, hướng dẫn kiểm tra bề mặt của hãng NDT / AOI) kết hợp định nghĩa định lượng + ảnh mẫu; **không có chuẩn quốc tế** cho "khe bao nhiêu sợi" trên cáp xoắn | ✅ / 🔎 | COCO / Cityscapes có hướng dẫn gán nhãn công khai (Claude biết, chưa đọc lại); "hãng NDT / AOI" không nêu tên → chưa kiểm được. Câu "không có chuẩn quốc tế cho khe" khớp GPT CONS-066 P11 | — |
| R4 | (6) **(a) Cỡ tối thiểu: dài ≥ 0,8–1,0 sợi và tương phản ≥ 0,30** (giữ QĐ 217); ngắn hơn → không vẽ / "dưới ngưỡng" | 💬 | Số **ý kiến**; tương phản 0,30 = QĐ 217 (chỉ vết **tối**) → vết **sáng** (abrasion, scratch Hydro C2 trắng) chưa có ngưỡng. "Dài ≥ 0,8–1 sợi" chưa đo trong dự án (cáp C 1 sợi = 43,6 px) | quy chuẩn vẽ v0.1 — số khởi đầu |
| R5 | (7) **(b) Mức nhẹ / rõ / nặng = tương phản × diện tích theo sợi²** (hoặc dài × tương phản); ngưỡng ở **phân vị 33 % / 67 %** của phân bố đã xác nhận | 💬 | Cách cụ thể, đo được; nhưng phân vị chia đều là **mức tương đối trong mẫu**, không phải mức hư hại thật (Copilot K32: gouge ngắn có thể nặng hơn scratch dài) → mức theo phân vị chỉ dùng tạm cho thứ tự review | quy chuẩn vẽ v0.1 · H2 `muc_do` |
| R6 | (8) **(c) Khe tách / liền: 0,5 sợi theo hướng vết** cho cùng loại; **khác loại hoặc lệch hướng > 25–30° → luôn tách** | 💬 | QĐ 164 đo khe **dọc trục cáp**; Grok đổi sang **hướng vết** (trùng Copilot K14). Ngưỡng góc 25–30° chưa đo (EXP-100: 69 % scratch lệch sợi > 10°) | thí nghiệm phân bố khe — kiểm số này |
| R7 | (9) **(d) Box ôm sát, lề tối đa 0,15–0,25 sợi** | 💬 / ⚠️ | 0,2 sợi ≈ 9–14 px; QĐ 161: vết mảnh lệch 10 px → IoU 0,43 → lề này **đủ làm IoU tụt mạnh với vết mảnh** → nên tách: box **đo** ôm sát 0 lề, box **xem** có lề (Copilot K5) | quy chuẩn vẽ v0.1 |
| R8 | (10) **(e) Vết vỡ mảnh: một box dài** nếu mảnh cùng hướng và khe ≤ 0,5 sợi; tách khi khe lớn / đổi hướng rõ | 💬 | Khớp mục đích QĐ 164; EXP-064 Q4 62 % vết dài vỡ mảnh → luật này có tác động lớn | quy chuẩn vẽ v0.1 |
| R9 | (11) Cách chắc hơn: **30 vùng (≥ 10 dày đặc)** → 2 người vẽ mù theo bản nháp → đo IoU trung bình + số box khớp → chỉnh số | ✅ | = phiếu §1.5 bước 1; thêm "≥ 10 vùng dày đặc" | H4 |
| R10 | (12) Rủi ro: không đo đồng thuận thì quy chuẩn lại chủ quan | ✅ | | — |
| R11 | (13–15) Q2: 0,5 sợi **dùng tạm cho người**; luật người ≠ luật máy về chi tiết; người cần luật đơn giản + ảnh mẫu, máy dùng thêm hướng + liên tục cường độ | ✅ | Khớp Copilot K17 | H3 tách Annotation / Machine |
| R12 | (18) Luật người: khe ≤ 0,5 sợi **theo hướng vết** + cùng loại → liền | 💬 | như R6 | quy chuẩn vẽ v0.1 |
| R13 | (19) **Luật máy nối mảnh: khe ≤ 0,5 sợi + góc lệch < 20–25° + tương phản dọc đường nối không tụt mạnh (hoặc skeleton liên tục)** | 💬 | Đề xuất cụ thể thay QĐ 164 (QĐ 164 chỉ có khe + chồng ngang ≥ 50 %, **không có điều kiện hướng / tương phản**). Chưa đo; EXP-109 không có biến thể này | **thí nghiệm mới: luật nối mảnh v2** (EXP-109 nhánh mới) |
| R14 | (20) Rủi ro: giữ 0,5 sợi không kiểm → tiếp tục mất vết dài (**EXP-109, EXP-064**) | ⚠️ | EXP-109 đúng (luật QĐ 164 thực chất bỏ box trùng — đo trên box vẽ tay). **EXP-064** là RF vỡ mảnh 62 % — **không do QĐ 164 gây ra** (vỡ mảnh có trước bước gộp) | — |
| R15 | (21) Q3: RF-DETR số truy vấn cố định → giới hạn khi một ô quá nhiều vật nhỏ sát nhau (thiếu / trùng truy vấn); thứ tự: ô nhỏ hơn / phân giải cao **trên ROI dày** → tăng truy vấn → RF khoanh vùng + pixel tách | ✅ / 💬 | Khác thứ tự Copilot (Copilot: tăng truy vấn P2 cuối; Grok: trước "khoanh vùng"). Đều đề xuất ô nhỏ hơn trước | thí nghiệm RF vùng dày đặc |
| R16 | (23) DETR giảm hiệu năng khi số vật trong ảnh tăng mạnh ("tài liệu DETR và biến thể"); "phủ 95–97 % không tách vùng dày đặc, bị rò video" | ✅ / 🔎 | Phần sau đúng (EXP-102, T24). Phần "tài liệu DETR" không nêu bài cụ thể → Claude chưa kiểm | — |
| R17 | (26) Tập kiểm **≥ 25–40 vùng dày đặc** từ video không dùng train, ghi số vết ước lượng mỗi vùng | ✅ / 💬 | Gần Copilot (30–40, ≥ 5 video); Grok thiếu "≥ 5 video" | như trên |
| R18 | (27) Thử 3 cấu hình: **(1) ô 512 như cũ · (2) ô 256–320 px chỉ trên ROI dày · (3) tăng truy vấn (nếu VRAM cho phép)** | ✅ | Cụ thể, chạy được trên RTX 2060; ô 512 hiện hành (EXP-021) | như trên |
| R19 | (28) Đo: tỉ lệ vết phủ **@IoU 0,3 và @tâm**, số box thừa | ⚠️ | Thiếu **Instance Recall vs Region Recall** (Copilot K24) và **thao tác người / vùng** (D7) — nên đo đủ | như trên |
| R20 | (29) Rủi ro: ô nhỏ mất ngữ cảnh sợi → giữ thông tin hướng sợi | ✅ | Đúng; hướng sợi cục bộ đã ước được (structure tensor, EXP-100 / 101) | — |
| R21 | (31) Q4 (i) train detector: **dùng được** (vị trí + lớp) | ✅ | EXP-027 Hydro khởi tạo tốt hơn COCO | H10 |
| R22 | (32) (ii) đặc tính / ngưỡng: chỉ dùng sau khi có **vùng đo tốt hơn** (mask / pixel lệch), không dùng box thô | ✅ | BANG_CHINH scratch Hydro đã đo trên 142 mask chuyên gia — đúng hướng này | H2 |
| R23 | (33) (iii) thước chấm hình học: **không dùng box gốc** | ✅ | Andy #1335 | — |
| R24 | (35) Giữ box Hydro cho khởi tạo; muốn dùng hình học → vẽ lại theo quy chuẩn Q1 **150–200 box (đủ 3 cáp)**, đo IoU + lệch cỡ theo lớp; chỉ dùng phần vẽ lại nếu đồng thuận cao | ✅ / 💬 | Trùng Copilot K27, **có cỡ mẫu cụ thể**; người vẽ: QĐ 192 → máy vẽ lại theo luật pixel + Andy duyệt ảnh, hoặc người Kinectrics (không chặn) | thí nghiệm Hydro vẽ lại |
| R25 | (37) Q5: tách chắc trên RGB 2D khó; ưu tiên **đặc tính bề mặt** (phá vân, độ sắc mép, tương phản cục bộ) hơn hình học tiết diện; **AUC phân biệt < 0,75–0,80 → gộp** thành nhóm "mất vật liệu / biến dạng bề mặt" + thuộc tính mức, hoặc giữ lớp riêng + "không chắc" | ✅ / 💬 | Cho **luật quyết bằng số** (Copilot không có); mốc AUC là ý kiến, gần GPT CONS-066 (≥ 0,80) | H5b |
| R26 | (39) Crush nghiêng biến dạng hình học · abrasion mài mòn sáng + phá vân · gouge sâu hơn nhưng vẫn bề mặt; 2D mất chiều sâu thật | ✅ | Khớp QĐ 215 (abrasion), Andy, Copilot K30 | §1A.5 |
| R27 | (41) **40–60 vùng người xác nhận (mỗi loại ≥ 15)** → AUC của độ sắc mép · **phá vân (coh)** · tương phản · diện tích / sợi² · lệch đường viền sợi | ✅ / ⚠️ | Cỡ mẫu cụ thể. **Lưu ý:** `coh` (độ đồng hướng vân) trong BANG_CHINH scratch bị **LOẠI** vì đổi chiều theo cáp (C2 + / C3 −) → đo coh **theo từng cáp**, không gộp | H5b |
| R28 | (43) Rủi ro: ép tách lớp khi đặc tính chồng → nhiễu cả đặc tính lẫn nhãn train | ✅ | | — |
| R29 | (43) Q6: đáng thử **VLM nhỏ (Qwen-VL 2B / 4B) chạy 6 GB** gợi tên / mô tả lỗi phụ sau khi RF khoanh vùng; chỉ hỗ trợ; đặc tính pixel vẫn quyết ngưỡng | ✅ / 💬 | Khớp Copilot K35; cỡ model là ý kiến (chưa đo VRAM trong dự án — ALN-050 To Do) | thí nghiệm VLM local |
| R30 | (45) Lỗi phụ mang tính **ngữ nghĩa + phụ thuộc ngữ cảnh chiếu sáng** → VLM mạnh hơn luật pixel thuần; nhưng dễ ảo giác, không ổn định trên miền hẹp | ✅ / 💬 | Hợp lý; khớp EXP-047 (chấm tối: dài + tương phản không đủ) | — |
| R31 | (48) VLM: ảnh cắt vùng RF + **2–3 ảnh mẫu** mỗi loại → **chọn 1 hoặc "không chắc"**; chấm **50–80 vùng video mới** (người xác nhận); đo khớp + thời gian / VRAM | ✅ / 💬 | **Khác Copilot:** Grok cho VLM **chọn lớp** (có "không chắc"), Copilot cho VLM chỉ **mô tả thuộc tính JSON**, không gọi lớp (K37) → thử **cả 2 kiểu** | như trên (2 nhánh) |
| R32 | (49) Mâu thuẫn VLM ↔ pixel: ưu tiên đặc tính nếu chỉ tiêu **rõ trong / ngoài ngưỡng**; sát ngưỡng → "báo người" | ✅ | Luật cụ thể, khớp KEEP / REVIEW Copilot | H8 tầng quyết định |
| R33 | (50) Người thứ 2 (Kinectrics / người khác): **tối thiểu 30 vùng (10 dày đặc)** đo đồng thuận Q1; không có → chủ dự án tự vẽ 2 lần cách ≥ 48 giờ | ✅ | Khớp Copilot K40 (30–50 vùng khó) + CONS-066 D9 | H4 |
| R34 | (51) Rủi ro VLM: tốn VRAM, chậm; phụ thuộc chất lượng ảnh mẫu | ✅ | | — |
| R35 | (53) Ưu tiên ngay: (1) **quy chuẩn vẽ v0.1 (số Q1) + 15–20 ảnh mẫu** → đồng thuận 30 vùng | ✅ | Cụ thể số ảnh mẫu | quy chuẩn vẽ v0.1 |
| R36 | (54) (2) Lập tập kiểm vùng dày đặc độc lập, **đo RF ngay** | ✅ | | thí nghiệm RF vùng dày đặc |
| R37 | (55) (3) Quyết ranh giới crush / abrasion / gouge **dựa trên số AUC trước khi đưa vào bảng đặc tính** | ✅ | Khớp D10 (không thêm ngưỡng chưa kiểm vào REF-018) | H5b |
| R38 | (56) Mọi số cụ thể là điểm xuất phát (dữ liệu dự án + thực hành phổ biến), phải xác nhận bằng đo đồng thuận người | ✅ | Trung thực | — |
**Tổng (38 ý):** ✅ 18 · ✅ / 💬 7 · ✅ / ⚠️ 2 (R1, R27) · ✅ / 🔎 2 (R3, R16) · 💬 6 (R4–R6, R8, R12, R13) · 💬 / ⚠️ 1 (R7) · ⚠️ 2 (R14, R19) · ❌ 0. Không bỏ ý nào vì QĐ cũ (QĐ 275).
### 2.3 GPT — phân tích từng dòng (Andy Tin #1377)
Nguyên văn: [gpt_20261113.md](ALN-CONS-067/gpt_20261113.md) (412 dòng, sha256 `7FCDD91E7DB3…`, không sửa). GPT cho **số thử nghiệm có vùng xám** (không một ngưỡng duy nhất), **thiết kế thí nghiệm chi tiết nhất** (M0–M3, tile 512 / 384 / 256, Hydro audit 6 bước, VLM 2 lượt, kappa) và 9 quyết định D1–D9. Kiểm V0 trong phiên: RF-DETR đã cài có `num_queries = 300`, `num_select = 300` (đọc `rfdetr.config`).
| # | Dòng GPT (dòng gốc · rút gọn đúng ý) | Kiểm | Bằng chứng / lý do | Vào đâu |
|---|---|---|---|---|
| P1 | (3) Không lấy box Andy / Hydro làm chuẩn hình học; không chọn ngay một bộ ngưỡng pixel cho cả 3 loại cáp; nhãn cho biết **người nhận diện ở đâu**, chưa chứng minh **ranh giới nào đúng** | ✅ | Andy #1334 / #1335 · CA-048 | — |
| P2 | (5–9) Tách 3 chuẩn: **nhận diện** (lỗi / nhóm / mức) · **hình học** (box / mask / Review ROI) · **máy** (detector + nối / tách); box xem nhanh ≠ box đo / train | ✅ | Trùng Copilot K2 / K5 (3 đặc tả · 3 loại box) — 2 / 3 AI | H1 / H3 |
| P3 | (11) Mọi số là giả thuyết khởi đầu, ghi rõ đâu là dữ liệu phiếu, đâu là đề xuất | ✅ | Trung thực | — |
| P4 | (14) Q1: **H-b làm lõi** + H-a + H-c; tách box nhận diện · vùng đo · Review ROI; chưa đủ bằng chứng chốt một ngưỡng | ✅ | 3 / 3 dùng H-a + H-b; GPT + Copilot giữ H-c, Grok bỏ (R1) | quy chuẩn vẽ v0.1 |
| P5 | (16–19) 3 trạng thái: **defect_instance** (người xác nhận) · **defect_candidate** (nghi, chưa chắc) · **ignore / uncertain** | ✅ | Khớp Copilot K11 | quy chuẩn vẽ v0.1 · H5 |
| P6 | (22) **Dài ≥ 1,0 bề rộng sợi** (liên tục hoặc cấu trúc nhận diện được) | 💬 | Trùng biên trên Grok (0,8–1,0) — **2 / 3 AI ~1 sợi** | quy chuẩn vẽ v0.1 (số nháp) |
| P7 | (23) **Không đặt ngưỡng cứng bề rộng**; vết mảnh < 1 sợi vẫn ghi nếu phân biệt được + người xác nhận | ✅ | Scratch LineVue mảnh (EXP-100) | như trên |
| P8 | (24) QĐ 217 ≥ 0,30 chỉ là **điều kiện hỗ trợ**, không bắt buộc duy nhất | ✅ | Khác Grok (Grok dùng 0,30 làm điều kiện cứng R4). QĐ 217 chỉ xác nhận trên 35 ô vết tối | như trên |
| P9 | (25) Vết sáng / abrasion **không** áp 0,30 vết tối; đo riêng độ sáng · phá vân · cấu trúc | ✅ | Trùng sửa Claude ở R4 | như trên |
| P10 | (26) Dưới ngưỡng → **UNCERTAIN / LOW_VISIBILITY**, không tự coi là nền | ✅ | Trùng Copilot K12 ("không phải lỗi" ≠ "lỗi nhẹ") | H5 nút |
| P11 | (28) QĐ 217 chưa chứng minh vết dưới 0,30 không phải lỗi → áp phổ quát dễ bỏ sót vết sáng / tương phản khác | ✅ | QĐ 217 ghi "không chốt lỗi / không lỗi, không chốt vết sáng" | — |
| P12 | (30–35) **Cách tìm ngưỡng:** ≥ 100 vùng (rõ · nhẹ · nền khó, 3 cáp, nhiều video) → 2 người DEFECT / NON_DEFECT / UNCERTAIN → đo tương phản · dài · rộng · diện tích · liên tục → **đường P–R / ROC theo lớp × cáp** → chọn điểm vận hành theo **công người / ảnh** với ràng buộc recall lỗi quan trọng | ✅ | Cụ thể nhất 3 AI; khớp D7 | **thí nghiệm ngưỡng nhìn thấy** |
| P13 | (36) **Không chọn ngưỡng bằng tối đa AUC**; AUC xếp hạng, không định ranh giới nghiệp vụ | ✅ | Sửa đúng Grok R25 (gộp lớp theo AUC) — AUC dùng **phân biệt có tín hiệu không**, không đặt ngưỡng | — |
| P14 | (38) Mức độ: đại lượng **riêng theo lớp**, rồi ánh xạ về 3 mức chung | ✅ | Khác Grok (một công thức tương phản × diện tích, R5); khớp Copilot K32 | H2 `muc_do` |
| P15 | (39–42) Bảng mức v0.1: scratch (dài / sợi · tương phản · liên tục · diện tích lệch nền) · deposit (diện tích / sợi² · tương phản · đồng nhất · **số sợi bị phủ**) · abrasion (diện tích phá vân · cường độ phá vân · sáng · liên tục) — nhẹ / rõ / nặng bằng lời | ✅ / 💬 | Mô tả bằng lời, chưa số — đúng mức "đề xuất vận hành" | quy chuẩn vẽ v0.1 · §1A.5 |
| P16 | (44) Không gán nặng chỉ vì box lớn | ✅ | | — |
| P17 | (46–49) Lưu **severity_label** (người) và **severity_features** (máy); không để máy suy mức từ diện tích box | ✅ | Ý mới (tách nhãn mức người / số máy) | H2 / H3 |
| P18 | (51–53) **Không chốt 0,5 sợi** làm luật chung; nối 2 bước: thành phần tín hiệu → chỉ nối khi có bằng chứng liên tục hình thái | ✅ | Trùng Copilot K13 | — |
| P19 | (55–58) **Khe: ≤ 0,25 sợi ứng viên nối · 0,25–0,75 vùng xám (cần hướng + skeleton + tương phản nối) · > 0,75 mặc định tách** | 💬 | Số **có vùng xám** — khác Grok (một mức 0,5). 0,5 của QĐ 164 nằm giữa vùng xám GPT | thí nghiệm phân bố khe — kiểm 3 mức |
| P20 | (60) Đo khe **theo trục vết**, không theo trục cáp — scratch xiên khoảng cách Euclid lớn dù liên tục | ✅ | **3 / 3 AI cùng ý** (Copilot K14 · Grok R6); QĐ 164 đo dọc trục cáp | luật nối mảnh v2 |
| P21 | (62–67) Lưu 2 hình học: **tight_box** (đo + hình học) · **review_roi** (ngữ cảnh); tight thử lề **0 và 0,25 sợi**; review lề **1–2 sợi**; **không dùng review_roi làm GT detector** | ✅ | Trùng sửa Claude ở R7 (box đo 0 lề); lề review cụ thể | quy chuẩn vẽ v0.1 · H8+ (d) |
| P22 | (69–74) Vết dài vỡ mảnh: theo **một vết vật lý**, không theo số mảnh RF; liên tục → 1 instance; đứt nhưng cùng hướng / cấu trúc → 1 instance + `fragment_ids`; không bằng chứng → 2 instance; không chắc → review_roi + **NEEDS_INSTANCE_SPLIT_REVIEW**; không gộp chỉ vì gần | ✅ | Chi tiết hơn Grok R8; EXP-064 vỡ mảnh 62 % | quy chuẩn vẽ v0.1 |
| P23 | (76–81) **Không có tiêu chuẩn ngành cáp cao thế** quy định cỡ / khe vẽ box; ISO 25178-2 / -700 · ISO 9001 chỉ là khung đo lường / quy trình | ✅ | 3 / 3 cùng: không có chuẩn ngành cho khe | — |
| P24 | (82) **30–50 thẻ ảnh mẫu** (ảnh gốc · crop phóng · tight box · review ROI · lớp · mức · ví dụ "không vẽ") → thử 30 vùng độc lập 2 người | ✅ | Nhiều hơn Grok (15–20); có mẫu "không vẽ" | quy chuẩn vẽ v0.1 |
| P25 | (84) Rủi ro: lấy box cũ làm mẫu đúng → hợp thức hoá sai lệch cũ; mẫu phải được 2 người xem + phân xử | ✅ | CA-048 | — |
| P26 | (86) Q2: 0,5 sợi **không** làm luật vẽ người, **không** giữ làm luật nối mặc định máy; chỉ là một giá trị thử | ✅ | Chặt hơn Grok (Grok "dùng tạm cho người") | — |
| P27 | (88) QĐ 164 là luật xử lý box; EXP-109 thiên bỏ trùng, vết ≥ 3 sợi bị ảnh hưởng nhất; **EXP-064 62 % vết dài bị RF chia mảnh** → không suy "hai box gần là một vết" | ✅ | Dẫn EXP-064 **đúng vai** (RF chia mảnh, không đổ cho QĐ 164 — khác Grok R14) | — |
| P28 | (90) Người vẽ theo **cấu trúc nhìn thấy + quy tắc instance**, không bắt đo khe 0,5 sợi bằng mắt | ✅ | Luật người đơn giản (trùng Copilot K16 / Grok R11) | quy chuẩn vẽ v0.1 |
| P29 | (92–97) **Ablation 4 bộ luật nối, giữ nguyên dự đoán RF:** M0 QĐ 164 · M1 khe theo trục vết 0,25 / 0,5 / 0,75 · M2 + lệch hướng ≤ 15° / 30° · M3 + skeleton / ridge liên tục + tương phản nối | ✅ | Gần Grok luật máy v2 (R13: 0,5 + < 20–25° + tương phản) — GPT thành **lưới thử**; EXP-109 chưa có M1–M3 | **thí nghiệm luật nối mảnh v2** |
| P30 | (99) Hướng nối theo **trục scratch cục bộ**, không mặc định scratch song song sợi; EXP-100 69 % lệch > 10° | ✅ | Dẫn đúng số phiếu | như trên |
| P31 | (101–105) Đánh giá: vết dài khôi phục đúng 1 instance · **2 vết bị nối nhầm** · số instance trước / sau · **thao tác người sửa** (tách / nối / vẽ lại / xoá) | ✅ | Đo cả lợi lẫn hại — EXP-109 chỉ đo R + thao tác | như trên |
| P32 | (106) Tập thử **100–150 vùng** vết dài / nhiều mảnh, ≥ 5 video, 3 cáp, thưa + dày; chia theo video | ✅ / 💬 | | như trên |
| P33 | (108) Rủi ro: skeleton đứt vì phản xạ / bóng; đường nối giả giữa 2 vết gần → **M3 không tự gộp mọi ca**, vùng mơ hồ sang người | ✅ | | — |
| P34 | (111) Q3: đo riêng vùng dày trước; ưu tiên ô nhỏ + độ phân giải hữu hiệu cao, rồi mới tăng query; RF chỉ khoanh Review ROI + pixel tách là **nhánh đối chứng** | ✅ | 3 / 3 cùng: ô nhỏ trước | thí nghiệm RF vùng dày |
| P35 | (113–116) **3 lỗi khác nhau** hay bị gộp thành "RF không tìm được": không có proposal · có box nhưng IoU thấp · nhập nhiều vết / chia mảnh | ✅ | Phân loại rõ nhất; EXP-102 phủ @0,3 cao nhưng @0,5 thấp = loại 2 | như trên |
| P36 | (117) EXP-102: @0,3 95–97 % nhưng @0,5 0,44–0,75 → tách bài toán **tìm vùng** và **định vị**; Q4 chung 9 / 10 video, chưa đo vùng dày → chưa kết luận RF đủ tốt | ✅ | Dẫn đúng phiếu + T24 | — |
| P37 | (119–123) RF-DETR mặc định **tối đa 300 query**; tăng `num_queries` + `num_select` được nhưng query mới chưa học → cần fine-tune; tăng `num_select` riêng chỉ ra box trùng; **300 là giới hạn cấu hình, chưa chắc mỗi ô đã dùng hết** → kiểm số proposal thực tế mỗi ô trước | ✅ | **V0:** `rfdetr.config` đã cài: `num_queries = 300`, `num_select = 300`. EXP-102: ~105–116 box / **ảnh** (nhiều ô gộp) → trung bình mỗi ô còn xa 300 → giới hạn query **khó** là nguyên nhân chính, trừ ô rất dày | như trên |
| P38 | (124–131) Thứ tự thử: 1 ô 512 / chồng 0,10 (đối chứng) · 2 **ô 384** · 3 **ô 256 chỉ vùng dày** · 4 giữ 512 tăng độ phân giải đầu vào · 5 query 300 → 450 / 600 + fine-tune · 6 RF tạo Review ROI + Gabor / ridge / skeleton tách instance | ✅ | Đủ nhất 3 AI (thêm ô 384 · tách lỗi resize vs model) | như trên |
| P39 | (137) Mỗi lượt chỉ đổi **một yếu tố** (giữ weights, ngưỡng tin, luật nối, dữ liệu) | ✅ | Đúng bài học EXP-104…109 | như trên |
| P40 | (139–145) Tập kiểm vùng dày: **≥ 8 video độc lập (tốt hơn ≥ 10)** · 20–30 ROI / video (200–300 ROI) · phân tầng 1–2 / 3–5 / ≥ 6 vết + "không đếm được" · ≥ 30 ROI mỗi tầng · 2 người kiểm ≥ 20 %; chỉ 18 video → không chia frame ngẫu nhiên; thiếu video thì báo là pilot | ✅ / ⚠️ | Lớn hơn Copilot / Grok nhiều (30–40 vùng). **Ràng buộc dữ liệu thật:** pilot 11 video + Q4 10 video (chung 9) + E3 — số video LineVue **chưa dùng train** có thể < 8 → Claude phải đếm trước; GPT tự nêu cách xử lý | như trên — đếm video độc lập trước |
| P41 | (146–154) Chỉ số: recall **instance @0,3 / @0,5** · recall **vùng** · số vết / proposal + proposal trùng · tỉ lệ **nhập** · tỉ lệ **chia** · thao tác + **giây người / ROI**; **bootstrap theo video** | ✅ | Trùng Copilot K24 + thêm giây người, bootstrap video | FID-000 · như trên |
| P42 | (156) Rủi ro: ô nhỏ mất ngữ cảnh, cắt vết qua biên; độ phân giải tăng VRAM; tăng query không giúp nếu lỗi do dữ liệu / nhãn / độ phân giải; pixel tách sinh ridge giả do vân / bóng / phản xạ | ✅ | | — |
| P43 | (159) Q4: không bỏ 4.798 khung; box + lớp = **nhãn ngữ nghĩa / vị trí yếu** cho detector; mask = hình học **có điều kiện**; box Hydro **không** làm thước hình học / ngưỡng pixel | ✅ | 3 / 3 cùng | H10 |
| P44 | (161–167) Bảng vai Hydro: train detector (box + lớp, audit lỗi trước) · detector 1 lớp (tâm / vùng, gộp lớp) · phân lớp (lớp, audit nhầm lớp; không tương đương taxonomy LineVue) · đặc tính (mask + nền, kiểm chất lượng mask) · ngưỡng pixel (không box cũ) · thước (chỉ benchmark tương đối, báo độ không chắc GT) | ✅ | `p23_hydro1` hiện là detector 1 lớp — đúng vai | H10 · H2 |
| P45 | (169) **ITU-T F.747.11** (dịch vụ phát hiện khuyết tật bề mặt thông minh): nhiễu nhãn chuyên gia khó tránh; chỉ số cấp ảnh **overkill / miss rate** | 🔎 | Claude **chưa kiểm** tài liệu này; "overkill / miss rate" là ý dùng được (báo cấp ảnh) | thước cấp ảnh (cân nhắc) |
| P46 | (173–181) Vẽ lại Hydro **tập con có kiểm soát**: 150–200 mẫu phân tầng 7 lớp × 3 cáp × cỡ × chất lượng (ưu tiên lớp có mask) → người xác nhận vùng + lớp **trước, không nhìn box thuật toán** → thuật toán tạo mask / biên theo lớp → người chỉnh theo quy chuẩn → người thứ 2 kiểm 20–30 % → lưu `expert_original_box · pixel_proposed_mask · human_corrected_mask · final_box` + nguồn | ✅ | Trùng cỡ Grok (150–200); quy trình chi tiết nhất. Người: QĐ 192 → máy đề xuất + Andy / Kinectrics duyệt (không chặn) | **thí nghiệm Hydro audit** |
| P47 | (182) **142 mask scratch cũng phải kiểm chất lượng** — mask chuyên gia chưa chắc biên pixel chuẩn | ✅ | BANG_CHINH scratch Hydro đo trên 142 mask này → các AUC 0,89–0,97 **phụ thuộc chất lượng mask** — cần ghi giới hạn | H2 · REF-018 V3 ghi chú |
| P48 | (184–188) Kiểm vẽ lại: người–người (IoU mask / box, diện tích, khoảng cách biên) · thuật toán–người (IoU mask, **boundary F-score**) · tác động (số sửa, thời gian); **không dùng IoU box duy nhất** — scratch mảnh box IoU khá dù mask sai | ✅ | QĐ 161 (vết mảnh nhạy IoU) | như trên |
| P49 | (190) Rủi ro: **Hydro cáp nằm ngang, LineVue cáp dọc** — vẽ lại không làm cùng phân phối | 🔎 | Phiếu không ghi hướng cáp; Claude chưa kiểm hướng cáp Hydro trong dữ liệu → kiểm trước khi dùng làm lý do | — |
| P50 | (193) Q5: **giữ lớp riêng ở tầng dữ liệu**, cho **gộp ở tầng quyết định** khi RGB 2D không đủ; thêm UNCERTAIN + thuộc tính; không suy độ sâu vật lý | ✅ | Khác Grok (gộp lớp nếu AUC < 0,75–0,80 — ở tầng nào không rõ); GPT tách tầng dữ liệu / tầng quyết định → **không mất thông tin** | H1 · H5b |
| P51 | (195–200) Bảng 4 lớp × 5 đặc tính (hình thái · phá vân · mép · sáng / tối · hình học tiết diện) | ✅ | Abrasion theo QĐ 215 (dẫn đúng); tiết diện "không suy ra chắc từ RGB" | §1A.5 |
| P52 | (202) **Curtiss-Wright visual acceptance criteria**: scratch dài hẹp · gouge rộng thô góc sắc / biến dạng · nick lõm nhỏ có vật liệu nhô mép — chỉ mượn cách mô tả, không phải chuẩn cáp | 🔎 / ✅ | Claude chưa kiểm tài liệu; GPT tự giới hạn phạm vi đúng | thẻ mẫu |
| P53 | (206–212) Lưu `canonical_class` · `visual_attributes` (linear · broad · sharp_edge · texture_broken · bright · dark · deformation_visible · uncertain_depth) · `severity` · `class_confidence` · `review_status`; 2 người chỉ đồng ý "mất vật liệu / phá vân" → lưu **lớp cha SURFACE_DAMAGE** + lớp ứng viên | ✅ | Khớp CONS-066 D4; danh sách thuộc tính cụ thể | H1 |
| P54 | (214–219) 5 nhóm đặc tính phân biệt: hình học 2D · phá vân (gradient · Gabor / ridge · coherence · liên tục vân) · tương phản **giữ dấu** · mép (gradient 2 phía · độ sắc · gờ sáng tối) · cấu trúc (biến dạng sợi · khoảng cách sợi cục bộ) | ✅ | Coherence đổi chiều theo cáp (BANG_CHINH `coh` LOẠI) → đo theo cáp | H5b |
| P55 | (220) Không đặt tên `depth`; dùng `depth_visual_proxy` / **`deformation_2d_score`**; `physical_depth` chỉ khi đo 3D | ✅ | Trùng CONS-066; thêm tên `deformation_2d_score` | H2 |
| P56 | (222–226) Thí nghiệm: **120–180 vùng, ≥ 5 video**, mỗi nhóm 30–50; 2 người độc lập có lớp cha + UNCERTAIN; confusion matrix · macro-F1 · balanced accuracy · AUC · **leave-one-video-out**; so 3 cách (lớp riêng · lớp cha + thuộc tính · lớp riêng có abstain); không ổn định → dùng lớp cha | ✅ | Lớn hơn Grok (40–60); luật quyết dựa LOVO + đồng thuận người, không chỉ AUC | H5b |
| P57 | (228) Rủi ro: sáng ≠ abrasion; giữ điều kiện **phá vân** (QĐ 215: loá sáng vân còn nguyên) | ✅ | Dẫn đúng QĐ 215 | — |
| P58 | (231) Q6: VLM đáng thử, **chỉ trợ lý mô tả + gợi ý tên**, không phân loại cuối, không thay pixel; 100–150 crop, đánh giá mù trên video chưa dùng | ✅ | 3 / 3 cùng vai trò hỗ trợ | thí nghiệm VLM local |
| P59 | (233–239) Bảng VLM vs CV: CV tốt cho số đo / phá vân; VLM có lợi ở bóng vs lỗi (ngữ cảnh) và gợi tên hiện tượng chưa có; VLM kém ở biên mask và nhất quán | ✅ | | — |
| P60 | (241) Hỏi VLM "**vùng này có dấu hiệu gì**", không hỏi "chắc chắn là lỗi gì" | ✅ | Gần Copilot (JSON thuộc tính) | như trên |
| P61 | (243–247) Bắt đầu **Qwen2.5-VL-3B-Instruct lượng tử thấp**; nguồn bên thứ 3 ước Q4 vừa 6 GB nhưng dư ít; **không bắt đầu 7B**; nhường VRAM cho RF; chạy tuần tự / CPU offload nếu cần | 🔎 / 💬 | Model / VRAM chưa đo trong dự án (ALN-050 To Do); GPT tự ghi không phải cam kết | như trên — đo VRAM thật |
| P62 | (249–254) Đo trên máy thật: VRAM / RAM peak · giây / crop · lỗi hết bộ nhớ · ổn định 100–200 crop · đồng thuận người theo video | ✅ | | như trên |
| P63 | (256–291) **Prompt 2 lượt:** lượt 1 mô tả không ép lớp (7 câu: có bất thường? sáng / tối? vân liên tục / phá? hình thái? giống bóng / phản xạ? mức chắc? điều không kết luận được từ RGB) · lượt 2 chọn trong taxonomy đã duyệt (9 nhãn + uncertain), tối đa 3 nhãn + dấu hiệu ủng hộ / phản đối; không tạo box / mask | ✅ | **Ghép** cách Copilot (mô tả) + Grok (chọn lớp + "không chắc") thành 2 lượt — giải mâu thuẫn R31 | như trên — dùng prompt này |
| P64 | (295–300) Đầu vào VLM: crop vùng RF + **crop rộng có sợi lân cận** + ảnh mẫu đã duyệt + ảnh đối chứng bóng / loá / nền; không chỉ crop sát | ✅ | | như trên |
| P65 | (302–306) Tập: 100–150 crop · ≥ 5 video · có video không dùng phát triển prompt · gồm chấm đen / bóng / đổi màu / loá / nền / vài lỗi chính · 2 người xác nhận | ✅ / 💬 | Gần Copilot (100–150) | như trên |
| P66 | (307–318) Chỉ số: accuracy · macro-F1 · precision theo nhãn (bóng, chấm đen) · tỉ lệ uncertain · tỉ lệ gợi ý sai bắt người sửa · **thời gian người tăng / giảm** · VRAM + giây; so CV · VLM · CV + VLM (2 nguồn hiển thị độc lập); VLM tăng accuracy mà người mất thêm 5 giây / crop → chưa chắc có ích | ✅ | D7 công người | như trên |
| P67 | (320–328) Bảng xử lý mâu thuẫn CV ↔ VLM **không bỏ phiếu tự động**: cùng đồng ý → gợi ý · CV bóng / VLM lỗi → CONFLICT_REVIEW · CV phá vân / VLM bóng → hiện bằng chứng, không tự loại · cả 2 thấp → UNCERTAIN · VLM nhãn ngoài taxonomy → OTHER / UNCERTAIN; lưu `cv_evidence · vlm_description · vlm_suggestion · human_final_label` | ✅ | Chi tiết hơn Grok R32 (Grok cho đặc tính thắng khi rõ) | H8 tầng quyết định |
| P68 | (332) **Người chấm thứ 2: nên có** — "khoản đầu tư giá trị nhất trước khi mở rộng detector / VLM"; chỉ Andy tự vẽ tự chấm thì không biết quy chuẩn người khác áp được không | ✅ | 3 / 3 cùng | H4 |
| P69 | (334–340) Lộ trình: **30 vùng** thử v0.1 (Andy + người 2) → 10–15 vùng bất đồng phân xử → **100 vùng** xác nhận v0.2 (2 người mù) → theo dõi 10–20 % dữ liệu mới; 30 vùng chỉ là pilot; ưu tiên Kinectrics cho 100 vùng | ✅ | Lớn hơn Copilot / Grok (30–50) — có vòng v0.2 | H4 |
| P70 | (342–350) Chỉ số đồng thuận: có / không lỗi · **số instance** · IoU box · IoU mask · **Cohen's kappa** (lớp) · **weighted kappa** (mức) · thời gian / vùng | ✅ | | H4 |
| P71 | (352–356) Ngưỡng nội bộ để sửa quy chuẩn: **kappa lớp ≥ 0,70 · kappa mức ≥ 0,60 · median IoU box ≥ 0,70 · đồng thuận số instance ≥ 85 %** | 💬 | GPT ghi "không phải chuẩn ngành"; IoU box 0,70 với vết mảnh có thể khó (QĐ 161) → đọc cùng số instance như GPT dặn | H4 tiêu chí nháp |
| P72 | (357) Không đạt → phân tích bất đồng (định nghĩa · mức · ranh giới · tách / liền), sửa ví dụ rồi chấm lại; không chỉ tăng mẫu | ✅ | | H4 |
| P73 | (360) Không chạy 6 vấn đề thành 6 EXP lớn song song; giải điểm phụ thuộc trước | ✅ / ⚠️ | Hợp lý; khác RPT-046 v0.4–0.5 (nhiều nhánh song song). Phụ thuộc thật: quy chuẩn vẽ (EXP-A) trước các đo cần nhãn người | lịch RPT-046 |
| P74 | (361–388) 4 giai đoạn: **EXP-A** annotation protocol v0.1 → **EXP-B** RF vùng dày + M0–M3 → **EXP-C** Hydro audit → **EXP-D** ranh giới lớp + VLM | ✅ | Khung EXP cụ thể nhất | RPT-046 |
| P75 | (390–400) **D1–D9:** không box cũ làm GT hình học · quy chuẩn = số + ảnh mẫu + mục đích · tách tight box / review ROI / instance · bỏ 0,5 sợi làm luật bắt buộc · kiểm vùng dày trước khi tăng query · Hydro cho detector / ngữ nghĩa, hình học sau audit · lớp con + thuộc tính, cho lớp cha / uncertain · VLM chỉ gợi ý, không tạo GT · có người chấm thứ 2 | ✅ | Phiếu quyết cho Andy (như CONS-066 D1–D9) | §6 đề xuất |
| P76 | (403–410) Mục tiêu không phải box đẹp hơn mà **quy trình 2 người vẽ gần giống, máy hỗ trợ đúng luật, công người / ảnh giảm trên video mới**; EXP-A phải trả lời 4 câu (instance · lỗi vs bóng / loá · box + mức nhất quán · thời gian / số sửa giảm) | ✅ | Đúng chủ trương Andy (QĐ 107 / 119) | EXP-A tiêu chí |
| P77 | (412) GPT đề nghị chuyển D1–D9 thành **đề cương EXP-A v0.1** (giả thuyết · mẫu · phép đo · pass / fail · test) | ✅ | Claude viết được (README EXP DRAFT, QĐ 109 Andy duyệt) | việc tiếp |
**Tổng (77 ý, đếm máy):** ✅ 65 · ✅ / 💬 3 (P15, P32, P65) · ✅ / ⚠️ 2 (P40, P73) · 💬 3 (P6, P19, P71) · 🔎 2 (P45, P49) · 🔎 / ✅ 1 (P52) · 🔎 / 💬 1 (P61) · ❌ 0. **GPT trả lời chặt và chi tiết nhất; không dòng sai; chỗ cần kiểm là 3 tài liệu ngoài + hướng cáp Hydro + VRAM VLM.**

## 3. So sánh — theo câu hỏi phiếu (Copilot + Grok + GPT)
| Câu | Copilot | Grok | GPT | Claude chốt (v0.3, đủ 3 AI) |
|---|---|---|---|---|
| Q1 quy chuẩn vẽ có số | **Không cho số**; cho cách: đơn vị sợi (K8), 2 loại ngưỡng (K10–K12), 3 loại box (K5) | **Số 1 mức:** dài ≥ 0,8–1 sợi + tương phản ≥ 0,30 · mức = tương phản × diện tích, phân vị 33 / 67 % · khe 0,5 theo hướng vết, lệch > 25–30° tách · lề ≤ 0,15–0,25 · vết vỡ mảnh 1 box (R4–R8) | **Số có vùng xám:** dài ≥ 1 sợi · không ngưỡng cứng bề rộng · 0,30 chỉ hỗ trợ, vết sáng đo riêng · dưới ngưỡng = UNCERTAIN · mức riêng theo lớp, lưu nhãn người + số máy · tight_box lề 0 / 0,25 · review_roi lề 1–2 sợi · vết vỡ mảnh theo vết vật lý + `fragment_ids`; **cách tìm ngưỡng: ≥ 100 vùng, 2 người, P–R / ROC theo lớp × cáp, chọn theo công người** (P5–P25) | **Quy chuẩn v0.1 = khung GPT** (instance / candidate / uncertain · tight_box / review_roi · mức theo lớp) + **số nháp: dài ≥ 1 sợi** (2 / 3 AI) · tight lề 0 · review lề 1–2 sợi · 0,30 hỗ trợ cho vết tối, vết sáng đo riêng · 30–50 thẻ mẫu; **ngưỡng thật đặt bằng thí nghiệm ≥ 100 vùng theo cách GPT** |
| Q2 khe 0,5 sợi | không mặc định cho người; đo 2 phân bố khe theo trục vết (K14); luật người ≠ máy (K17) | tạm 0,5 cho người; luật máy v2: khe ≤ 0,5 + lệch < 20–25° + tương phản nối (R11–R13) | **bỏ 0,5 làm luật bắt buộc** cả người lẫn máy; khe ≤ 0,25 nối · 0,25–0,75 xám · > 0,75 tách; **ablation M0–M3** (khe 0,25 / 0,5 / 0,75 · lệch ≤ 15° / 30° · skeleton + tương phản), đo nối nhầm + thao tác, 100–150 vùng (P18–P33) | **3 / 3: khe đo theo trục vết.** Người vẽ theo cấu trúc nhìn thấy (không đo khe bằng mắt); máy: **chạy M0–M3 của GPT** (bao luôn luật v2 Grok ≈ M2 / M3, phân bố khe Copilot là phân tích phụ) |
| Q3 RF vùng dày đặc | ô nhỏ / chồng → phân giải / khoanh vùng → query (K22); Region ≠ Instance Recall (K24) | ô 512 · ô 256–320 ROI dày · tăng query; ≥ 25–40 vùng (R15–R19) | 3 loại lỗi (không proposal · IoU thấp · nhập / chia) · 300 query là giới hạn cấu hình, kiểm số proposal mỗi ô trước · thứ tự 512 → 384 → 256 vùng dày → tăng phân giải → query 450 / 600 + fine-tune → Review ROI + pixel; đổi 1 yếu tố / lượt; **≥ 8 video, 200–300 ROI**, bootstrap theo video (P34–P42) | **Thứ tự GPT** + chỉ số đủ (instance @0,3 / 0,5 · vùng · nhập · chia · giây người); **V0: `num_queries = 300`, EXP-102 ~105–116 box / ảnh → query khó là nguyên nhân chính**; cỡ tập: **đếm video LineVue chưa dùng train trước** — < 8 thì làm pilot (GPT cho phép) |
| Q4 dùng lại Hydro | ảnh / lớp / box / mask / severity / metadata; vẽ lại tập con (K26–K28) | train được · đặc tính chỉ trên mask / pixel · thước không box gốc; vẽ lại 150–200 box (R21–R24) | box + lớp = nhãn ngữ nghĩa / vị trí yếu · mask có điều kiện · **audit 142 mask scratch** · vẽ lại 150–200 mẫu 6 bước, lưu 4 lớp hình học + nguồn · đo người–người, thuật toán–người, boundary F-score (P43–P49) | **Quy trình audit của GPT, cỡ 150–200 (Grok + GPT)**; thêm: AUC scratch Hydro trong BANG_CHINH phụ thuộc chất lượng 142 mask (P47); kiểm Hydro có severity không (K26) + hướng cáp (P49) |
| Q5 crush / abrasion / gouge | 4 loại + type ≠ severity + đặc tính (K30–K33) | đặc tính bề mặt; AUC < 0,75–0,80 → gộp (R25–R27) | **giữ lớp riêng ở dữ liệu, gộp ở tầng quyết định**; lớp cha SURFACE_DAMAGE + thuộc tính + confidence + review_status; 120–180 vùng, LOVO, so 3 cách; **không đặt ngưỡng bằng tối đa AUC** (P13, P50–P57) | **Theo GPT** (không mất thông tin); AUC của Grok chỉ dùng xem có tín hiệu, quyết gộp bằng LOVO + đồng thuận 2 người |
| Q6 VLM + người thứ 2 | VLM mô tả JSON (K35–K39); Kinectrics 30–50 vùng khó (K40) | VLM 2B / 4B chọn lớp hoặc "không chắc"; 50–80 vùng (R29–R33) | **prompt 2 lượt** (mô tả không ép lớp → chọn trong taxonomy + uncertain, ≤ 3 nhãn); Qwen2.5-VL-3B lượng tử, không 7B; 100–150 crop; bảng xử lý mâu thuẫn **không bỏ phiếu tự động**; người thứ 2: 30 → 100 vùng, kappa (P58–P72) | **Prompt 2 lượt GPT** (gộp Copilot + Grok); đo VRAM thật trước; người thứ 2: lộ trình 30 → 100 vùng, tiêu chí nháp kappa lớp ≥ 0,70 · mức ≥ 0,60 · số instance ≥ 85 % |

## 4. Phương án tốt nhất — ý mới so với CONS-066 (chưa có trong RPT-046 v0.5; Claude đề xuất nhận cả 9)
1. **3 đặc tả** Defect / Annotation / Machine (K2, K3, K17, K47) — REF-018 V3 tách 3 phần.
2. **3 loại box** detection / measurement / review (K5) — quy chuẩn vẽ v0.1 + H8+ (d).
3. **Ngưỡng báo cáo khách** ≠ ngưỡng nhìn thấy; "lỗi nhẹ dưới ngưỡng báo cáo" ≠ "không phải lỗi" (K10–K12).
4. **Đo 2 phân bố khe theo trục vết** để đặt luật tách / liền (K14).
5. **Region Recall ≠ Instance Recall** (K24).
6. **Hydro vẽ lại tập con** để định lượng phần nhãn đáng tin (K27).
7. **Gouge / nick**: hốc, rãnh, cạnh sắc; type ≠ severity (K30, K32).
8. **VLM mô tả thuộc tính dạng JSON**, không gọi lớp (K37).
9. **Định nghĩa âm + ảnh âm + chính sách review** mỗi lớp trong Spec DB (K42).
**Thêm từ Grok (v0.2):**
10. **Bộ số khởi đầu cho quy chuẩn vẽ v0.1** (R4–R8) — duy nhất có số; dùng làm nháp để đo đồng thuận, không làm chuẩn.
11. **Luật máy nối mảnh v2**: khe ≤ 0,5 sợi + lệch < 20–25° + tương phản dọc nối không tụt / skeleton liên tục (R13) — thí nghiệm mới thay QĐ 164.
12. **Ô 256–320 px chỉ trên ROI dày** (R18).
13. **Luật gộp lớp bằng AUC** (< 0,75–0,80 → gộp nhóm + mức) cho crush / abrasion / gouge (R25).
14. **VLM chọn lớp có "không chắc"** — nhánh so với VLM mô tả JSON của Copilot (R31) · luật mâu thuẫn VLM ↔ đặc tính (R32).
15. Cỡ mẫu cụ thể: 150–200 box Hydro vẽ lại · 40–60 vùng crush / abrasion / gouge · 50–80 vùng VLM · 15–20 ảnh mẫu quy chuẩn (R24, R27, R31, R35).
**Thêm từ GPT (v0.3):**
16. **4 thí nghiệm EXP-A → D theo phụ thuộc** (P74): **A** annotation protocol v0.1 (đi trước — các đo khác cần nhãn người theo quy chuẩn) → **B** RF vùng dày + nối mảnh M0–M3 → **C** Hydro audit → **D** ranh giới lớp + VLM.
17. **Cách đặt ngưỡng nhìn thấy:** ≥ 100 vùng · 2 người · P–R / ROC theo lớp × cáp · chọn theo công người (P12); **không đặt ngưỡng bằng tối đa AUC** (P13).
18. **Khe có vùng xám** 0,25 / 0,75 sợi + **ablation M0–M3** (P19, P29) — thay một con số.
19. **severity_label (người) + severity_features (máy)** (P17); `fragment_ids` + `NEEDS_INSTANCE_SPLIT_REVIEW` (P22).
20. **3 loại lỗi RF** (không proposal · IoU thấp · nhập / chia) phải báo riêng (P35); kiểm số proposal mỗi ô trước khi tăng query (P37).
21. **Audit 142 mask scratch Hydro** — AUC trong BANG_CHINH phụ thuộc mask này (P47); lưu 4 lớp hình học + nguồn khi vẽ lại (P46).
22. **Lớp cha SURFACE_DAMAGE** + `visual_attributes` + `class_confidence` + `review_status` (P53); gộp ở tầng quyết định, không ở tầng dữ liệu (P50).
23. **VLM prompt 2 lượt** + bảng mâu thuẫn CV ↔ VLM không bỏ phiếu + lưu `cv_evidence · vlm_description · vlm_suggestion · human_final_label` (P63, P67).
24. **Lộ trình người thứ 2:** 30 vùng pilot → 10–15 bất đồng phân xử → 100 vùng xác nhận v0.2 → kiểm 10–20 % dữ liệu mới; kappa / weighted kappa / số instance (P69–P71).
25. **9 quyết định D1–D9** của GPT (P75) — dùng làm phiếu quyết cho Andy.

## 5. Không nhận / sửa — vì sao
| Ý | Vì sao |
|---|---|
| K20 "NMS loại box gần nhau" là giới hạn ở vùng dày | EXP-102: NMS làm mất 0 vết trên pilot / Q4 — **chưa đo vùng dày đặc**, nên giữ làm giả thuyết, không bỏ |
| K41 cặp khó welded vs discoloration | QĐ 220: cặp thực tế là welded vs deposit (overheat); thêm cặp này vào danh sách ca khó, giữ cặp Copilot |
| K45 "deposit / bụi / mốc là nguồn precision thấp" | chưa có số theo lớp — đo trước khi xếp ưu tiên bằng lý do này |
| Grok R1 "không dùng H-c" | Giữ H-c (3 loại box theo mục đích, Copilot K5) — box đo ≠ box xem có bằng chứng (EXP-101 §1) |
| Grok R7 lề 0,15–0,25 sợi | Áp cho box **xem**; box **đo** ôm sát 0 lề — lề ~10 px làm IoU vết mảnh tụt mạnh (QĐ 161) |
| Grok R14 "QĐ 164 làm mất vết dài (EXP-064)" | EXP-064 (vỡ mảnh 62 %) là của RF, có trước bước gộp — chỉ EXP-109 nói về QĐ 164 |
| Grok R19 chỉ đo phủ @0,3 / @tâm | Thêm Instance Recall + thao tác người / vùng (Copilot K24, D7) |
| Grok R25 "gộp lớp nếu AUC < 0,75–0,80" | GPT P13 / P50: AUC xếp hạng, không định ranh giới; quyết gộp ở **tầng quyết định** bằng LOVO + đồng thuận người, giữ lớp riêng ở dữ liệu |
| GPT P40 tập kiểm vùng dày ≥ 8 video độc lập | Đúng phương pháp; **dữ liệu thật** có thể không đủ 8 video chưa dùng train (pilot 11 + Q4 10 chung 9 + E3) → đếm trước, thiếu thì gọi là pilot (GPT tự cho phép) |
| GPT P45 ITU-T F.747.11 · P52 Curtiss-Wright · P61 VRAM Qwen2.5-VL-3B · P49 Hydro cáp ngang | Claude **chưa kiểm** các tài liệu / dữ kiện này → không dùng làm căn cứ cho tới khi kiểm (VRAM: đo thật trên RTX 2060; hướng cáp: xem ảnh Hydro) |
| GPT P71 median IoU box ≥ 0,70 | Với vết mảnh IoU rất nhạy (QĐ 161) → đọc cùng đồng thuận số instance, như GPT dặn |
Không bỏ ý nào vì QĐ cũ (QĐ 275); QĐ 192 (Andy không vẽ CVAT) chỉ đổi **ai vẽ** ở K27, không bỏ ý.

## 6. Việc tiếp theo — đề xuất (chờ Andy)
1. ~~Gửi GPT · Grok~~ **Đủ 3 AI** (Copilot · Grok · GPT).
2. **Andy quyết D1–D9 của GPT** (P75; Copilot + Grok đồng ý nội dung, khác chi tiết số — §3).
3. Claude viết **README EXP-A (annotation protocol v0.1)** theo đề nghị GPT P77 — DRAFT, Andy duyệt mới chạy (QĐ 109); kèm quy chuẩn vẽ v0.1 (số nháp §3 Q1) + 30–50 thẻ mẫu.
4. Cập nhật RPT-046: thêm EXP-A → B → C → D (§4 mục 16) + REF-018 V3 tách 3 đặc tả.
5. Kiểm trước khi dùng: Hydro có severity (K26) · hướng cáp Hydro (P49) · số video LineVue chưa dùng train (P40) · VRAM VLM 3B trên RTX 2060 (P61).

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.3 | 2026-11-13 | + GPT (Andy Tin #1377 / #1378): §2.3 phân tích từng dòng 77 ý (✅ 65 · ❌ 0; 🔎 4 tài liệu / dữ kiện chưa kiểm) · V0 `num_queries = 300` · §3 thêm cột GPT + Claude chốt lại đủ 3 AI · §4 +10 ý (EXP-A → D, cách đặt ngưỡng, khe vùng xám + M0–M3, audit mask, lớp cha, VLM 2 lượt, kappa, D1–D9) · §5 +5 · §6 viết lại |
| v0.2 | 2026-11-13 | + Grok (Andy Tin #1376): §2.2 phân tích từng dòng 38 ý (✅ 18 · ✅/💬 7 · 💬 6 · ⚠️ 2 · ❌ 0) · §3 thêm cột Grok · §4 +6 ý (số khởi đầu Q1 · luật nối mảnh v2 · ô 256–320 · gộp lớp theo AUC · VLM chọn lớp · cỡ mẫu) · §5 +4 chỗ sửa |
| v0.1 | 2026-11-13 | Đợt 1 — Copilot (Andy Tin #1375): phân tích từng dòng 47 ý · đánh giá theo Q1–Q6 · 9 ý mới · 3 chỗ sửa · việc tiếp |
