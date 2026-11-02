# ALN-EXP-017 — N1: gọi tên lớp trên box chuyên gia Hydro — so sánh chính M2 (thuộc tính + luật G5) vs M1 (GPT chọn thẳng)
ID: ALN-EXP-017 | Version: v1.3 | Status: DONE | Date: 2026-11-01
Truy vết: SRS-CS-001, SRS-S1-005 · CONS-028 F07, F08, F09, F13, F14, F28, F29 (QĐ 59) · FID-014 v1.3 DONE (QĐ 77) · FID-007 v1.4 D1b · FID-000 §3.9–§3.10 | Bước pipeline: 2 · J01 (cổng bước 2: "N1 xong")
Owner: Andy Phan | Author: Claude | Chạy: `python scripts/run_exp.py ALN-EXP-017 -- python experiments/ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/n1.py --chinh-thuc` · thử khô: `python …/n1.py --thu-kho` | Phần nặng: `runs/ALN-EXP-017/` (ngoài git)
Dự án: AutoLine (project_id: autoline) · Backlog **ALN-119** | Train gộp nguồn? **KHÔNG** (không train; GPT chỉ đọc ảnh Hydro công khai — QĐ 3 / 8, CLAUDE.md điều 3) | Chỉ số chính: top-1 macro theo lớp (F29), không phải chỉ số E10 phát hiện

## 1. Mục tiêu
Trả lời **một câu đăng ký trước** (F29): trên cùng vùng Hydro có nhãn chuyên gia, **M2** (GPT chỉ trả 12 thuộc tính T1–T10, T11a, T11b → engine `g5.py` suy lớp) có gọi tên **tốt hơn đủ nhiều** so với **M1** (GPT chọn 1 trong 7 lớp + `uncertain`) để đáng giữ tầng thuộc tính + luật không. Kết quả quyết giữ / hạ cấp G5 theo bảng F07 (§2.3), rồi **khoá bước khai báo lớp** (F28: N1 chạy một vòng).
**Không** trả lời: GPT có gọi tên tốt trên LineVue không (F07: kết quả Hydro **không** suy cho LineVue) · mức (light / important…) — engine không đoán mức (FID-007 C5) · GPT tìm vùng (N2, ALN-120).

## 2. Kế hoạch + tiêu chí đạt (chốt TRƯỚC khi chạy — không sửa sau)
### 2.1 Đơn vị + mẫu (V0 2026-11-01, đếm bằng loader EXP-016 `do.nap` trên `data/raw/cableinspect_ad/`)
- **Đơn vị = (nhóm vết, lớp)**, như T01 (RPT-009 §4.1). V0: **3.864 box → 236 đơn vị, 193 nhóm**; 0 nhóm nằm ở 2 fold.
- **Mỗi đơn vị 1 box** chọn bằng seed (đề xuất `20261105`): ưu tiên box **không chạm** box lớp khác cùng khung **và không sát mép ảnh** (E-03: box sát mép thiếu thông tin); hết cách → lấy box còn lại, ghi cờ `da_nhan` (lớp chồng) / `edge_cut`. Không lấy nhiều khung của cùng đơn vị (K20: khung kề làm nhất quán cao giả).
- Theo lớp (tổng · **không xem khi đặt luật** · **đã xem khi đặt luật** = 67 nhóm REF-011: bảng mẫu + bài kiểm 1, 2; ca khó nằm trong 67 nhóm này). Cột "không xem" **vẫn gồm 38 nhóm T01** (Andy xem *sau* khi khoá luật, RPT-009 §4.4) và nhóm T03 (Claude áp luật):
  | Lớp | Tổng | Không xem khi đặt luật | Đã xem khi đặt luật |
  |---|---|---|---|
  | broken strand | 31 | 17 | 14 |
  | welded strand | 17 | 3 | 14 |
  | bent strand | 15 | 8 | 7 |
  | long scratch | 24 | 15 | 9 |
  | crushed | 29 | 17 | 12 |
  | spaced strand | 81 | 54 | 27 |
  | deposit | 39 | 27 | 12 |
  | **Tổng** | **236** | **141** | **95** |
- **Rủi ro tiếp xúc (§6 câu 3):** luật cặp H-01 / H-03 v2 / H-04 (M2 dùng) và `dinh_nghia_lop` (M1 dùng) được Andy đặt khi xem **ca khó** (67 nhóm đã xem) và kiểm trên T01 (38 nhóm) / T03 → chấm M2, M1 trên chính các nhóm này **lạc quan**. Cả M1 và M2 cùng lấy card RPT-009, nên thiên lệch không chỉ một phía, nhưng luật cặp chỉ M2 dùng.

### 2.2 Nhánh (F29) — cùng box, cùng 2 ảnh (FID-014 §3.5: ảnh thu nhỏ có khung + crop có lề), cùng model, cùng ngày chạy
| Nhánh | Vai trò | Prompt / engine | Gọi GPT |
|---|---|---|---|
| **M1** | **so sánh chính** | `vlm_chon_lop` (7 lớp + `uncertain`) | 3 lượt / đơn vị; đa số ≥ 2 / 3 → nhãn; không có đa số → `uncertain` (`phieu_lech`) — **đề xuất Claude** để M1 cùng số lượt với M2 (§6 câu 4) |
| **M2** | **so sánh chính** | `vlm_thuoc_tinh` (12 thuộc tính, không tên lớp) → `g5.decide(variant="M2", che_do="thi_nghiem")` — bỏ phiếu 3 lượt F14 (≥ 3 / 12 trường lệch → `phieu_lech`) | 3 lượt / đơn vị |
| M0 | khám phá (mốc sàn) | luôn đoán lớp đông nhất ở **phần train của fold** | 0 |
| M3a / M3b | khám phá | M2 + từ điển dựng từ `free_text` M2 của **phần train fold** (FID-014 §3.7) | 0 (dùng lại đầu ra M2) |
| M1b | khám phá | `vlm_chon_lop` mục `m1b` (lớp + thuộc tính cùng lượt) | 3 lượt — **tuỳ Andy** (§6 câu 5) |
| anchor 3 / lớp | khám phá | M1, M2 + 3 anchor / lớp từ 3 nhóm khác nhau ở phần train fold (F13, `check_anchors`) | 3 lượt × 2 nhánh — **tuỳ Andy** |
- `che_do: thi_nghiem` cho M2: luật `HYPOTHESIS` (17 cặp cũ) **được** dùng; luật `UNRESOLVED` (deposit ↔ welded) **không bao giờ** → `uncertain` `luat_cap_chua_co` (FID-014 §3.1b). Ghi `rule_sources` từng bản ghi.
- Giá trị ngoài schema → gọi lại 1 lần → vẫn sai = `error`, đếm riêng (FID-014 §3.4); `error` **tính là sai** trong chỉ số chính (giữ mẫu số cố định).

### 2.3 Chỉ số + luật kết luận (F29, F07 nguyên văn bảng quyết định — CONS-028 §2.10; FID-000 §3.10)
- **Chỉ số chính:** top-1 macro = trung bình 7 lớp của (số đơn vị gọi đúng lớp chuyên gia / số đơn vị của lớp) **trên toàn mẫu**; `uncertain`, `out_of_scope`, `not_defect`, `error` = **sai**. **Đúng** = đúng lớp chuyên gia của box (luật chặt); số phụ: đúng nếu thuộc `da_nhan` (như QĐ 72).
- **Δ = macro(M2) − macro(M1)**, KTC 95 % **paired bootstrap theo cụm** (114 cụm khoá trong `split_hydro_lock.json` — V0 đếm `fold_cum`; 2.000 lần; seed cố định; cùng chỉ số cụm rút cho 2 nhánh — FID-000 §3.9). `stats.paired_ci` hiện tính tỉ số tổng (đếm / mẫu số), **chưa** tính macro theo lớp → thêm hàm macro dùng cùng cách rút cụm (`_draws`), test đỏ trước; lớp vắng trong một lần rút → bỏ lớp đó khỏi trung bình lần rút đó, ghi số lần xảy ra.
- **Độ phủ M2** = % đơn vị M2 ra `suggested` (không `uncertain` / `error` / ngoài phạm vi).
- **Mức đăng ký trước — ĐÃ CHỐT (QĐ 78):** **δ = 0,10** (mức cải thiện thực tế tối thiểu của Δ, ước lượng điểm) · **c_min = 60 %** (độ phủ M2 tối thiểu) · mẫu chính = **toàn bộ 236 đơn vị** · M1 3 lượt + đa số.
| Kết quả | Điều kiện | Quyết định G5 (F07) |
|---|---|---|
| **PASS** | cận dưới KTC Δ > 0 **và** Δ̂ ≥ δ **và** độ phủ M2 ≥ c_min | giữ G5 làm phân lớp ứng viên **trong phạm vi Hydro đã đo** |
| M2 hơn, phủ thấp | cận dưới > 0 và Δ̂ ≥ δ, độ phủ < c_min | chưa đưa G5 vào pipeline chính; giữ nghiên cứu |
| M2 hơn, dưới mức thực tế | cận dưới > 0 nhưng Δ̂ < δ | **không** chọn M2, kể cả có ý nghĩa thống kê |
| **INCONCLUSIVE** | KTC Δ chứa 0 | không tuyên bố G5 tốt hơn; không làm mặc định; giữ M1 hoặc chỉ tìm vùng (F28 luật dừng) |
| **FAIL** | cận trên KTC Δ ≤ 0 | hạ cấp / bỏ luật thuộc tính → lớp khỏi phân lớp chính |
- G5 trượt (không PASS): trích 12 thuộc tính chỉ giữ khi có **giá trị độc lập được chứng minh**; cơ chế `uncertain` giữ nếu đo riêng thấy có ích. Không giữ G5 vì đã đầu tư.
- **Báo thêm (không quyết định):** độ đúng trên phần không `uncertain` · ma trận nhầm 7 × 7 (+ cột `uncertain`) · nhất quán 3 lượt (M1: % đơn vị 3 / 3 cùng nhãn; M2: số trường lệch) · **độ đúng từng thuộc tính T1–T10** (đối chiếu dấu hiệu card, chỉ khi card có giá trị kỳ vọng — không có thì ghi "không có thước") · phân theo lớp với ghi chú "< 30 nhóm → chưa đủ kết luận theo lớp" (QĐ 11) · theo cáp (3 cáp, không bootstrap cáp) · tách **chưa xem / đã xem** (§2.1).
- **Chi phí thật (F29, Copilot):** số ảnh · số crop · số lượt gọi · model + version · token vào / ra trung bình · **USD / ảnh · USD / vết · crop / ảnh · token trung bình**.

### 2.4 Dự toán (chạy trước khi gọi API; vượt → dừng hỏi Andy)
- Nhánh chính: 236 đơn vị × (3 M1 + 3 M2) = **1.416 lượt gọi**, mỗi lượt 2 ảnh. M1b: + 708 · anchor 3: + 1.416 (mỗi lượt + 21 ảnh anchor).
- USD = lượt × token / lượt × đơn giá model — **tính khi Andy chọn model** (§6 câu 6); backlog ALN-119 ghi ước "~2–3 USD" (chưa có căn cứ đơn giá trong hồ sơ ALN — **thấp ~3 lần**, ước trước khi chốt 3 lượt × 2 nhánh × 2 ảnh). Trần: số Andy duyệt; chạy ghi dồn, vượt trần → dừng.
- **ĐÃ CHỐT (QĐ 80):** giá V2 bên thứ ba **2 USD / 1 M token vào · 10 USD / 1 M ra** (LVL-EXP-037 README_EN dòng 30, chưa xác nhận) · dự kiến ≈ 8,2 USD · **trần 11 USD** (tính cả lượt đã gọi ở lần chạy trước). Sau lượt: đối chiếu usage tài khoản OpenAI.

**Kiểm theo bài học LVL (ALN-REF-008 §11c.7 · AIMS E11):**
| Ô | Điền |
|---|---|
| Đơn vị đếm + luật vết nhỏ (BH-M1) | (nhóm vết, lớp); box < 8 px một cạnh không chọn (như T01) |
| Cách ghép: tâm 1–1 + chỉ số E10; số phụ nếu có (BH-M2) | không ghép — box chuyên gia cho sẵn, đo gọi tên trên box đó; số phụ `da_nhan` |
| IoU + lý do theo cỡ box chuẩn (BH-M3) | không dùng IoU (không tìm vùng) |
| Nguồn gốc thước (BH-M4) | lớp chuyên gia Hydro trong `cable_{1,2,3}.json` (thước); ứng viên = GPT + `g5.py`, không sinh thước |
| Luật kết luận 3 trạng thái + KTC (BH-M5) | §2.3 (PASS / INCONCLUSIVE / FAIL + 2 ô quyết định F07), paired bootstrap theo cụm |
| Chọn cấu hình trên tập nào; đọc mấy lần (BH-M7 / M8) | không chọn cấu hình trên N1: prompt / schema / từ điển / luật khoá trước (FID-014 DONE); M0, từ điển, anchor chỉ từ phần train fold. Đọc kết quả **1 lần** → ghi `so_nhin.py` (cả 5 fold, mục đích `cham`) |
| Giao nhau train ↔ tập kiểm (BH-D3 / M9) | không train; từ điển / M0 / anchor: kiểm fold khác fold chấm + không khung `drop` (leak_guard `doc_tep_chia_khoa`, `check_anchors`) |
| GPU dài: thử khô (BH-P3) | thử khô **5 đơn vị × 1 lượt / nhánh** (≈ 10 lượt gọi) → `runs/ALN-EXP-017/dry/`; ghi dồn từng lượt vào `goi_ten.jsonl` (chạy lại không gọi lại lượt đã có) |
| Số trích từ EXP khác (BH-R8, AIMS E14) | số đơn vị §2.1: V0 2026-11-01 đếm lại trên `data/raw` (khớp RPT-009 E-01 "236 cặp") · 114 cụm: FID-000 §3.9 |

## 3. Cách chạy (sau APPROVED)
- **Dữ liệu:** `data/raw/cableinspect_ad/` (CableInspect-AD, Hydro-Québec, CC BY-NC-SA 4.0 — dùng nội bộ QĐ 3 / 8; gửi GPT = dữ liệu công khai). Tệp chia khoá `projects/autoline/split/` (sha `774c59f3…`). Không dùng ảnh LineVue.
- **Khai báo:** `declare.load_project()` → từ điển `hydro7_tu_dien` + 3 prompt + 2 schema (phiên bản + sha ghi `RUN_INFO`). Request qua `leak_guard.build_request_nhieu` (mã ảnh mờ; không tên tệp / nhãn — FID-013 LG-1).
- **Đầu ra:** `runs/ALN-EXP-017/goi_ten.jsonl` (1 dòng / lượt gọi, nguyên văn JSON GPT + bản ghi g5) · `ket_qua.json` · `RUN_INFO.json` · `figs/` (ma trận nhầm). README §4 chép số.
- **Đã viết (QĐ 79):** [`config.yaml`](config.yaml) (seed 20261105 · ảnh thu nhỏ cạnh dài 1.024 px, khung vàng cách box 4 px dày 3 px · crop lề max(0,5 × cạnh dài box, 32 px) → cạnh dài 768 px · JPEG 90 · `gpt-6.1-sol` · schema strict · bootstrap 2.000, seed 20261106) — tham số ảnh / mép là **đề xuất kỹ thuật Claude**, khoá trước lượt chính · [`n1.py`](n1.py) · [`tests/test_exp017_n1.py`](../../tests/test_exp017_n1.py) 22 test viết đỏ trước, phá thử 5 / 5. Box Hydro dùng `bbox` trục thẳng (như T01, REF-011), bỏ qua `rotation`. Macro bootstrap viết trong `n1.py` (dùng `stats._draws` — cùng cách rút cụm FID-000), không sửa `stats.py`. Lượt chính thức: code **chặn** khi `chi_phi` trong config còn `null`; phần chấm (`--chinh-thuc`) viết + test sau khi có trần.

## 4. Kết quả
### 4.0 Thử khô (2026-11-01, `--thu-kho`, V0 — `runs/ALN-EXP-017/dry/tom_tat_thu_kho.json`)
5 đơn vị (seed 20261105) × 1 lượt × 2 nhánh = **10 lượt gọi**. **Không chấm** đúng / sai (không đối chiếu lớp chuyên gia — không tính là nhìn kết quả).
| Nhánh | Hợp lệ schema | Gọi lại vì schema | Token vào / lượt | Token ra / lượt | Giây / lượt | Model trả |
|---|---|---|---|---|---|---|
| M1 | 5 / 5 | 0 | 1.631 | 94 | 4,6 | `gpt-6.1-sol` |
| M2 | 5 / 5 | 0 | 2.380 | 265 | 7,2 | `gpt-6.1-sol` |
- **Dự toán lượt chính** (708 lượt / nhánh): M1 ≈ 1,15 triệu token vào + 0,07 triệu ra · M2 ≈ 1,69 triệu vào + 0,19 triệu ra → **tổng ≈ 2,84 triệu token vào + 0,25 triệu token ra** (V3: ngoại suy từ 5 đơn vị). USD = token × đơn giá `gpt-6.1-sol` — hồ sơ chưa có đơn giá → Andy đặt trần.
- Kiểm: 0 dòng chứa khoá trong `runs/ALN-EXP-017/dry/`; `runs/` ngoài git.

### 4.1 Lượt chính thức (2026-11-01, `run_exp` lượt `run-20261102t020746z-18f035`, COMPLETED — V0 [`ket_qua.json`](ket_qua.json))
1.416 / 1.416 lượt gọi, **0 lỗi còn lại**, model trả `gpt-6.1-sol` · `goi_ten.jsonl` sha256 `eef800b28e6e…` (đủ trong `ket_qua.json`) · `config.yaml` sha256 `7776b56c57af…` (= bản commit `4a8eadd`). Sổ lượt nhìn: Claude đọc 1 lần, mục đích `cham` (mỗi fold đã nhìn 5 lần).

**So sánh chính (QĐ 78):**
| | M1 (GPT chọn lớp) | M2 (12 thuộc tính + g5) |
|---|---|---|
| top-1 macro (`uncertain` = sai) | **0,579** | **0,252** |
| độ phủ (% gọi được tên) | 98,7 % | **50,8 %** (< 60 %) |
| độ đúng trên phần gọi được tên | 0,661 | 0,675 |
- **Δ = M2 − M1 = −0,327, KTC 95 % [−0,394; −0,260]** (bootstrap 2.000 lần theo 114 cụm, seed 20261106; 0 lần thiếu lớp).

**Theo lớp** (đúng / n; lớp < 30 nhóm → chưa đủ kết luận theo lớp, QĐ 11):
| Lớp | n | M1 | M2 |
|---|---|---|---|
| spaced strand | 81 | 68 | 47 |
| deposit | 39 | 23 | **0** |
| broken strand | 31 | 18 | 12 |
| crushed | 29 | 10 | 17 |
| long scratch | 24 | 22 | 5 |
| welded strand | 17 | 11 | **0** |
| bent strand | 15 | 2 | **0** |

![N1 theo lớp: M1 vs M2](figs/n1_theo_lop.png)
*Hình 1 (V0, `figs/ve.py` từ `ket_qua.json`, v1.3):* tỉ lệ gọi đúng lớp chuyên gia theo từng lớp. M1 hơn M2 ở 6 / 7 lớp; M2 chỉ hơn ở crushed (17 vs 10). M2 = 0 ở deposit, welded, bent.

![M1 ma trận nhầm](figs/ma_tran_nham_m1.png)
*Hình 2 (V0):* ma trận nhầm M1 — hàng = lớp chuyên gia, cột = GPT gọi. Cặp nhầm nhiều: bent → spaced 6 / 15 · broken → bent 7 / 31 · crushed → long scratch 8 / 29, crushed → broken 5 / 29 · deposit → crushed / long scratch 5 + 5 / 39.

**Báo thêm:**
- M2 không gọi tên 116 / 236 đơn vị: `thieu_thong_tin` 57 · `phieu_lech` 26 · `khong_dau_hieu` 16 · `luat_cap_chua_co` 13 · `ngoai_7_lop` 4.

![M2 lý do không gọi tên](figs/m2_ly_do_uncertain.png)
*Hình 3 (V0):* gần một nửa phần M2 không gọi tên là do GPT trả "unclear" cho thuộc tính (`thieu_thong_tin` 57) — thuộc tính khó trả lời hơn tên lớp.
- Nhất quán 3 lượt: M1 3 / 3 cùng nhãn 87 %; M2 lệch tối đa giữa 2 lượt 0 trường ở 103 đơn vị, ≥ 3 trường ở 26.
- Mốc M0 (luôn đoán spaced): macro 0,143.
- Tách tiếp xúc: không xem khi đặt luật (141) M1 0,577 / M2 0,253 · đã xem (95) M1 0,598 / M2 0,251 → thiên lệch tiếp xúc không đổi kết luận.
- Theo cáp: M1 0,668 / 0,605 / 0,489 · M2 0,260 / 0,284 / 0,264 (cáp 1 / 2 / 3).
- Số phụ `da_nhan` (14 đơn vị box chồng): M1 0,584 · M2 0,253. `edge_cut`: 5 đơn vị.
- **Chi phí thật:** 2.834.094 token vào + 240.658 ra (trung bình 2.001 + 170 / lượt) ≈ **8,07 USD** theo giá V2 (chưa xác nhận) · 0,036 USD / ảnh · 0,034 USD / vết · 1,04 crop / ảnh (226 ảnh).
- M3a / M3b **chưa tính**: cần hàm dựng từ điển từ `free_text` phần train fold (FID-014 §3.7) — chưa code; không ảnh hưởng kết luận chính (M3 = M2 + từ điển, chỉ có thể thêm `uncertain`). Ghi là sai lệch so kế hoạch §2.2.

## 5. Kết luận: **KHÔNG ĐẠT — FAIL** (bảng F07 §2.3 — cận trên KTC Δ = −0,260 ≤ 0)
**KHÔNG ĐẠT (FAIL)** — so sánh chính đăng ký trước (QĐ 78): M2 không hơn M1; cả KTC của Δ nằm dưới 0.
- **M2 (thuộc tính + luật G5) kém M1 (GPT chọn thẳng) rõ ràng trên Hydro:** Δ −0,33, cả khoảng tin cậy < 0; độ phủ M2 51 % cũng dưới mức 60 %.
- **Quyết định theo F07 (đăng ký trước, CONS-028 §2.10):** **hạ cấp / bỏ luật thuộc tính → lớp khỏi phân lớp chính.** Gọi tên ứng viên dùng **M1** (người chọn lớp cuối — SRS-S1-005). Không giữ G5 vì đã đầu tư.
- **3 thành phần (F07):** (1) trích 12 thuộc tính — chỉ giữ khi chứng minh giá trị độc lập (chưa có); (2) luật thuộc tính → 7 lớp — **bỏ khỏi phân lớp chính**; (3) cơ chế `uncertain` — M2 khi gọi tên đúng 0,675 ≈ M1 0,661, tức `uncertain` của M2 **không** lọc ra phần chắc hơn → chưa thấy ích lợi.
- **Phạm vi:** chỉ trên box chuyên gia Hydro (F07: không suy cho LineVue).
- Việc kéo theo (Andy quyết): sửa FID-014 (vai trò G5 → khám phá; M1 là cách gọi tên chính) · T11 pilot (ALN-044) dùng M1.

## 6. Đánh giá, bài học, vì sao không chọn phương án khác (v1.3 — viết sau DONE, không đổi số / kết luận)
**Chỉ số chuẩn (E10):** đầu ra = phân lớp trên box cho sẵn → chỉ số chính **top-1 macro theo lớp** (trung bình 7 lớp, không để lớp đông như spaced chi phối) + độ phủ; không có ghép box / IoU vì box là của chuyên gia.
**Đánh giá:**
1. **G5 thua vì đi đường vòng:** GPT phải trả 12 câu thuộc tính rồi luật mới suy ra lớp → mỗi câu "unclear" làm rơi cả vết (Hình 3: 57 vết thiếu thông tin); phần gọi được tên thì đúng ngang M1 (0,675 vs 0,661) → `uncertain` của M2 không lọc ra phần chắc hơn, chỉ làm mất độ phủ.
2. **M1 yếu ở 3 lớp:** bent 2 / 15, crushed 10 / 29, deposit 23 / 39 (Hình 2). Định nghĩa làm việc của crushed / long scratch trong REF-015 còn `UNRESOLVED` (chưa kiểm mù) → không tách được lỗi do GPT hay do chính định nghĩa của chúng tôi. Lớp < 30 nhóm → chưa kết luận theo lớp (QĐ 11).
3. **M1 dùng làm gợi ý, người chốt** (SRS-S1-005) — 0,58 đủ hơn mốc đoán bừa 0,14 nhưng chưa đủ làm nhãn nháp tự động cho bent / crushed / deposit.
4. **M2 "thiếu thông tin" là GPT trả `unclear`, không liên quan phép đo** (Andy #623; tính lại từ `runs/ALN-EXP-017/chinh/goi_ten.jsonl` bằng `g5.decide`, khớp 57 — V0). Thuộc tính `unclear` sau bỏ phiếu trong 57 vết: T6 fused 25 · T7 flattened 21 · T2 lower layer 20 · T1 gap 19 · T5 material on top 18 · T11b 9 · T9 7 · T3 cut end 7 · T11a 6 · T10 1. Đếm theo lượt ≈ 3 lần → GPT nói `unclear` **nhất quán 3 lượt** (không phải do lượt lệch). Theo lớp chuyên gia (M2): deposit = 0 vì thiếu thông tin 14 · sai tên 9 · luật cặp chưa có 8 · ngoài 7 lớp 4 · khác 4; welded = 0 vì thiếu thông tin 8 · sai tên 3 · lệch phiếu 3 · luật cặp 3; long scratch: `khong_dau_hieu` 13 / 24 (Hydro: "long scratches are hard to spot"). → câu thuộc tính hỏi chi tiết nhỏ (chảy, ép bẹp, lớp dưới) mà 2 ảnh gửi không đủ rõ. **[QĐ 88 — tạm dừng] Nhánh cải thiện GPT M1 (crop / prompt / anchor) = NOT_RUN** — kế hoạch gốc detector-first (CONS-028 F03 / F28): model nền RF-DETR 7 lớp Hydro (EXP-004) là nguồn chính, M1 chỉ gợi ý; chỉ giữ kiểm mù luật crushed (ALN-129, phục vụ người duyệt). Câu hỏi tiếp: model nền tách crushed / bent / long scratch được bao nhiêu — so với M1 trên cùng 236 đơn vị làm số tham khảo. *(Ghi chú cũ:)* **Hướng (QĐ 87, thay thứ tự QĐ 86 — CONS-036 3 / 3 nguồn):** khoá định nghĩa + **kiểm mù luật** crushed ↔ long scratch / broken trên nhóm Hydro chưa xem **trước** (sạch, 0 USD) → crop / độ phân giải, một yếu tố mỗi lần (EXP mới, đăng ký trước; giới hạn: chấm lại trên 236 vết đã xem) → anchor 1–2 / lớp. Luật chưa kiểm không vào prompt.
5. **Giả thuyết (EXPLORATORY, phát hiện sau khi xem kết quả):** crushed M2 17 / 29 > M1 10 / 29, và M2 chỉ 1 lần gọi crushed → long scratch (M1: 8). Câu "flattened / deformed" có thể giúp phân biệt crushed. **Không kết luận** (< 30 nhóm, QĐ 11; hậu nghiệm, QĐ 67; không còn vết Hydro chưa dùng) → kiểm trên dữ liệu mới, đăng ký trước.
6. **Độ tin theo nhãn GPT gọi (đọc ma trận theo cột — QĐ 85):** spaced 68 / 76 (0,89) · deposit 23 / 30 (0,77) · welded 11 / 15 (0,73) · long scratch 22 / 41 (0,54) · broken 18 / 36 (0,50) · crushed 10 / 22 (0,45) · **bent 2 / 13 (0,15)** — 7 / 13 lần GPT gọi bent thật ra là broken. Dùng làm bảng khởi đầu cho hiển thị người duyệt ([FID-007](../../docs/features/ALN-FID-007_20261030_BO_LOP_HYDRO.md) v1.8 §3.8); **không** dùng để sửa prompt rồi chấm lại trên cùng 236 vết.
**Ràng buộc đã xét (E13 — giá ràng buộc):** GPT chỉ xem ảnh Hydro công khai, 2 ảnh / vết, không anchor (F13 — anchor chỉ từ fold train, chưa dựng) · không chạy M1b / anchor (QĐ 78 câu 5, tiết kiệm ~2.100 lượt) → kết quả M1 có thể thấp hơn trần khả năng của GPT; đây là ràng buộc tự đặt, nới bằng EXP mới.
**Vì sao không chọn phương án khác:** không giữ G5 dù đã đầu tư (F07 đăng ký trước) · không chạy thêm nhánh khám phá trong EXP này (E4: chạy lại / đổi tiêu chí = mã mới) · M3a / M3b chưa tính (sai lệch kế hoạch §4.1) — M3 = M2 + từ điển chỉ có thể thêm `uncertain`, không đổi kết luận.
**Bài học:** (a) hình + đánh giá phải nằm trong thư mục EXP cùng lúc với DONE, không chỉ ở sổ cái (CA-021) · (b) thử cải thiện M1 theo thứ tự (QĐ 87, thay QĐ 86): **kiểm mù luật crushed ↔ long scratch / broken trước** → crop / độ phân giải → anchor theo lớp ([ALN-CONS-036](../../docs/records/consultations/ALN-CONS-036_20261102_CONSULTATION_REPORT_TONG_HOP_GOI_TEN_PILOT_T11.md)).

## 6a. Câu hỏi cho Andy — chốt trước khi APPROVED (khuyến nghị in đậm)
1. **δ — mức cải thiện thực tế tối thiểu** của Δ top-1 macro (M2 − M1). Căn cứ duy nhất có: FID-000 §3.9 dự kiến KTC Hydro theo lớp ± 0,10–0,21 → δ nhỏ hơn ~0,05 gần như chắc ra INCONCLUSIVE. **Khuyến nghị: 0,10 (10 điểm %)** — M2 thêm một tầng (12 thuộc tính + luật) phải đáng công giữ; GPT không đưa số (§2.10: "không tự đặt khi chưa có cơ sở").
2. **c_min — độ phủ M2 tối thiểu.** Chế độ thí nghiệm, deposit ↔ welded luôn `uncertain` → phủ chắc chắn < 100 %. **Khuyến nghị: 60 %** (dưới mức này người duyệt vẫn phải tự gọi tên phần lớn vết → G5 không giảm việc).
3. **Mẫu tính chỉ số chính:** (a) **toàn bộ 236 đơn vị**, báo tách đã xem / không xem khi đặt luật · (b) chỉ 141 đơn vị không xem khi đặt luật (welded còn 3 → macro rất nhiễu). **Khuyến nghị: (a)** — thiên lệch tiếp xúc ghi giới hạn + báo tách; (b) làm số phụ.
4. **M1 cũng 3 lượt + đa số** (cùng số lượt, cùng chi phí với M2)? **Khuyến nghị: có.**
5. **Nhánh khám phá có tốn tiền:** M1b (+ 708 lượt) · anchor 3 / lớp (+ 1.416 lượt). **Khuyến nghị: không chạy vòng này** — chỉ M0, M3a / M3b (0 lượt thêm); F28 "N1 một vòng" → khám phá thêm chỉ khi kết quả chính INCONCLUSIVE và Andy quyết.
**Kết quả câu 1–5 (QĐ 78, Andy chọn cả 4 khuyến nghị):** δ = 0,10 · c_min = 60 % · (a) toàn bộ 236 · M1 3 lượt + đa số · không M1b / anchor vòng này. [Nguồn](../../docs/records/source/20261101_andy_aln_qd78_chot_tieu_chi_n1.md)

6. **(CHỜ một phần) Model GPT + đường gọi API + trần USD** (backlog ALN-119: "cần Andy cấp đường gọi API").
   - **Đường gọi — CÓ (Andy #502 "vào .env của linvue lấy open api key"):** khoá OpenAI ở `D:\LineVue_Label\docs\.env`, dòng dạng `API Key = sk-proj-…` (V0 2026-11-01: chỉ kiểm tên + tiền tố, không in giá trị). `n1.py` đọc khoá **lúc chạy** từ tệp đó (LVL chỉ đọc); **không chép** khoá vào `D:\AutoLine`, không ghi vào log / `RUN_INFO` / `goi_ten.jsonl`.
   - **Model — chưa chốt.** Căn cứ có: LVL dùng `gpt-6.1-sol` (LVL-EXP-037 `config.yaml` dòng 19, ghi "mới nhất trong models.list"; LVL-EXP-053 dòng 21). **Khuyến nghị: `gpt-6.1-sol`** (cùng model đã gọi ở LVL; tên ghi `RUN_INFO`). Thử khô gọi `models.list` để xác nhận model còn có.
   - **Trần USD — chưa chốt.** Hồ sơ chưa có đơn giá model → thử khô 5 đơn vị đo **token thật / lượt** → nhân 1.416 lượt → Claude báo dự toán token; Andy đặt trần USD trước lượt chính thức.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-01 | Kế hoạch (Andy #499 "ALN-119 (viết README N1)"): đơn vị + mẫu V0 · nhánh F29 · chỉ số + bảng quyết định F07 nguyên văn · dự toán · 6 câu chốt trước |
| v0.2 | 2026-11-01 | **QĐ 78** chốt câu 1–5 (δ 0,10 · c_min 60 % · 236 đơn vị · M1 3 lượt · không khám phá tốn tiền) · sửa chữ §2.1: "đã / không xem **khi đặt luật**" (cột không xem vẫn gồm 38 nhóm T01 xem sau). Câu 6 chờ → vẫn DRAFT |
| v1.3 | 2026-11-02 | **Bổ sung trình bày, không chạy lại, không đổi số / tiêu chí / kết luận** (Andy #620–#621, CA-021): `figs/` + `ve.py` (3 hình từ `ket_qua.json`) chèn §4.1 · §6 đánh giá / bài học / E10 / E13 · câu hỏi lập kế hoạch đổi thành §6a · **QĐ 85** (#625): §6 mục 4–6 — thuộc tính `unclear` theo vết / lớp (tính lại từ `goi_ten.jsonl`), giả thuyết crushed M2, độ tin theo nhãn GPT gọi · **QĐ 86** (#626): hướng crop sát trước luật → **QĐ 87** (#635): đổi lại kiểm mù luật trước, crop sau · Word [ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO_v1.3.docx](ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO_v1.3.docx) (tiếng Việt, sinh từ README bằng `md_to_docx.py`: 3 hình, 7 bảng) |
| v1.2 | 2026-11-01 | **DONE — FAIL**: lượt chính thức 1.416 / 1.416 (0 lỗi, ~8,07 USD V2) · M1 0,579 · M2 0,252 · Δ −0,327 [−0,394; −0,260] · phủ M2 50,8 % · §4.1 + §5; M3a / M3b chưa tính (sai lệch kế hoạch, ghi §4.1) |
| v1.1 | 2026-11-01 | **APPROVED chạy chính thức — QĐ 80** (Andy #508 "ok 11usd"): giá V2 $2 / $10 · trần 11 USD · phần chấm `cham()` + 5 test đỏ trước (27 test) · thử phần chấm trên kết quả giả (236 đơn vị, 114 cụm) · số phụ T9 không thêm |
| v1.0 | 2026-11-01 | **APPROVED — QĐ 79** (Andy #502 khoá ở LVL `docs/.env`, #503 "ok" `gpt-6.1-sol` + code + thử khô) cho code + thử khô; lượt chính thức chờ trần USD · config + n1.py + 22 test · thử khô 10 / 10 hợp lệ, dự toán ≈ 2,84 M token vào + 0,25 M ra |
