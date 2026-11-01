# ALN-REF-013 — Bối cảnh dự án AutoLine cho người / AI tư vấn
ID: ALN-REF-013 | Version: v1.1 | Status: DONE | Date: 2026-11-01
Nguồn: Claude soạn từ hồ sơ AutoLine (PROJECT_STATUS, SRS, `configs/pipeline_map.yaml`, `data/DATASET_TABLE.md`, ALN-CONS-025 §1.2) — phiên 8, hàng đợi #324 | Độ tin cậy: V0 cho số AutoLine · V2 cho số dự án trước (LVL, chưa đo lại) | Thẻ: tư vấn, bối cảnh
Dự án: AutoLine (project_id: autoline)

<!-- Thay cho D:\LineVue_Label\docs\records\consultations\CONS_CONTEXT_LINEVUE.md v1.2 (2026-10-26, dự án LVL — đã cũ: ontology v1.5 có mold / other).
     Cập nhật khi số liệu / quyết định lớn đổi: tăng version + ghi lịch sử. Tệp này CHỈ chứa dữ kiện — không ghi hướng nội bộ đang nghiêng (tránh dẫn dắt AI, ALN-CONS-026 §3a). -->

> **Cách dùng (Andy):** mở phiên mới với một AI → dán **toàn bộ tệp này một lần** → rồi mới dán **phiếu hỏi** (mục 1 của `ALN-CONS-NNN_…_REQUEST.md`) hoặc FID / README cần phản biện. Trong cùng phiên chỉ dán phần mới.
> **Gửi người tư vấn:** bạn không đọc được kho mã. Mọi thông tin cần thiết nằm dưới đây; các mã EXP / QĐ / FID / SRS là để chúng tôi truy lại, bạn không cần mở. Mức chắc chắn: **V0** = đã đo / đã kiểm trên tệp thật · **V1** = suy từ số đã đo · **V2** = số của dự án trước, chưa đo lại ở dự án này · **V3** = ước lượng.

## 1. Dự án là gì
**AutoLine** = pipeline **tự gán nhãn ảnh lỗi dây cáp điện cao thế** có AI hỗ trợ, theo đề bài 3 slide của trưởng dự án (James). Mỗi vết lỗi cần **box + mask + OBB + tên lớp**; **người duyệt cuối** trong CVAT.
- Khách đầu tiên: **LineVue** — ảnh kiểm tra cáp điện trên không (ảnh hiện trường).
- **Chuẩn nhãn = chuyên gia Hydro-Québec** (dataset công khai CableInspect-AD): **7 lớp**, không có lớp `other`.
- AutoLine làm mới thay dự án trước **LineVue_Label (LVL, đóng băng 2026-10-28)**. LVL thất bại chủ yếu vì nhãn LineVue vẽ **sai chuẩn** (có lớp `mold`, `other`, cách vẽ riêng) → AutoLine làm lại với **một chuẩn duy nhất = Hydro**. Code LVL chỉ chép chọn lọc, kết quả LVL phải đo lại.
- Mục tiêu sản phẩm: **giảm giờ người gán nhãn**, không phải tối đa F1 của một model.

## 2. Đề bài — 3 slide James (nguyên văn ô, đánh số J01–J21)
**Slide 1 — Cold start (một lần / lớp / dự án):** J01 *Define class* (type, anchors, prompts) → J02 *Build gold set* (people label a small set; **it is never trained on**) → J03 *VLM finds items* (boxes or points; **Qwen locally; GPT only if data is public**) → J04 *SAM 3 makes masks* (box prompt → mask → OBB) → J05 **Good enough?** (score the drafts on the gold set) → J06 YES: VLM + SAM 3 draft, people check and adjust · J07 NO: people label from scratch in CVAT → J08 go to labeling loop.
**Slide 2 — Labeling loop:** Stage 1 (chưa có model): J09 next batch → J10 VLM finds items → J11 SAM 3 masks → J12 people verify in CVAT → J13 *Enough labels to train? e.g. [ ] images* (NO → lô tiếp). Stage 2: J14 train model v1 on all verified labels → J15 model drafts boxes and masks → J16 people verify → J17 *Retrain due? N new labels* → J18 retrain, **kept if better on the gold set**.
**Slide 3 — Phase 1:** J19 GPT thử ~50 ảnh LineVue, xem bằng mắt · J20 Qwen chạy tại chỗ, benchmark, **so box với model độc quyền** · J21 pipeline một người dùng + vòng tự gán nhãn + hạ tầng.
- Slide **không** ghi ngưỡng "good enough", số ảnh "[ ]", N retrain → dự án phải tự đặt và ghi trước.
- Slide ghi "Client data is never pooled" — dự án **lệch có chủ đích** (QĐ 4): được gộp Hydro + LineVue + dataset ngoài để train **model nền**, có điều kiện (mục 5).

## 3. Ràng buộc
- **Một người** (chủ dự án, không phải chuyên gia cáp) vừa vẽ vừa duyệt. Không có chuyên gia Hydro trong dự án.
- Máy: Windows 11 + **GPU 6 GB** (RTX 2060). RF-DETR Small train được trên GPU này (VRAM 2,6–4,6 GB); Qwen3-VL-4B chạy NF4 (V2).
- GPT (API) chỉ dùng cho dữ liệu công khai; **ngoại lệ LineVue** (khách cho phép gửi ảnh ra ngoài, QĐ 171). Khách khác có thể không cho → nhánh chạy tại chỗ (Qwen) phải tự đứng được. Ngân sách GPT nhỏ (vài USD / thí nghiệm).
- Model / dữ liệu đã duyệt licence để dùng và giao khách: Hydro, LineVue, SAM 3 … (bảng quyền SRS-DATA-015, QĐ 8).
- Đầu vào thật của một khách mới (QĐ 19): vài chục → vài trăm ảnh **không nhãn** + mô tả công ty / ngành / dữ liệu + một câu yêu cầu kiểu prompt. Khách không rành dataset; kỹ thuật do dự án quyết.

## 4. Dữ liệu (V0 — kho AutoLine: 9 bộ · 32.617 tệp · 15,6 GB, mỗi bộ có manifest sha256)
| Bộ | Nội dung | Dùng làm |
|---|---|---|
| **Hydro CableInspect-AD** | 3 cáp · 4.798 khung (2.639 có box) · **3.864 box** · **193 nhóm vết** (một vết vật lý qua nhiều khung) · 114 cụm khung chung · phông xanh, cáp ngang to, có thước đo trong ảnh · box theo lớp: broken 580 · welded 288 · bent 163 · long scratch 515 · crushed 399 · spaced 1.309 · deposit 610 · mọi box có **mức** (light / important…) | chuẩn lớp + gold chính + train (theo fold) |
| **LineVue** (khách) | 2.241 ảnh 1920 × 1080 trích từ video (thư mục khách: 1.250 "anomaly" · 991 "good") · cáp dọc / nghiêng, nền rừng / đất / giá kim loại · **vết rất mảnh: trung vị rộng 13–19 px** · 70,7 % cặp khung liền kề gần như trùng | **chưa có nhãn theo chuẩn Hydro** — nhãn cũ v1.5 (có `mold`) **không dùng** (QĐ 10, 12) |
| 6 bộ ngoài (DS-005, DS-006, OVERHEAT_CERT, Wire Rope, araz, kinectrics) | ảnh cáp / đường dây / ống từ nguồn công khai | tham chiếu; muốn train phải **vẽ lại theo chuẩn Hydro**; kinectrics chỉ để đánh giá |
- Cờ "good" / "anomaly" của khách **không đáng tin**: 82–88 % ảnh "good" có vết thật khi người xem kỹ → không dùng làm nhãn.
- Phân bố lớp LineVue (ước từ nhãn cũ, V2) khác Hydro: crushed ~39 % · long scratch ~30 % · spaced ~19 % · deposit ~6 % · broken / welded / bent ~2 %. Hydro: spaced 35 % · deposit 18 % …

## 5. Bộ lớp + luật dữ liệu đã khoá
- **7 lớp = nhãn gốc chuyên gia Hydro:** `broken strand` · `welded strand` · `bent strand` · `long scratch` · `crushed` · `spaced strand` · `deposit` (QĐ 2, 18). **Không có `other`**: vết ngoài 7 lớp (discoloration, shadow, corrosion, mold…) không vẽ.
- Mỗi box có **mức** theo bảng S1 của bài báo Hydro; train theo **lớp**, không tách mức (mức đổi giữa các khung của cùng vết). **Lưu ý:** Hydro không công bố định nghĩa lớp — bảng S1 chỉ định nghĩa **mức**; chuyên gia gán lớp theo hình dạng. Chính chuyên gia Hydro cần ≥ 4 người, lặp 5 lần mới thống nhất luật gán.
- Bộ lớp là tệp có phiên bản + sha, máy kiểm (validator) — đã code + test.
- **Gold không bao giờ train**, không làm ảnh mẫu (anchor). Gold Hydro: cả 193 nhóm chia **5-fold theo cụm vết** (không cắt nhóm, có vùng đệm khung kề), **không giữ holdout Hydro**; phép chia khoá bằng hash (QĐ 25, 26). **LineVue / khách mới (QĐ 57): không vẽ gold, không vẽ lại.** Nhãn = model nền Hydro (+ GPT) đề xuất → người duyệt (không chuyên, không có chuyên gia) kiểm / sửa. Nghiệm thu AutoLine một lần: ~10 ảnh của video cách ly `_09` chấm điểm mù rồi kiểm đề xuất; `_14` giữ làm holdout bàn giao chạy một lần.
- Chặn rò bằng code: video gold không vào train, tên tệp không vào prompt, ảnh mẫu không lấy từ fold đang chấm / video gold.
- **Gộp dữ liệu để train model nền:** được, khi đủ điều kiện (ghi nguồn, licence, nhãn LineVue = đề xuất model Hydro đã được người kiểm theo chuẩn Hydro (QĐ 57), đã chuẩn hoá ảnh, gold không bao giờ vào) — SRS-DATA-013.
- Chuẩn hoá ảnh trước khi train / đưa VLM: tách vùng cáp, bỏ thước, tô nền (Hydro) · LineVue: tìm dải cáp (Qwen → SAM 3 mask). Cỡ sợi chuẩn hoá tạm ≈ 75 px, chốt bằng thí nghiệm.

## 6. Thước đo + cổng (hợp đồng chỉ số FID-000 v0.6, đã duyệt)
- Số chính: ghép box **IoU 0,5**; báo tổng + theo lớp + theo video; KTC 95 % bootstrap theo nhóm / cụm.
- Hai tầng đánh giá: **kỹ thuật** (P / R / F1 theo lớp) + **quy trình** (giờ người).
- Lớp có **dưới ~30 vết** trong bộ kiểm → "chưa đủ để kết luận", không làm cổng (QĐ 11).
- **Cổng chọn nguồn nháp** (SRS-S1-003, S1-004 v3.4 — QĐ 57): model nền Hydro được làm nháp ngay; cổng "Good enough?" đo trên **lô sửa đầu** của khách (% box giữ / xoá / thêm, % đổi lớp, phút / ảnh) so mốc vẽ tay nhỏ; luật thắng ghi trước: **giờ −20 %** + số box người phải thêm dưới mức chốt; chênh nhỏ → INCONCLUSIVE; không qua → người tự gán.
- Mốc so sánh chính = model **chưa từng train trên LineVue** (zero-shot) — QĐ 29.
- Cấu hình / ngưỡng **khoá trước khi chấm**; không chọn cấu hình trên gold.

## 7. Pipeline — 12 bước theo lưu đồ James (QĐ 54) + trạng thái
| # | Bước | Ô James | Trạng thái (2026-11-01) |
|---|---|---|---|
| 0 | Kho dữ liệu + manifest | thêm | **xong** |
| 1 | EDA | thêm | **xong** |
| 2 | Define class: type · anchors · prompts | J01 | **ĐANG LÀM** — bộ lớp có code; khai báo lớp (class card + prompt) đang thiết kế, chờ tư vấn |
| 3 | Chuẩn hoá ảnh | thêm | thiết kế duyệt, chưa code |
| 4 | Thu gọn khung LineVue | thêm | chưa (lần thử đo trên cả ảnh không đạt, làm lại theo dải cáp) |
| 5 | Build gold set (+ chia, khoá, chặn rò) | J02 | Hydro **xong**; LineVue: nghiệm thu ~10 ảnh (QĐ 57), chưa làm |
| 6 | VLM finds items | J03, J19, J20 | chưa (chỉ có số dự án trước) |
| 7 | SAM 3: box → mask → OBB | J04 | chưa |
| 8 | Good enough? | J05–J08 | chưa |
| 9 | Stage 1: lô → nháp → người sửa CVAT → đủ nhãn? | J09–J13 | chưa |
| 10 | Stage 2: train → model nháp → sửa → retrain, giữ khi tốt hơn trên gold | J14–J18 | chưa |
| 11 | Pipeline một người dùng + bàn giao | J21 | chưa |
Đã có code nền: đo (geometry, masks, score, stats), bảo vệ (manifest, provenance, prep, run_exp), bộ chặn rò, bộ lớp — 590 test tự động xanh.

## 8. Kết quả đã có — từ dự án trước LVL, cùng dữ liệu (V2, chưa đo lại ở AutoLine)
| Mảng | Kết quả chính |
|---|---|
| GPT tìm vùng, Hydro | 1 lớp "defect", prompt cố định: **F1 72 %** (P 84 / R 63) — ngang RF-DETR train 44 box / lớp; RF-DETR train đủ: F1 80,6 % |
| GPT tìm vùng, LineVue | nguyên khung F1 0,26 (R 0,15) → **cắt dải cáp + phóng ×2: F1 0,44** (P 0,77 / R 0,31) · ~2 box / ảnh dù ảnh có ~10 vết; 1/3 ảnh trả 0 box · câu tự hạn chế trong prompt làm mất lớp nhẹ |
| GPT gọi tên | prompt mở: tên tự do hợp lý nhưng **không nhất quán** ("abrasion", "gouge", "scraping"…); hỏi từng lớp: "đồng ý giả" (trả "có" ở 50 % lượt hỏi lớp vắng); thêm định nghĩa lớp bằng chữ không sửa được F1 |
| Qwen3-VL 2B / 4B (local) | tự tìm vùng F1 0,01–0,19; hợp **xác minh** vùng có sẵn (AUROC 0,78) hơn tìm |
| Gọi tên bằng ảnh mẫu (DINOv2 + kNN / logistic) | Hydro top-1 0,53–0,70 · LineVue tập tách video top-3 **thấp hơn** mốc "luôn gợi 3 lớp đông nhất" |
| Cả chuỗi tìm + gọi tên, LineVue | **đúng chỗ + đúng tên 8 %**; 77 % vết mất ở bước **tìm vùng** |
| RF-DETR 7 lớp train trên Hydro (cùng miền) | box F1 có lớp 0,64–0,66 · theo lớp: welded 0,89 · spaced 0,83 · broken 0,75 · deposit 0,62 · crushed 0,55 · **long scratch 0,18 · bent 0,00** |
| RF-DETR trên LineVue (nhãn cũ sai chuẩn) | ô 512 px dọc dải cáp, 45–85 ảnh: R@10 ~0,52 — **có rò video** ở tập chấm, nhãn có `mold` → chỉ tham chiếu |
| **Hydro → LineVue** | **chưa có số nào** |
| Người vẽ gold vs chuyên gia | chủ dự án làm bài kiểm 20 box Hydro: khớp lớp **11 / 20** (2 lần) |

## 9. Quyết định lớn còn hiệu lực (không cần bàn lại trừ khi thấy sai rõ — nêu bằng chứng)
Chuẩn = chuyên gia Hydro, 7 lớp, không `other` (QĐ 2, 10, 18) · nhãn LineVue cũ v1.5 không dùng (QĐ 10, 12) · **không có chuyên gia; khách mới chỉ đưa ảnh + prompt; model nền Hydro (+ GPT) đề xuất, người duyệt chỉ kiểm / sửa; không vẽ lại, không vẽ gold theo khách; cổng = lô sửa đầu; nghiệm thu AutoLine một lần ~10 ảnh (QĐ 57)** · được gộp dữ liệu train model nền có điều kiện (QĐ 4) · pipeline giữ khung 3 slide, zero-shot chạy thật ở cold start, nguồn nháp phải qua cổng (QĐ 5) · gold Hydro 5-fold theo cụm, không holdout Hydro; gold khách là holdout (QĐ 25) · lớp < ~30 vết không làm cổng (QĐ 11) · mốc chính = zero-shot (QĐ 29) · không sửa kết quả mong đợi của test để test xanh (QĐ 42) · CVAT riêng cho AutoLine (QĐ 13) · báo cáo / hình gửi ra ngoài viết tiếng Anh (QĐ 21).

## 10. Đang làm (2026-11-01)
- Bước 2 (J01 Define class): thiết kế **cách khai báo lớp** (class card, prompt, ảnh mẫu) và **cách ra tên 1 trong 7 lớp nhất quán** từ VLM.
- Tư vấn: đã qua vòng 1, vòng 2 và vòng kiểm A; đang **vòng kiểm B** bảng phương án F v0.3 (ALN-CONS-028) trước khi thực hiện.
- Việc chặn đường găng: **code chuẩn hoá ảnh Hydro → train model nền Hydro** (chưa có) — để có đề xuất trên LineVue.

## 11. Cách trả lời mong muốn
- Trả lời theo **số câu** của phiếu; mỗi ý ghi **P0** (chặn) / **P1** (nên) / **P2** (tuỳ chọn) + **cách kiểm** (đo gì, trên tập nào).
- Tách rõ **số đã có** (dẫn mã trong phiếu) và **suy đoán**; nêu **độ tin cậy**.
- Có dẫn chuẩn / bài báo / phương pháp thì ghi tên nguồn cụ thể; không có thì nói là ý kiến.
- Không lấy số của dataset này làm kỳ vọng cho dataset khác (vd số Hydro cho LineVue) nếu không nêu lý do.
- Không đề xuất đổi luật / thước sau khi đã xem kết quả mà không nêu cách chống thiên lệch.

## Thuật ngữ
**Gold** ảnh người vẽ, chỉ để chấm, không bao giờ train · **nhóm vết** một vết vật lý qua nhiều khung video · **cụm** các nhóm có chung khung (đơn vị chia fold) · **mức** độ nặng theo bảng S1 Hydro · **anchor / ảnh mẫu** box có lớp dùng để gợi ý / so sánh · **cắt dải cáp ×2** cắt vùng quanh cáp rồi phóng to 2 lần trước khi đưa VLM · **ô dải cáp** ô 512 px độ phân giải gốc dọc theo cáp · **R@10** recall khi lấy tối đa 10 nháp / ảnh · **model nền** model train trên dữ liệu gộp (Hydro + …), dùng cho khách mới ít dữ liệu · **nguồn nháp** cái tạo box / tên gợi ý cho người sửa (VLM, model nền) · **INCONCLUSIVE** chênh lệch nhỏ hơn độ bất định, không kết luận.

## Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.1 | 2026-11-01 | QĐ 57 (§5, §6, §7, §9, §10): khách mới không vẽ gold / vẽ lại; cổng = lô sửa đầu; nghiệm thu ~10 ảnh; đường găng = chuẩn hoá Hydro → model nền |
| v1.0 | 2026-11-01 | Bản đầu (Andy #324): thay `CONS_CONTEXT_LINEVUE.md` v1.2 của LVL (cũ). Dữ kiện tới phiên 8; không ghi hướng nội bộ đang nghiêng |
