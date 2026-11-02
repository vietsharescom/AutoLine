# BẢNG KẾT QUẢ MỌI LẦN TRAIN / CHẠY THỬ — Auto_Label + LineVue_Label + AutoLine · GPT · Qwen · Grounding DINO · DINOv2 · PatchCore · RF-DETR · YOLO · Mask2Former · SAM 2 / 3 · …

| Mục | Giá trị |
|---|---|
| Ngày | 2026-11-02 (phiên 14) — yêu cầu Andy: "bảng kết quả từ các lần train hay chạy thử … chi tiết để nhìn thấy có thể tận dụng kết quả gì" |
| Nguồn số | **AutoLine:** 10 README ALN-EXP.<br>**LVL:** dòng tóm tắt 59 / 59 thí nghiệm + §4 / §5 ~30 thí nghiệm + 10 báo cáo tổng hợp (RPT-011, 019, 021, 024, 026, 027, 028, 032, 033, 034).<br>**Auto_Label:** CAL-RES-016 (bảng so model, sinh tự động từ tệp kết quả), CAL-RES-030, CAL-RES-031, CAL-RES-022, CAL-RPT-010, ~35 CAL-EXP.<br>Thư mục checkpoint / tệp kết quả **đã kiểm tồn tại trên đĩa** ở §C |
| Đợt 2 đã đọc thêm | **LVL:** RPT-002, 008, 009, 015, 017, 029, 031, 034, 035, 036, 039.<br>**Auto_Label:** quét CLAIM_REGISTER theo tên model (OWLv2, DINOv3, WinCLIP, EfficientAD, RT-DETR, SAM 2 / 3 làm mịn, CogVLM) |
| Chưa đọc kỹ | **LVL:** ~20 / 41 báo cáo còn lại — kế hoạch, họp, quản trị, không có kết quả model mới theo tiêu đề; 341 tệp `results/` (chỉ mở khi số mơ hồ); 251 phiếu tư vấn.<br>**Auto_Label:** CLAIM_REGISTER toàn văn; CAL-RES-026; các CAL-EXP về kiểm dữ liệu (007–013, 022, 023, 078, 079); bản Word.<br>**Không có** lượt chấm chất lượng cho DINOv3 / OWLv2 / EfficientAD / RT-DETR trong cả 3 dự án |
| Không làm | Không chạy lại gì. Số LVL là số LVL đã ghi, chưa đo lại ở AutoLine |
| Trạng thái | **v1.0 — bảng chính thức đợt 2** (Andy #705). Tài liệu tham chiếu bằng chứng (bậc 7 trong ALN-RPT-012) — **không phải quyết định**. Khuyến nghị ở §I.4 chờ Andy |

# PHẦN I — BẢNG CHÍNH THỨC (v1.0, 2026-11-02)

> Tổng hợp **3 dự án**: Auto_Label (CAL, 21/09–10/10) · LineVue_Label (LVL, 09–28/10) · AutoLine (ALN, 29/10–02/11). Mọi số có mã nguồn để tra ở Phần II.
> Nhãn mức tin:
> - **Mạnh** — đủ mẫu, nhãn chuyên gia, nhiều seed hoặc KTC.
> - **Vừa** — một seed, hoặc nhãn người không chuyên.
> - **Yếu** — mẫu < 30 ảnh, thước vòng tròn, hoặc số trích từ bài báo.

## I.1 Dữ liệu đã dùng

> ⚠️ **MỌI SỐ LINEVUE CỦA LVL (GT1 / GT2 / GT3 / VALID / train_fit) ĐO TRÊN NHÃN ANDY TỰ DỰNG, TỰ VẼ BOX THEO CHUẨN ANDY (ontology v1.5).**
> - Bộ lớp gồm cả **mold, deposit (nghĩa Andy), discoloration, shadow, other** — không phải 7 lớp chuyên gia Hydro.
> - QĐ 10 (Andy): "linevue làm bị sai do tính mold và shadow" → nhãn v1.5 **sai chuẩn**, không dùng làm bằng chứng chất lượng model.
> - Mold + deposit chiếm 31 % vết train, 41 % VALID, 50 % GT3, nhưng chỉ 3,5 % ở bộ vẽ mù I-gold (LVL-RPT-035). Ngành không coi rêu / mốc / bóng là hư hại.
> - Số LineVue ở bảng dưới chỉ là **tham chiếu thứ tự giữa các nguồn trên cùng thước**, không phải độ chính xác thật.
> - Chỉ **pilot T11 (AutoLine, 25 ảnh)** được vẽ theo **luật 7 lớp Hydro**, nhưng người vẽ vẫn là Andy, không phải chuyên gia.

| Bộ | Loại ảnh | Số lượng | Nhãn | Ai gán | Dùng ở |
|---|---|---|---|---|---|
| **Hydro CableInspect-AD** | Video trong phòng thí nghiệm, nền xanh, cáp ngang, 3 cáp, 1920 × 1080 | **4.798 khung · 3.864 box · 193 lỗi vật lý · 7 lớp + mức** | Box xoay + 644–~900 mask | **Chuyên gia Hydro-Québec** | CAL: train 2.514 khung / 2.418 box · val 579 / 441 / 29 lỗi · test 790 / 769 · LVL: TRAIN v3 3.296 khung · gold v1 289 khung / 494 nhãn · ALN: 5-fold 114 cụm |
| **LineVue (Kinectrics)** | Video robot ngoài trời, cáp dọc, ≥ 3 loại dây, vết nhỏ (cạnh ngắn trung vị 22–44 px) | **2.241 ảnh / 18 nguồn video** (sạch 2.230) | Chỉ thư mục `good` / `anomaly` — **không khớp vết bề mặt** (90 % ảnh "good" có vết) | Khách | — |
| LineVue — **GT1 / GT2** gold_dev (LVL) | như trên | 50 ảnh · GT1 188 vết (crushed 73 · long scratch 56 · spaced 36 · deposit 12 · other 8 · welded 3) · GT2 = GT1 + 59 vết (44 là chấm rất nhỏ) | Box = khung bao mask SAM 3 | **Andy tự dựng, tự chấm, theo chuẩn Andy** (không phải chuẩn Hydro); **dựng từ đề xuất máy** (126 / 188 vết từ bản đồ bất thường, 60 có GPT, Andy tự vẽ 2) | LVL — **thước lạc quan, không phải gold chuyên gia** |
| LineVue — **GT3** (LVL) | như trên | 24 ảnh · 262 box = 254 vết + 7 shadow + 1 unsure; **mold 82** · discoloration 4 · crushed / long scratch / deposit … | Box, ontology **v1.5 của Andy** | **Andy vẽ mù, theo chuẩn Andy**; có lớp **mold, deposit, discoloration, shadow** | LVL — thước độc lập duy nhất **về cách lấy mẫu**, nhưng **sai chuẩn lớp** (QĐ 10) |
| LineVue — VALID / train_fit (LVL) | như trên | VALID 15 ảnh / 172 vết · train 45 → 85 ảnh / 266 → 566 vết (crushed 224 · long scratch 126 · **mold 123** · deposit 50 · welded 21 · **discoloration 13** · other 9) | Box, ontology **v1.5 của Andy** | **Andy tự vẽ theo chuẩn Andy** | LVL-EXP-051 / 056 — train + chấm RF-DETR LineVue |
| LineVue — **pilot T11** (ALN) | như trên, 15 video, không `_09` / `_14` | **25 ảnh · 82 box + 8 bất định** (long scratch 39 · crushed 33 · deposit 9 · welded 1) | Box **7 lớp Hydro** (FID-007), **không mold** (chấm đen không vẽ, QĐ 83) | **Andy vẽ mù theo luật vẽ chuẩn Hydro**, khoá sha — **vẫn là người không chuyên** (QĐ 62) | ALN — thước E1 (nhãn vận hành) |
| `_09` / `_14` | như trên | 194 / 226 ảnh | — | — | Niêm phong (độc lập một phần) |
| Ngoài: transmission-line · Wire Rope · RF100 · ARAZ | ảnh cáp khác | 1.185 · 16.524 (46 % trùng) · … | Box | bên thứ ba | CAL pretrain (+1,54, không đạt) |

## I.2 Bảng chính thức theo model

| Model | Kiểu | Bộ dữ liệu · số lượng | Kết quả tốt nhất | Mức tin | Đánh giá · nhận xét |
|---|---|---|---|---|---|
| **GPT-6 Astra** (API) | zero-shot | Hydro val **579 khung / 441 box** | **F1 72,1 @ IoU 0,3** · 57,3 @ 0,5 · AUROC ảnh 0,922 | **Mạnh** (đủ val, 1 lượt) | Zero-shot tốt nhất từng đo trên Hydro; **= RF-DETR train 44 box / lớp** |
| **GPT-6.1 Sol** (API, AutoLine đang dùng) | zero-shot | Hydro 234 khung · H20 20 khung · LineVue GT1 50 ảnh / **GT3 24 ảnh (nhãn chuẩn Andy, có mold)** · Hydro 236 đơn vị (gọi tên) · LineVue 82 box T11 (gọi tên, luật Hydro) | tìm: 77,7 (Astra 81,7 cùng khung) · H20 0,69 · GT1 **0,44** (lạc quan) · **GT3 ghép tâm R 0,16 · P 0,80** · gọi tên Hydro **0,579** · gọi tên LineVue trùng Andy 54 %, crushed 0 / 33 · polygon mask 0,346 | Vừa | **Precision cao, recall thấp** ("trần mềm" ~2 box / ảnh, 8–9 / 24 ảnh trả 0 box). Nguồn nháp zero-shot tốt nhất cả hai miền nhưng **thiếu vết**. Gọi tên chỉ là gợi ý |
| GPT-5.6 Sol · **GPT-4o** | zero-shot | Hydro 194 / 579 khung | 71,2 · **7,0** | Vừa | 4o không dùng được |
| **Qwen3-VL 2B / 4B** (local) | zero-shot | Hydro gold 289 khung · LineVue 296 / 50 / 24 ảnh | Hydro không lớp F1 **0,49** (2B điểm), theo lớp 0,30–0,33 · LineVue **0,07–0,19** · cấp ảnh gần đoán mò · xếp hạng +0,041 AUROC · 2,0–2,6 s / ảnh | **Mạnh** (nhiều EXP cùng chiều) | **Loại khỏi vai trò tìm vết.** Có thể làm bước xác minh nhẹ, lợi nhỏ |
| Qwen2.5-VL-3B · InternVL3-2B · LLaVA / Phi-4 / MiniCPM / Molmo | zero-shot | Hydro 579 | 22,4 · 3,1 · không chạy được (6 GB) | Vừa | **Loại** |
| **Grounding DINO (+ SAM 2)** | zero-shot | Hydro 26 / 60 / 98 ảnh | F1 2,6; theo ô R 0,37 nhưng P 0,01 | Vừa | **Loại** — box cả ảnh hoặc chìm báo sai |
| **SAM 3 đứng một mình** (prompt chữ) | zero-shot | Hydro 579 | F1 6,1 (1 prompt) | Vừa | **Loại làm bộ tìm** — chỉ dùng cho mask |
| **SAM 3 / SAM 2** từ box | box → mask | Hydro 644 mask (SAM 3) · 101 mask val (SAM 2) | trần từ box chuyên gia: SAM 3 0,28 (spaced)…0,70 (welded) · SAM 2 TB 0,597 · từ box GPT 0,425 ≈ trần 0,483 · **box > điểm** (0,42 vs 0,27) · làm mịn mask Mask2Former: **kém hơn** | **Mạnh** trên Hydro · LineVue **chưa có thước** | Dùng **box** làm prompt; **lỗi dài / mảnh kém** (long scratch 0,32–0,40) |
| **DINOv2** (đặc trưng) | bộ nhớ ảnh / ảnh mẫu | Hydro 26 ảnh (tìm) · **2.452 vùng / 164 lỗi** (gọi tên) · LineVue 296 ảnh (cấp ảnh) · 112 ảnh mẫu (gọi tên LV) | tìm theo ảnh mẫu AP 0,084 · **gọi tên Hydro top-1 0,70 / top-3 0,90** (out-of-fold) · cấp ảnh LineVue AUROC **0,845** · gọi tên LineVue 0,427 | Vừa | **Mạnh ở gọi tên (Hydro) và lọc ảnh nghi lỗi**; yếu ở tìm box |
| **PatchCore / A8 anomaly-first / AnomalyCLIP** | bộ nhớ ảnh tốt / zero-shot | Hydro 98 / 579 · LineVue 296 / 50 / 24 ảnh | Hydro PatchCore AP **0,229**, báo sai ảnh lành 0,007 / ảnh · A8 F1 33,2 · LineVue cấp ảnh 0,76–0,78 · tìm vùng F1 ≤ 0,31 (GT2) · GT3 recall 21–28 % | Vừa | Không cần nhãn → **hợp khách chưa có nhãn**; không phân biệt mold / bẩn với cáp lành; hợp với GPT tăng recall nhưng chưa có cách lọc |
| **RF-DETR Small** 1 lớp | fine-tune (COCO) | Hydro train 2.418 box → val 579 | **83,05 @ 0,3** (đáp án đúng) · 3 seed 82,28 ± 0,38 · **test 68,2** · 768 px +2,41 (44 / lớp) | **Mạnh** | **Detector tốt nhất khi có đủ nhãn cùng miền**; khoảng cách val → test lớn |
| RF-DETR Small **7 lớp** | fine-tune | Hydro (CAL 579 val · LVL gold 289) | CAL tìm 78,5 / đúng lớp **69,0** · LVL **0,641–0,655 có lớp @ 0,3** · bent 0,00 · long scratch 0,18 | **Mạnh** | Lớp yếu: crushed, broken, bent, long scratch |
| RF-DETR Small, **ít nhãn** | fine-tune | Hydro 44 box / lớp (~311 box) | **72,1** (= GPT-6 zero-shot), 3 seed | **Mạnh** | Với ~13 % số nhãn giữ ~89 % F1 |
| RF-DETR học **Hydro → dùng thẳng LineVue** | fine-tune khác miền | LineVue 50 ảnh | **125 / 137 box ngoài cáp → 0 giữ** | Vừa | **Thất bại**; bản có chuẩn hoá chưa ai đo |
| RF-DETR học **trên nhãn LineVue** | fine-tune | 41 ảnh / 130 box · 85 ảnh / 566 vết — **nhãn Andy chuẩn Andy v1.5, có mold 123 / discoloration 13** | 41 ảnh F1 0,03 · 85 ảnh: VALID R 0,52 (luật chạm) / **0,12–0,32 @ IoU 0,3** · GT3 R 0,45–0,52 (chạm) · ~4,5 s / ảnh, 1,3 GB | Vừa (nhãn v1.5, nhiễm `_09`) | Tăng theo số nhãn; **chưa đủ nhãn đúng chuẩn**; box mảnh khó khớp IoU |
| **YOLO11n** | fine-tune | Hydro 579 | 77,6 · 44 / lớp 64,4 | **Mạnh** | Thua RF-DETR ~5 điểm → không chọn |
| **Mask2Former** Swin-T | fine-tune (COCO) | Hydro 433 khung mask → 101 mask val | mask-level F1 **84,7** · IoU đầu–cuối 0,54 · lỗi dài 0,50 · gọi lớp macro **72,5** (RF-DETR 62,8) · làm detector box 65,9 | Vừa–Mạnh | **Mask tốt nhất**; gọi lớp bù RF-DETR; licence checkpoint cần kiểm |
| RF-DETR-Seg | fine-tune | Hydro | F1 74,2 · mask lỗi dài 0,29 | Vừa | Kém Mask2Former |
| Pipeline **RF-DETR → Mask2Former (G1) + SAM 2 dự phòng** | tổ hợp | Hydro val 579 | box F1 79,95 · mask IoU 0,537 · lỗi dài trung vị 0,614 · cờ 3 model bắt mask kém 14 / 14 | **Mạnh** | **Production của CAL** — mẫu tham chiếu cho Stage 2 |
| Nhãn AI + người duyệt kỹ → train | fine-tune | Hydro | **79,7 vs 79,8** nhãn chuyên gia | Vừa (1 seed) | **Nhãn qua công cụ ≈ nhãn chuyên gia** → vòng Stage 1 → 2 có cơ sở |
| CogVLM-17B · WinCLIP · Enhanced-PatchCore | bài báo CableInspect-AD | Hydro (cấp ảnh) | CogVLM F1 0,77 · Enhanced-PatchCore 0,75 | **Yếu** (V1, không chạy lại) | Chỉ tham khảo |
| DINOv3 · OWLv2 · EfficientAD · RT-DETR | — | — | DINOv3 chỉ đo tốc độ (0,49 s / ảnh, 289 MB); còn lại không có lượt chấm | — | **Chưa thử** |

## I.3 Theo khâu — ai tốt nhất ở đâu

| Khâu | Hydro (nhãn chuyên gia) | LineVue (nhãn Andy) | Khoảng trống |
|---|---|---|---|
| **A — tìm vùng, 0 nhãn** | **GPT-6 Astra 72,1** · Qwen 0,30–0,49 · PatchCore AP 0,23 | *(thước = nhãn chuẩn Andy, có mold)* **GPT P 0,80 / R 0,16 trên GT3** · các nguồn GT3 R 21–28 % · Qwen 0,07 | **Recall thấp trên LineVue** — E1 đo lại GPT ×1 / ×2 trên 25 ảnh pilot |
| **A — tìm vùng, có nhãn** | RF-DETR **83,05** (đủ) / 72,1 (44 / lớp) | RF-DETR 85 ảnh v1.5: R 0,12–0,32 @ 0,3 | Nhãn LineVue đúng chuẩn Hydro chưa có |
| **B — gọi tên lớp** | DINOv2-kNN 0,70 (2.452 vùng) · RF-DETR 7 lớp 69,0 · Mask2Former macro 72,5 · GPT 0,579 | GPT trùng Andy 54 % · DINOv2 ảnh mẫu 0,427 | Cặp crushed / broken / welded / long scratch khó ở **mọi** model |
| **G — mask / OBB** | Mask2Former 0,54 · SAM từ box ≤ 0,60 · GPT polygon 0,37 | **Chưa có thước độc lập** | Thước mask / OBB (FID-000 v0.7) |
| **C — cả chuỗi** | RF-DETR → Mask2Former 79,95 / 0,537 | Qwen + SAM 3: F1 0,01 · RF-DETR R1-tile pipeline ~4,5 s / ảnh | Chưa chạy với GPT |
| **T — giờ người** | duyệt mask AI ~60 s / khung (20 khung) | sửa nháp Qwen 20 ảnh ~45 phút ("chậm hơn vẽ tay") | **Chưa có cặp vẽ tay vs sửa nháp** → E2 / E3 |

## I.4 Khuyến nghị bố trí model (RECOMMENDATION — Claude đề xuất, chờ Andy; không thay QĐ 91 / kim chỉ nam)

| Vị trí trong lưu đồ James | Đề xuất | Căn cứ | Điều kiện / việc cần đo |
|---|---|---|---|
| **Cold start — tìm vùng (ô 3), 0 nhãn khách** | **GPT-6.1 Sol, cắt dải cáp** (×1 / ×2); prompt trung tính | Zero-shot tốt nhất ở cả Hydro (72,1, model Astra) và LineVue (P 0,80) | **E1** đo trên 25 ảnh pilot; nếu R < 0,2 và P < 0,5 → không dùng (D6) |
| Tăng recall cold start (tuỳ chọn) | GPT **∪** bản đồ bất thường (DINOv2 / PatchCore) có lọc | GPT thiếu vết (~2 box / ảnh); hợp nguồn tăng R (CAL: 0,28 + 0,37 → 0,50) nhưng P tụt | **Ngoài QĐ 91** — chỉ mở khi E1 cho thấy recall là nút thắt, cần QĐ |
| **Mask / OBB (ô 4)** | **SAM 3 (hoặc SAM 2) với prompt là box**, không dùng điểm | box > điểm; từ box GPT gần trần | Thước mask LineVue chưa có; lỗi dài kém |
| **Gọi tên (gợi ý cho người)** | GPT M1 (đã có, 0,58 Hydro) — **người chốt** | EXP-017 | Ứng viên rẻ: DINOv2-kNN ảnh mẫu (0,70 Hydro) — so cùng 236 đơn vị **ngoài QĐ 91** |
| **Cổng Good enough (ô 5)** | **F26 giờ người** (E2 / E3) | QĐ 57 / 59 / 91 | — |
| **Stage 1 — người sửa** | CVAT + đếm 6 loại thao tác + ghi giờ | CAL: nhãn duyệt kỹ ≈ chuyên gia | Người không chuyên hay giữ báo sai → cờ / bước kiểm |
| **Stage 2 — detector** | **RF-DETR Small** 1 lớp (tìm) ± 7 lớp (gợi ý lớp), train trên **nhãn LineVue đã duyệt** chuẩn Hydro; thử **768 px** | CAL 83,05; LVL tăng theo số nhãn; 768 px +2,41 | Đủ nhãn theo F32; **chuẩn hoá cỡ sợi** (QĐ 14) |
| **Stage 2 — mask + gọi lớp** | **Mask2Former** (G1) + SAM 2 dự phòng + cờ 3 model | Production CAL; macro lớp 72,5 | Cần mask LineVue đã duyệt; licence checkpoint |
| Model nền Hydro (khởi tạo) | Khởi tạo RF-DETR từ checkpoint Hydro (LVL-EXP-010) **chỉ là ứng viên** | Dùng thẳng thất bại; pretrain ngoài +1,5 (không đạt) | Câu hỏi treo T1 (kim chỉ nam); licence CC BY-NC-SA |
| **Không dùng** | Qwen (tìm vết) · Grounding DINO · GPT-4o · VLM nhỏ local · SAM 3 prompt chữ làm bộ tìm · YOLO11n (thua RF-DETR) · CLAHE · copy-paste synthetic · SAHI · xoay augment · ưu tiên lỗi dài kiểu 213-D | Đều âm tính / thua rõ (Phần II) | Không mở lại nếu không có lý do mới |

**Ba điều cần nhớ khi chọn:**
1. **Không so số khác thước** — xem "ĐỌC TRƯỚC" dưới.
2. **Zero-shot chỉ đủ cho cold start.** Mọi bằng chứng đều cho thấy detector học trên **nhãn cùng miền đã duyệt** mới đạt chất lượng làm nháp chính (Hydro 83 so với 72 zero-shot).
3. **Chưa có số giờ người** → chưa thể nói model nào "tiết kiệm công". E2 / E3 quyết định.

---

# PHẦN II — CHI TIẾT TỪNG LƯỢT

## ⚠️ ĐỌC TRƯỚC: các số KHÔNG so trực tiếp được với nhau
1. **Thước khác nhau:**
   - **Hydro:** nhãn chuyên gia (gold hydro_sim 289 khung, hoặc H-gold AutoLine).
   - **LineVue (LVL):** **Andy tự dựng gold, tự vẽ box, tự chấm theo chuẩn Andy (ontology v1.5)**, gồm mold, deposit, discoloration, shadow, other. Đây là nhãn sai chuẩn (QĐ 10), không phải chuyên gia. Có nhiều bản: GT1 / GT2 (50 ảnh, dựng từ đề xuất máy), GT3 (24 ảnh vẽ mù), VALID (15 ảnh).
   - **LineVue (AutoLine T11):** Andy vẽ theo luật 7 lớp Hydro, không mold — vẫn là người không chuyên.
2. **Luật ghép khác nhau:** IoU 0,5 · IoU 0,3 · ghép tâm 1–1 · ghép tâm "chạm" một–nhiều · cấp ảnh (AUROC). Cùng một bộ dự đoán, đổi luật ghép thì số đổi rất mạnh. Ví dụ LVL-EXP-048: Qwen 0,194 → 0,419 chỉ vì đổi cách đếm.
3. **Có lớp hay không lớp:** "F1 có lớp" (phải đúng cả lớp) thấp hơn "F1 không lớp" (chỉ đúng vị trí).
4. **Train hay zero-shot:** RF-DETR luôn là **model có train**. GPT / Qwen / AnomalyCLIP là **zero-shot**. DINOv2 + kNN / PatchCore cần **ảnh mẫu / ảnh tốt** làm bộ nhớ.

---

## A. BẢNG TỔNG — theo bộ dữ liệu × model

Ký hiệu cột "Kiểu":
- **ZS** = zero-shot, không train;
- **FT** = fine-tune có giám sát;
- **MEM** = so với bộ nhớ ảnh tốt / ảnh mẫu, không train mạng;
- **ORA** = dùng box / điểm chuyên gia làm đầu vào (đo trần).

### A0. AUTO_LABEL (CAL, 21/09–10/10) — Hydro CableInspect-AD, nhãn chuyên gia

**Điều kiện chung:**
- Tập **val 579 khung / 441 box / 29 lỗi vật lý**; test 790 khung (đọc 1 lần ngày 28/09).
- Chấm `autolabel.evaluate` (FID-601): ghép Hungarian, **không lớp**, **IoU 0,3** (chính) / 0,5; ngưỡng chọn trên val (lạc quan).
- Ngày 09/10 phát hiện đáp án val sai góc xoay 31 box (CA-112). Chấm lại thì mọi số **+2–3,7 điểm**, thứ tự giữa các model giữ nguyên (CAL-EXP-084).

| # | Nguồn | Model | Kiểu | Dữ liệu | Kết quả chính (F1 box @ IoU 0,3, trừ khi ghi khác) | Ghi chú |
|---|---|---|---|---|---|---|
| C1 | CAL-EXP-001 | **Grounding DINO + SAM 2**, prompt chữ | ZS | 26 ảnh / 35 box | P 9,4 % · R 8,6 % · AP 0,0095; box trung vị rộng **99 % ảnh** | Prompt chữ không khoanh được vết nhỏ |
| C2 | CAL-EXP-002 | **DINOv2-small** tìm theo ảnh mẫu + SAM 2 | MEM | 26 ảnh | P 19,2 % · R 14,3 % · AP 0,084 (IoU 0,5: R 2,9 %) | Cửa sổ cố định |
| C3 | CAL-EXP-003 / 004 | **PatchCore** (đặc trưng DINOv2) | MEM | 26 → **98 ảnh**, 5 bank | AP **0,229 ± 0,014**; P 0,33 · R 0,28; báo sai ảnh lành **0,007 box / ảnh** | Ổn định, ít báo sai, sót ~72 % |
| C4 | CAL-EXP-004 | Grounding DINO theo ô, prompt / lớp | ZS | 98 ảnh | R **0,374** nhưng P **0,011**, ~40 box / ảnh lành; hợp với PatchCore: R 0,50 | Chìm trong báo sai |
| C5 | CAL-RES-016 | **A8 anomaly-first** (DINOv2, bank 100) | MEM | **579** | F1 **33,2** (P 39,6 · R 28,6) · AP 0,190 | Không cần nhãn; ~38 s / ảnh |
| C6 | CAL-RES-016 | **Grounding DINO + SAM 2** (FID-204) | ZS | 26 / 60 ảnh | F1 **2,6**; ~18 box / ảnh lành | Không dùng được |
| C7 | CAL-RES-016 | **SAM 3 đứng một mình**, prompt "broken strand" | ZS | 579 | F1 **6,1** | 1 prompt / 1 lớp |
| C8 | **CAL-EXP-051** | **GPT-6 Astra** (zero-shot, API) | ZS | **579** (đủ val) | F1 **72,1** · AP 64,9 · AUROC ảnh 0,922; IoU 0,5: **57,3** | Chưa chấm lại đáp án đúng góc xoay. Trên 400 khung "dễ" là 80,2 |
| C9 | CAL-EXP-055 | **GPT-6.1 Sol** vs Astra | ZS | 234 khung | 6.1 Sol **77,7** vs Astra 81,7 (−4); GPT-5.6 Sol 71,2 vs 82,2 | **6.1 Sol = model AutoLine đang dùng** |
| C10 | CAL-EXP-053 | **GPT-4o** | ZS | 579 | F1 **7,0** · R 4,5 % | Không dùng được |
| C11 | CAL-EXP-054 | **Qwen2.5-VL-3B** · **InternVL3-2B** (4-bit, local) | ZS | 579 | Qwen2.5-3B **22,4** (báo nhầm 52 % khung sạch) · InternVL3-2B **3,1**; LLaVA / Phi-4 / MiniCPM / Molmo không chạy được | Rất nhạy prompt |
| C12 | CAL-EXP-052 | GPT vẽ **polygon mask** | ZS | 80 khung / 101 mask | mask IoU: Astra 0,366 (gọn 0,494 · **dài 0,170**) · 6.1 Sol 0,346 vs pipeline RF-DETR → Mask2Former 0,472 | GPT kém ở lỗi dài |
| C13 | CAL-RES-016 / 030 / EXP-084 | **RF-DETR Small** 1 lớp, train đủ (2.418 box, 15 epoch) | FT | 579 | **80,6 → 83,05** (đáp án đúng); P 87,9 · R 74,4; **test 68,2** (đáp án cũ) | Mốc production; khoảng cách val → test lớn |
| C14 | CAL-EXP-081 | RF-DETR Small, nhãn đúng góc xoay, **3 seed** | FT | 579 | **82,28 ± 0,38**; Medium 81,64 (không hơn) | Dao động seed + checkpoint ~2,9 điểm (EXP-080) |
| C15 | CAL-EXP-045 / 084 | RF-DETR Small **44 box / lớp** (~311 box) | FT | 579 | **72,1** (đáp án đúng ~74,3), 3 seed | **= GPT-6 zero-shot** với ~13 % số nhãn |
| C16 | CAL-EXP-040 / 059 | RF-DETR **7 lớp** | FT | 579 | tìm lỗi 78,5 · **đúng lớp F1 69,0**; theo lớp: bent 0,95 (1 lỗi) · welded 0,91 · spaced 0,77 · deposit 0,75 · long scratch 0,59 · **crushed 0,51 · broken 0,35** | crushed ↔ broken / welded nhầm nhau |
| C17 | CAL-EXP-014 / 057 / 084 | **YOLO11n** | FT | 579 | 74,0 → **77,6**; 44 box / lớp 64,4 | Kém RF-DETR ~5 điểm |
| C18 | CAL-EXP-033 / 062 / 073 | **Mask2Former** Swin-T (433 khung mask) | FT | 101 mask val | mask-level F1 **84,7**, IoU đầu–cuối 0,541; lỗi dài 0,50 (tự tìm + vẽ); làm detector box **65,9**; gọi lớp macro **72,5** vs RF-DETR 7 lớp 62,8 | Bù RF-DETR theo lớp |
| C19 | CAL-RES-016 | **SAM 2** từ box GT (trần) | ORA | 101 mask val | IoU TB **0,597**; deposit 0,83 · welded 0,79 · broken 0,78 · crushed 0,61 · spaced 0,55 · bent 0,53 · **long scratch 0,32** | — |
| C20 | CAL-RES-030 / EXP-084 | Cải tiến RF-DETR | FT | 44 box / lớp | **768 px +2,41 (ĐẠT)** · pretrain transmission-line +1,54 (không đạt) · synthetic copy-paste −1,4 · CLAHE / xoay / SAHI / ưu tiên lỗi dài: âm tính | Đường học 9 / 23 / 128 lỗi vật lý → 72,6 / 76,1 / 80,6 |
| C21 | CAL-RES-031 | **Nhãn AI + người duyệt kỹ** dùng để train | FT | đủ | **79,7 vs 79,8** nhãn chuyên gia (1 seed); duyệt qua loa −5,5 | Nhãn qua công cụ ≈ nhãn chuyên gia |
| C22 | CAL-RES-031 | **Đo giờ duyệt** (Andy, R003) | — | 20 khung val | **~60 s / khung** duyệt mask AI; gán loại đúng 41 % (R003) – 85 % (R001) | Mẫu nhỏ; người không chuyên nhầm deposit ↔ welded, crushed ↔ broken |

### A1. HYDRO (nhãn chuyên gia)

| # | Thí nghiệm | Model | Kiểu | Khâu | Dữ liệu (số lượng) | Thước | Kết quả chính | Hợp lệ / giới hạn |
|---|---|---|---|---|---|---|---|---|
| H1 | LVL-EXP-001 (11/10) | Qwen3-VL-2B · Qwen2.5-VL-3B | ZS | tìm box theo lớp | G-579 Hydro, 784 khung × 7 lượt | F1 gộp | 2B **30,6** · 2.5-3B 23,1 · (số GPT-6 74,4 là **số cũ dự án khác**, ngưỡng chọn trên gold) | So GPT **không công bằng** |
| H2 | LVL-EXP-002 (12/10) | Qwen3-VL 2B / 4B | ZS | tìm box theo lớp | hydro_sim gold v1 289 khung, 2.023 lượt / model | F1 theo lớp | gộp 2B **33,3** / 4B 30,5; broken / deposit 14–19; lỗi dài / mảnh **0–2** | ≤ 5 nhóm / lớp |
| H3 | LVL-EXP-004 (12/10) | Qwen3-VL 2B / 4B | ZS | tìm **điểm** theo lớp | gold v1 289 khung | R / F1 | R điểm **61,5 / 69,4 %** nhưng F1 26,0 / 21,4 (thừa nhiều); 2B hỏng định dạng 18 % | — |
| H4 | LVL-EXP-014 (16/10) | Qwen3-VL 2B / 4B | ZS | tìm **không lớp** | gold v1 289 khung | P / R / F1 | tốt nhất **2B điểm P 0,66 · R 0,38 · F1 0,49**; hỏi 1 lần chính xác hơn hỏi 7 lần | Không có lớp |
| H5 | LVL-EXP-037 (19/10) | **GPT-6.1-sol** | ZS | tìm box hỏi mở | **H20 = 20 khung / 20 lỗi** (8 có mask) | P / R / F1 · mask mIoU | box **P 0,92 · R 0,55 · F1 0,69**; điểm F1 0,32; box GPT → SAM 3 mIoU **0,425** (trần box chuyên gia 0,483); hỏi 1 lớp / lượt: GPT báo lớp cả khi vắng | **Mẫu rất nhỏ**; 20 khung đã dùng ở EXP-005 / 008 |
| H6 | LVL-EXP-003 / 006 (12–13/10) | **SAM 3** | ORA | box → mask | 644 mask chuyên gia / 454 khung TRAIN v3 | mask IoU | welded **0,70** · broken 0,61–0,62 · deposit 0,60–0,62 · crushed 0,48–0,49 · long scratch 0,36–0,40 · bent 0,36 · spaced **0,28–0,29**; 32 % mask chuyên gia lệch box | Đầu vào là box chuyên gia → đây là trần |
| H7 | LVL-EXP-025 (18/10) | SAM 3 | ORA | điểm hay box | TRAIN (chọn) + gold 289 khung / 9 đơn vị | mIoU | **box 0,420 > điểm 0,271** | KTC rộng (9 đơn vị) |
| H8 | LVL-EXP-005 (13/10) | Qwen 2B / 4B → SAM 3 | ZS | nháp + **đếm thao tác sửa** | 20 khung DEV (15 lỗi + 5 sạch) | thao tác | 2B: 143 nháp → **xoá 133**, sửa 5, thêm 10; 4B: 114 → xoá 106; **0 nháp giữ nguyên**; ~6–8 thao tác / khung so với ~1 khi vẽ mới | Đếm tự động, chưa đo giờ thật |
| H9 | LVL-EXP-008 / 011 (13/10) | Qwen điểm → SAM 3 | ZS | cả chuỗi | 20 khung DEV · gold 289 khung | F1 theo lớp | F1 ≤ 0,25 ở 6 / 7 lớp; chỉ welded (4B điểm) 0,79 dùng được; SAM 3 từ điểm tô cả sợi | — |
| H10 | LVL-EXP-007 (13/10) | **RF-DETR** NANO | FT | chạy thử khô | 48 khung TRAIN | kỹ thuật | 15,7 s / epoch, VRAM 2,6 GB | Không đo chất lượng |
| H11 | **LVL-EXP-010** (13/10) | **RF-DETR Small** (khởi tạo **COCO**) + Mask2Former | FT | box 7 lớp + mask | train **3.296 khung** TRAIN v3 → chấm **gold 289 khung**, 3 seed | **F1 @ IoU 0,3** | **có lớp 0,641 / 0,648 / 0,655** (P 0,73–0,81 · R 0,54–0,57); không lớp 0,70; theo lớp: welded 0,89 · spaced 0,83 · broken 0,75 · deposit 0,62 · crushed 0,55 · **long scratch 0,18 · bent 0,00** | Trong miền Hydro; licence "chỉ nội bộ" |
| H12 | LVL-EXP-012 (16/10) | RF-DETR Small | FT | đường học theo ảnh | 2.162 khung train, 10 → 200 ảnh / lớp | F1 có lớp | 10 ảnh / lớp ~0,31 → **200 ảnh / lớp 0,66–0,68** (đạt 0,9 × EXP-010 ở ~1.600 khung); spaced đủ ở ~100 ảnh | Chưa bão hoà |
| H13 | LVL-EXP-013 (18/10) | RF-DETR Small | FT | đường học theo số lỗi | như H12, 1 / 2 / 5 / 10 lỗi / lớp | F1 có lớp | 10 lỗi / lớp → 0,60–0,63; welded / deposit / long scratch ≥ 0,7 từ ~5 lỗi; crushed ~0,35; **bent 0** | Ít lỗi bent |
| H14 | LVL-EXP-009 (13/10) | checkpoint Auto_Label (RF-DETR) | FT (dự án khác) | mốc | 44 khung sạch / 7 lỗi vật lý | F1 không lớp | box **0,64** (P 0,72 · R 0,58); điểm 0,56; mask 0,35 | Chỉ 7 lỗi vật lý → mô tả |
| H15 | LVL-EXP-034 (18/10) | **DINOv2-small** + kNN | MEM | **gọi tên** trên vùng chuyên gia | TRAIN v3 **2.452 vùng / 164 lỗi vật lý**, 5-fold theo lỗi | top-1 / top-3 | **K = tất cả: top-1 0,70 / top-3 0,90**; K = 5: 0,53 / 0,82; mốc đoán 0,14; yếu deposit / bent / crushed (0,52–0,57) | Out-of-fold; khác tập với H16 |
| H16 | **ALN-EXP-017** (01/11) | **GPT-6.1-sol** | ZS (có card định nghĩa) | **gọi tên** trên box chuyên gia | **236 đơn vị / 193 nhóm / 226 khung**, 3 lượt, 1.416 lượt gọi, 8,07 USD | top-1 macro 7 lớp | **M1 chọn thẳng 0,579** (chưa xem 0,577 · đã xem 0,598) · M2 thuộc tính **0,252 → FAIL**; M1 theo lớp: spaced 68 / 81 · long scratch 22 / 24 · welded 11 / 17 · deposit 23 / 39 · broken 18 / 31 · crushed 10 / 29 · **bent 2 / 15** | Đăng ký trước, KTC theo cụm — **tin được nhất về gọi tên** |
| H17 | ALN-EXP-016 (01/11) | đo hình học | — | chuẩn lớp | 3.864 box / 193 nhóm | — | 1 sợi ≈ 35–37 px; cỡ box **không** suy ra mức S1 (light 1 / 91) | Chỉ mô tả |
| H18 | ALN-EXP-018 B2 (02/11) | RF-DETR Small | FT | đo tốc độ | dataset V0, 1 epoch | — | 1.108 s / epoch, VRAM 4,6 GB | **Không phải kết quả chất lượng**; kế hoạch bị bác |

### A2. LINEVUE (nhãn Andy hoặc nhãn thư mục khách — không phải chuyên gia)

| # | Thí nghiệm | Model | Kiểu | Khâu | Dữ liệu (số lượng) | Thước | Kết quả chính | Hợp lệ / giới hạn |
|---|---|---|---|---|---|---|---|---|
| L1 | LVL-EXP-017 (17/10) | Qwen3-VL 2B / 4B | ZS | ảnh có lỗi? | `train_dev` **296 ảnh** (157 lỗi / 139 tốt) | cấp ảnh, nhãn khách | điểm 2B P 0,67 / R 0,61, báo nhầm 33 % ảnh tốt; **box 2B báo lỗi 99 % ảnh tốt** | Nhãn thư mục khách sai (7 / 10 "good" có lỗi — RPT-010) |
| L2 | LVL-EXP-018 (17/10) | Qwen 2B / 4B | ZS | prompt kiểu khách + tự đặt tên | 296 ảnh | Youden | prompt khách **0,05**; hỏi mở 0,12; tên lặp từ gợi ý | Không dùng được |
| L3 | LVL-EXP-021 / 022 / 023 / 024 (17/10) | Qwen "mắt" + kNN ảnh tốt · Qwen + SAM 3 tách cáp | MEM | ảnh có lỗi? | 296 ảnh; bộ nhớ 586 ảnh tốt; **mask cáp 882 / 882 ảnh** | AUROC | cả ảnh **0,48** (đoán mò) → tách cáp + thay nền **0,71**; Qwen đặt tên "normal" 100 % | Có **mask dải cáp 882 ảnh** dùng lại được |
| L4 | LVL-EXP-030 / 031 / 032 (18/10) | **DINOv2** · **PatchCore** · **AnomalyCLIP** · Qwen-kNN | MEM / ZS | ảnh có lỗi? (trong lượt) | 296 ảnh; bộ nhớ 526 ảnh tốt | AUROC trong lượt | **DINOv2 cả khung 0,845** · PatchCore 0,778 · AnomalyCLIP 0,757 · Qwen-kNN 0,612 | Cấp ảnh; AUROC gộp đo "lượt nào" nhiều hơn đo lỗi (EXP-030) |
| L5 | LVL-EXP-036 (19/10) | Qwen3-VL-4B + SAM 3 | ZS | tìm + đặt tên | 20 ảnh | xem bằng mắt | báo lỗi **20 / 20**; 11 / 20 box = cả đoạn cáp; 6 / 20 trên bu-lông | KHÔNG ĐẠT |
| L6 | LVL-EXP-037 (19/10) | **GPT-6.1-sol** | ZS | tìm box hỏi mở | **L50** (25 lỗi / 25 tốt) | cấp ảnh | bắt **16 / 25** ảnh lỗi, báo nhầm 7 / 25; mọi box trên cáp; tên giống nhau ở ảnh lỗi / tốt | ~5 USD |
| L7 | **LVL-EXP-038** (19/10) | GPT · Qwen 4B · DINOv2 / PatchCore / AnomalyCLIP · **RF-DETR Hydro (S6)** · Mask2Former Hydro (S7) | ZS / MEM / FT-Hydro | tìm vết | **Gold LineVue v1: 50 ảnh / 188 vết** (Andy xác minh) | F1 mức vết | **GPT cắt cáp ×2 0,44** (P 0,77 · R 0,31) · GPT nguyên khung 0,26 · Qwen 4B **0,07** · điểm ≤ 0,04 · **RF-DETR Hydro: 125 / 137 box ngoài cáp → 0 giữ** · Mask2Former Hydro 208 / 250 ngoài cáp | Thước = nhãn Andy (có other / mold); chỉ 5 ảnh Good. **Thước GT1 dựng từ chính đề xuất máy:** 126 / 188 vết chỉ từ bản đồ bất thường, **60 có GPT**, Andy tự vẽ 2, Qwen 0 → **số GPT 0,44 lạc quan** (LVL-RPT-024, 026) |
| L8 | LVL-EXP-046 / 048 / 049 / 050 (23–24/10) | bản đồ bất thường S3–S5 · GPT S2 · Qwen xếp hạng | MEM / ZS | tìm vùng + xếp hạng | gold_dev 50 ảnh (GT2) | F1 GT2 | AnomalyCLIP **0,305**; GPT S2 **0,416**; Qwen bỏ phiếu 0,419 (bỏ chấm nhỏ 0,202); bản đồ cũ + Qwen xếp hạng **0,423**; recall spaced: bản đồ + Qwen 0,694, GPT 0,028 | Thước GT2 nhạy với "vết nhỏ" (CA-046) |
| L9 | LVL-EXP-040 (20/10) | Qwen 4B + SAM 3 + CVAT | ZS | **cả chuỗi ô 1–10** | gold 50 ảnh + lô 20 ảnh | F1 @ IoU 0,5 | **0,010** nguyên khung · 0,013 cắt ×2 (chấm lại theo thước EXP-038: 0,09 → 0,15 sau lọc, LVL-RPT-021); 65–96 % nháp là box cả ảnh; Andy dừng: "nháp làm tốn thời gian hơn vẽ tay"; **task 35: 20 ảnh sửa nháp ~45 phút** (LVL-RPT-027) | Không có mốc vẽ tay để so; "×2" của Qwen thực ra chỉ ×1,6 (giới hạn `max_pixels`) |
| L10 | LVL-EXP-042 (23/10) | SAM 3 chế độ cắt M0–M4 | ORA | mask | 50 ảnh, 188 box | mIoU | M0 0,80 … nhưng **186 / 188 mask "gold" do chính SAM 3 sinh** | **Thước vòng tròn → CHƯA KẾT LUẬN** |
| L11 | LVL-EXP-051 (24/10) | **RF-DETR Small** (COCO) | FT LineVue | 1 lớp `defect` | **41 ảnh / 130 box** (nhãn Andy task 39 + s1b002), L50 / L100 | F1 @ IoU 0,3 | **GT3 F1 0,023 / 0,029**; gold_dev 0,111 / 0,018; **kém** nháp bản đồ (0,064 / 0,358) | Quá ít nhãn; IoU 0,3 không hợp box mảnh |
| L11b | LVL-RPT-026 / 028 / 032 | GPT S2 · Qwen bỏ phiếu · bản đồ + Qwen | ZS / MEM | tìm vết theo nhiều thước | GT1 (50 ảnh) · **GT2 = GT1 + 59 vết** · **GT3 = 24 ảnh vẽ mù (thước độc lập)** | F1 | GT1 → GT2: GPT 0,441 → 0,416 · **Qwen 0,194 → 0,419** (do thêm chấm nhỏ; bỏ chấm nhỏ → 0,202) · **GT3: các nguồn chỉ tìm 21–28 % vết**; **GPT có "trần mềm" ~2 box / ảnh** bất kể số vết | **Thước quyết định kết quả**; GT3 là thước LineVue độc lập duy nhất (nhãn v1.5, lẫn mold) |
| L12 | LVL-EXP-053 (25/10) | 4 nguồn nháp + DINOv2 gọi tên | ZS / MEM | Stage 0 trọn vòng | **GT3 24 ảnh / 262 box** | ghép tâm · F1 @ 0,5 | nguồn tốt nhất **recall 0,23** [0,17; 0,30]; F1 @ 0,5 ≤ 0,12 mọi nguồn; gọi tên top-1 0,48 / top-3 0,80; **đúng chỗ + đúng tên 8 %**; Andy: "quá yếu" | — |
| L13 | LVL-EXP-052 (27/10) | DINOv2-small + logistic (ảnh mẫu) | MEM | gọi tên trên box RF-DETR | ảnh mẫu 112 ảnh / 847 box · VALID 15 ảnh / 172 vết | top-1 / top-3 | **top-1 0,427** / top-3 0,83; mốc "3 lớp đông nhất" top-3 0,97 → INCONCLUSIVE | Nhãn v1.5 |
| L14 | **LVL-EXP-056** (25–27/10) | **RF-DETR Small** (COCO) 2 × 2 | FT LineVue | tìm vết | lượt chính thức train **85 ảnh / 12 video / 566 vết** (crushed 224 · long scratch 126 · **mold 123** · deposit 50 · welded 21 …, nhãn v1.5); VALID 15 ảnh / 172 vết; GT3 24 ảnh | R / P @ K 10, **luật chạm** (tâm trong box) | **VALID R 0,52 / P 0,59–0,60** (N3 0,29 / 0,48); **GT3 R 0,45–0,52 / P 0,48–0,55**; bỏ mold → R 0,62. **Đòi khớp vết IoU ≥ 0,3: R chỉ 0,12–0,32** (R1-tile 0,32). Thêm nhãn 45 → 85 ảnh: luật chạm 0,08 → 0,52, nhưng IoU 0,3 chỉ +0,08…+0,10 | **Nhãn v1.5 sai chuẩn (QĐ 10), lẫn mold; 3 ảnh `_09` trong train; số 0,52 là luật lỏng** |
| L15 | ALN T11 / RPT-010 (02/11) | **GPT-6.1-sol** | ZS | gọi tên trên box Andy | **25 ảnh / 82 box** (không `_09` / `_14`) | trùng nhãn Andy | trùng **44 / 82** (ép 7 lớp) · 42 / 82 (cho `not_defect`); **crushed 0 / 33** (→ long scratch); 2,19 USD | Kiểm vận hành, không phải độ đúng |
| L16 | ALN-EXP-011 (31/10) | che phần tĩnh + tương quan pha | — | thu gọn khung | LineVue + đối chứng Hydro | T1 | **KHÔNG ĐẠT** | — |

### A3. AUTOLINE (ALN, 29/10–02/11) — toàn bộ lượt đã chạy

Một số dòng đã có ở A1 / A2 (H16–H18, L15–L16); gom lại đây cho đủ.

| # | Thí nghiệm | Model / phương pháp | Kiểu | Dữ liệu | Kết quả thực tế | Trạng thái / tệp kiểm |
|---|---|---|---|---|---|---|
| N1 | ALN-EXP-000 (29/10) | thống kê EDA | — | Hydro 4.798 khung · LineVue 2.241 ảnh | cỡ sợi Hydro 36–38 px, LineVue 72–78 px (khoảng LVL); cụm vết theo video; `_09` 11 cụm, `_14` 8 cụm | DONE · `runs/ALN-EXP-000/` |
| N2 | ALN-EXP-003 (30/10) | **Qwen3-VL 2B** fp16 / **4B** nf4 — tốc độ, VRAM | ZS | 40 ảnh (Hydro + LineVue) | 2B: 40 / 40 parse ở 589k / 1,016M pixel, **2,0–2,6 s / ảnh**, VRAM còn trống thấp nhất 107–219 MiB (sát trần); 1,327M cắt 2 ảnh · **4B: INVALID RUN** (crash mã 139 lúc nạp) | APPROVED, chưa đạt B2 · `results/tong_hop.csv` |
| N3 | ALN-EXP-010 (29/10) | gom nhóm vết | — | Hydro 3.864 box | **193 nhóm vết / 114 cụm** | DONE |
| N4 | ALN-EXP-011 (31/10) | thu gọn khung: che phần tĩnh + tương quan pha | — | LineVue + đối chứng Hydro | **KHÔNG ĐẠT** — T1 347 px ngoài 380–480; T3 18,6 % | DONE · `runs/ALN-EXP-011/run-20261031t185116z-1aaae1/` |
| N5 | ALN-EXP-012 (30/10) | chia Hydro phương án B | — | 193 nhóm | 5-fold theo cụm, đệm ±15 khung, khoá sha `774c59f3…` | DONE |
| N6 | ALN-EXP-013 (30/10) | vùng cáp / gần trùng / thước | — | Hydro | **KHÔNG ĐẠT** (N1 1,83 % > 1 %); thước lộ ở 26,7 % ảnh | DONE |
| N7 | ALN-EXP-016 (01/11) | đo chuẩn lớp từ box chuyên gia | — | 3.864 box / 193 nhóm | 1 sợi ≈ 12,1–12,6 % bề ngang cáp (≈ 35–37 px, CV ≤ 3,5 %); cỡ box **không** suy ra mức S1 (light 1 / 91); 2 cặp lớp có ≥ 10 nhóm đi cùng | DONE · `runs/ALN-EXP-016/run-*` |
| N8 | **ALN-EXP-017 (01/11)** | **GPT-6.1-sol gọi tên** trên box chuyên gia: M1 chọn thẳng vs M2 12 thuộc tính + luật | ZS (có card định nghĩa) | 236 đơn vị / 193 nhóm / 226 khung · 1.416 lượt gọi · **8,07 USD** | M1 **0,579** (chưa xem 0,577 · đã xem 0,598) · M2 **0,252 → FAIL** (Δ −0,327 [−0,394; −0,260]); M1: spaced 68 / 81 · long scratch 22 / 24 · welded 11 / 17 · deposit 23 / 39 · broken 18 / 31 · crushed 10 / 29 · **bent 2 / 15**; nhất quán 3 lượt 87 % | DONE · `runs/ALN-EXP-017/chinh/ket_qua.json` |
| N9 | ALN-EXP-018 B1 (02/11) | dựng ô 512 từ ảnh Hydro gốc | — | 3.864 box | V0: rơi **394 / 3.560 box** (long scratch 36,4 %, spaced 13,8 %) → v2: **rơi 1**, 9.552 ô | Kế hoạch **bị Andy bác** · `runs/S1/dataset*/INFO.json` |
| N10 | ALN-EXP-018 B2 (02/11) | **RF-DETR Small** 1 epoch (đo tốc độ) | FT | dataset V0 | **1.108 s / epoch**, VRAM đỉnh 4.578 MB | Không phải số chất lượng · `runs/S1/models/thu_do_toc_do/` |
| N11 | **T11 / ALN-RPT-010 (02/11)** | Andy vẽ mù + **GPT-6.1-sol gọi tên** trên box Andy | ZS | **25 ảnh LineVue** (15 video, không `_09` / `_14`) · 82 box + 8 bất định | Andy: long scratch 39 · crushed 33 · deposit 9 · welded 1; **không có broken / bent / spaced**; 0 / 25 vướng cờ; cạnh ngắn trung vị **27,8 px**; 7 / 10 ảnh "good" của khách có lỗi · GPT trùng Andy **44 / 82** (ép 7 lớp) · 42 / 82 (cho `not_defect`); **crushed 0 / 33**; 2,19 USD | APPROVED · `runs/ALN-044/` (khoá `1354d48b…`) |
| N12 | ALN-RPT-011 (02/11) | chuẩn hoá ảnh Hydro (tách vùng cáp, tô nền xám) | — | 4.798 ảnh | **4.798 / 4.798 PASS**: T3a / T3b / T7 / T8 / T9 ĐẠT; T2c 62 box ĐẠT (Andy xác nhận); broken strand chỉ 92,4 % tâm box trong vùng giữ; T2d / T6 / T5 / T4 deep chưa | DRAFT · `ket_qua.json` |
| N13 | T8 (01/11) | CVAT round-trip bộ lớp | — | project 9 / task 48 | cấu hình nhãn đọc lại khớp manifest, 7 / 7 lớp | Done · `runs/ALN-043/t8/ket_qua.json` |

**Tổng AutoLine:**
- **Số chất lượng model duy nhất:** GPT gọi tên (N8 trên Hydro, N11 trên LineVue).
- **Chưa có:** số "tìm vết" nào (khâu A); số mask / OBB nào; số giờ người nào.
- **Chi phí API đã tiêu:** 8,07 + 2,19 ≈ **10,3 USD**.

### A4. Chưa chạy / chỉ kế hoạch (không có số)
- **LVL:** EXP-015 · 028 · 039 · 041 · 043 · 054 (một phần có mốc) · 055 · 057 · 058 (**đo giờ 30 ảnh — chưa chạy**) · 059 (vòng Stage 1 / 2) · 060 (test bàn giao) · 061 (Qwen vs GPT benchmark) · 062 · 063.
- **AutoLine:** EXP-015 · EXP-018 (bị bác) · EXP-003 Qwen 4B (crash, INVALID).

---

## B. NHÌN THEO MODEL — chứng minh được gì

| Model | Hydro | LineVue | Kết luận được phép |
|---|---|---|---|
| **GPT (6 Astra / 6.1 Sol)** | **CAL: Astra F1 72,1 trên đủ 579 khung** (= RF-DETR 44 box / lớp); 6.1 Sol thấp hơn Astra ~4 điểm · LVL: 6.1 Sol F1 0,69 (20 khung) · gọi tên 0,58 (236 đơn vị) · polygon mask kém ở lỗi dài | F1 0,44 cắt ×2 **trên thước GT1 dựng một phần từ chính GPT** (lạc quan) · GT2 0,416 · trần mềm ~2 box / ảnh · **GT3 độc lập: R 0,16 · P 0,80** · gọi tên trùng Andy 54 %, crushed 0 / 33 | **Nguồn zero-shot tìm vùng tốt nhất ở cả hai miền**; trên Hydro gần ngang detector có ít nhãn; gọi tên chỉ làm gợi ý |
| **Qwen3-VL 2B / 4B · Qwen2.5-VL-3B · InternVL3-2B** | Qwen3 F1 0,30–0,49 (không lớp tốt hơn) · CAL: Qwen2.5-3B 22,4 · InternVL3-2B 3,1 | 0,07–0,19 (13 cấu hình); gần đoán mò; báo lỗi mọi ảnh | **Loại khỏi vai trò tìm vết**; xếp hạng / xác minh chỉ lợi nhỏ (+0,041 AUROC) |
| **Grounding DINO (+ SAM 2)** | CAL: F1 2,6 · P 9,4 / R 8,6 (26 ảnh) · theo ô R 0,37 nhưng P 0,01 | — | **Loại**: box cả ảnh hoặc chìm báo sai |
| **GPT-4o** | CAL: F1 7,0 | — | **Loại** |
| **RF-DETR (COCO → fine-tune)** | CAL: **1 lớp 83,05** (val, IoU 0,3; test 68,2) · 7 lớp tìm 78,5 / đúng lớp 69,0 · 44 box / lớp 72,1 · LVL: **0,64–0,66 có lớp @ 0,3** với 3.296 khung; đường học tăng tới 200 ảnh / lớp | học trên LineVue: 41 ảnh → F1 0,03 (IoU 0,3) · 85 ảnh → R 0,52 (luật chạm) / **R 0,12–0,32 (IoU 0,3)**; học Hydro dùng thẳng → **0 giữ** | **Mạnh khi có đủ nhãn cùng miền** (Hydro 3.296 khung); trên LineVue với ≤ 85 ảnh nhãn lỗi chuẩn **chưa mạnh**; chuyển miền thẳng thất bại |
| **SAM 3** | trần từ box chuyên gia 0,28–0,70; box > điểm | chưa có thước độc lập | Chỉ hình học; lỗi dài / mảnh kém |
| **DINOv2** | gọi tên kNN top-1 **0,70** (2.452 vùng, out-of-fold) | ảnh có lỗi AUROC **0,845**; gọi tên trên box LineVue 0,427 | **Gọi tên trên Hydro có thể ngang hoặc hơn GPT** (khác tập — cần đo cùng tập) · bản đồ bất thường cấp ảnh tốt |
| **PatchCore / AnomalyCLIP / A8 anomaly-first** | CAL: PatchCore AP 0,229, báo sai ảnh lành 0,007 / ảnh · A8 F1 33,2 | AUROC 0,78 / 0,76 cấp ảnh; tìm vùng F1 ≤ 0,31; không phân biệt mold / deposit với cáp lành | Hợp lọc ảnh nghi lỗi / khách chưa có nhãn, không đủ làm box |
| **YOLO11n** | CAL: 77,6 (kém RF-DETR ~5) | — | RF-DETR thắng |
| **Mask2Former** | CAL: mask tốt nhất (IoU 0,54; lỗi dài 0,50); gọi lớp macro 72,5 > RF-DETR 62,8 | — | Ứng viên mask + gọi lớp cho Stage 2 |
| **SAM 2** | CAL: trần từ box GT 0,597; long scratch 0,32 | — | Như SAM 3 |

---

## C. TẬN DỤNG ĐƯỢC GÌ (đã kiểm tồn tại trên đĩa)

| # | Tài sản | Đường dẫn (V0) | Dùng cho | Lưu ý |
|---|---|---|---|---|
| T1 | **Mask / khung dải cáp LineVue 882 ảnh** (Qwen + SAM 3) | `D:\LineVue_Label\data\clean\LineVue_v1_cable\cable_map_full.csv` | **E1 cắt dải ×1 / ×2** — phủ 13 / 25 ảnh pilot; 12 ảnh còn lại chạy cùng cách (QĐ 91 D4) | Chỉ đọc LVL → chép theo QĐ 170 + ghi SO_KE_THUA |
| T2 | **Mã GPT cắt cáp ×2** + 50 phản hồi GPT | `D:\LineVue_Label\experiments\LVL-EXP-038…\exp038.py` · `runs\LVL-EXP-038\gpt_crop.jsonl` | Khuôn cho E1 (prompt A-box, quy đổi toạ độ) | Prompt E1 phải theo F05 (trung tính) |
| T3 | **RF-DETR Hydro 3 seed** (F1 0,64–0,66) | `D:\LineVue_Label\runs\LVL-EXP-010\full\box_s0..s2\` | Ứng viên pretrain Stage 2 / phép thử chuyển giao **sau** E1–E3 (T1 ALN-RPT-012) | Licence "chỉ nội bộ"; dùng thẳng đã thất bại |
| T4 | **RF-DETR LineVue (baseline A)** | `D:\AutoLine\models\baseline_a_lvl_exp056\R0-full · R1-tile` | Tham chiếu cấu hình train Stage 2 (công thức: batch 2 × accum 8, lr 1e-4, ô dải cáp) | Nhãn v1.5 + nhiễm `_09` → **không dùng làm số** (QĐ 29) |
| T5 | **Đường học Hydro** | LVL-EXP-012 / 013 | Ước số nhãn cần cho Stage 2 (F32): ~5–10 lỗi / lớp cho lớp gọn, ~200 ảnh / lớp để bão hoà | Trên Hydro; LineVue cần đo lại |
| T6 | **Embedding DINOv2 Hydro 2.452 vùng + dự đoán out-of-fold** | `D:\LineVue_Label\runs\LVL-EXP-034\embeddings.npy · oof_predictions.npz` | Nhánh nghiên cứu khâu B (gọi tên): so DINOv2-kNN vs GPT M1 **trên cùng 236 đơn vị N1** — rẻ, 0 USD | Phải ánh xạ lại về đơn vị AutoLine; không dùng vùng gold |
| T7 | **Kết quả N1 (GPT gọi tên 1.416 lượt)** | `D:\AutoLine\runs\ALN-EXP-017\chinh\ket_qua.json · goi_ten.jsonl` | Mốc khâu B; nhãn gợi ý M1 cho nháp E3 (D8) | — |
| T8 | **Pilot 25 ảnh LineVue + nhãn Andy khoá** | `runs\ALN-044\pilot\danh_sach.json` · `runs\ALN-044\cvat\vong1_khoa_20261102_b2.json` | **Thước E1-LV** | Nhãn vận hành, 1 người |
| T9 | **Ảnh tốt LineVue làm bộ nhớ + bản đồ DINOv2 / PatchCore** | `D:\LineVue_Label\runs\LVL-EXP-031\` | Lọc ảnh nghi lỗi để chọn ảnh E2 / E3 hoặc lô Stage 1 (F31) — **chưa có trong kế hoạch** | Mở mới phải có QĐ |
| T10 | **Số thao tác sửa nháp** | LVL-EXP-005 | Cảnh báo cho E3: nháp nhiều box thừa → xoá chiếm phần lớn công; E3 phải đếm riêng "xoá" | — |
| T11 | Công thức + mã train RF-DETR trên ô dải cáp | LVL-EXP-056 · AutoLine `scripts/s1_stage0.py` (phần `dataset`) | Stage 2 sau này | `s1_stage0.py` chưa có suy luận / chấm |

## D. Những điều bảng này cho thấy (INFERENCE — để Andy cân nhắc, chưa phải quyết định)
1. **Trên LineVue, mọi nguồn zero-shot đều ≤ F1 0,44.**
   - RF-DETR học trên nhãn LineVue có R 0,52 nhưng theo **luật chạm lỏng**; đòi khớp vết (IoU 0,3) chỉ còn 0,12–0,32, trên nhãn v1.5 lẫn mold.
   - Tức là **chưa có nguồn nào trên LineVue đủ tốt theo thước chặt**.
2. **Số nhãn quyết định RF-DETR:**
   - Hydro: 10 → 200 ảnh / lớp cho F1 0,31 → 0,68.
   - LineVue: 41 → 85 ảnh tăng mạnh theo luật lỏng, nhưng ít theo IoU 0,3.
   - Mục tiêu của Stage 1 là **thu nhãn đúng chuẩn nhanh nhất**; E2 / E3 đo đúng việc đó.
3. **Gọi tên:** DINOv2-kNN trên Hydro (0,70) có thể tốt hơn GPT M1 (0,58), nhưng hai số **đo trên tập khác nhau**. So trên cùng 236 đơn vị là phép đo rẻ (T6). Hiện **ngoài phạm vi QĐ 91**; muốn làm phải có QĐ.
4. **Lớp khó lặp lại ở mọi model:** bent, long scratch, crushed (RF-DETR 0,00 / 0,18 / 0,55; GPT bent 2 / 15, crushed 10 / 29; SAM 3 mask kém với lỗi dài / mảnh). Đây là giới hạn của lớp, không riêng một model.
5. **Chưa ai đo giờ người** (LVL-EXP-058 chưa chạy; LVL-040 dừng không ghi phút). E2 / E3 là khoảng trống lớn nhất.
6. **Trên Hydro, GPT zero-shot gần bằng detector ít nhãn** (CAL: GPT-6 72,1 = RF-DETR 44 box / lớp 72,1; RF-DETR đủ nhãn 83,05). Đây là bằng chứng mạnh nhất cho nhánh nghiên cứu A (VLM cold start). Lưu ý: 6.1 Sol thấp hơn Astra ~4 điểm.
7. **Trên LineVue, số GPT trên GT1 / GT2 lạc quan** (dựng một phần từ đề xuất GPT). **Trên thước độc lập GT3 (24 ảnh vẽ mù), GPT ghép tâm 1–1: R 0,16 · P 0,80** (LVL-EXP-053 / 054, nhãn v1.5 lẫn mold); 8–9 / 24 ảnh GPT trả 0 box. → **E1 trên 25 ảnh pilot** (chuẩn 7 lớp Hydro, không mold) là phép đo độc lập thứ hai, có cắt ×1 / ×2 và prompt F05. *(Đính chính bản trước đã ghi "GPT chưa đo trên GT3".)*
8. **Số đo giờ cũ** (chỉ dấu, không phải bằng chứng):
   - CAL R003: duyệt mask AI ~60 s / khung (Hydro, 20 khung).
   - LVL-EXP-040: sửa nháp Qwen 20 ảnh ~45 phút, Andy đánh giá "chậm hơn vẽ tay" nhưng không có mốc vẽ tay.
   - LVL-EXP-005: sửa nháp Qwen ~6–8 lần thao tác vẽ mới.
   - **Chưa bao giờ có cặp vẽ tay / sửa nháp đo cùng điều kiện** → E2 / E3.
9. **Nhãn AI + người duyệt kỹ train ra model ngang nhãn chuyên gia** (CAL 79,7 vs 79,8) → hướng Stage 1 → Stage 2 có cơ sở. Người không chuyên lại hay giữ báo sai và gán loại kém.
10. **Đính chính tài liệu phiên 14:** audit.md, audit_v2.md, audit_v3_consolidated.md, ALN-RPT-012 ghi "RF-DETR học LineVue R 0,52" và "45 → 85 ảnh: 0,08 → 0,52" **mà không ghi đó là luật chạm lỏng**. Theo IoU 0,3 là R 0,12–0,32. RF-DETR Hydro F1 0,64–0,66 là **@ IoU 0,3** trên gold hydro_sim 289 khung. Cần sửa RPT-012 §4.2 trước khi duyệt.
