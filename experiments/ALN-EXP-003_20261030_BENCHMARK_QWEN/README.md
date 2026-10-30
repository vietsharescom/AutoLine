# ALN-EXP-003 — Benchmark Qwen3-VL 2B / 4B nf4: giây / ảnh và VRAM trên máy thật, môi trường AutoLine (GPU, không chấm điểm)
ID: ALN-EXP-003 | Version: v1.0 | Status: APPROVED | Date: 2026-10-30
Truy vết: SRS-P1-005
Owner: Andy Phan | Author: Claude AutoLine | Chạy: `python scripts/run_exp.py ALN-EXP-003 -- python experiments/ALN-EXP-003_20261030_BENCHMARK_QWEN/bench.py --config experiments/ALN-EXP-003_20261030_BENCHMARK_QWEN/config.yaml` | Phần nặng: `runs/ALN-EXP-003/` (ngoài git)
Dự án: AutoLine (project_id: autoline) | Train gộp nguồn? KHÔNG (không train) | Chỉ số chính theo E10: **không áp dụng** — đo tốc độ, không đo độ chính xác
Backlog: **ALN-050** · Căn cứ: [ALN-CONS-016 v0.2](../../docs/records/consultations/ALN-CONS-016_20261030_CONSULTATION_REPORT_BENCHMARK_QWEN.md) · QĐ 29, 39

## 1. Mục tiêu
**Câu hỏi:** trên RTX 2060 6 GB với môi trường AutoLine, cấu hình Qwen nào chạy ổn định, mỗi ảnh mất bao lâu, còn bao nhiêu VRAM?

**Kết quả dùng để:** chọn ứng viên model + `max_pixels` cho EXP-004, ước thời gian chạy toàn bộ dữ liệu.

**Không làm:** chấm độ chính xác · đọc hoặc lưu câu trả lời model · làm nhãn · cắt ô · CPU offload · dùng video gold LineVue.

**Số đã thấy (V0, công khai E11-5):** trọng số 2B 3,96 GiB, 4B 8,27 GiB · VRAM trống 4.476 MiB, nền Windows ~1,48 GB · LVL-EXP-017 §4.1 lượt chính thức: 2B fp16 đỉnh 4.437 MB, 1,93 s / ảnh; 4B nf4 đỉnh 3.573 MB, 2,83 s / ảnh, `max_pixels` 1.016.064, môi trường khác. **4B fp16 không thử:** trọng số lớn hơn cả card.

## 2. Kế hoạch + tiêu chí đạt (chốt TRƯỚC khi chạy — không sửa sau)
- **Ảnh:** cùng 20 ảnh Hydro + 20 ảnh LineVue cho mọi điều kiện, chọn bằng seed; loại `new_inspection_09`, `_14`, `old_old_defect_folder`. Tên tệp không vào prompt. Không lưu câu trả lời; đo trên ảnh chưa che thước vì không dùng nội dung.
- **Điều kiện (6):** 2B fp16, 4B nf4 × `max_pixels` 589.824 · 1.016.064 · 1.327.104. Mỗi điều kiện một tiến trình riêng, không offload.
- **Prompt:** một câu cố định yêu cầu JSON vùng nghi ngờ, không nêu tên lớp. Chưa phải prompt chốt của EXP-004. `max_new_tokens` 128, `do_sample` tắt.
- **Đo:** nạp model · 3 ảnh warm-up riêng từng điều kiện · giây / ảnh có đồng bộ CUDA · thời gian tới token đầu · token vào, ra · finish reason · parse JSON · kích thước sau processor · `allocated`, `reserved` · `nvidia-smi` lấy mẫu 0,5 s: dùng đỉnh, free thấp nhất · nhiệt độ, xung · OOM theo load / prefill / decode. Báo riêng Hydro, LineVue.

| Tiêu chí | Phục vụ | Ngưỡng | Đơn vị |
|---|---|---|---|
| B1 có ứng viên | chọn model | ≥ 1 điều kiện RUNNABLE hoặc RUNNABLE_WITH_RISK | điều kiện |
| B2 đo tin được | ước thời gian | mọi điều kiện có trạng thái; không có INVALID RUN chưa giải thích | điều kiện |

**Trạng thái mỗi điều kiện:** RUNNABLE: đủ 40 ảnh, không OOM, free thấp nhất ≥ 300 MiB · RUNNABLE_WITH_RISK: đủ ảnh, free < 300 MiB · OOM: ghi giai đoạn · INVALID RUN: lỗi harness / cấu hình, không tính là model không chạy được · TIMEOUT: quá trần 30 phút, ghi số ảnh xong. Ngưỡng 300 MiB + trần 30 phút do Claude đề xuất, Andy duyệt.

**Luật:** ĐẠT khi B1, B2 đạt. Không có ngưỡng tốc độ. 40 ảnh là **sàng lọc**: p95 của 37 mẫu chỉ mô tả.

**Kết quả nào cũng có việc tiếp:** có ứng viên → chạy thêm ≥ 100 ảnh rồi dùng cho EXP-004 · chỉ 2B có rủi ro → dùng 2B ở mức thấp hơn, hoặc 4B nf4 nếu ổn định hơn · 2 model đều OOM mọi mức → kiểm VRAM nền rồi Andy quyết · chọn theo thứ tự: ổn định → headroom → nhanh. **Chỉ là ứng viên, không kết luận chất lượng.**

**Kiểm theo bài học LVL (ALN-REF-008 §11c.7 · AIMS E11):**
| Ô | Điền |
|---|---|
| Đơn vị đếm + luật vết nhỏ (BH-M1) | ảnh; không có vết |
| Cách ghép: tâm 1–1 + chỉ số E10; số phụ nếu có (BH-M2) | không áp dụng |
| IoU + lý do theo cỡ box chuẩn (BH-M3) | không áp dụng |
| Nguồn gốc thước (người / model nào vẽ; không do ứng viên sinh) (BH-M4) | đồng hồ, torch, `nvidia-smi` |
| Luật kết luận 3 trạng thái ĐẠT / KHÔNG ĐẠT / INCONCLUSIVE + KTC (BH-M5) | luật §2; KTC không áp dụng |
| Chọn cấu hình / checkpoint trên tập nào; test / holdout đọc mấy lần (BH-M7 / M8) | không dùng nhãn, không chạm gold LineVue |
| Giao nhau train ↔ tập kiểm theo video + vết = 0 (lệnh kiểm) (BH-D3 / M9) | không có train; loại video gold bằng code |
| GPU dài: đã thử khô trên vài ảnh đúng bản code? ghi kết quả dần? (BH-P3) | thử khô 3 ảnh 2B; ghi jsonl từng ảnh |
| Số trích từ EXP khác ghi mã + lượt (thử / chính thức) + dòng (BH-R8, AIMS E14) | LVL-EXP-017 lượt chính thức §4.1, dòng 130–135, chỉ để đối chiếu |

## 3. Cách chạy (dữ liệu + thẻ ALN-DS, model, config.yaml, seed)
Dữ liệu ALN-DS-002, ALN-DS-003, chỉ đọc. Model `models/qwen3vl_2b`, `models/qwen3vl_4b`, chép từ LVL (QĐ 39), có manifest sha256, Apache-2.0. Tham số: [config.yaml](config.yaml). Ước công (V3, từ số LVL): 6 × 43 ảnh × ~3 s ≈ 15 phút + nạp model.

## 4. Kết quả (số ghi mức V0–V3; hình chèn tại chỗ)
**Lượt chính thức 1** (V0, 2026-10-30, `RUN_INFO.json`, `git_dirty: true`, [tong_hop.csv](results/tong_hop.csv)). 40 ảnh, 3 warm-up riêng; p95 chỉ mô tả.
| Điều kiện | Trạng thái | Sau processor | VRAM đỉnh torch (alloc / reserved MiB) | Free thấp nhất | Hydro p50 / p95 s | LineVue p50 / p95 s | Cắt length | Parse |
|---|---|---|---|---|---|---|---|---|
| 2B fp16 · 589.824 | RUNNABLE_WITH_RISK | 1024 × 576 | 4.265 / 4.322 | 219 | 2,04 / 2,34 | 2,01 / 2,16 | 0 | 40 / 40 |
| 2B fp16 · 1.016.064 | RUNNABLE_WITH_RISK | 1344 × 736 | 4.439 / 4.478 | 167 | 2,28 / 2,50 | 2,60 / 3,04 | 0 | 40 / 40 |
| 2B fp16 · 1.327.104 | RUNNABLE_WITH_RISK | 1536 × 864 | 4.624 / 4.662 | 107 | 2,52 / 6,19 | 2,56 / 2,74 | 2 | 38 / 40 |
| 4B nf4 · 3 mức | **INVALID RUN** | — | — | — | — | — | — | — |

- Khớp LVL-EXP-017: đỉnh 2B 4.439 so với 4.437 MB.
- **4B:** tiến trình crash mã 139 lúc nạp, **không phải OOM**, chưa kết luận về 4B. `bitsandbytes` tự chạy được trên GPU (V0). Crash ở đọc storage trong `transformers/core_model_loading.py:1215`; nạp trước vào RAM qua `state_dict` cũng crash ở `deepcopy` (`auto_factory.py:325`). Tệp model đọc được, sha khớp nguồn. Nguyên nhân chưa rõ, nghi tổ hợp thư viện + model nhiều shard (V3). Script thử ở [tien_kiem/](tien_kiem/).
- Lỗi harness: `tong_hop.csv` không ghi dòng cho tiến trình crash; đã phát hiện vì thiếu tệp 4B.
- Ước Hydro 4.798 ảnh ở 1.016.064: 4.798 × 2,28 s ≈ 3 giờ (V3, chưa tính nạp, chưa che thước).

## 5. Kết luận: ĐẠT / KHÔNG ĐẠT
**Chưa ĐẠT:** B1 đạt (2B chạy đủ cả 3 mức), B2 chưa đạt vì 4B INVALID RUN chưa giải thích. Status giữ APPROVED.

**Ứng viên tạm cho EXP-004: 2B fp16 @ 1.016.064:** 40 / 40 parse, không cắt, khớp LVL, nhưng **sát trần VRAM** (free thấp nhất 167 MiB < 300), mọi mức 2B đều có rủi ro. 1.327.104 bị cắt 2 ảnh, parse 38 / 40. Không phải kết luận chất lượng.

**Việc tiếp:** sửa nạp 4B (thử bản `transformers` khác trong môi trường riêng, hoặc gộp 1 shard) rồi chạy lại 3 điều kiện 4B · Andy quyết có làm không.

## 6. Đánh giá, bài học, vì sao không chọn phương án khác
Không thử 4B fp16, không thử 768 px: trọng số 8,27 GiB lớn hơn cả card (CONS-016).

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-30 | Kế hoạch (Andy Tin #429) |
| v1.0 APPROVED | 2026-10-30 | Sửa theo CONS-016 v0.2 + kiểm V0: 6 điều kiện theo `max_pixels`, nf4 là cấu hình chính 4B, trạng thái, không offload. **Andy duyệt** (QĐ 39, Tin #441 "ok") |
| v1.1 | 2026-10-30 | Ghi lượt 1: 2B xong, 4B INVALID RUN (crash 139 lúc nạp), Andy Tin #459 sắp compact |
