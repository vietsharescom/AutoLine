# ALN-RPT-014 — Đọc toàn bộ thử nghiệm + báo cáo LineVue_Label (LVL): bài học, bẫy đo lường, và những gì AutoLine áp dụng được
ID: ALN-RPT-014 | Version: v1.1 | Status: DONE | Date: 2026-11-03
Truy vết: SRS-CS-004, SRS-CS-006, SRS-S1-004 · bộ FINAL [ALN-RPT-012](../../BO_CHOT/README.md) / [CONS-040](../../BO_CHOT/ALN-CONS-040_20261102_CONSULTATION_REPORT_TONG_HOP_PIPELINE_MODEL_DATA_GOLD.md) · [ALN-RPT-013](../ALN-RPT-013_20261103_BAO_CAO_GIUA_KY_E1/README.md) · [ALN-EXP-020](../../../../experiments/ALN-EXP-020_20261103_G3_RFDETR_HYDRO_LV/README.md) · QĐ 92 / 100
Owner: Andy Phan | Author: Claude AutoLine | Project: AutoLine (`project_id: autoline`)
Yêu cầu: Andy #836 "đọc toàn bộ báo cáo thử nghiệm và báo cáo đọc có trách nhiệm tập trung và tư duy phân tích. báo cáo cho tôi cần áp dụng được gì trong các thử nghiệm này" (`D:\LineVue_Label\docs\records\reports` + `experiments`)

> 🔒 **QĐ 92:** số LineVue đo trên nhãn v1.5 (GT1 / GT2 / GT3 / VALID / train_fit) ghi **🔒** — chỉ để hiểu bài học, **không** làm thước / căn cứ chọn model. Số Hydro (nhãn chuyên gia) và kết luận **phương pháp** không bị khoá.
> Mức: **V0** = Claude đọc số trong README LVL · **V1** = suy từ nhiều README · **V3** = nhận định của Claude.

## 0. Tóm tắt — 10 điều AutoLine nên áp dụng
| # | Bài học (một dòng) | Căn cứ LVL | AutoLine hiện tại | Áp dụng |
|---|---|---|---|---|
| 1 | **Detector cuối phải train trên nhãn của chính khách**; zero-shot chỉ làm nháp | EXP-010 (Hydro: train 0,65 vs zero-shot 0,07, ×9) · EXP-038 · RPT-028 §9.5 · RPT-036 §0.7 | ✅ đúng bộ FINAL (Stage 2) · EXP-020 xác nhận Hydro zero-shot không sang LineVue | Giữ; ưu tiên đi nhanh tới Stage 1 → nhãn |
| 2 | **Dùng box, không dùng point** để gợi ý SAM 3 (point trên cáp xoắn → tô cả sợi) | EXP-008 / 011 / 025 / 037 (Hydro GPT box mask 0,425 vs point 0,137) | ✅ E1 dùng box | **FID-008:** chỉ box |
| 3 | **Tìm vùng trước (không lớp), gán lớp sau**; hỏi 1 lớp / lượt làm VLM "gật đầu" | EXP-014 / 037 (1 lớp / lượt F1 0,20 vs mở 0,69, Hydro) · RPT-021 | ✅ E1 không lớp | Giữ; pipeline v0 không hỏi theo lớp |
| 4 | **Gọi tên bằng module (ảnh mẫu / RF-DETR) không hơn danh sách lớp cố định** → người chọn từ danh sách | EXP-052 🔒 (top-1 0,427 = RF-DETR tự gọi; top-3 < mốc "3 lớp đông nhất") · EXP-034 (Hydro top-1 0,53 khi vùng đúng) | — chưa có | **Pipeline v0 / CVAT:** danh sách 7 lớp Hydro thứ tự cố định theo tần suất LineVue; không đầu tư module gọi tên lúc này |
| 5 | **Cắt dải cáp là bước tạo khác biệt lớn nhất**; lề phải đủ (sợi lòi) | EXP-021 → 022 (AUROC 0,48 → 0,71, cấp ảnh) · RPT-031 (0 / 254 vết ngoài khung) | ✅ E1 dải + lề 16 px, 0 / 82 box bị cắt | Giữ cho mọi model |
| 6 | **Detector LineVue: ô dải cáp ở độ phân giải gốc, checkpoint cuối** — train cả ảnh 512 px làm vết 13 px còn ~3,5 px | EXP-051 / 056 🔒 (ô dải IoU ≥ 0,3 gấp ~1,8 cả ảnh; best vs cuối lệch ±0,16) | — Stage 2 chưa tới | **Gate 4 (FID-011):** công thức EXP-056 R1-tile làm cấu hình gốc |
| 7 | **Nút thắt detector LineVue là xếp hạng, không phải phát hiện**: ~85–88 % vết đã có nháp khớp nhưng chỉ ~31 % trong top-10 | RPT-033 §B1 🔒 · EXP-062 (DRAFT, chưa chạy) | — | Gate 4: báo recall theo **mọi hạng**, thử xếp hạng lại trước khi train thêm |
| 8 | **Cần bao nhiêu nhãn:** Hydro đạt 0,9 × mức đủ dữ liệu ở ~200 ảnh / lớp (~1.600 khung); 10 lỗi vật lý / lớp chưa đủ; đường học chưa bão hoà | EXP-012 / 013 (Hydro, nhãn chuyên gia — trần) | — | Ước khối lượng Stage 1 trước Gate 4 (F32) — đếm theo **lỗi vật lý**, không theo khung |
| 9 | **Hai nhóm nguồn bổ sung nhau:** bản đồ bất thường bắt lỗi **cấu trúc** (spaced), GPT bắt lỗi **bề mặt** (xước) | EXP-046 / 048 🔒 (spaced: bản đồ + Qwen 0,69 vs GPT 0,03) · EXP-031 (S5 AnomalyCLIP zero-shot, không cần ảnh good) | — chưa dùng bản đồ | **Đề xuất (cần QĐ):** S5 AnomalyCLIP làm nguồn phụ cho spaced / cấu trúc — nhất là **khách mới chưa có nhãn** |
| 10 | **Thước quyết định kết luận** — 5 bẫy đã làm LVL kết luận sai (§3) | CA-044 / 051 / 053 · EXP-030 / 042 · RPT-026 / 033 | ✅ phần lớn đã có (b3 vẽ mù, IoU + tâm, D6 ghi trước) | Thêm 3 luật còn thiếu vào mẫu EXP (§3, cột "Áp dụng") |

## 1. Đã đọc gì và đọc thế nào
- **59 / 59 README thí nghiệm** `D:\LineVue_Label\experiments\LVL-EXP-*`: dòng ID + §0 tóm tắt (mục đích · độ chính xác · ổn chưa · cải thiện) + §5 kết luận + §6 bài học (trích bằng script, đọc từng mục). Một số EXP chỉ có kế hoạch, chưa có số (vd 015, 020 SUPERSEDED, 028, 039, 041, 043, 047, 055, 057–063) — ghi là **kế hoạch**, không dùng làm kết quả; EXP-040 / 051 / 054 có kết quả một phần (đã dùng).
- **41 / 41 báo cáo** `docs/records/reports\LVL-RPT-*`: tiêu đề + tóm tắt; **đọc sâu** RPT-021 (vì sao Qwen + SAM 3 ghép hỏng), RPT-028 (đánh giá tổng GPT + SAM 3), RPT-031 (gỡ ràng buộc Stage 0), RPT-033 (sau EXP-056), RPT-036 (so Hydro ↔ LineVue, chuẩn hoá), RPT-041 (bàn giao).
- Không chạy lại gì; 0 USD.

## 2. Áp dụng theo bước pipeline AutoLine
| Bước | LVL đã chứng minh (căn cứ) | Hệ quả cho AutoLine | Trạng thái |
|---|---|---|---|
| **3 · Chuẩn hoá ảnh** | Tách cáp trước mọi phép so (EXP-021 / 022) · thay nền > crop cho so ảnh (EXP-022 / 023) · đổi màu nền / CLAHE **không** giúp (EXP-023) · chuẩn hoá S1–S5 (xoay, cắt dải + lề, sợi = 48 px, nền xám, metadata cỡ dây) là **đề xuất chưa đo** (RPT-036 §0.5) | Giữ cắt dải + lề; ghi `soi_px` / hệ số vào metadata mọi ảnh (cần cho Gate 4 học chung Hydro + LineVue) | Cắt dải ✅ · metadata cỡ sợi ❌ |
| **5 · Thước đo** | Gold dựng từ đề xuất máy = thước vòng tròn (CA-044, EXP-042: 186 / 188 mask gold = mask máy) · đổi thước đổi kết luận (RPT-026: Qwen 0,19 → 0,42 chỉ nhờ đổi thước) · luật chạm thưởng box to (RPT-033 §B2) · AUROC gộp đo "ảnh thuộc lượt nào" (EXP-030: chỉ biết lượt 0,843) | Pilot T11 vẽ **mù** ✅ · thước IoU + tâm ✅ · **thêm luật:** mọi số định vị kèm **tỉ lệ diện tích box / vết** (chặn box to) | 2 / 3 |
| **6 · Nguồn nháp** | GPT box trên dải cáp phóng là nguồn zero-shot tốt nhất (EXP-038) nhưng "dè dặt": ~⅓ ảnh trả 0 box dù có vết, câu "may need repair" / "not defects" lọc vết nhẹ (RPT-031 §1) · chia đoạn cáp tăng R nhưng FP × 4 (EXP-054 🔒) · Qwen **không** tự tìm được (mọi EXP) nhưng **xếp hạng** được đề xuất có sẵn (EXP-044 / 048) · few-shot nhét ảnh không giúp (EXP-049) | Khớp E1 (prompt là đường đánh đổi P ↔ R). **Không** mở lại Qwen tìm vùng. Bản đồ S5 là ứng viên bổ sung cho spaced (mục 9 §0) | E1 ✅ khép · S5 chưa |
| **7 · SAM 3** | Box chuyên gia → mask: lỗi gọn 0,48–0,70, lỗi dài / mảnh 0,29–0,36 (EXP-003 / 006, Hydro) · SAM 3 **không sửa** được box xấu (EXP-003) · box Qwen cả cáp → mask cả cáp (RPT-021) · chế độ cắt M0–M4 **chưa phân được** vì thiếu mask độc lập → giữ M0 (EXP-042) · multimask không giúp | **FID-008:** box (không point) · M0 mặc định · **lọc box phủ cả dải** trước SAM 3 · cờ mask lớp dài / mảnh để người xem kỹ · đo mask bằng **giờ sửa mask** (E3, X8) vì không có mask độc lập | FID-008 chưa viết |
| **8 · Good enough** | "Cold start đạt" trước đây là **nói quá** — chỉ đạt quy trình (CA-053, RPT-028 §9.7) · good enough = **tiết kiệm công người** (QĐ 117 LVL) · nháp Qwen làm Andy **chậm hơn** vẽ tay (EXP-040, Phase 1B KHÔNG ĐẠT) · đo giờ công (EXP-058) **chưa từng chạy** | E2 / E3 bấm giờ là phép đo **chưa ai làm** → giá trị thật; cổng F26 đúng hướng | Gate 2 đang chuẩn bị ✅ |
| **9 · Stage 1** | kỳ vọng lô đầu: Andy giữ được ~60–75 % nháp, tự vẽ thêm ~¾ vết (RPT-027 🔒, ước từ GT3) · khung video LineVue 75 % cặp liền kề gần trùng (EXP-063, DRAFT) | Chọn ảnh lô theo cụm video (AutoLine đã có luật ≥ 30 khung) ✅ · đếm theo **lỗi vật lý** | ✅ |
| **10 · Stage 2** | Công thức RF-DETR Small (batch 2 × accum 8, lr 1e-4, 15 epoch, ≥ 3 seed) tái lập được (EXP-009 / 010) · ô dải cáp ở độ phân giải gốc (EXP-056) · checkpoint cuối, không best (EXP-056) · long scratch yếu cả trong Hydro (0,18) · train-val không đại diện long scratch (EXP-012 §6) · Hydro dùng thẳng thất bại; **chuẩn hoá + học chung + fine-tune chưa ai thử** (RPT-036 §0.6, thiết kế N0 / N1 / N2) | **FID-011 / Gate 4:** lấy EXP-056 R1-tile làm cấu hình gốc; so **N0 (chỉ LineVue) · N1 (khởi tạo Hydro) · N2 (học chung Hydro + LineVue, cùng chuẩn hoá)** — EXP-020 đã đóng câu "zero-shot", câu "fine-tune" còn mở | Chưa tới |
| **Gọi tên lớp** | GPT / Qwen zero-shot không gọi đúng tên, kể cả có định nghĩa (EXP-018 / 036 / 037) · ảnh mẫu trên Hydro top-1 0,53 khi vùng đúng (EXP-034) nhưng trên LineVue không hơn danh sách cố định (EXP-052 🔒) · 1 lỗi vật lý ra nhiều mã qua các khung → cần bỏ phiếu theo lỗi (EXP-035: 38 % lỗi ra 1 mã) | Người chọn lớp từ danh sách cố định; gom nhãn theo **lỗi vật lý** khi nhiều khung | Thiết kế ALN-133 |

## 3. Năm bẫy đo lường đã làm LVL kết luận sai — và luật chặn ở AutoLine
| Bẫy | Chuyện đã xảy ra ở LVL | Luật AutoLine | Có chưa |
|---|---|---|---|
| **B1 Thước vòng tròn** | GT1 / gold dev dựng từ đề xuất máy → GPT 0,44 lạc quan; mask gold = mask SAM 3 → so chế độ SAM 3 vô nghĩa (CA-044, EXP-042) | Thước vẽ **mù**, ghi nguồn gốc thước (BH-M4 trong mẫu EXP) | ✅ |
| **B2 Luật chấm thưởng box to** | Luật chạm cho R0-full "thắng" nhờ box × 4,6–6,3 diện tích vết; IoU ≥ 0,3 đảo chiều (RPT-033 §B2) | IoU 0,5 + tâm ✅ · **thêm:** báo **tỉ lệ diện tích box / vết** (trung vị) cạnh mọi R ghép tâm | ⚠️ thiếu cột diện tích |
| **B3 Chỉ số đo thứ khác** | AUROC gộp LineVue đo "ảnh thuộc lượt quay nào" (chỉ biết lượt 0,843 > mọi detector — EXP-030) | Cấp ảnh luôn kèm mốc "chỉ biết video" + chỉ số **trong video** | ⚠️ chưa ghi luật (AutoLine chưa dùng AUROC) |
| **B4 Chọn trên tập kiểm** | Dev 50 ảnh dùng ≥ 15 lần (`SPLIT_UNVERIFIED`) · checkpoint best chọn trên VALID lệch ±0,16 | Pilot T11 = khám phá (QĐ 97) ✅ · E2 / E3 ảnh mới khoá sha ✅ · **thêm:** Stage 2 dùng checkpoint **cuối** | ⚠️ ghi vào FID-011 |
| **B5 "Đạt" quy trình ≠ đạt chất lượng** | "Cold start đạt" chỉ là chạy hết ô (CA-053) | QĐ 100: kết quả cuối ĐẠT / KHÔNG ĐẠT / MỘT PHẦN + số ✅ | ✅ |

## 4. Không làm lại (đã thử ở LVL, kết luận rõ)
Qwen tự tìm vùng (EXP-002 / 017 / 036 / 040 / 041) · Qwen prompt kiểu khách tự đặt tên (EXP-018) · point làm gợi ý SAM 3 trên cáp (EXP-008 / 025 / 037) · hỏi 1 lớp / lượt hoặc thêm định nghĩa chữ (EXP-037) · few-shot nhét 1 cặp ảnh vào prompt (EXP-049) · đổi màu nền / CLAHE (EXP-023) · làm sạch kho ảnh good tự động hoặc dùng kho Hydro cho bản đồ (EXP-024 / 046) · lưới bản đồ mịn hơn (EXP-046 C5 / T10) · module gọi tên bằng ảnh mẫu cho LineVue (EXP-052 🔒) · model Hydro chạy thẳng LineVue — kể cả có xoay + chuẩn hoá cỡ (EXP-038 S6 + **ALN-EXP-020**).

## 5. Đề xuất việc cụ thể (chờ Andy — mỗi việc gắn bước / mã)
| # | Việc | Bước / mã | Vì sao (căn cứ) | Chi phí |
|---|---|---|---|---|
| D1 | Viết **FID-008** SAM 3 theo §2 dòng 7: box only · M0 · lọc box phủ cả dải · cờ lớp dài / mảnh · đo bằng giờ sửa mask | Bước 7 · ALN-053 (sửa phụ thuộc) / 133 | EXP-003 / 008 / 025 / 037 / 042 · RPT-021 | 0 USD |
| D2 | Pipeline v0 (ALN-133): **danh sách lớp thứ tự cố định**, không module gọi tên; gom nhãn theo lỗi vật lý | Bước 8 · ALN-133 | EXP-035 / 052 | 0 USD |
| D3 | Thêm 3 luật đo vào mẫu EXP (AIMS E11): tỉ lệ diện tích box / vết · chỉ số trong video khi dùng AUROC · checkpoint cuối | AIMS §13.1 | Bẫy B2 / B3 / B4 | 0 USD |
| D4 | Ghi `soi_px` + hệ số chuẩn hoá vào metadata dải cáp | Bước 3 | RPT-036 S5 — cần cho Gate 4 học chung | 0 USD |
| D5 | FID-011 (ALN-141) dựa EXP-056 R1-tile + thí nghiệm **N0 / N1 / N2** (RPT-036 §5) + báo recall theo hạng | Gate 4 | RPT-033 §B1 · RPT-036 · ALN-EXP-020 | GPU, 0 USD |
| D6 | (Cần QĐ) **S5 AnomalyCLIP** làm nguồn phụ cho lỗi cấu trúc / khách chưa có nhãn — chỉ đo khi có ảnh spaced LineVue | Bước 6 nhánh phụ | EXP-031 / 046 / 048 | GPU |

**Nhận định chung (V3):** LVL đã trả lời gần hết câu "zero-shot làm được gì" — câu trả lời là **nháp một phần**; AutoLine E1 và EXP-020 xác nhận trên thước sạch. Phần **chưa ai đo** và có giá trị nhất bây giờ là: (1) **giờ công người** sửa nháp vs vẽ tay (E2 / E3), (2) **detector train trên nhãn LineVue chuẩn Hydro** (Gate 4), (3) **học chung / khởi tạo Hydro có giúp fine-tune không** (N1 / N2). Mọi nỗ lực tiếp nên dồn vào ba câu này, không quay lại tối ưu zero-shot.

## 6. Vì sao LVL đạt được kết quả trên xước nhỏ LineVue (Andy #837 — phân tích, V0 đọc [LVL-EXP-056](../../../../../LineVue_Label/experiments/LVL-EXP-056_20261025_RFDETR_O_DAI_CAP_2X2/README.md) §4g–§4h)
🔒 RF-DETR R1-tile, checkpoint cuối: long scratch R **0,78** (VALID, luật chạm) · 0,61 (GT3) — N3 GPT cùng VALID 0,32.

| # | Nguyên nhân (xếp theo mức đóng góp) | Bằng chứng | AutoLine hiện có? |
|---|---|---|---|
| N1 | **Học thẳng nhãn vết LineVue, đúng kiểu box mảnh bám sợi** — 2 lớp chính LineVue cũng là 2 lớp nhiều mẫu nhất (85 ảnh / 566 vết: crushed 224 · long_scratch 126) | EXP-056 §4g dòng dữ liệu | ❌ — chưa train trên nhãn LineVue chuẩn Hydro |
| N2 | **Ô dải cáp ở độ phân giải gốc** — train cả ảnh 512 px làm vết 13 px còn ~3,5 px | EXP-051 → 056: bản thử 45 ảnh R0-tile **0,49** vs R0-full **0,08**; IoU ≥ 0,3 ô dải ~1,8 lần cả ảnh | ✅ có khung dải (E1); ❌ chưa có bước train theo ô |
| N3 | **Cùng miền + một phần cùng video** — cùng robot / dây / ánh sáng; 9 / 13 video GT3 có ảnh trong train; khung liền kề gần trùng 75 % | EXP-056 §2.6 · EXP-063 | AutoLine tách video (E2 / E3 ≥ 30 khung, khác video) ✅ |
| N4 | **Thước dễ với vết dài** — luật chạm + top-10; đòi khớp: IoU ≥ 0,3 R **0,31**, IoU ≥ 0,5 **0,19** | EXP-056 §4h (2) | AutoLine IoU 0,5 + tâm ✅ |
| N5 | **Thêm nhãn có giúp, nhỏ** — 45 → 85 ảnh: ô dải IoU ≥ 0,3 0,22 → 0,30 | EXP-056 §4h | — |

**Đọc:** công thức cho xước nhỏ **đã có bằng chứng** (N1 + N2); phần "số đẹp" do N3 / N4. GPT E1 và model Hydro EXP-020 thiếu cả N1 lẫn N2 → xước < 20 px ≈ 0 / 18.

## 7. Thử nghiệm A (đề xuất) — áp đúng công thức LVL lên nhãn LineVue Andy vẽ lại theo chuẩn Hydro (chưa dùng dữ liệu Hydro)
Andy #838: *"autoline andy đã vẽ lại box mới theo chuẩn hydro. nếu áp dụng đúng những gì model và thuật toán đang làm trên linevue thì kết quả thế nào. chưa cần đề cập hydro dataset"*.

### 7.1 Ước tính trước khi chạy (V3 — neo vào mốc LVL)
| Mốc | Dữ liệu train | Kết quả LVL (🔒) |
|---|---|---|
| LVL-EXP-051 | 41 ảnh / 130 vết · cả ảnh 512 px | GT3 F1 ~0,03 · R 0,09 |
| LVL-EXP-056 bản thử | 45 ảnh / 266 vết · ô dải | R chạm 0,49 · IoU ≥ 0,3 0,22 |
| LVL-EXP-056 chính thức | 85 ảnh / 566 vết · ô dải | R chạm 0,52 · IoU ≥ 0,3 0,31 |
| **AutoLine thử nghiệm A** (mỗi fold) | **~20 ảnh / ~65 vết** · ô dải | **ước rất thấp** (giữa EXP-051 và bản thử; IoU ≥ 0,3 có lẽ < 0,15) |
| **AutoLine đường chính** (pilot + E2 + E3 + lô Stage 1) | **~170 ảnh / ~560 vết** (chuẩn Hydro ~3,3 vết / ảnh vs LVL ~6,7) | **kỳ vọng ≥ EXP-056** — không có mold (lớp khó nhất LVL, bỏ mold R +0,10), box vẽ mù có góc xoay |

### 7.2 Kế hoạch thử nghiệm A (README EXP viết sau khi Andy duyệt kế hoạch — mã dự kiến ALN-EXP-021, việc **ALN-147**)
| Mục | Nội dung |
|---|---|
| Câu hỏi | Công thức LVL (RF-DETR Small, ô dải cáp ở độ phân giải gốc) **có học được** nhãn chuẩn Hydro Andy vẽ trên LineVue không — và so GPT E1 trên cùng ảnh |
| Dữ liệu | Pilot T11 khoá b3 (25 ảnh · 82 vết · 8 `bat_dinh` · 15 video) · **5-fold theo video** (seed ghi trước; ~3 video / ~5 ảnh mỗi fold kiểm) · khung dải E1 (`crop_xyxy`, lề 16) |
| Model + công thức | RF-DETR Small, khởi tạo **COCO** (`models/pretrain/rf-detr-small.pth`, đã có) · cấu hình **đúng LVL-EXP-056 R1-tile** (ô dải, batch 2 × accum 8, lr 1e-4, 15 epoch — đọc `config.yaml` LVL khi viết README) · **checkpoint cuối** · nhánh 1 lớp (R0-tile) + nhiều lớp (R1-tile) · 1 seed (thăm dò) |
| Thước | Hàm chấm E1 (IoU 0,5 Hungarian + ghép tâm `center_hit_v0`) + IoU 0,3 + **tỉ lệ diện tích box / vết** + R theo cạnh ngắn (< 20 / 20–40 / > 40 px) + R@10 (để đặt cạnh LVL) · đối chứng GPT v2.2 / mở / v2.3 trên đúng ảnh kiểm mỗi fold |
| Mức mô tả ghi trước (đề xuất — khoá trong README) | **CÓ TÍN HIỆU HỌC**: gộp 5 fold R ghép tâm > GPT v2.2 (0,18) **và** R IoU ≥ 0,3 ≥ 0,15 · **KHÔNG TÍN HIỆU**: R ghép tâm < 0,10 · còn lại **KHÔNG RÕ** |
| Chi phí | 0 USD · 2 nhánh × 5 fold × ~5 phút GPU ≈ 1 giờ (theo EXP-051 ~5 phút / mức) |
| Giá trị | Kiểm sớm **khả năng học** + dựng sẵn **code train theo ô trong AutoLine** (dùng lại cho Gate 4) |
| Rủi ro / cái giá | Pilot đã xem nhiều lần (khám phá, QĐ 97) · 25 ảnh → KTC rất rộng · **pilot hết vai thước sạch** (X4) → Gate 4 phải chấm trên tập mới không chung video · **cần QĐ** |

## 8. Áp dụng bài học LVL cho dữ liệu Hydro trên AutoLine (kế hoạch — làm sau thử nghiệm A / song song khi có GPU rảnh)
| # | Việc | Bài học LVL áp vào | Không làm lại | Mã |
|---|---|---|---|---|
| H1 | **Model nền Hydro trên phép chia AutoLine** (5-fold 114 cụm, `split_hydro_lock` `774c59f3…`): RF-DETR Small 7 lớp, COCO, công thức EXP-010 · **≥ 3 seed · checkpoint cuối** · ngưỡng chọn trên train-val tách theo cụm · chấm fold giữ lại: IoU 0,5 + 0,3 + diện tích + **theo lớp, theo lỗi vật lý** | EXP-010 (công thức tái lập) · EXP-056 (checkpoint cuối) · bẫy B2 / B4 | Không dùng số LVL-EXP-010 làm số AutoLine (phép chia khác) | ALN-051 (sửa phụ thuộc) |
| H2 | **Ô dải ở độ phân giải gốc cho Hydro** — so ô dải vs cả khung trên lớp yếu (long scratch 0,18 · bent 0,00 · crushed 0,55 trong EXP-010) | N2 §6 (EXP-051 → 056) | — | ALN-151 |
| H3 | **Chuẩn hoá chung Hydro + LineVue** (RPT-036 S1–S5: xoay, cắt dải + lề, sợi = 48 px, nền xám, metadata `soi_px`) — điều kiện cho học chung ở Gate 4 | RPT-036 §0.5 · EXP-020 (xoay + ×0,5 sửa "ngoài cáp") | Không chạy lại model Hydro zero-shot trên LineVue (EXP-020 đã đóng) | ALN-149 + ALN-151 |
| H4 | **Đếm và cân bằng theo lỗi vật lý** khi train / chấm Hydro (≤ 3 khung / lỗi khi cân bằng) | EXP-012 / 013 · RPT-036 §0.7 | Không đo lại đường học Hydro (đã có: ~200 ảnh / lớp) | trong H1 |
| H5 | **Spaced strand (lỗi cấu trúc):** RF-DETR train đã 0,63–0,83 → nguồn chính; bản đồ AnomalyCLIP chỉ là nguồn phụ khi chưa có nhãn | EXP-010 / 046 / 048 | Không tối ưu GPT cho spaced (E1 khép) | ALN-145 / 150 |
| H6 | **SAM 3 + gợi ý lớp trên Hydro đã đo đủ** → dùng làm trần / mốc cho FID-008 và M1 | EXP-003 / 006 / 025 / 034 / 035 | Không đo lại SAM 3 / ảnh mẫu trên Hydro | ALN-053 / 133 |
| H7 | **Gate 4 N0 / N1 / N2** (chỉ LineVue · khởi tạo Hydro · học chung cùng chuẩn hoá), tập kiểm LineVue không chung video | RPT-036 §5 · ALN-EXP-020 | — | ALN-141 |

## 9. Kế hoạch tổng Claude đề xuất sau khi đọc LVL (chờ Andy duyệt từng dòng)

**Kế hoạch thử nghiệm chi tiết (Andy #840, ưu tiên Andy trước):** [Andy_Note/ke_hoach_thu_nghiem_sau_LVL.md](../../Andy_Note/ke_hoach_thu_nghiem_sau_LVL.md) · thử nghiệm A = [ALN-EXP-021](../../../../experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/README.md) v0.1 DRAFT.
| Đợt | Việc | Mã | Ai | Chi phí | Cần QĐ? | Điều kiện / cổng |
|---|---|---|---|---|---|---|
| **P0 — ngay, chỉ hồ sơ** | D3 thêm 3 luật đo vào mẫu EXP (diện tích box / vết · chỉ số trong video · checkpoint cuối) | ALN-148 | Claude | 0 | duyệt AIMS | — |
| | D1 viết FID-008 SAM 3 (box only · M0 · lọc box cả dải · cờ lớp dài / mảnh · đo bằng giờ sửa mask) | ALN-053 | Claude → Andy | 0 | duyệt FID | trước E3 |
| | D2 sửa ALN-133: danh sách lớp thứ tự cố định, không module gọi tên, gom theo lỗi vật lý | ALN-133 | Claude | 0 | — | — |
| | D4 ghi `soi_px` + hệ số vào metadata dải cáp | ALN-149 | Claude | 0 | — | — |
| **P1 — Gate 2 (đường chính)** | E2 Andy vẽ tay 10 ảnh bấm giờ → D9 → bước 7 SAM 3 chạy (FID-008) → E3 sửa nháp 20 ảnh bấm giờ → F26 | ALN-135 / 031 / 053 / 133 / 071 | Andy + Claude | ~0,5 USD (E3) | duyệt danh sách E2 / E3 | — |
| **P1' — song song** | **Thử nghiệm A** (§7) — 5-fold theo video trên pilot | ALN-147 | Claude | 0 · ~1 giờ GPU | **QĐ: pilot làm train thăm dò** | sau QĐ |
| **P2 — Stage 1** | Lô Stage 1 (nháp tốt nhất theo E3 + SAM 3 → Andy sửa) tới **~170 ảnh / ~560 vết**, đếm theo lỗi vật lý, đủ long scratch + crushed | ALN-060–062 / 070 | Andy + Claude | GPT ~0,005 USD / ảnh (V2) | — | F26 qua (hoặc Andy quyết vẽ tay) |
| **P3 — Hydro (song song, GPU)** | H1 model nền Hydro 5-fold AutoLine → H2 ô dải vs cả khung → H3 chuẩn hoá chung | ALN-051 / 151 / 149 | Claude | 0 · GPU ~3 seed × 5 fold × ~2–3 giờ (V2, theo EXP-010) | duyệt README; ALN-051 sửa phụ thuộc cũ | — |
| **P4 — Gate 4 · Stage 2** | FID-011 (ALN-141): công thức EXP-056 R1-tile · N0 / N1 / N2 · tập kiểm LineVue mới không chung video · IoU 0,3 / 0,5 + diện tích · recall theo hạng + thử xếp hạng lại | ALN-141 | Claude → Andy | GPU | duyệt FID-011 | đủ nhãn P2 |
| **Tuỳ chọn** | D6 AnomalyCLIP nguồn phụ lỗi cấu trúc / khách chưa có nhãn | ALN-150 | Claude | GPU | **QĐ** | khi có ảnh spaced LineVue |
| **P5 — Gate 5** | nghiệm thu `_09` · licence Hydro (X7) · Andy quyết | ALN-030 / 140 | Andy | — | — | sau P4 |

**Thứ tự ưu tiên đề xuất:** P0 (hôm nay, không tốn gì) → P1 đường chính (E2 có thể bắt đầu ngay) song song P1' nếu Andy cho → P2 → P4; P3 chạy nền khi GPU rảnh.

## 10. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.1 | 2026-11-03 | Andy #837–#839: §6 vì sao LVL đạt trên xước nhỏ (N1–N5) · §7 thử nghiệm A (ước tính + kế hoạch, ALN-147) · §8 áp dụng bài học cho Hydro (H1–H7) · §9 kế hoạch tổng P0–P5 |
| v1.0 | 2026-11-03 | Andy #836: đọc 59 EXP + 41 RPT LVL → 10 bài học áp dụng · theo bước · 5 bẫy đo · danh sách không làm lại · 6 đề xuất D1–D6 |
