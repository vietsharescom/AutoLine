# ALN-RPT-018 — Nghiệm thu ALN-163: khoá gold E3 theo toàn cụm khung ở mọi pipeline (ALN-FID-013 v1.2 §3.3b)
ID: ALN-RPT-018 | Version: v1.0 | Status: DONE | Date: 2026-11-03
Truy vết: SRS-CS-011, SRS-CS-003 · [ALN-FID-013](../../../features/ALN-FID-013_20261030_BO_CHAN_RO.md) v1.2 APPROVED (QĐ 115) §3.3b · QĐ 114 · CA-027 · CA-028 · backlog ALN-163
Owner: Andy Phan | Author: Claude AutoLine | Project: AutoLine (`project_id: autoline`)
Stage: 0
Yêu cầu: Andy phiên 19 — *"bất cứ thử nghiệm nào cũng phải có kế hoạch và báo cáo"* · 4 điểm bổ sung · *"Thiếu 1–4"* · QĐ 114 · *"…ALN-FID-013… approve"* (QĐ 115)

## 0. Tóm tắt
| Câu hỏi | Trả lời (V0 — chạy thật 2026-11-03) |
|---|---|
| Làm gì | Bộ chặn rò tự khoá **toàn bộ cụm khung** chứa 20 ảnh gold E3 (gom trên toàn kho LineVue, khoảng hở > 30 khung → cụm mới, gộp `anomaly` / `good` cùng lượt quay), áp ở **mọi lần dựng tập / train RF-DETR** trên LineVue + anchor VLM + nhãn giả |
| Khoá được gì | 20 cụm / **97 ảnh kho**; ngoài 20 ảnh E3, ảnh đã gán nhãn nằm trong cụm khoá chỉ có **P19** (cụm của E3-02, cách 45 khung) và **P17** (cụm của E3-07, cách 84 khung). P18 và 22 ảnh pilot khác không dính |
| Hồi tố | **13 / 13** thư mục train RF-DETR đã dựng (EXP-021 `dataset_T0/T1_f1–5`, EXP-025 `dataset_f1–3`; EXP-022 / 026 dùng lại dataset EXP-021) **dừng R20** — đều có ô cắt từ P17 / P19. **0 ô** cắt từ chính ảnh E3 |
| Tiêu chí FID §4 8–17 | **8 / 10 ĐẠT**, 2 đạt một phần (15, 17 — điểm vào chưa có code; xem §2) |
| Hệ quả cần Andy biết | Dữ liệu train cũ của EXP-021 … 026 **không train lại được** (đúng QĐ 114). **EXP-026 đang train** ở cửa sổ phiên 18 vẫn chạy (tiến trình đã nạp code cũ; 24 / 36 lượt lúc kiểm) — **nếu dừng giữa chừng thì chạy tiếp sẽ bị guard chặn** (§4) |

## 1. Đã làm (theo FID-013 v1.2 §3.3b)
| Mục FID | Làm ở | Ghi chú |
|---|---|---|
| 1 `gold_images` | `configs/gold_registry.yaml` | 20 ảnh E3 (mã · đường dẫn · sha · lượt quay · khung) chép từ danh sách khoá `8489faa9…`; nhãn `86e6344f…`; `kho`, `gap_khung: 30` |
| 2 khoá theo cụm | `src/autoline/leak_guard.py`: `lv_clusters` · `gold_lock` · `gold_hit` | Guard **tự** kiểm sha danh sách + khớp từng ảnh, **tự** gom cụm từ kho — không tin trường `cum` đã ghi (CA-027). Vùng khoá = [mép cụm − 30, mép cụm + 30] theo lượt quay. Cùng lượt quay gold mà không có số khung → INCONCLUSIVE |
| 2 (mọi bộ chặn) | `check_no_gold` (train / nhãn giả → R20 / R31) · `check_anchors` (R30) · `check_train_images` / `check_train_dir` (đường train thật: thư mục COCO ô `MA__tK.jpg`, dòng dõi tra từ bộ nhãn đã đăng ký `configs/data_sources.yaml`) | `preflight('train', images=… / dataset_dir=…)` |
| 3 nối dây | `a.py` `buoc_du_lieu` / `buoc_train` · `h.py` `train` · `lc.py` `du_lieu` / `train` · `dv.py` `train` — **chỉ thêm 1 lời gọi guard trước dựng tập / `.train(`** | khai ở `configs/guard_points.yaml` (`diem_thu_nghiem`); `scripts/s1_stage0.py` ngoài LineVue (chỉ Hydro) — khai `ngoai_linevue` có lý do |
| 4 hồi tố | `scripts/e3_khung_gan.py` → `runs/ALN-163/khung_gan.json` | §3 |
| 5 giới hạn bắt buộc | `scripts/check_docs.py` `stage0_gioi_han` · mẫu `experiments/EXP_TEMPLATE.md` (dòng `Stage:` + mục "Giới hạn gold E3") | README / RPT có `Stage: 0` hoặc `cham_tren: gold_e3` thiếu `CUNG_VIDEO_KHAC_KHUNG` → check_docs đỏ, hook chặn commit |
| 6 khung gần nhất | `scripts/e3_khung_gan.py` | 20 ảnh × 13 thư mục, Δ + số ảnh trong ±100 / ±300 / ±1.000 |
| 7 canary ảnh thật | `tests/test_leak_guard_e3.py` T5g / T5h / T5k | chạy trên 20 ảnh E3 thật + kho thật; máy không có dữ liệu → skip |
| 8 mọi pipeline | xem §2 tiêu chí 17 | |
| (một luật) | `scripts/data_table.py` gọi `leak_guard.lv_clusters` | bảng dataset mục "Kiểm rò theo cụm khung" và guard dùng **cùng hàm** — test `test_cum_guard_trung_bang_dataset` |
| (gốc CA-027) | `scripts/chon_e2_e3.py` `kiem(…, cum_toan_kho=…)` | chọn tập sau này kiểm cụm trên **toàn kho**; test trên danh sách thật bắt đúng E3-02 / E3-07 |

## 2. Tiêu chí FID-013 §4 (chốt trước) — kết quả
| # | Tiêu chí | Kết quả | Bằng chứng |
|---|---|---|---|
| 8 | Canary T5b–T5f đỏ / xanh đúng bảng §5 | **ĐẠT** | `tests/test_leak_guard_e3.py`: T5b (ảnh gold · trùng sha đổi tên) · T5c (cùng cụm nối qua ảnh kho · ảnh mới sát mép cụm) · T5d (không chặn nhầm: ngoài cụm + gap, lượt khác) · T5e (ô dẫn xuất) · T5f (không số khung → INCONCLUSIVE) · danh sách gold bị sửa → EVID |
| 9 | Registry ra đủ 20 / 20 ảnh E3, sha khớp `8489faa9…` | **ĐẠT** | T5g |
| 10 | Không chặn nhầm pilot | **ĐẠT theo QĐ 114** — 23 / 25 qua; **P17 / P19 bị chặn đúng luật cụm** (bản v1.2 trước QĐ 114 ghi 25 / 25) | T5k |
| 11 | Hồi tố EXP-021 … 026 | **ĐẠT** — bảng §3 | `runs/ALN-163/khung_gan.json` |
| 12 | 4 / 4 script gọi guard trước train / dựng tập; T5i xanh repo + đỏ với script giả | **ĐẠT** (6 hàm trong 4 tệp) | `tests/test_guard_wiring.py` T5i |
| 13 | T5g 20 / 20 + T5h đỏ R20 | **ĐẠT** | T5g · T5h |
| 14 | `khung_gan.json` đủ 20 ảnh × mọi tập | **ĐẠT** — 20 × 13 | §3 |
| 15 | T5j đỏ với README `Stage: 0` thiếu giới hạn; repo thật 0 vi phạm | **ĐẠT phần tài liệu.** Phần "tệp kết quả chấm E3 thiếu `limitations` → từ chối" **chưa làm** — chưa có code chấm E3; làm cùng code bước 2a (README 2a sẽ ghi) | T5j |
| 16 | Guard gom cụm ra đúng 2 cụm dính pilot | **ĐẠT** — 20 cụm / 97 ảnh kho; dính: E3-02 ↔ P19, E3-07 ↔ P17 | T5k · `test_cum_guard_trung_bang_dataset` |
| 17 | Mỗi điểm vào bảng mục 8 đỏ đúng mã với ảnh E3 | **Một phần:** train (manifest · `images=` · thư mục COCO) R20 · nhãn giả R31 · anchor VLM R30 **ĐẠT**. **Chọn lô Stage 1 / task CVAT duyệt / fit / augment / chọn ngưỡng / import**: chưa có code điểm vào → khai + canary khi viết (FID §3.3b-8) | T5l (3 test) |

Toàn bộ: **921 test xanh** (thêm 18 test `test_leak_guard_e3.py`, 2 T5i, 2 chọn E2 / E3, 4 bảng dataset) · `check_docs` 0 · `data_table --check` 0.
Trạng thái RPT-007 cho R20 trên đường train thử nghiệm LineVue: **có code + canary + gọi ở mọi điểm vào trong phạm vi + chạy trên dữ liệu thật + bằng chứng**; còn thiếu integration test động "guard lỗi thì `.train(` không chạy" (T5i là kiểm tĩnh thứ tự lời gọi) → **chưa ghi ENFORCED** (FID §3.10).

## 3. Hồi tố + khung gần nhất
![Hồi tố 13 thư mục](figs/hoi_to.png)

| Thư mục | Ô (train / valid) | Guard | Ô vi phạm |
|---|---|---|---|
| EXP-021 `dataset_T0_f1` … `f5` | 63–60 / 12–18 | **FAIL R20** | 6 mỗi thư mục (P17 / P19) |
| EXP-021 `dataset_T1_f1` … `f5` | 75–108 / 12–18 | **FAIL R20** | 6–12 |
| EXP-025 `dataset_f1` … `f3` | 250–345 / 45–60 | **FAIL R20** | 30–40 |
0 ô cắt từ chính ảnh E3 ở cả 13 thư mục (kiểm cùng lượt với CA-027: 26 tập train / valid).

![Khung gần nhất từng ảnh E3](figs/khung_gan_nhat.png)

Ảnh E3 → ảnh pilot gần nhất cùng lượt quay (giống nhau ở 13 thư mục vì cùng 25 ảnh pilot): **≤ 100 khung: 2** (E3-02 / P19 Δ 45 · E3-07 / P17 Δ 84 — cùng cụm) · **101–1.000: 3** (E3-12 / P08 Δ 450 · E3-10 / P14 Δ 486 · E3-11 / P08 Δ 624 — khác cụm, không chặn) · **> 1.000: 15**. Khung đọc từ tên tệp, fps chưa biết.

### Giới hạn gold E3
`CUNG_VIDEO_KHAC_KHUNG`: gold E3 cùng 14 lượt quay với ảnh pilot, khác cụm khung (gom toàn kho, gap 30) — **không phải "độc lập theo video"**. Ảnh cùng cụm gold phải loại khỏi train (QĐ 114: P17 / P19 · CA-027); kiểm ở `data/DATASET_TABLE.md` mục "Kiểm rò theo cụm khung" + guard `preflight('train', …)`. 3 ảnh E3 cách pilot 450–624 khung (khác cụm) chưa so pixel.

## 4. Hệ quả cho các thử nghiệm đang có
- **EXP-021 / 022 / 025 / 026: dữ liệu train cũ có P17 / P19 → guard chặn mọi lần train lại.** Số đã báo của các EXP này chấm trên **fold pilot**, không chấm trên E3 → không phải sửa kết quả; nhưng **model của chúng không được dùng để chấm gold E3** (P17 / P19 cùng cụm E3-02 / E3-07).
- **EXP-026 đang train** (cửa sổ phiên 18, đã nạp code trước khi sửa): chạy tiếp bình thường; **nếu dừng giữa chừng, `dv.py --buoc train` lần sau sẽ dừng R20 ở lượt đầu chưa xong.** Khi đó cần Andy quyết: (a) dừng EXP-026 ở số lượt đã có · (b) README mới dựng lại tập không P17 / P19 (khác thiết kế EXP-026 đã duyệt). `--buoc cham` không gọi train → không bị chặn.
- **Bước 2a (ALN-156):** dựng tập mới từ 23 ảnh pilot (trừ P17 / P19) → guard qua; README 2a phải có `Stage: 0` + mục "Giới hạn gold E3" + `limitations` trong tệp kết quả (tiêu chí 15 phần còn lại).

## 5. Giới hạn
- Bộ chặn chỉ chặn luật đã code; không phủ R24 (pretrain), R28, trí nhớ người (Andy đã vẽ cả pilot lẫn E3).
- Cụm là **giao thức gom theo số khung** (gap 30), không phải bằng chứng vật lý; chưa so pixel các cặp gần (450–624 khung).
- Điểm vào chưa có code (chọn lô Stage 1, CVAT duyệt, fit / augment, import) chưa được nối — khai khi viết.

## 6. Việc tiếp
1. Andy: đóng CA-027 / CA-028 · commit (gồm code guard — **commit trước khi chạy `dv.py --buoc cham`**, câu 9) · push.
2. ALN-162: EXP-026 chấm khi đủ 36 lượt (không bị chặn).
3. ALN-156: README 2a DRAFT (23 ảnh pilot, `Stage: 0`, ngưỡng YES / NO Andy chốt trước, ~0,2 USD GPT) → Andy duyệt.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.0 | 2026-11-03 | Nghiệm thu ALN-163 (phiên 19): tiêu chí 8–17, hồi tố 13 thư mục, khung gần nhất, hệ quả EXP-026 |
