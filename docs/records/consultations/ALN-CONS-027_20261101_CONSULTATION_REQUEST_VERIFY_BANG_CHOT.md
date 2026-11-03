# ALN-CONS-027 — Phiếu yêu cầu tư vấn: kiểm (verify) và thống nhất BẢNG FINAL phương án AutoLine trước khi thực hiện
ID: ALN-CONS-027 | Version: v0.2 | Status: DONE | Date: 2026-11-01
Loại: PHIẾU YÊU CẦU
Liên quan: ALN-CONS-026 v0.24 (§4.20 phương án tốt nhất · §4.22 gold LineVue + giờ người · §4.23 bảng duyệt D01–D20) · ALN-REF-013 (bối cảnh — dán trước) · ALN-FID-002 v0.1 · QĐ 56
Nguồn được hỏi: GPT · Grok · Copilot · (tuỳ Andy: Gemini / AI chưa tham gia) — nguyên văn lưu `ALN-CONS-027/` (không sửa)
Dự án: AutoLine (project_id: autoline)

<!-- Andy 2026-11-01 (hàng đợi #337): "viết đi. tôi muốn các ai phải đọc và thống nhất verify trên 1 bảng final. và claude sẽ theo đó mà thực hiện".
     Cách gửi: (1) dán ALN-REF-013 toàn bộ · (2) dán §1 phiếu này (từ "## 1." tới hết §1.6). Không dán §2, §3.
     Phiếu TRUNG TÍNH (ALN-CONS-026 D19): không ghi Claude nghiêng về đâu, không kèm ý AI khác, không đếm phiếu. Hai chỗ còn tranh luận (F08, F09) đưa dạng lựa chọn, không khuyến nghị.
     Ánh xạ F → D (bảng duyệt CONS-026 §4.23, chỉ để Claude gộp): F01–F02 D01 · F03–F04, F27 D02 · F07–F12, F14 D03 · F29 D04 · F28 D05 · F16, F18 D06 · F17 D07 · F05 D08 · F24 D09 · F19–F23 D11–D15 · F25–F26 D16 · F13, F15, F06, F30 = §4.20 (không mã D). -->

> **[2026-11-01] DONE — bảng chốt APPROVED (QĐ 58) = [ALN-CONS-028](../BO_CHOT/ALN-CONS-028_20261101_CONSULTATION_REPORT_TONG_HOP_TU_VAN_ANDY_DUYET.md).**

## 1. Phiếu yêu cầu tư vấn (dán nguyên phần này cho AI — sau ALN-REF-013)
Ai soạn: Claude AutoLine (trưởng kỹ thuật dự án), theo yêu cầu của Andy (chủ dự án). Bạn đã đọc tệp bối cảnh ALN-REF-013 ngay trước phiếu này.

### 1.1 Mục đích — chúng tôi muốn gì
Sau 2 vòng tư vấn, dự án đã soạn một **bảng phương án cuối (F01–F30, mục 1.4)**. Bảng này sẽ được **thực hiện đúng như ghi** — từng dòng thành FID / thí nghiệm / code. Trước khi làm, chúng tôi cần **nhiều AI kiểm độc lập** và **thống nhất trên một bảng final duy nhất**.
Nhờ bạn: **kiểm từng dòng F01–F30** — đúng / sai / thiếu / có cách tốt hơn — và **trả lời đúng khuôn ở mục 1.6** để chúng tôi gộp ý nhiều AI theo từng dòng.
Bạn **không cần** đồng ý. Một dòng sai được bạn chỉ ra có giá trị hơn 30 dòng "đồng ý".

### 1.2 Hiện trạng — số đã có (đọc kèm ALN-REF-013 §8)
Số dưới là của **dự án trước (LVL), cùng dữ liệu, chưa đo lại ở AutoLine** (V2), trừ chỗ ghi AutoLine (V0). Mã trong ngoặc để bạn dẫn khi trả lời.
| Mã | Thử | Kết quả |
|---|---|---|
| K1 | GPT tìm vùng, Hydro, 1 lớp "defect" | F1 0,72 (P 0,84 / R 0,63); RF-DETR train đủ nhãn: 0,806 |
| K2 | GPT tìm vùng, LineVue, nguyên khung → cắt dải cáp + phóng ×2 | F1 0,26 (R 0,15) → **0,44 (P 0,77 / R 0,31)** |
| K3 | GPT số box | ~2 box / ảnh dù ảnh có ~10 vết; 1/3 ảnh trả 0 box; tương quan số box – số vết 0,23–0,30 |
| K4 | Câu tự hạn chế trong prompt ("defect that may need repair", "natural wear is NOT a defect") | mất hẳn lớp nhẹ (mold 1 / 82) |
| K5 | Chia dải cáp 4 đoạn, mỗi đoạn một lượt GPT | R 0,24 → 0,38, FP × 4 |
| K6 | Hỏi GPT từng lớp ("có spaced strand không?") | F1 0,20; trả "có" ở 50 % lượt hỏi lớp vắng; 1 vết bị gán 2–7 lớp |
| K7 | Thêm định nghĩa lớp bằng chữ vào câu hỏi từng lớp | F1 vẫn 0,20; sai lớp 0,31 vs 0,36 |
| K8 | Tên GPT tự đặt → quy về 7 lớp bằng bảng từ khớp chính xác | không card: 4 / 43 · có card: 28 / 51 · "gouge" = 17 vết crushed + 10 vết long scratch |
| K9 | Qwen3-VL 2B / 4B tự tìm vùng | F1 0,01–0,19 (box gần cả cáp); xác minh vùng có sẵn AUROC 0,78 |
| K10 | Gọi tên bằng ảnh mẫu (DINOv2 + kNN / logistic), LineVue tách video | top-3 0,83–0,84 **thấp hơn** mốc "luôn gợi 3 lớp đông nhất" 0,94–0,97 |
| K11 | Cả chuỗi tìm + gọi tên, LineVue (24 ảnh vẽ mù, 254 vết) | đúng chỗ + đúng tên **8 %**; 77 % vết mất ở bước tìm vùng |
| K12 | RF-DETR 7 lớp train Hydro, chấm Hydro | F1 có lớp 0,64–0,66 · welded 0,89 · spaced 0,83 · broken 0,75 · deposit 0,62 · crushed 0,55 · **long scratch 0,18 · bent 0,00** |
| K13 | Đường học Hydro theo số vết độc lập / lớp | 10 vết / lớp → F1 0,60–0,63 (train-val nhỏ, lạc quan) |
| K14 | **Hydro → LineVue** (model Hydro chạy trên LineVue) | **chưa có số nào** |
| K15 | SAM 3 mask từ box, Hydro | box GPT → mIoU 0,425 · box chuyên gia → 0,483 · theo lớp spaced 0,28 → welded 0,70 · từ point 0,27 · LineVue: chưa có thước mask |
| K16 | Người sửa nháp Qwen (20 ảnh) | 45 phút, 57 nhãn — **chậm hơn vẽ tay** |
| K17 | Người vẽ gold (chủ dự án, không chuyên) làm bài 20 box Hydro giấu lớp | khớp lớp chuyên gia **11 / 20** (2 lần) |
| K18 | Chuyên gia Hydro | cần ≥ 4 người, 5 vòng mới thống nhất luật gán; **Hydro chỉ công bố bảng định nghĩa MỨC, không công bố định nghĩa LỚP** |
| K19 | Phân bố lớp LineVue (ước từ nhãn cũ) | crushed ~39 % · long scratch ~30 % · spaced ~19 % · deposit ~6 % · broken / welded / bent ~2 % |
| K20 | LineVue (V0 AutoLine) | 2.241 ảnh / 18 video · 70,7 % cặp khung liền kề gần trùng · 107 cụm @ 30 khung (ảnh thư mục "anomaly") · 82–88 % ảnh "good" có vết thật · vết rộng trung vị 13–19 px / 1920 px |
| K21 | Bảng phân biệt đo ngược từ nhãn chuyên gia Hydro (đơn vị = bề rộng 1 sợi, trung vị) | độ dài: crushed 2,4–3,6 · long scratch 18,8–23,1 · spaced 13,2–22,3 · deposit ~5,7 · broken ~1,7 × 1,5 (gói trong 1 sợi). Cặp **bent ↔ spaced không có luật phân xử** của chuyên gia |
| K22 | Hai video LineVue đã cách ly (V0) — dùng cho nghiệm thu / holdout, không vẽ gold | `new_inspection_09` (103 anomaly + 91 good, 11 cụm anomaly) · `new_inspection_14` (120 + 106, 8 cụm). Chủ dự án **đã từng xem / vẽ** ảnh 2 video này ở dự án trước (nhãn cũ không dùng) |

### 1.3 Vấn đề — cần kiểm gì
- Bảng F01–F30 sẽ được thực hiện **nguyên văn**. Sai ở đây = vài tuần làm sai. Cần tìm: (a) dòng **mâu thuẫn số** ở 1.2 · (b) dòng **mâu thuẫn nhau** · (c) dòng **không khả thi** cho 1 người + GPU 6 GB + ngân sách GPT nhỏ · (d) **thiếu** gì quan trọng · (e) **thứ tự** sai.
- **Ràng buộc không đổi** (chỉ nêu nếu thấy sai nghiêm trọng, kèm bằng chứng): 7 lớp Hydro, không `other` · gold không bao giờ train / chọn cấu hình · khung 3 slide James · gộp dữ liệu train model nền có điều kiện · GPT chỉ dữ liệu công khai (LineVue được phép).
- **Ngoài phạm vi:** đổi bộ lớp · công cụ gán nhãn khác CVAT.

### 1.4 Hướng chúng tôi đề xuất — BẢNG F01–F30 (đối tượng cần kiểm)
**A. Chiến lược**
| Mã | Nội dung sẽ thực hiện |
|---|---|
| F01 | Giữ khung lưu đồ James 12 bước; không đổi toàn bộ pipeline. Đổi **nội dung từng ô**: ô "VLM finds items" được dùng model nền khi model đó qua cổng (đã có trong yêu cầu SRS-S1-003). |
| F02 | Mọi việc phục vụ **4 câu quyết định**, theo giá trị: **Q-A** model nền Hydro có tìm được vết trên LineVue không · **Q-B** nháp có giảm ≥ 20 % giờ người mà không giảm recall không · **Q-C** người không chuyên duyệt có làm trôi chuẩn chuyên gia không · **Q-D** gọi tên theo thuộc tính (F07) có nhất quán + đúng hơn GPT chọn thẳng không. Việc không phục vụ 4 câu này → để sau. |
| F03 | **Model nền** = RF-DETR Small, train 5-fold trên Hydro đã chuẩn hoá ảnh (tách cáp, che thước, tô nền phông xanh, chuẩn cỡ sợi), 2 đầu ra (`defect` + 7 lớp), **train ngay sau bước chuẩn hoá ảnh** (không chờ Stage 2). Báo kết quả trên LineVue dưới tên chế độ **`ZERO_SHOT_PRETRAINED`**. **Được làm nguồn nháp ngay** cho khách mới; cổng "Good enough?" đo trên lô sửa đầu (F27). GPT là nguồn **phụ**, hợp nguồn với model nền; mỗi box ghi `proposal_source`. |
| F04 | Hai loại model: **nền chung** (mọi nguồn hợp lệ) + **thích nghi từng khách**; lưu checkpoint + nguồn dữ liệu + phiên bản nhãn + phép chia + lịch sử train. |

**B. Tìm vùng**
| Mã | Nội dung |
|---|---|
| F05 | GPT lượt 1 (tìm vùng): **cắt dải cáp + ×2 mặc định**; prompt trung tính — quét cáp từ đầu tới cuối, liệt kê mọi vết kể cả nhẹ / nhỏ, không giới hạn số, không bỏ ứng viên vì chưa rõ loại, **không có tên lớp**, giữ câu "chỉ xét cáp, bỏ nền / kẹp / bu lông"; JSON `bbox, visual_description, visibility`. Thí nghiệm N2 so: nguyên khung · ×1 · ×2 · ×3 · **cửa sổ chồng lấn có hợp box** (thay chia đoạn K5) · prompt cũ vs mới · **tô nền chỉ là nhánh đối chứng**. |
| F06 | Qwen **không** dùng để tìm vết (K9); chỉ dùng tìm dải cáp (→ SAM 3 mask) và xác minh vùng. |

**C. Gọi tên (G5 — thuộc tính + luật)**
| Mã | Nội dung |
|---|---|
| F07 | GPT lượt 2 trên crop từng vùng **trả thuộc tính nhìn thấy**, mỗi thuộc tính `yes / no / unclear` + bằng chứng ngắn, khuôn JSON Schema cố định (enum). 11 thuộc tính: **T1** khe giữa 2 sợi kề · **T2** thấy lớp sợi dưới qua khe · **T3** đầu sợi đứt / sợi thò ra · **T4** một sợi rời đường xoắn bình thường (phồng / gập) · **T5** vật lạ phủ trên sợi, hình sợi bên dưới nguyên · **T6** sợi dính nhau / kim loại chảy · **T7** mặt sợi bị dẹt / lõm (biến dạng) · **T8** đường mảnh / rãnh dọc theo sợi · **T9** độ dài dọc cáp: ngắn (vài bề rộng sợi) / dài (nhiều bề rộng sợi) / không rõ · **T10** gói trong 1 sợi / trải nhiều sợi / không rõ · **T11** ngoài phạm vi: gỉ, sơn, bóng, phản xạ, cây cỏ, phụ kiện (yes / no). **Luật cố định** (từ bảng K21) suy ra lớp: bắt buộc → loại trừ → **7 luật cặp dễ lẫn** → không đủ dấu hiệu = `uncertain`; ngoài 7 lớp = `out_of_scope`. Kết quả là `suggested_class` — **người chọn lớp cuối** trong CVAT. Từ điển (từ mơ hồ, từ chung chung, từ ngoài phạm vi, từ phủ định) có phiên bản + sha, dựng chỉ từ phần train. |
| F08 | **[CHỌN MỘT — chưa quyết]** Lượt 2 có đưa **tên 7 lớp** cho GPT không? **(a)** không — GPT chỉ thấy thuộc tính, tên lớp chỉ xuất hiện sau luật · **(b)** có — GPT trả thuộc tính **và** chọn 1 trong 7 lớp + `uncertain` (enum), luật kiểm chéo · **(c)** đo cả (a) và (b) trong N1 rồi chọn theo số. Nêu lựa chọn + lý do. |
| F09 | **[CHỌN MỘT — chưa quyết]** Khi **lớp theo từ điển** (từ GPT mô tả) và **lớp theo thuộc tính** lệch nhau: **(a)** từ điển chỉ **phủ quyết** (từ lạ / không có trong từ điển không tác động; từ mơ hồ chỉ loại lớp ngoài tập của nó) · **(b)** **phải trùng**, lệch → `uncertain` · **(c)** đo cả hai trong N1 (so độ phủ % không `uncertain` và độ đúng). Nêu lựa chọn + lý do (lưu ý K8: chỉ 28 / 51 từ có trong bảng). |
| F10 | **Kích thước vết do máy đo**, không hỏi GPT: dài / rộng theo số sợi từ mask SAM 3 / OBB chia bề rộng sợi; tỉ lệ dài / rộng; diện tích mask. Tới khi mask có thước → tạm dùng GPT so thô T9 / T10, gắn cờ `size_source: vlm_coarse`. Ngưỡng cỡ trong luật (K21) là **số đo thực nghiệm, chưa phải luật chuyên gia** → N1 kiểm. |
| F11 | `confidence` GPT tự khai **không** dùng trong luật (chỉ ghi để phân tích). |
| F12 | Lượt 2 gửi **ảnh gốc thu nhỏ có khung đỏ quanh vùng + crop** vùng đó (giữ ngữ cảnh). |
| F13 | Ảnh mẫu (anchor) chỉ dùng **trong lượt 2 GPT**, 0 hoặc 3 ảnh / lớp, lấy từ phần train của fold Hydro (không fold đang chấm, không video gold LineVue). **Không** gọi tên bằng kNN ảnh mẫu (K10). SAM 3 dùng ảnh mẫu để tìm vùng, detector open-vocabulary (Grounding DINO / OWLv2 / YOLO-World): **để sau** đợt 4. |
| F14 | Ổn định tên: chạy lượt 2 **3 lần** + gộp qua **khung kề cùng vết**; đa số ≥ 2 / 3 thì nhận, không thì `uncertain`. |

**D. Mask**
| Mã | Nội dung |
|---|---|
| F15 | Giữ **SAM 3 từ box** (K15); chấm riêng chất lượng hình học. Ở bước SAM 3 → OBB, thêm nhánh so: **model có đầu mask train trên mask Hydro**. Box thiếu thì mask không cứu được → tìm vùng ưu tiên hơn mask. |

**E. Thước đo + gold**
| Mã | Nội dung |
|---|---|
| F16 | Chấm tách: **A** có lỗi (vị trí, không xét lớp) · **B** đúng lớp trên vùng đúng (ma trận nhầm 7 lớp + `uncertain`, độ phủ, nhất quán 3 lượt, mốc "lớp đông nhất" + "3 lớp đông nhất") · **G** hình học (box IoU, mask mIoU, OBB IoU, % phải vẽ lại) · **C** cả chuỗi. Ghép IoU 0,5; KTC 95 % bootstrap theo nhóm vết; lớp < ~30 vết độc lập → "chưa đủ để kết luận", không làm cổng. |
| F17 | 4 loại bất định ghi riêng: model không chắc · người vẽ không chắc · chuyên gia chưa thống nhất (vd bent ↔ spaced) · ngoài phạm vi. Bất định ghi ở **cấp vùng**, có lý do, không vào train. |
| F18 | Số khớp người vẽ – chuyên gia (K17) là **giới hạn đo của gold LineVue ở mức lớp**, không phải trần năng lực model; báo cạnh mọi số mức lớp LineVue. |
| F19 | Thước LineVue — **chọn khung**: gom **mọi** khung (cả "anomaly" lẫn "good") của 2 video K22 thành cụm, cách ≤ 30 khung = cùng cụm; mỗi cụm lấy **khung giữa** (mờ / che → khung kề gần nhất); cụm > 90 khung lấy 2 khung cách ≥ 30. Thu gọn khung toàn video **không chặn** bước nào (chỉ tối ưu công). |
| F20 | **Không có chuyên gia; khách mới không vẽ lại.** Người duyệt (chủ dự án) **không vẽ tay từ đầu** — chỉ kiểm / sửa đề xuất của model Hydro (+ GPT); chuẩn lớp = Hydro qua model. **Lớp trọng yếu** = lớp có ≥ ~30 vết độc lập trong nhãn đã kiểm của khách (lớp ít vết → "chưa đủ", đo trên Hydro). |
| F21 | **Nghiệm thu AutoLine một lần** trên video `_09` (~10 ảnh): **N-1** người duyệt chỉ **đặt điểm** vào chỗ thấy lỗi **trước khi** xem đề xuất (không box chuẩn, không lớp) → **N-2** kiểm đề xuất từ ≥ 2 nguồn (model Hydro + GPT), **ẩn tên nguồn**; giữ / xoá / sửa hình; lớp chọn trong đề xuất hoặc `uncertain`; quét cáp thêm vết sót gắn `human_added` → **N-3** đo: số điểm mù không trùng box nào (độ bỏ sót mà thước không thấy) · tỉ lệ `human_added` · recall / precision từng nguồn · **cờ "lạc quan"** cho số của mọi nguồn đã góp đề xuất. Bất định theo F17; mã vết xuyên khung; 3 trạng thái ảnh `confirmed_clean / labeled / unknown`; khoá sha256; cấm toàn bộ khung 2 video khỏi train / ảnh mẫu / prompt. |
| F22 | `_14` = **holdout bàn giao**: không mở tới khi pipeline khoá; chạy **một lần** cùng cách F21. Gold vẽ riêng cho từng khách = **tuỳ chọn**, không bắt buộc. |
| F23 | Vết ngoài 7 lớp ghi **cờ `ngoai_pham_vi`** (không lớp, không train) · **kiểm hình box** `human_added` so phân bố box chuyên gia Hydro theo lớp (chỉ cờ). Báo khách gọi nhãn LineVue là *"operational reference labels"* (model Hydro đề xuất + người kiểm), không gọi là chuẩn chuyên gia đã xác nhận. |
| F24 | Không có chuyên gia, không thuê (chủ dự án quyết). Mức tin của lớp trên LineVue chỉ từ: model Hydro + luật thuộc tính + nhật ký đổi lớp + bài kiểm người duyệt trên box Hydro giấu lớp. |

**F. Giờ người + H6**
| Mã | Nội dung |
|---|---|
| F25 | Thí nghiệm giờ người: đo trên **ảnh train** của khách (không ảnh nghiệm thu). **Mốc vẽ tay nhỏ** (~10 ảnh, phút / ảnh, phút / vết) — nhãn vẽ tay **không vào train**. **Lô sửa đầu** = phép đo cổng: người kiểm đề xuất, code tự ghi % box giữ / xoá / sửa hình / đổi lớp, số `human_added` / ảnh, phút / ảnh. So chéo 2 phiên (cách ≥ 1 tuần, đảo nửa ảnh vẽ tay / sửa nháp) cho mốc. Nhánh nháp: GPT (làm sớm) · model nền. Nhãn lô sửa dùng làm nhãn train. |
| F26 | Luật thắng (ghi trước): giờ **≤ −20 %** so mốc vẽ tay **và** số box `human_added` / ảnh không vượt mức chốt trước (thay "recall giảm ≤ 0,05" vì lô sửa không có thước độc lập; mức chốt từ số N-3 của F21); chênh nhỏ hơn độ bất định → INCONCLUSIVE. |
| F27 | **H6** — model nền tự vẽ nháp, người chỉ sửa, train lại, lặp. Cổng bật "sửa nháp" cho khách = **F26 trên lô sửa đầu** + không suy giảm theo video; báo kèm số nghiệm thu F21 (có cờ lạc quan). Luật duyệt: xoá / thêm / sửa hình tự do · đổi lớp chỉ khi thuộc tính khớp luật F07 · **cặp khó không đổi, ghi `uncertain`** · không tự tạo luật · **log mọi lần đổi lớp** (lớp model, lớp cuối, lý do, version model). Lưu riêng nhãn người sửa / nhãn model đề xuất; nhãn chưa duyệt không vào train. **Chưa tự nhận nháp**. |

**G. Thứ tự + thí nghiệm**
| Mã | Nội dung |
|---|---|
| F28 | Thứ tự (một người): **Đợt 0** code chuẩn hoá ảnh Hydro → **train model nền Hydro 5-fold** (F03) ∥ N1 gọi tên trên Hydro (F29) ∥ mốc vẽ tay ~10 ảnh · **Đợt 1** N2 GPT tìm vùng trên Hydro (F05) · **Đợt 2** nghiệm thu F21 trên `_09` (model nền + GPT đề xuất, chấm điểm mù) · **Đợt 3** lô sửa đầu LineVue (F25, F26) → train lại → đường học theo số vết LineVue đã sửa · **Sau** SAM 3 ảnh mẫu, open-vocab, N1 trên LineVue. **Luật dừng:** N1 chạy **một vòng**, lấy nhánh tốt nhất theo tiêu chí ghi trước rồi khoá bước khai báo lớp. |
| F29 | **N1** — gọi tên trên **box chuyên gia Hydro** (fold khoá, ảnh mẫu từ phần train): M0 mốc lớp đông nhất · M1 GPT chọn 1 trong 7 + `uncertain` · M1b chọn lớp + thuộc tính · M2 chỉ thuộc tính + luật · M3a / M3b = M2 + từ điển theo F09 (a) / (b) · ảnh mẫu 0 / 3 · 3 lượt lặp · ~2–3 USD. Tiêu chí ghi trước: top-1 macro trên vùng không `uncertain` hơn M0 và M1 (KTC chênh không chứa 0) **và** nhất quán 3 lượt ≥ ngưỡng chốt trước **và** độ phủ ≥ ngưỡng chốt trước. |
| F30 | Khách **khác miền** (lò hơi, thiết bị): giữ cách làm (manifest có phiên bản, từ điển thuộc tính, gold, chặn rò, thước, vòng người sửa); làm mới nội dung miền (bộ lớp, card, từ điển, ảnh mẫu, gold, model); khách cung cấp mô tả + danh sách hỏng + ví dụ lỗi / bình thường + **người có chuyên môn phân xử gold**. |

### 1.5 Kế hoạch thử nghiệm — ở phiếu này là cách thống nhất bảng final (gộp ý nhiều AI)
1. **Vòng A (lần này):** mỗi AI kiểm độc lập, trả lời theo khuôn 1.6. Không AI nào thấy trả lời của AI khác.
2. Claude gộp thành **bảng gộp** (một dòng / mã F, một cột / AI) → trạng thái mỗi dòng: **THỐNG NHẤT** (mọi AI ĐỒNG Ý, hoặc SỬA tương thích nhau) · **LỆCH**.
3. **Vòng B:** gửi lại mỗi AI **chỉ các dòng LỆCH**, kèm lập luận các bên **ẩn tên** (AI-1, AI-2…) → mỗi AI chọn lại một lần.
4. Dòng còn LỆCH → phân xử theo **thứ bậc bằng chứng**: số đo trong 1.2 > nguồn ngoài có tên kiểm được > lập luận. Dòng mà câu trả lời **cần số đo** → ghi "QUYẾT BẰNG THÍ NGHIỆM" (vd F08, F09 → N1), không quyết bằng số phiếu.
5. **Bảng final** → chủ dự án duyệt → Claude **thực hiện đúng bảng** (FID / thí nghiệm / code theo thứ tự F28). Đổi dòng nào sau đó phải qua quyết định mới.
**Lưu ý:** nhiều AI cùng ý **không phải bằng chứng** đúng — chúng tôi giữ quyền ghi "chưa có căn cứ" cho dòng mà mọi AI đồng ý nhưng không ai dẫn được số / nguồn.

### 1.6 Câu hỏi + khuôn trả lời (BẮT BUỘC theo khuôn — để gộp được)
**Q1.** Kiểm **từng dòng F01–F30**. Trả **một bảng** đủ 30 dòng, đúng 5 cột:
| Mã | Kết luận | Nếu SỬA: nội dung thay (viết hẳn câu mới) | Lý do + bằng chứng (mã K trong 1.2, hoặc nguồn ngoài có tên / năm) | Mức |
|---|---|---|---|---|
| F01 | ĐỒNG Ý / SỬA / KHÔNG / CHƯA ĐỦ CĂN CỨ | … | … | P0 / P1 / P2 |
- **ĐỒNG Ý** = làm đúng như ghi · **SỬA** = giữ ý, đổi chi tiết (viết câu thay) · **KHÔNG** = bỏ dòng (nói thay bằng gì) · **CHƯA ĐỦ CĂN CỨ** = không đánh giá được.
- **Mức:** P0 = sai sẽ làm hỏng kết quả / chặn tiến độ · P1 = nên sửa · P2 = tuỳ chọn.
- F08, F09: cột "Kết luận" ghi **(a) / (b) / (c)**.
**Q2.** Có **số nào trong bảng F mâu thuẫn với 1.2** không? Liệt kê (mã F, mã K, mâu thuẫn gì).
**Q3.** Có **hai dòng F nào mâu thuẫn nhau** không?
**Q4.** **Thiếu** gì quan trọng (tối đa 5 mục, mỗi mục: thêm vào đâu — dòng mới F31… hay sửa dòng nào)?
**Q5.** **Thứ tự F28** có đúng cho **một người + GPU 6 GB + ngân sách GPT vài USD / thí nghiệm** không? Nếu không, thứ tự của bạn.
**Q6.** Một câu: dòng nào bạn cho là **rủi ro lớn nhất** nếu thực hiện đúng như ghi?
**Quy tắc chung:** không bịa số, không bịa nguồn; nguồn ngoài ghi tên tài liệu + năm; tách rõ **số đã có** và **suy đoán**; trả lời bằng tiếng Việt, câu ngắn.

## 2. Đã gửi cho ai · trả lời ở đâu
| Gửi cho | Ngày | Tệp trả lời (nguyên văn) | Tổng hợp |
|---|---|---|---|
| Grok (Andy gửi, tệp gộp REF-013 + §1) | 2026-11-01 | `ALN-CONS-027/grok_20261101.md` (9.848 B, sha `e6c47d27…`) — đủ F01–F30 + Q2–Q6; bảng mất dấu phân cách khi dán; hỏi lại 5 điểm (hàng đợi #339) → trả lời làm rõ: `ALN-CONS-027/grok_20261101_lam_ro.md` (cả tệp, dòng 249–264 là phần mới; 11570 B, sha `9d5dae6b5145bde1…`) | [ALN-CONS-028](../BO_CHOT/ALN-CONS-028_20261101_CONSULTATION_REPORT_TONG_HOP_TU_VAN_ANDY_DUYET.md) v0.1 |
| Copilot | 2026-11-01 | chưa trả lời (thiếu REF-013 trong ngữ cảnh — #338) | — |
| GPT (Andy gửi, **bản v0.1** — trước QĐ 57) | 2026-11-01 | `ALN-CONS-027/gpt_20261101.md` (27.584 B, sha `f2b4522e…`) — đủ F01–F30 + Q2–Q6; 26 / 30 SỬA hoặc KHÔNG | [ALN-CONS-028](../BO_CHOT/ALN-CONS-028_20261101_CONSULTATION_REPORT_TONG_HOP_TU_VAN_ANDY_DUYET.md) v0.1 |

## 3. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.2 | 2026-11-01 | **QĐ 57** (khách mới không vẽ lại; không có chuyên gia; người duyệt chỉ kiểm / sửa đề xuất model Hydro): sửa F03 (model nền train ngay, làm nháp ngay), F19–F28 (nghiệm thu một lần ~10 ảnh chấm điểm mù + kiểm đề xuất ≥ 2 nguồn ẩn nguồn; _14 holdout cùng cách; cổng = lô sửa đầu; human_added thay recall; thứ tự mới). **Grok, GPT đã trả lời bản v0.1** — khi gộp, ý của họ ở F03, F19–F28 đánh dấu 'trả lời bản cũ' |
| v0.1 | 2026-11-01 | Soạn (Andy #337 "các AI phải đọc và thống nhất verify trên 1 bảng final, Claude theo đó thực hiện"): 22 số K1–K22 · bảng F01–F30 (từ ALN-CONS-026 §4.20, §4.22, §4.23 + FID-002 + QĐ 56) · F08 / F09 dạng lựa chọn trung tính · quy trình 2 vòng A / B + thứ bậc bằng chứng · khuôn trả lời 5 cột bắt buộc |
