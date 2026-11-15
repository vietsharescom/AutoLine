# ALN-RPT-047 — Rà chéo kiến trúc đích QĐ 319 / 320 với hệ ISO (SAD · SRS · AIMS 5 lớp · bộ FINAL · kế hoạch · FID · code)
ID: ALN-RPT-047 | Version: v0.2 | Status: DRAFT | Date: 2026-11-15
Truy vết: SRS-CS-002, SRS-CS-004, SRS-CS-005, SRS-CS-006, SRS-CS-009, SRS-S1-003, SRS-S1-005 · QĐ 318 / 319 / 320 · AIMS §8 · ALN-RPT-012 · ALN-FID-026
Owner: Andy Phan | Author: Claude AutoLine | Dự án: AutoLine
Yêu cầu: Andy Tin #1672 — *"autoline thiết kế trên hệ thống iso có tiêu chuẩn đang chéo nhau từ kiến trúc đến ai 5 lớp. Claude phải rà lại đầy đủ trước khi đi tiếp. đây là những lưu ý phải kiểm tra cross check. báo cáo tôi."* + ý kiến Copilot `docs/records/Andy_Note/COPILOT.md`.

## 00. Trạng thái xử lý (cập nhật 15/11 cuối phiên 50)
| Mục | Xử lý |
|---|---|
| M1 Gold | ✅ QĐ 322 (+ v1.2a ô 07 / 28a) |
| M2–M5 | ✅ QĐ 324 — CONS-040 A1 / A3–A6 hết hiệu lực; SRS v3.9 tiền tố [QĐ 324] |
| Copilot 1–6 · S-a…S-d | ✅ SAD v1.5 (hiện hành ≠ đích · nguyên lý QĐ 313 · 3 lớp tài liệu · FID chưa viết · luật 1 `leak_guard` · luật 6 · luật 10 · §4) |
| §1b QĐ chưa vào hệ (313 · 316 · 314 / 315 · 317 · 304 / 306 · 222 / 297 · 295) | ✅ SRS nhóm KT-001…011 + dòng CS / S1 / S2 |
| §4 tên L | ✅ QĐ 321 (AIMS K1–K5); Q-L1 (đọc QĐ cũ) — chưa trả lời; tầng cây lớp T0–T3 — chưa đổi |
| AIMS §8.3 ↔ §8.4 · dòng Trạng thái · E10 (c) | ✅ AIMS v2.23 |
| Bộ FINAL thứ bậc | ✅ RPT-012 v1.4 tệp 0 = kiến trúc đích · `bo_chot.yaml` + test xanh |
| pipeline_map | ✅ dang_lam + tên bước 6–10 · ❌ ánh xạ đủ 53 ô ↔ 12 bước chưa làm |
| Lưu đồ FINAL cũ `luu_do_stage_0_1_2` (vi / en) | ⚠️ ghi "lịch sử" ở RPT-012; **chưa vẽ lại** (sinh bằng script — sửa tay sẽ bị ghi đè) |
| `configs/prompts/vlm_chon_lop.schema.json` (7 lớp) | ❌ sửa khi code FID-026 |
| Chưa duyệt | G1–G3 Gold có trợ giúp (§3b) · ô 54 bàn giao · ô RAG |

## 0. Kết luận ngắn
- Kiến trúc đích (QĐ 319 / 320) **mới vào được 3 nơi**: SAD v1.4 · FID-026 · RPT-046 §4a. **Các tài liệu cấp trên vẫn ghi kiến trúc cũ**: SRS v3.7 (07/11), bộ FINAL (CONS-040 v1.5, RPT-012 v1.3, lưu đồ FINAL), CLAUDE.md, pipeline.html 12 bước.
- **Theo thứ bậc RPT-012 §1, CONS-040 (bậc 3) đứng trên lưu đồ.** Vì vậy hiện nay, nếu đọc đúng luật, kiến trúc cũ vẫn "thắng" kiến trúc mới ở mọi chỗ chưa sửa. Đây là lệch nặng nhất.
- Có **5 chỗ mâu thuẫn thật giữa hai quyết định** (§3). Theo AIMS G01, Claude không tự chọn, Andy cần quyết.
- **Chữ "L1" đang mang 4 nghĩa** (§4). Đây là chỗ chéo "từ kiến trúc đến AI 5 lớp" mà Andy nói.
- SAD v1.4 đã sửa được 4 / 6 điểm Copilot nêu. Còn 2 điểm (2, 6) và còn **4 lỗi mới Claude tìm thấy trong chính SAD** (§2).

## 1. Đã đọc (bằng chứng)
SAD v1.4 (cả tệp) · SRS v3.7 (các dòng CS / S1 / S2) · AIMS v2.21 §8 (thẻ nhắc, quy tắc, 5 lớp, hook) + dòng E10 · RPT-012 v1.3 · CONS-040 v1.5 (A1–A17) · `configs/bo_chot.yaml` · `configs/pipeline_map.yaml` (12 bước + dang_lam) · `configs/stage1_nhap.yaml` + `scripts/stage1_lo.py` · `configs/taxonomy/canonical_classes_v0.1.yaml` · danh mục `docs/features/` · `src/autoline/` (22 module, docstring) · `tests/` (leak_guard) · nguồn QĐ 286 / 289 / 320 · lưu đồ `KIEN_TRUC_DICH_QD319.mmd`.

## 1b. Claude tự rà: QĐ nào chưa vào hệ tài liệu (Andy Tin #1673 — Copilot chỉ nhắc, không biết hệ tài liệu)
Cách làm: quét **mọi tệp QĐ 162–320** trong `docs/records/source/`, tìm chữ "QĐ n" trong 7 tài liệu điều khiển (script scratchpad `qd_trace.py`, chỉ đọc).
| Tài liệu | QĐ mới nhất có mặt | QĐ 176–320 có mặt |
|---|---|---|
| SRS v3.7 | 175 | **chỉ QĐ 275** (0 / 144 QĐ khác) |
| AIMS v2.21 | 275 | rải rác 178–211 · 262 · 268 · 275 |
| CONS-040 v1.5 · RPT-012 v1.3 (bộ FINAL) | 268 | **chỉ 268** |
| CLAUDE.md | 319 | 268 · 275 · 318 · 319 (không có 320) |
| SAD v1.4 | 320 | 268 · 275 · 278–280 · 293 · 317–320 |
| RPT-046 v1.5 (kế hoạch) | 319 | phần lớn 276–319, chưa có 320 |

![Số QĐ 176–321 có trong từng tài liệu](figs/qd_trong_tai_lieu.png)
*Cách đọc: thanh = số QĐ được nhắc trong tệp, trên tổng 145 QĐ (176–321). SRS và bộ FINAL mỗi tệp chỉ 1 QĐ.*

Phần lớn QĐ 176–320 chỉ là **duyệt README / kết quả EXP**, không cần vào SRS / SAD. Claude đọc từng QĐ và lọc ra **các QĐ đổi luật / thiết kế mà tài liệu cấp trên chưa có**:
| Nhóm | QĐ | Nội dung (tóm tắt từ tệp nguồn) | Phải vào |
|---|---|---|---|
| **Nguyên lý kiến trúc** | **313** | "Tiêu chuẩn kỹ thuật = thông số dẫn đường + thước đo, không phải giới hạn học của model. Tiêu chuẩn sinh nhãn → người xác nhận → model học vượt luật, không tự định nghĩa lại lỗi; Gold độc lập kiểm." · RF-DETR **1 lớp**, bộ gọi lớp là tầng riêng · **5 loại box tách tên**: `rf_proposal_box` · `pixel_candidate_region` · `tight_box` · `review_roi` · `training_box` · 5 điều kiện P0 / P1 · danh sách "không làm" | SAD §1 (đây chính là vòng Copilot điểm 6 hỏi — **đã có QĐ, SAD chưa ghi**) · SRS · FID-023 |
| Máy không tự làm | **316** | 7 việc: chọn Qwen 2B / 4B · lên Stage 1 vì vài chục mẫu · lấy gold 20–30 ảnh làm nghiệm thu cuối · áp ngưỡng hồ sơ cũ cho data mới · tự khai lớp mới · tự loại box theo hồ sơ (Phần D) · train RF mới khi chưa có README | SAD §3 (luật) · SRS · FID-026 (đã trỏ một phần) |
| Cold start khách / miền mới | **314 · 315** | khởi động từ định nghĩa sơ bộ + so hồ sơ đặc tính, không mượn GT nguồn khác · **quy trình 7 bước** = thiết kế chuẩn (RPT-046 §3.0) | SRS-CS-001…007 · SAD Cold start |
| Vai trò Qwen | **317** | Qwen **không tìm vết**, chỉ gọi lớp trên box RF, chỉ khi đo đạt | SRS-CS-004 (đang ghi "Qwen local tìm vật") · bước 6 pipeline |
| Gọi lớp | **304 · 306** | cổng 2 bước: scratch tin ≥ 0,966 → máy gán · còn lại / abrasion → người · logistic 345 box, macro-F1 0,68 | SRS-S1-005 (đang **cấm** DINOv2 / logistic — M2) |
| Đặc tả 3 tầng | **222 · 292 · 297** | 3 tầng: định nghĩa chung · đặc tính đo **vết pixel** chung · cách vẽ box theo khách · REF-018 V3 chính thức · **Phần D**: đặc tính nào dùng vào việc gì; **loại box chỉ khi OPERATIONAL_VALIDATED** (hiện 0) | SAD (lớp Specification — đúng ý Copilot §5) · SRS |
| Cây lớp + định nghĩa | 212–215 · 218 · 220 · 231 · 256 · 278–291 · 294 · 307–309 | abrasion · gouge → scratch · crushed giữ · welded = chảy · deposit theo giai đoạn · OTHER = vùng âm (286) · quy tắc mở lớp (285) · mức quy ra số (288 / 290) | SRS-DATA-001 / S1-005 · AIMS E10 (c) |
| Nháp Stage 1 | 191 · 192 · 310 / 311 | máy điền sẵn, không giao CVAT · **bỏ luật xoá** → cấu hình B | SRS-S1 · SAD "hiện hành vận hành" · pipeline_map dang_lam (đang ghi B0) |
| **Tập nghiệm thu** | **235 · 295** | QĐ 295: **nghiệm thu cuối V19 = `new_inspection_14`** (vẽ mù theo V4, chấm 1 lần) · **E3 gold → tập so sánh có ghi sổ**, không tuyên bố kết quả cuối | `pipeline_map` dang_lam (đang ghi "nghiệm thu B0 **trên gold E3**", **trái QĐ 295**) · SRS-CS-009 · SAD: "GOLD v1" trong lưu đồ chưa nói là `_14` hay bộ khác |
| Máy làm, người xác minh | 173 · 188 | ngưỡng theo mắt người nhưng máy đo ổn định · máy đưa bằng chứng, người chỉ xác minh / quyết | SRS mục tiêu · SAD §1 (đã có ý, chưa trỏ QĐ) |

**Câu cần Andy trả lời (mới, từ phần rà này):**
- **Q-G:** "GOLD v1" trong lưu đồ v1.1 có phải là `new_inspection_14` vẽ mù theo V4 (QĐ 295) không, hay là một bộ mới? Andy trả lời xong thì dang_lam bước 8 sửa theo.
- **Q-L1:** QĐ 265 / 266 / 313 dùng "L1" theo nghĩa **người xác nhận**, còn QĐ 320 dành L1 cho **mức tự động**. Khi đọc các QĐ cũ, Claude hiểu "L1" là "đã qua người xác nhận". Andy xác nhận cách hiểu này.

## 2. Sáu điểm Copilot đối chiếu với SAD v1.4
| # | Copilot nêu | SAD v1.4 hiện tại | Còn phải làm |
|---|---|---|---|
| 1 | §1 còn "không union ở cold start" | ✅ đã thay: "mọi nguồn cùng chạy", câu cũ chuyển vào dòng *Đã thay* | đổi nhãn thành **SUPERSEDED BY QĐ 319** cho rõ (Copilot) |
| 2 | B3 / GPT tắt (vận hành) ↔ GPT Discovery luôn chạy (đích) | ❌ v1.4 **bỏ mất** dòng QĐ 268 / 311. Không còn chỗ nào nói **hệ đang chạy thật** là gì | thêm mục **"Hiện hành vận hành ≠ kiến trúc đích"**. Code thật = nháp B (QĐ 311): RF-DETR 1 lớp + NMS IoU + top-7, **GPT tắt, không lớp, không pixel, không Candidate Store** (`stage1_nhap.yaml` `loai: hang1_b_qd311`). Đích chỉ bật dần khi FID + EXP được duyệt |
| 3 | §2 T2 còn module cũ | ✅ đã tách T2a–T2e theo khối mới | — |
| 4 | Luật 6 khoá 7 lớp, không other | ✅ đã theo cây v1.1 | thêm 2 ý: **OTHER khi train = vùng âm** (QĐ 286) · tách rõ 4 loại: lớp lỗi · NON_DEFECT · OTHER · UNCERTAIN (trạng thái) |
| 5 | "Tìm vùng trước, gọi tên sau bằng 7 lớp cố định" | ✅ §5 đã đổi sang enum cây v1.1 | — |
| 6 | Chưa có vòng Specification → nhãn ứng viên → người xác nhận → RF học → Gold độc lập | ⚠️ chỉ có 1 dòng Stage 2 | thêm mục **vòng học có đặc tả** (đặc tả REF-018 → nhãn ứng viên → người xác nhận → RF-DETR / DINOv2 học → Validation Stage 2 → Gold độc lập), mỗi khâu ghi ô lưu đồ |

**4 lỗi Claude tự tìm thêm trong SAD v1.4:**
| # | Lỗi | Bằng chứng |
|---|---|---|
| S-a | SAD trỏ **FID-022 / 023 / 024 / 025 như đã có thiết kế**, nhưng **các tệp này chưa tồn tại** (`docs/features/` chỉ có FID-026 trong dải 020+). Chúng mới là tên trong kế hoạch task v0.1 | `docs/features/` (12 FID + template) |
| S-b | **Luật 1, luật duy nhất chặn thật**, mô tả cơ chế `store` / `gold.read_for_scoring` / `GOLD_KEY` / `IsolationError` / `split_audit` và ghi "Cả hai có test". **Không module, không test nào có các tên đó.** Cơ chế thật là `leak_guard.gold_lock` / `gold_hit` (R20), test ở `test_leak_guard*.py` | grep `src/` + `tests/` = 0 kết quả |
| S-c | §4 "ngoài phạm vi: giao diện riêng ngoài CVAT". Nhưng màn người xác nhận (V4 Bước 0) là trang HTML, và QĐ 192 không giao CVAT cho Andy | SAD §4 ↔ RPT-046 V4 |
| S-d | Copilot khuyên SAD **không chứa ngưỡng / số thuật toán** (0,68 · 0,966 · 54 %). v1.4 có ghi số ở §1 | COPILOT.md §5 |

## 3. Mâu thuẫn giữa quyết định — Andy cần quyết (AIMS G01)
| # | Quy định cũ (còn hiệu lực trên giấy) | Quy định mới | Đề xuất của Claude |
|---|---|---|---|
| M1 | **SRS-CS-002 (QĐ 57):** khách mới **không vẽ bộ kiểm riêng**, gold khách tuỳ chọn · CS-009 holdout = video `_14` | **QĐ 319:** GOLD v1 vẽ độc lập theo V4, chia theo video ngay đầu + tập đo công | QĐ 319 thay QĐ 57 phần (ii) và CS-009 |
| M2 | **SRS-S1-005:** tên lớp từ 7 lớp Hydro, **"không gọi tên bằng ảnh mẫu (vector DINOv2 / logistic)"** | **QĐ 320:** DINOv2 + đặc tính (logistic) gọi lớp ở Stage 1 | QĐ 320 thay S1-005. Căn cứ: số EXP-118 là mới, trên nhãn AutoLine; số 0,427 cũ là của LVL |
| M3 | **CONS-040 A5:** tạm dừng GPT gọi tên M2 · **SRS-CS-004:** "Qwen local; GPT chỉ khi dữ liệu công khai" · bước 6 pipeline cùng câu | **QĐ 318:** VLM = GPT trước mắt (gọi tên + Discovery); QĐ 89 đã cho GPT trên mọi bộ | QĐ 318 thay A5 và CS-004 |
| M4 | **CONS-040 A1 / A3 / A4, SRS-S1-003, CLAUDE.md "2 điều phải nhớ" mục 2:** cold start = GPT zero-shot + người chốt; RF Hydro chỉ là ứng viên, không vào workflow | **QĐ 319:** RF-DETR 1 lớp = lưới vét trong workflow; mọi nguồn cùng chạy | QĐ 319 thay A1 / A3 / A4 / S1-003. CLAUDE.md sửa cùng lượt |
| M5 | **SRS-CS-005 / bước 7:** SAM 3 → mask → OBB **trước** người sửa · **CS-006:** good enough = 1 cổng trên gold | **QĐ 319:** SAM 3 tuỳ chọn **sau** người xác nhận · good enough = **2 cổng** (Gold + công người) | QĐ 319 thay CS-005 / CS-006 |

### 3a. M1 (Gold) — phân tích tư vấn GPT (Andy Tin #1678)
Nguồn: `docs/records/Andy_Note/GPT.md` (95 dòng, sha256 `d52f84f7c2683d03981efc14a8929e7cd0834514d0a03514ccb624e84f5c5c64`; Andy hỏi GPT, tệp có thể bị ghi đè ở lần hỏi sau). Đối chiếu với nguồn QĐ 57 (`20261101_andy_aln_qd57_khach_moi_khong_ve_lai.md`), QĐ 316, QĐ 319 và lưu đồ v1.1.

**Ý chính của GPT:** Gold là **cổng đánh giá**, không phải **điều kiện bắt đầu**. Khách mới chạy ngay ở chế độ người xác nhận. Nhãn sửa từ bản nháp máy là dữ liệu phát triển, không phải Gold. Muốn tuyên bố "good enough" thì phải có Gold vẽ độc lập. Không đủ video độc lập thì ghi INCONCLUSIVE, không ép chia tập.

| Ý GPT | Claude kiểm | Nhận? |
|---|---|---|
| Khách mới không cần Gold để bắt đầu | Đúng ý Andy khi duyệt QĐ 57 (#343: "nếu khách mới data mới phải vẽ lại là không tối ưu") | ✅ |
| Nhãn sửa từ nháp ≠ Gold độc lập (vd pilot T11) | Đúng; chính Claude đã nêu ở phiên 49 (Tin #1642). Pilot sau ALN-197 là máy điền sẵn (QĐ 191) | ✅ |
| Gold = điều kiện để **qua** cổng good enough; chưa có Gold → NOT EVALUABLE / INCONCLUSIVE, không tự PASS | Khớp QĐ 316 mục 2 ("chuyển Stage 1 phải qua cổng good enough trên gold") và ô 35 lưu đồ | ✅ |
| Ô 03 đổi thành "manifest + nhóm theo video + gán vai trò", không ép đủ 4 tập | Hợp lý cho khách vài chục ảnh | ✅ có sửa — xem sai 2 |
| Đặc tính đo được không cần Gold, nhưng xác nhận ngưỡng thì cần nhãn người + đánh giá độc lập; profile khớp ≠ ngưỡng chuyển giao (EXP-095) | Khớp QĐ 315 mục 2 · REF-018 V3 (0 dòng VALIDATED) · EXP-095 0 / 8 | ✅ (ghi vào FID-024 / 025 khi viết) |
| **"QĐ 57 vẫn được giữ nguyên"** | **Sai 1.** QĐ 57 có 2 mục khác: (1) cổng good enough = số đo trên **lô sửa đầu** · (2) nghiệm thu = ~10 ảnh **chấm điểm mù**. Chính GPT nói lô sửa không phải Gold, nên mục 1 **bị thay**. Chỉ giữ **tinh thần** "khách mới không phải vẽ để bắt đầu" | ⚠️ sửa |
| Gold "chỉ tạo khi cần đánh giá" | **Sai 2 (thiếu).** Nếu tới lúc cần chấm mới chọn ảnh làm Gold, thì người đã xem nháp của mọi video, nên không còn video độc lập. QĐ 319 mục 1 đặt chia **trước khi ai xem nháp** là vì vậy. Đúng phải là: **giữ chỗ** video Gold ngay khi nhận ảnh (ô 03, không ai xem nháp), **vẽ** Gold sau, khi cần chấm cổng | ⚠️ sửa |

**[QĐ 322, Andy Tin #1679 "DUYỆT VÀ VẼ LẠI"] ĐÃ LÀM:** lưu đồ v1.2 · SRS v3.8 CS-002 · SOFTWARE_ARCHITECTURE v1.4a. **Q-G đã trả lời:** Gold LineVue = `new_inspection_14` (QĐ 295).
**Hiệu chỉnh M1 đã duyệt:**
1. **Hai nhánh tách rõ:** (a) *bắt đầu vận hành có người xác nhận*: không cần Gold · (b) *tuyên bố good enough / lên Stage 1*: cần Gold độc lập (QĐ 316 mục 2).
2. **Ô 01** bỏ chữ "lô" (lô Stage 1 vào ô 39) → "Ảnh mới · khách / loại cáp mới".
3. **Ô 03** → "Manifest · nhóm theo video · gán vai trò · **giữ chỗ video Gold khi đủ video** (chưa ai xem nháp)". Không đủ video độc lập thì không giữ chỗ, ghi "Gold: chưa có".
4. **Ô 07** → "GOLD v1 · video đã giữ chỗ · **vẽ khi cần chấm cổng** · vẽ độc lập theo V4 · không train". Không là điều kiện bắt đầu.
5. **Ô 35** thêm kết quả **NOT EVALUABLE** (chưa có Gold hợp lệ), không bao giờ tự PASS.
6. **QĐ 57:** giữ tinh thần "không vẽ để bắt đầu". **Thay** mục 1 (cổng = lô sửa đầu) bằng 2 cổng QĐ 319. Mục 2 (~10 ảnh chấm điểm mù) thay bằng Gold V4 (với LineVue: `new_inspection_14`, QĐ 295). SRS-CS-002 sửa theo.

### 3b. Gold có trợ giúp nhưng không rò (Andy Tin #1684, tranh luận T38) — ĐỀ XUẤT, chờ Andy
Vấn đề Andy nêu: vẽ Gold "không xem gì" thì người sai / sót (người vẽ mù sót ~30 % vết máy thấy — EXP-045 / QĐ 191; mỗi người mỗi mức; mắt người không đo được khoảng cách sợi, độ sáng, tỉ lệ cáp mới — QĐ 222).
**Rò thật sự nằm ở đâu:** Gold bị rò khi **đầu ra của chính hệ thống đang được chấm** (box / lớp / điểm của cấu hình đóng băng ô 28) quyết định Gold có gì. Hệ thống sẽ được chấm "trúng" những gì nó đã gợi ý, và Gold sẽ sót đúng những gì nó cũng sót. Trợ giúp **không đến từ hệ thống đang chấm** thì không rò.
| Lớp trợ giúp | Gợi ý gì | Rò? | Cách giữ độc lập |
|---|---|---|---|
| **G1 Thước đo theo yêu cầu** | người khoanh vùng → máy **đo** (rộng / khe theo đơn vị sợi · sáng / tối so nền · dài) + hiện định nghĩa Phần A, ảnh mẫu / ảnh âm, ngưỡng đặc tả | **Không** về vị trí (máy không chỉ chỗ) | dùng **REF-018 V3 phiên bản khoá**, ghi vào từng box Gold. Đặc tả là chuẩn chung cho người và máy (ý Andy). Rủi ro còn lại: đặc tả sai thì Gold cũng sai theo → ghi cờ "lớp do thước quyết" để soát |
| **G2 Hai lượt** | lượt 1 vẽ không gợi ý → **khoá** → lượt 2 hiện gợi ý (trộn nguồn, ẩn nguồn và điểm) **chỉ để bổ sung vết sót** | có, nhưng **đo được** | box thêm ở lượt 2 gắn `them_sau_goi_y`, người vẽ lại theo V4 (không lấy box máy). Báo recall trên **cả 2 bản** (lượt 1 / đầy đủ); chênh lệch = mức lạc quan |
| **G3 Gợi ý từ nguồn khác** | ở lượt 2 dùng nguồn **không nằm trong cấu hình đang chấm** (vd model / cấu hình đời trước, pixel đặc tả thuần) | thấp | nếu buộc dùng chính cấu hình đang chấm thì gắn cờ "lạc quan" (đã có trong cách hiểu QĐ 57) |
Vận hành (ô 25 / 42, QĐ 308 / 309, EXP-119): máy điền sẵn để người xác nhận là đúng. **Gold khác vận hành:** không lấy y nguyên luồng điền sẵn đó làm Gold.
Chỗ đặt: ô 28a "Vẽ GOLD v1 theo V4 + G1 thước đo + G2 hai lượt" · giao thức ghi vào Annotation Spec V4 (EXP-113, QĐ 296) · trang vẽ cần công cụ đo (V4 Bước 0).

### 3c. RAG đã thử ở những dạng nào (Andy Tin #1690 "RAG quan trọng cho vết nhỏ elongated, đã từng thử")
| # | Dạng RAG | Ở đâu | Kết quả (nguồn) |
|---|---|---|---|
| R1 | **RAG ảnh qua GPT**: crop vết giống nhất (TOP_K = 1) → đưa vào prompt GPT quyết định | **nhóm khác trong dự án**, trên Hydro (CONS-065 phiếu §1.2 f, `ALN-CONS-065/nhom_rag_hydro_*.png`) | L4 không RAG F1@0,3 **0,52** ↔ RAG tốt nhất **0,50**; P@0,3 0,530 → **0,586**, báo nhầm khung lành 0,071 → **0,000**, nhưng R@0,3 0,512 → **0,443**. Mẫu = vết cắt tốt hơn cả ảnh. Chưa có chi tiết model / tập / cách chia |
| R2 | **DINOv2-kNN gọi lớp** (tra láng giềng gần nhất) | bảng kết quả BỘ FINAL (Hydro) · EXP-029 · EXP-118 C1 (LineVue) | Hydro 0,70 trên 2.452 vùng · EXP-029 LineVue E3 0,305 / Q4 0,51 **INCONCLUSIVE** · EXP-118 C1 kNN macro-F1 0,49 → 0,59 (sau vòng chấm), **thua C3 logistic + đặc tính** (đang dùng) |
| R3 | **RAG đặc tả nội bộ** (bảng đặc tả + DINOv2-kNN xếp hạng box RF) — W9 | EXP-106 (QĐ 273) | **KHÔNG ĐẠT**: 15 / 15 lượt chọn lại cấu hình cũ, R 0,421 không đổi |
| R4 | **Anchor 3 ảnh / lớp trong prompt GPT** | EXP-017 nhánh khám phá | **không chạy** (QĐ 78, tiết kiệm ~1.416 lượt) |
| R5 | **Few-shot 3 ảnh mẫu / lớp, Qwen local** | EXP-121 | README **DRAFT, chưa duyệt, chưa chạy** |
| R6 | DINOv2-kNN trên nhãn Andy v3 (bản đồ đặc trưng) | EXP-043 | README v0.1 **DRAFT, không có `runs/`** |
| (người) | ảnh mẫu Class Card REF-017 · bảng 40 ô EXP-072 làm thang "vùng li ti" (QĐ 300) | người gán | là "RAG cho người", dùng thật |
**Khoảng trống:** **chưa có thử nghiệm nào đo RAG riêng cho vết nhỏ / dài mảnh (elongated)**. R1 không tách theo cỡ vết; R3 hỏng vì luật gộp dài. Giả thuyết của Andy (RAG giúp vết nhỏ elongated) **chưa được kiểm**. Gợi ý từ R1: RAG tăng precision / giảm báo nhầm, không tăng recall; TOP_K = 1 dễ khuếch đại nhãn sai; kho mẫu mơ hồ thì RAG truyền mơ hồ.

### 3d. Kiểm chéo bản kiểm kê RAG của Copilot (`Andy_Note/COPILOT.md`, Andy Tin #1691)
**RAG đang dùng thật trong vận hành: KHÔNG có.** Nháp B (`stage1_nhap.yaml` `hang1_b_qd311`) = RF + NMS + top-7, GPT tắt, không gọi lớp. Chỉ có "RAG cho người" (ảnh mẫu Class Card REF-017, bảng 40 ô EXP-072).
| Copilot nói | Kiểm hồ sơ | Ô lưu đồ v1.4 | Kết luận |
|---|---|---|---|
| Image RAG GPT trên Hydro: L4 0,52 ↔ RAG crop 0,50, P tăng R giảm | **Đúng**, khớp CONS-065 phiếu §1.2 f (nhóm khác làm, chưa có chi tiết tập / model) | không có (sẽ là 15a) | tham khảo, không dùng |
| **Anchor Bank 112 ảnh / 679 box, top-1 0,48 / top-3 0,83, macro-F1 0,54 — "đã chứng minh giá trị cho naming"** | **Sai.** "112 ảnh / 679 box" là **số kế hoạch LVL đã xác định sai** (RPT-002 N4: thật ra 85 ảnh / 566 vết, CA-075 LVL). Số top-1 0,48 / top-3 0,80 / xáo 0,19 / lớp đông 0,32 là **LVL trên nhãn LineVue v1.5** (CONS-026 D2); top-3 0,83 là LVL-EXP-052 nhãn v1.5 (bảng kết quả L13, INCONCLUSIVE). Nhãn v1.5 **KHOÁ QĐ 92 — không trích, không làm căn cứ**. "macro-F1 0,54": không tìm thấy nguồn | — | **loại** — không có bằng chứng hợp lệ trên AutoLine |
| DINOv2-kNN "có tín hiệu cho classification" | Hydro: top-1 0,70 / top-3 0,90 trên 2.452 vùng (LVL-EXP-034, nhãn Hydro — dùng được) · LineVue AutoLine: EXP-029 **INCONCLUSIVE** · EXP-118 C1 kNN 0,59 **thua** C3 logistic + đặc tính 0,68 | 17 / 41 dùng **logistic**, không kNN | đúng trên Hydro, **không** đúng trên LineVue |
| EXP-106 chỉ đo ranking, không bác bỏ gọi lớp | **Đúng** (EXP-106 = xếp hạng box trúng / rác) | — | đồng ý |
| Specification RAG "đang thiết kế" | Đúng một phần: REF-018 V3 Phần D (`configs/ref018_v3/decision_spec.yaml`, `ref018_v3.py quyet_dinh_dong`) **đã có code + test**; 0 dòng OPERATIONAL_VALIDATED; chưa nối pipeline. Đây là **tra bảng tất định**, không phải RAG đúng nghĩa | 14–15 → 17 | đúng hướng (khớp QĐ 324), chưa vận hành |
| "Qwen + Class Card đang thử" (EXP-121) | **Sai**: README **DRAFT, chưa duyệt, chưa chạy** | — | chưa có số |
| Sơ đồ đề xuất: Decision Engine → **KEEP / REVIEW / REJECT** → **Qwen** gợi tên | **REJECT** trái QĐ 311 / 319 (không xoá candidate) + QĐ 316 mục 6 (máy không tự loại box theo hồ sơ) · **Qwen** gợi tên trái QĐ 318 (GPT trước mắt; Qwen chỉ khi đo đạt — QĐ 317) | 17–24 dùng PREFILL / REVIEW / CONFLICT / UNCERTAIN / NO_OPINION | **không nhận** 2 điểm này; nhận ý "kết hợp Specification + Image retrieval vào Decision Policy" |

**Copilot đề xuất khác với lưu đồ đã duyệt** (Andy chọn, không có bên nào sai rõ ràng):
| Chỗ | Lưu đồ v1.1 (QĐ 320) | Copilot | Claude |
|---|---|---|---|
| Kết quả Decision Policy | PREFILL · REVIEW · CONFLICT · UNCERTAIN · NO_OPINION · (L3) | KEEP · REVIEW · **REJECT** | giữ lưu đồ: "REJECT" trái với "không xoá candidate" (QĐ 311 / 319) |
| DINOv2 | logistic trên DINOv2 + đặc tính (EXP-118) | DINOv2-kNN | giữ logistic (đã có số); kNN là phương án đo sau |
| Tầng Specification | đặc tính nằm trong ô 14–15 + REF-018 | tách hẳn "Specification Database (Common + Cable Profile)" | nhận ý Copilot: SAD gồm 3 lớp tài liệu Architecture / Specification / Implementation |

## 4. Chữ "L1" đang mang 4 nghĩa (chéo kiến trúc ↔ AI 5 lớp)
| Nơi | "L1" nghĩa là |
|---|---|
| AIMS §8.2 / §8.3 (kiểm soát AI 5 lớp) | **L1 Output** · L2 Validation · L3 Governance · L4 Human gate · L5 Audit |
| QĐ 119 / 320, SAD, lưu đồ | **mức tự động**: L1 REVIEW · L2 PREFILL · L3 tự chấp nhận |
| Cây lớp v1.1 (`canonical_classes`) | **tầng cây**: `tang: L0 / L1 / L2 / L3` |
| FID-026 tiêu đề + §1 ("người L1"), Copilot ("Human L1 review"), AIMS §14.0 **L1–L8** (luật pipeline), §11d L1–L7 (sổ cái) | **người xác nhận** / số thứ tự luật. QĐ 320 mục 3 đã bỏ cách gọi "người L1" |

**[QĐ 321, Andy Tin #1675] ĐÃ LÀM phần AIMS:** 5 lớp kiểm soát AI đổi thành **K1–K5** (AIMS v2.22). 5 lớp là thiết kế của khuôn `ISO_lean_template`, không phải điều khoản ISO (ISO/IEC 42001 chỉ là khung chung). Các tên còn lại dưới đây vẫn chờ Andy.
Đề xuất: giữ **L1 / L2 / L3 chỉ cho mức tự động** (QĐ 320). Đổi tên các nghĩa còn lại: AIMS 5 lớp → **K1–K5** (kiểm soát) · cây lớp → **T0–T3** (tầng) · luật AIMS §14.0 / §11d → **P1–P8 / S1–S7** · FID-026 "người L1" → "người xác nhận". Đổi tên AIMS phải kèm sửa `check_docs` / test nếu có mã đọc chữ này (chưa kiểm).

**AIMS 5 lớp ↔ kiến trúc mới**, các chỗ AIMS chưa nói gì:
| Lớp AIMS | Kiến trúc mới cần | Hiện có |
|---|---|---|
| L1 Output | số GPT / DINOv2 đều ghi nguồn + thước (vd 0,68 macro-F1 ≠ 54 % trùng Andy, FID-026 §3.5b) | chưa có quy tắc |
| L2 Validation | prompt VLM khoá snapshot (SAD luật 9) · schema enum tên lớp | luật 9 có, schema còn 7 lớp |
| L3 Governance | ngân sách USD GPT dừng máy (FID-026 §3.6) · gold khoá (luật 1 = `leak_guard`) | ngân sách: chưa code |
| L4 Human gate | lớp lên L2 / L3 = Andy duyệt theo `cong_lop.yaml` | `cong_lop.yaml` **chưa có tệp** |
| L5 Audit | lineage Candidate Store · log request VLM | chưa code (FID-023 chưa viết) |
AIMS §8.3 cột L4 còn ghi "hook chặn commit / push khi đỏ", trong khi §8.4 (QĐ 275) nói hook này không nối. Hai mục trong cùng tệp lệch nhau. Dòng `Trạng thái:` đầu AIMS còn ghi "APPROVED v2.12; v2.13 chờ", trong khi bản thật là v2.21.

## 5. Ma trận đồng bộ (Copilot §3 + Claude kiểm)
| Tài liệu | QĐ mới nhất trong tệp | Lệch với QĐ 319 / 320 | Ưu tiên |
|---|---|---|---|
| SAD | 320 (v1.4) | §2 điểm 2, 6 · S-a…S-d | P0 |
| SRS v3.7 | 161 | M1–M5 · **chưa có yêu cầu** Candidate Store · đặc tính / hồ sơ cáp · cổng VLM · Decision Policy · mức tự động · tập đo công · vòng học có đặc tả | P0 |
| Bộ FINAL: CONS-040 v1.5 · RPT-012 v1.3 · lưu đồ html (vi + en) · `bo_chot.yaml` / `test_bo_chot.py` | 268 | M3 / M4. RPT-012 bậc 3 = CONS-040, nên kiến trúc cũ thắng theo luật. Ô "3 VLM finds items = GPT-6.1 Sol zero-shot" | P0 — cần QĐ: lưu đồ v1.1 vào bộ FINAL, thay `luu_do_stage_0_1_2` |
| CLAUDE.md | 319 (1 dòng) | "2 điều phải nhớ" mục 2 = kiến trúc cũ (M4) | P0 |
| AIMS v2.21 | 275 | §4: L1 trùng nghĩa · §8.3 ↔ §8.4 · dòng Trạng thái · v2.3 E10 (c) "bỏ other" | P1 |
| pipeline_map / pipeline.html | 320 (dòng dang_lam) | 12 bước cũ (bước 6 "GPT chỉ dữ liệu công khai", bước 7 SAM trước người) · dang_lam "nghiệm thu **B0**" trong khi cấu hình hiện hành là **B** (QĐ 311) · 53 ô chưa ánh xạ | P1 |
| FID-022…025 | — | **chưa viết** (Candidate Store · đặc tính · hồ sơ cáp · màn người xác nhận) | P0 (thiết kế) |
| FID-026 v0.2 | 320 | tiêu đề "người L1" · schema còn 7 lớp (đã ghi trong FID) | P0 |
| `configs/prompts/vlm_chon_lop.schema.json` | — | enum 7 lớp, thiếu ABRASION / OTHER | P1 (khi code FID-026) |
| `stage1_nhap.yaml` / `stage1_lo.py` | 311 | đúng **vận hành hiện hành**, không phải lỗi. Cần SAD ghi rõ đây là baseline | — |
| RPT-008 · REF-013 (bối cảnh gửi AI tư vấn) | 269 / 265 | chưa có kiến trúc mới. REF-013 lệch thì AI tư vấn mới nhận bối cảnh sai | P1 |

## 6. Đề xuất thứ tự sửa (chờ Andy)
1. **Andy quyết M1–M5** (bảng §3). Một câu "ok M1–M5" là đủ để Claude ghi QĐ 321.
2. **Andy trả lời Q-G và Q-L1** (§1b), và quyết **cách đặt tên L1** (§4): đồng ý K / T / P / S hay giữ nguyên.
3. Claude sửa cùng lượt (bộ FINAL luật 8):
   - **SAD v1.5:** điểm 2, 6 · S-a…S-d · nguyên lý QĐ 313 + 5 loại box · luật QĐ 316 · lớp Specification (QĐ 222 / 297).
   - **SRS v3.8:** M1–M5 · QĐ 295 / 304 / 306 / 311 / 313–317 · yêu cầu mới (Candidate Store, đặc tính, cổng VLM, Decision Policy, mức tự động, tập đo công).
   - **Bộ FINAL:** đưa lưu đồ v1.1 vào, sửa CONS-040 / RPT-012 / `bo_chot.yaml` / test.
   - **Các tệp khác:** CLAUDE.md · AIMS (tên L, §8.3, dòng trạng thái, E10) · pipeline_map (ánh xạ 53 ô + dang_lam = cấu hình B, nghiệm thu theo QĐ 295) · REF-013.
4. Sau đó mới tiếp **ALN-325 duyệt FID-026**.

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v0.2 | 2026-11-15 | Andy Tin #1673 "Copilot chỉ remind, Claude phải chủ động đọc các quy định hiện nay": §1b quét QĐ 162–320 × 7 tài liệu · lọc QĐ đổi luật / thiết kế chưa vào (313 · 316 · 314 / 315 · 317 · 304 / 306 · 222 / 297 · 295) · câu Q-G / Q-L1 |
| v0.1 | 2026-11-15 | Tạo theo Andy Tin #1672 + COPILOT.md |
