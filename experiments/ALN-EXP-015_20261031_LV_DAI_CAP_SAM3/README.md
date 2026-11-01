# ALN-EXP-015 — LineVue: tìm dải cáp bằng Qwen + SAM 3, đo chất lượng mask (trước thu gọn khung)
ID: ALN-EXP-015 | Version: v0.1 | Status: DRAFT | Date: 2026-10-31
Truy vết: SRS-DATA-006, SRS-DATA-005, SRS-DATA-013, SRS-CS-002
Owner: Andy Phan | Author: Claude AutoLine | Chạy (sau APPROVED): `python scripts/run_exp.py ALN-EXP-015 -- python experiments/ALN-EXP-015_20261031_LV_DAI_CAP_SAM3/dai_cap.py --config experiments/ALN-EXP-015_20261031_LV_DAI_CAP_SAM3/config.yaml --buoc <kho|qa|du>` | Phần nặng: `runs/ALN-EXP-015/` (ngoài git)
Dự án: AutoLine (project_id: autoline) | Train gộp nguồn? KHÔNG (không train) | Chỉ số chính theo E10: **không áp dụng**, vì đây là đo chất lượng mask, không chấm dự đoán lỗi
Backlog: **ALN-038** · Căn cứ: [QĐ 53](../../docs/records/source/20261031_andy_aln_qd53_day_cap_linevue_truoc_thu_gon_khung.md) · [FID-003 v1.2 APPROVED](../../docs/features/ALN-FID-003_20261030_CHUAN_HOA_ANH.md) §3.2, §3.4 · [FID-013 v1.0 APPROVED](../../docs/features/ALN-FID-013_20261030_BO_CHAN_RO.md) §3.2 · [EXP-011 DONE KHÔNG ĐẠT](../ALN-EXP-011_20261029_LV_TRUNG_NOI_DUNG/README.md) · EXP-003 (ứng viên Qwen)

## 1. Mục tiêu
**Câu hỏi:** trên ảnh LineVue **không thuộc video gold**, cách làm đã duyệt ở FID-003 v1.2 §3.2 (Qwen tìm khung "the cable" → SAM 3 → mask, 5 cờ chất lượng) cho mask dải cáp **đúng và đủ tin** để làm đầu vào cho thu gọn khung (ALN-117 / EXP-001) không?

**Vì sao làm bây giờ:** EXP-011 KHÔNG ĐẠT: đo dịch chuyển trên cả ảnh không tin được (T1 Hydro 347 px ngoài 380–480; T3 18,6 %). Thu gọn khung phải đo **trên dải cáp**. Andy chọn (a) "ok a" → QĐ 53.

**Không làm:**
- Không viết FID mới: cách làm + cờ đã APPROVED ở FID-003 v1.2.
- Không chạm video gold `new_inspection_09`, `new_inspection_14` (đường (b) FID-003 §3.2 chỉ chạy trong chiến dịch chấm FID-006). Không dùng `old_old_defect_folder` (cách ly).
- Không tìm lỗi, không đặt tên lớp, không tạo nhãn giả. Qwen ở đây chỉ tìm cáp: **ngoại lệ bootstrap** FID-003 §3.2.
- Không tô nền, không tạo ảnh dẫn xuất cho train (tô nền LineVue là bước sau, theo hợp đồng FID-003 §3.5).
- Không gửi ảnh ra ngoài (không GPT, không API). Chỉ model local.
- Không đo thu gọn khung (việc của EXP mới sau ALN-117).

**Số đã thấy (V0 / dẫn nguồn):**
- LineVue `data/raw/linevue`: 2.241 ảnh `.jpg` (đếm phiên này, V0). Trừ 420 ảnh gold (194 + 226, `configs/gold_registry.yaml`) và 39 ảnh cách ly (RPT-007 §3e) → **ước 1.782 ảnh** (V3, script đếm lại bằng code).
- LVL-EXP-022 v1.5 §4.1 (lượt chính thức, môi trường khác, chỉ để đối chiếu): 882 / 882 ảnh có mask · mask trung vị 15,9 % ảnh (7,6–25,3 %) · 3 cờ `sam3_iou_lt_0.9` · kiểm mắt 19 / 20 đúng (ảnh sai là ống thép).
- EXP-003 §5: ứng viên tạm Qwen3-VL **2B fp16 @ `max_pixels` 1.016.064**, sát trần VRAM (free thấp nhất 167 MiB).

## 2. Kế hoạch + tiêu chí đạt (chốt TRƯỚC khi chạy — không sửa sau)
**Ba bước, có điểm dừng:**
1. **`kho` — thử khô 3 ảnh:** kiểm script, bộ chặn, VRAM. Không tính kết quả.
2. **`qa` — 30 ảnh kiểm mắt:** chọn bằng seed, rải đều theo video × cờ khách (`anomaly` / `good`), loại video gold + cách ly bằng code. Sinh ảnh ghép (ảnh · box Qwen · viền mask). **Andy chấm (M2) → dừng.** Chỉ chạy bước 3 khi M2 đạt.
3. **`du` — toàn bộ ảnh không gold:** tính M1, M3, M5, M6.

| Tiêu chí | Ngưỡng | Đơn vị |
|---|---|---|
| **M1** phủ | Ảnh **PASS** (không cờ nào) ≥ **90 %** số ảnh bước `du`. Báo đủ PASS / REVIEW / FAIL + mã cờ theo video | ảnh |
| **M2** kiểm mắt (Andy) | 30 ảnh bước `qa`, Andy chấm mỗi ảnh: **Đ** đúng dải cáp · **T** đúng cáp nhưng thiếu phần thấy rõ (sợi chìa, đoạn cáp) · **S** sai vật / sai vùng. Đạt khi **Đ ≥ 27 / 30** **và** mọi ảnh **S** đều đã bị cờ (REVIEW / FAIL), tức **0 ảnh S mà PASS** | ảnh |
| **M3** không lệch theo nhãn khách | Chênh tỉ lệ PASS giữa ảnh `anomaly` và `good` **≤ 10 điểm %**; báo theo video. Có video mất hết ảnh PASS → báo Andy (FID-003 §3.4 báo cáo loại trừ) | ảnh |
| **M4** bộ chặn R16 / R17 | **100 %** request Qwen đi qua `leak_guard.build_request` + `preflight("vlm_call", request=…)`; 0 vi phạm `check_text` trên request + log. Canary trong test: request chèn `val_anomaly_x.jpg` → **dừng R16**; chèn `C02_B01_frame_000376` → **dừng R17** | request |
| **M5** lặp lại | Chạy lại 10 ảnh bước `qa` trong tiến trình mới, cùng config: box Qwen giống hệt **và** IoU mask ≥ **0,99** ở 10 / 10 ảnh | ảnh |
| M6 chỉ báo cho bước sau (không có ngưỡng) | Góc trục cáp (PCA trên mask) · bề rộng dải · độ lệch góc giữa 2 ảnh liền nhau cùng video. Dùng để thiết kế EXP thu gọn khung | ảnh / cặp |
| **Cả lượt** | **ĐẠT** = M1 + M2 + M3 + M4 + M5. **INCONCLUSIVE** = M2, M4 đạt nhưng M1, M3 hoặc M5 không → Andy quyết (sửa prompt = phiên bản README mới + lượt mới). **KHÔNG ĐẠT** = M2 hoặc M4 không đạt, hoặc script lỗi | — |

**Cờ chất lượng (FID-003 v1.2 §3.2, không đổi):** `no_box` · `empty_mask` · `mask_lt_1pct` · `mask_gt_40pct` · `sam3_iou_lt_0.9`. Xếp: không cờ → PASS · `sam3_iou_lt_0.9` hoặc `mask_gt_40pct` → REVIEW · `no_box`, `empty_mask`, `mask_lt_1pct` → FAIL. Thiếu `status` / mask không tìm thấy / hash mask lệch → FAIL (FID-003 §3.4). **PASS chỉ nói mask đạt chất lượng, không cấp quyền dùng cho train.**

**Kiểm theo bài học LVL (ALN-REF-008 §11c.7 · AIMS E11):**
| Ô | Điền |
|---|---|
| Đơn vị đếm + luật vết nhỏ (BH-M1) | ảnh (M1–M5) · request (M4) · cặp ảnh liền nhau (M6) |
| Cách ghép: tâm 1–1 + chỉ số E10; số phụ nếu có (BH-M2) | không áp dụng |
| IoU + lý do theo cỡ box chuẩn (BH-M3) | IoU chỉ dùng ở M5 (mask lượt 1 với lượt 2), không phải IoU vết |
| Nguồn gốc thước (BH-M4) | M2 do **Andy** chấm bằng mắt · cờ do code · không dùng model khác làm thước |
| Luật 3 trạng thái (BH-M5) | bảng §2; KTC không áp dụng (đếm toàn bộ) |
| Chọn cấu hình trên tập nào; test / holdout đọc mấy lần (BH-M7 / M8) | prompt + model + ngưỡng chốt trước ở config; **không chạm gold LineVue**; không chọn lại theo kết quả trong cùng lượt |
| Giao nhau train ↔ tập kiểm theo video + vết = 0 (BH-D3 / M9) | không có train. Loại video gold + cách ly bằng `leak_guard.load_registry`, ghi số ảnh bị loại vào `RUN_INFO.json` |
| Thử khô (BH-P3) | bước `kho` 3 ảnh; ghi `jsonl` từng ảnh, chạy tiếp được khi dừng giữa chừng |
| Số trích từ EXP khác (BH-R8, AIMS E14) | LVL-EXP-022 v1.5 §4.1 (lượt chính thức) · EXP-003 v1.1 §5 · EXP-011 v1.0 §4 |

## 3. Cách chạy (dữ liệu + thẻ ALN-DS, model, config.yaml, seed)
- **Dữ liệu (chỉ đọc):** `data/raw/linevue/` (ALN-DS-003). Trước khi chạy: `python scripts/data_table.py --check` phải ra 0 biến động.
- **Model (local, không gửi ra ngoài):**
  - `models/qwen3vl_2b` fp16, `max_pixels` 1.016.064, `do_sample` tắt, `max_new_tokens` 128 (EXP-003).
  - `models/sam3` (`Sam3TrackerModel`, fp16) nhận box → 1 mask.
  - Chạy tuần tự: Qwen hết ảnh → dọn VRAM → SAM 3 (FID-003 §3.2).
- **Prompt Qwen (chép nguyên văn LVL-EXP-022 D1, sha ghi trong config):** *"Locate the power cable (the thick braided metal wire) in this image. Output a JSON list only: [{"bbox_2d": [x1, y1, x2, y2], "label": "cable"}]."* Lấy box điểm cao nhất; nhiều box hay JSON hỏng → ghi lý do, cờ `no_box`.
- **Khác LVL-EXP-022:**
  - **Không nới mask 12 px.** FID-003 §3.1 cấm nới trơn; dải sát mép mask là vùng `U` (giữ), tính ở bước tô nền sau.
  - Ảnh gửi Qwen là **pixel + mã mờ** `opaque_image_id` (`leak_guard.canonical_pixels` → `opaque_image_id`), mã hoá lại JPEG nên không mang EXIF / tên. Không truyền đường dẫn vào hàm gọi model.
  - Mỗi request qua `leak_guard.build_request` → `preflight("vlm_call", request=…)` trước khi gọi. Log, cache, kết quả chỉ khoá theo mã mờ.
- **Đầu ra:**
  - Trong git (không tên tệp khách): `results/dai_cap.csv` (mã mờ, video, cờ khách, box, điểm SAM 3, % mask, cờ, status, `mask_sha256`, góc trục, bề rộng dải) · `results/tong_hop.json` (M1–M6) · `results/qa_andy.csv` (Andy điền M2) · `RUN_INFO.json`.
  - Ngoài git `runs/ALN-EXP-015/`: mask PNG · bảng nối mã mờ → đường dẫn (chỉ bộ chấm đọc, FID-013 §3.2) · ảnh ghép kiểm mắt `qa/*.jpg`.
- **Tham số:** `config.yaml`: seed `20261031`, số ảnh `kho` 3 · `qa` 30, model + revision + sha, prompt sha, ngưỡng cờ, ngưỡng M1–M5.
- **Script:** `dai_cap.py` viết **sau** khi README APPROVED; dùng lại `leak_guard`, `manifest` (FID-005). Test đỏ trước cho M4 (canary R16 / R17) và cờ / status.
- **Ước công (V3):** `du` ~1.782 ảnh × (~2,3 s Qwen + ~1 s SAM 3) ≈ 1,5–2 giờ GPU · **Andy ~15 phút** chấm 30 ảnh (M2). Chi phí 0 USD. Không tải thêm model.
- **Licence:** Qwen3-VL Apache-2.0 · SAM 3 theo `models/sam3/LICENSE` (SAM License), dùng nội bộ thử nghiệm như LVL; bảng quyền đầy đủ ở CT-003 / SRS-DATA-015.

## 4. Kết quả (số ghi mức V0–V3; hình chèn tại chỗ)
_(chưa chạy)_

## 5. Kết luận: ĐẠT / KHÔNG ĐẠT
_(chưa chạy)_

## 6. Đánh giá, bài học, vì sao không chọn phương án khác
- **Vì sao Qwen + SAM 3, không dùng luật màu như Hydro:** LineVue không có nền xanh cố định; nền là rừng, đất, cỏ, robot (LVL-EXP-022). Cách làm này đã được duyệt ở FID-003 §3.2.
- **Vì sao kiểm mắt trước khi chạy đủ:** LVL-EXP-022 sai 1 / 20 ở ảnh ống thép mà cờ không bắt được bằng % mask; M2 đòi mọi ảnh sai phải bị cờ.
- **Không chọn:**
  - (a) bỏ qua dải cáp, đo thu gọn khung trên cả ảnh: EXP-011 đã KHÔNG ĐẠT.
  - (b) tìm cáp bằng đường thẳng / luật cạnh: LineVue có cáp xa, cáp nghiêng, thanh kẹp song song cáp; dễ bám vật khác.
  - (c) chỉ SAM 3 với chữ "cable" không có box Qwen: chưa thử ở AutoLine; FID-003 đã chốt Qwen box → SAM 3.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-31 | Kế hoạch (QĐ 53, ALN-038): đo mask dải cáp LineVue theo FID-003 v1.2 §3.2; 3 bước kho → qa (Andy chấm) → du; M1–M6; nối bộ chặn R16 / R17 lần đầu. Chờ Andy duyệt |
