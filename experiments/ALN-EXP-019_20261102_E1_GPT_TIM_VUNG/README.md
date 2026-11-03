# ALN-EXP-019 — E1: GPT tìm vùng (khâu A, không lớp) trên dải cáp ×1 / ×2 — LineVue pilot 25 ảnh + Hydro chẩn đoán
ID: ALN-EXP-019 | Version: v1.2 | Status: DONE | Date: 2026-11-03
Truy vết: SRS-CS-004, SRS-CS-006, SRS-S1-004 · [CONS-040](../../docs/records/BO_CHOT/ALN-CONS-040_20261102_CONSULTATION_REPORT_TONG_HOP_PIPELINE_MODEL_DATA_GOLD.md) v1.1 A1 / X1 / X2 / §6 Gate 1 · **[QĐ 94](../../docs/records/source/20261102_andy_aln_qd94_d6_bon_trang_thai_e1.md)** (D6) · [CONS-042](../../docs/records/consultations/ALN-CONS-042_20261102_CONSULTATION_REPORT_TONG_HOP_E1_GPT_TIM_VUNG.md) · CONS-028 F05 / F16 / F28 · QĐ 91 D2–D5 · FID-000 v0.6 §3.4–§3.5 · [ke_hoach_E1_E3.md](../../docs/records/Andy_Note/ke_hoach_E1_E3.md) §1.1 | Bước pipeline: 6 · Gate 1
Owner: Andy Phan | Author: Claude | Chạy (sau APPROVED): `python scripts/run_exp.py ALN-EXP-019 -- python experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG/e1.py --buoc <dai_cap|thu_kho|lv|hy|cham>` | Phần nặng: `runs/ALN-EXP-019/` (ngoài git)
Dự án: AutoLine (project_id: autoline) · Backlog **ALN-132** | Train gộp nguồn? **KHÔNG** (không train; GPT chỉ đọc ảnh — QĐ 89) | Chỉ số chính: TP / FP / FN · P / R / F1 @ IoU 0,5 ghép 1–1 bỏ lớp (D6) + `FP / ảnh`; `defect_id` chỉ cho báo cáo phụ **Defect Coverage** (Andy #743)

<!-- Andy #733: viết README E1 · #735–#741: tư vấn CONS-041 (GPT 4 lượt) → CONS-042 + QĐ 94 → v0.2. Gate 1 = README này APPROVED. -->

> **v1.1 APPROVED — [QĐ 96](../../docs/records/source/20261103_andy_aln_qd96_readme_e1_v11_prompt_v21.md) (Andy #772 "duyệt prompt v2.1 · duyệt v1.1"). Chưa gọi GPT khi duyệt.** Thay đổi so v1.0 (QĐ 95): bảng dưới — **bảng thắng mọi chữ cũ bên dưới khi lệch**.
>
> | Mục | v1.0 | v1.1 | Vì sao |
> |---|---|---|---|
> | Thước LV | khoá b2 `1354d48b…` | **b3** `runs/ALN-044/cvat/vong1_khoa_20261103_b3.json` sha `91c6fae6f1954bc1f67f1dfe5821531cae9c2b3ac35d2956b4d63c5363aab9b1` | **CA-024:** xuất CVAT bỏ góc xoay → 24 / 90 box xoay bị lưu sai (box xiên thành dải ngang). b3 = cùng task 49 (cập nhật cuối 02/11 12:53 UTC = giờ khoá b2, vẫn mù) có `rotation` + `obb`; Andy #761 "ok đúng task 49". 0 box lệch b2 ngoài góc xoay |
> | Hình học box chấm | xywh | `bbox` = **AABB bao box xoay** (GPT trả box thẳng trục); `obb` giữ để vẽ / báo | box xoay mảnh dài có AABB lớn hơn box — ghi giới hạn khi đọc IoU |
> | Khung dải LV | mask nới 12 px + lề 16 px | **mask SAM 3 gốc (không nới) + lề 16 px** (rộng TB ≈ 334 px, trước 358); thử trên b3: **0 box bị cắt** | Andy #762–#765 muốn khung sát mask; #768–#769: thêm lề an toàn vì sợi lòi / broken strand chìa ra ngoài thân cáp (lề 0 cắt 4 box 3–16 px ở P09, P11) — "chính xác vậy claude làm ok" |
> | Khung dải Hydro | mask M_CORE + lề 16 px | **mask M_CORE + lề 32 px** | M_CORE chỉ ôm lõi; đếm 226 khung: lề 0 / 16 / 32 cắt 51 / 15 / **1** box chuyên gia (Andy #769) |
> | `defect_id` | 7 cặp trên b2 (sai hình học) | **10 cặp trên b3, 10 / 10 riêng** → 82 vết; phiếu `runs/ALN-EXP-019/defect_id_b3/phieu_defect_id.json` sha `aa39012d698d…` | Andy #764–#767 |
> | Khung sạch Hydro | 40 | **32** (luật giữ nguyên: ≤ 3 / video, cách ≥ 30 khung) | luật chỉ cho 32 (12 video đủ điều kiện); Andy #764 chọn (a) |
> | **Prompt** | v1 `041a0aba…` (F05: "mọi vết kể cả mờ / nhỏ") → giữ ở `prompt_v1.txt` | **v2.2** [prompt.txt](prompt.txt) sha `3ae87cae…` (= v2.1 `a040fb35…` + dòng nền / khung đỡ / rừng, Andy #775) — v2.1: bỏ "faint or minor"; nêu cáp sợi tròn **hoặc sợi dẹt bản rộng**; báo "hư hại vật lý rõ, đáng kể" + vật lạ bám lớn (deposit); **không** báo: lỗ / lõm cực nhỏ · hàng chấm nhỏ · xước nhỏ / mảnh · vạch / vệt đen · mốc · vết bẩn · đổi màu · bóng · phản chiếu · khe giữa sợi | Andy #770–#772: thước LV theo **chuẩn chuyên gia Hydro** — chỉ vết đáng kể; mốc / xước nhỏ / discoloration / shadow / chấm đen **không phải lỗi**; LineVue có **3–5 loại dây** (sợi tròn nhỏ · cáp to nhiều sợi mảnh · sợi dẹt bản rộng không có broken strand) — cáp trung thế trên giá đỡ, khác cáp cao thế Hydro. Lệch F05 (QĐ 59) → QĐ 96. Rủi ro ghi trước: danh sách loại trừ có thể làm GPT bỏ sót vết thật nhỏ — Hydro có vết mức light → đọc R Hydro kèm cỡ vết |
> | **Chẩn đoán thêm** (không vào D6) | — | **FP theo cỡ** (cạnh ngắn < 10 px = nhỏ hơn box Andy nhỏ nhất / còn lại) · **phủ**: vết có ≥ 50 % diện tích nằm trong một box GPT (một box phủ được nhiều vết) · **box gộp**: box GPT phủ ≥ 2 vết — đọc cạnh FP / ảnh + diện tích box GPT TB | Andy #768 lo GPT vẽ box to trùm 2 vết; #770 thước chỉ vết lớn |
> | Số lượt GPT | 598 (Hydro 266 khung × 2 = 532) | **582** (Hydro 258 khung × 2 = **516**; + 6 thử khô + 60 LV) | khung sạch 40 → 32 |
> | Cờ "mask chạm biên crop" | có | **bỏ** | lề 0 → luôn chạm, vô nghĩa |
> | Khoá API (sau 03/11 03:2x UTC) | `D:/LineVue_Label/docs/.env` | `D:/AutoLine/.env` (git-ignore), tổ chức OpenAI khác | key cũ hết tiền (429) giữa lượt Hydro / v2.3; model vẫn `gpt-6.1-sol` (code dừng nếu trả khác) — không đổi phương pháp. Ghi `model_tra` + `request_id` mỗi lượt như cũ |
> | Luật `bat_dinh` (3) "bao trùm" | FP + cờ | giữ, ghi chú: **không bao giờ xảy ra** (IoU ≥ 0,5 ⇒ ≥ 50 % diện tích trong vùng) | kiểm toán học khi viết test |
>
> *(v1.0 APPROVED — [QĐ 95](../../docs/records/source/20261102_andy_aln_qd95_duyet_readme_e1.md), Andy #752 — các mục dưới chưa sửa chữ theo bảng trên; bảng trên thắng khi lệch.)* §2–§3 **đã khoá**; đổi dòng nào = phiên bản README mới + lượt mới (ke_hoach §1.6). Prompt khoá: [prompt.txt](prompt.txt) sha256 `041a0aba36150c3e8d2835da01f025e837d21688acb0518fa7407f5f1737f8bb` (898 byte, LF; khớp khối §3.3).

## 1. Mục tiêu
E1 là **cổng sàng lọc pilot** cho cold start (GPT zero-shot + người chốt): đủ cơ sở để bỏ công đo giờ người ở E2 / E3 hay chưa. E1 **không** xác nhận GPT phù hợp cho toàn bộ LineVue, không chứng minh hiệu quả sản xuất, không thay đánh giá vận hành trên các lô khách sau (CONS-042).

**Ba câu hỏi riêng** (CONS-042 §2.1):
| # | Câu | Trả lời ở | Số chính |
|---|---|---|---|
| 1 | GPT **tìm được bao nhiêu vết**? | E1 | **R @ IoU 0,5** (TP / FN); phụ: `defect_hit_rate` = báo cáo **Defect Coverage** |
| 2 | GPT **tạo thêm bao nhiêu box sai**? | E1 | `FP / ảnh` |
| 3 | Các box đó có **giúp người sửa nhanh hơn**? | **E2 / E3** — không suy từ F1 | R = (T_sửa − T_vẽ) / T_vẽ (F26) |

**Hai bộ, hai vai:**
- **E1-LV** (thước vận hành — 25 ảnh pilot, 82 box Andy vẽ mù): quyết **D6** (QĐ 94) + chọn ×1 / ×2 cho E3. **25 ảnh chỉ đủ pilot, không đủ kết luận chiến lược** (Andy #736).
- **E1-HY** (thước chuyên gia — **chạy bắt buộc**, Andy #736): xem §3.2 "Vai trò Hydro".

**Không kết luận:** GPT đạt trên mọi video / khách · recall cho lớp không có mẫu (pilot không có broken / bent / spaced, 1 welded) · cấu hình tối ưu lâu dài · tiết kiệm giờ · chất lượng sản phẩm · gộp Hydro + LineVue · gọi lớp. Nhãn LineVue v1.5 của LVL **không dùng** (QĐ 92).

## 2. Kế hoạch + tiêu chí (chốt TRƯỚC khi chạy — không sửa sau)

### 2.1 Đơn vị tham chiếu
| Khái niệm | Định nghĩa |
|---|---|
| **box tham chiếu** | 1 box Andy vẽ (LV, 82) / 1 box chuyên gia (Hydro, 389) |
| **vết (`defect_id`)** | **Chỉ dùng cho báo cáo phụ "Defect Coverage" — không thay TP / FP / FN, P, R, F1 chính** (Andy #743, nguyên văn). LV: các box Andy xác nhận là cùng một vết gộp chung một `defect_id`; mặc định 1 box = 1 vết. **7 cặp ứng viên** (cùng lớp, chồng theo trục ngang, cách dọc < 60 px — Claude tính trên tệp khoá): P01 · P02 × 2 · P03 × 2 · P05 · P10 → **Andy xác nhận mù (#745–#751): 7 / 7 = hai vết riêng** → **82 box = 82 `defect_id`** trên LineVue pilot. Phiếu khoá `runs/ALN-EXP-019/defect_id/phieu_defect_id.json` sha256 `e00af32971f2…`. Andy giải thích: có đoạn ngắt giữa hai vết → riêng; vết xiên / nằm xoay nhưng box vuông trục nên box vết lớn "bao" box vết nhỏ — đó không phải cùng vết. Hydro: `defect_id` = box (mỗi box chuyên gia trên một khung là một thể hiện vết; nhóm vết `nhom` dùng cho cụm, không gộp box cùng khung) |
| **vùng `bat_dinh`** | 8 vùng Andy đánh dấu: 7 `ly_do = khong_phai_loi` (P09 × 6, P12 × 1) · 1 `ngoai_7_lop` (P11) |

### 2.2 Luật ghép
| Mục | Luật khoá |
|---|---|
| **Thước chính (D6, P / R / F1)** | Ghép **1–1 trong ảnh, bỏ lớp**, chỉ cặp **IoU ≥ 0,5**; Hungarian cực đại số cặp rồi tổng IoU; hoà → box GPT có chỉ số nhỏ hơn trong tệp trả về (`autoline.score.match(..., iou=0.5, by_class=False)`). TP · FP (box GPT không ghép, trừ ignore) · FN (box tham chiếu không ghép) |
| **Ghép tâm (chẩn đoán)** | Tâm box GPT nằm trong box tham chiếu nới mỗi cạnh `max(5 px, 0,25 × cạnh ngắn)` (gọi `center_hit_v0`, V3 — không đổi sau khi xem số); P / R ghép tâm 1–1 Hungarian theo khoảng cách tâm. **Không** có quyền ngang IoU trong D6 (QĐ 94) |
| **Hit theo vết** | Vết được **tìm thấy** khi ≥ 1 box GPT `center_hit_v0` với ≥ 1 box của vết — **nhiều–một**, không 1–1 (mảnh vụn vẫn tính vết đó tìm được) |
| **`bat_dinh` — phân tích chính (a)** | (1) Ghép box tham chiếu trước. (2) Box GPT chưa ghép **≥ 50 % diện tích nằm trong** một vùng `bat_dinh` → **ignore** (không TP, không FP). (3) Box GPT có IoU ≥ 0,5 với vùng nhưng < 50 % diện tích trong vùng (box bao trùm cả vùng và cáp khác) → **FP + cờ `bao_trum_bat_dinh`**, không ignore. (4) Vùng `bat_dinh` không bao giờ là FN. Thước tâm: tâm trong vùng nới → ignore |
| **`bat_dinh` — độ nhạy (b)** | Tính lại: chỉ vùng `ngoai_7_lop` được ignore; box GPT ở vùng `khong_phai_loi` = FP. Báo **cạnh** (a), không chọn số đẹp hơn; không gọi là "P thứ hai". 6 / 7 vùng ở P09 → không phải 7 quan sát độc lập |
| **Chấm chuẩn (X1)** | Mọi box GPT không ghép (ngoài ignore) = FP, kể cả trên chấm đen / mốc Andy không vẽ. Không thêm vùng `not_defect` |
| **Toạ độ** | GPT trả `[x1, y1, x2, y2]` thang 0–1000 theo **ảnh gửi đi** (QĐ 94). Giữ số thô; quy đổi `x = cx1 + x_rel / 1000 × W_gửi / zoom` (W_gửi = bề rộng ảnh thật đã gửi, ×2 = ảnh phóng); không làm tròn trước khi chấm. Box w hoặc h = 0, đảo toạ độ, ngoài [0, 1000] → `box_hong`, không chấm, đếm riêng |
| **Box ngoài cáp** | Tâm box GPT (toạ độ gốc) ngoài crop → đếm `ngoai_cap`; vẫn là FP |

### 2.3 Chỉ số (mỗi bộ × mỗi crop; KTC 95 % bootstrap §2.5)
| Câu | Chỉ số | Định nghĩa | Vai trò |
|---|---|---|---|
| 1 | **R @ IoU 0,5** (`box_recall_1to1`) | TP / (TP + FN), ghép 1–1 | **số chính câu 1** · thước D6 |
| 1 | `defect_hit_rate` — **Defect Coverage (phụ)** | vết có hit (§2.2, theo `defect_id`) / mọi vết có thể đánh giá | báo cáo phụ — không thay R chính (Andy #743) |
| 1 | `image_hit_rate` (phụ) | ảnh có lỗi mà ≥ 1 vết hit / ảnh có lỗi (LV 20) | bổ trợ — có thể cao dù sót nhiều vết / ảnh |
| 2 | **`FP / ảnh`** | FP (ngoài ignore) / số ảnh — tách: ảnh có lỗi · ảnh không lỗi (LV 5) · khung sạch Hydro (40) | **số chính câu 2** |
| 2 | P @ IoU 0,5 · F1 | thước chính | D6 (P) |
| 2 | `box / vết được tìm` | số box GPT có hit / số vết hit | GPT có chia vụn vết không |
| — | P / R ghép tâm | §2.2 | chẩn đoán; ngoại lệ D6 |
| — | phụ | ảnh không box GPT · box / ảnh · `ngoai_cap` · `box_hong` · `bao_trum_bat_dinh` · ignore (số + ảnh) · R theo lớp tham chiếu + theo cạnh ngắn (< 20 / 20–40 / > 40 px) — mô tả, lớp < 5 vết hoặc 1 video → `insufficient_evidence` |
| — | độ ổn định | 5 ảnh LV × **×2** × thêm 2 lượt (seed 20261109, chọn trong 20 ảnh có lỗi): số box / lượt min–max · % box lượt 1 có cặp IoU ≥ 0,5 ở cả lượt 2 và 3 — không tuyên bố repeatability tổng quát |
| — | chi phí | lượt · token vào / ra (+ token ảnh nếu API báo) · lượt lỗi / gọi lại · giây · USD thật · USD / ảnh · USD / vết |

**`OPERATIONAL_BURDEN_WARNING`:** không đặt ngưỡng (chưa có số giờ E2 / E3); gắn cờ khi FP / ảnh dồn vào ảnh không lỗi / khung sạch, hoặc một video chiếm > 50 % FP. Cờ đi kèm kết luận D6, không đổi trạng thái D6.

### 2.4 Cổng dừng D6 — QĐ 94 (thay D6 QĐ 91 + X2 QĐ 93)
Tính trên **P, R @ IoU 0,5** của **E1-LV**, KTC 95 % bootstrap theo **video**, cho **từng cấu hình** (×1, ×2); **cấu hình đưa vào E3 phải tự có trạng thái ≠ DỪNG**.
| Trạng thái | Điều kiện | Hành động |
|---|---|---|
| **DỪNG** | cận trên P < 0,5 **và** cận trên R < 0,2 | không sang E3; Hydro vẫn chạy |
| **TIẾP** | cận dưới P ≥ 0,5 **và** cận dưới R ≥ 0,2 | sang E3 |
| **TIẾP — CẢNH BÁO** | cận dưới P ≥ 0,5 **hoặc** cận dưới R ≥ 0,2, không đủ cả hai | quyền sang E3 để đo thao tác người sửa — **không** là kết luận khoanh vùng đạt, không gọi PASS; ghi rõ chỉ số yếu |
| **INCONCLUSIVE** | còn lại; **hoặc** IoU thoả DỪNG mà ghép tâm có cận dưới R ≥ 0,2 ("bất đồng ghép") | Andy quyết (thu thêm mẫu / E3 thăm dò / dừng) |
Báo kèm: P, R điểm ước lượng · số video có lỗi · **leave-one-video-out** (15 lần) · số lần bootstrap thiếu TP + FP hoặc TP + FN (mẫu số 0 → bỏ lượt, ghi số; > 10 % lượt bỏ → INCONCLUSIVE). Ghép tâm không bao giờ tạo TIẾP. Đổi ×1 / ×2, prompt, model, cách cắt sau D6 → D6 cũ không dùng được. Không nới KTC hay quay về điểm ước lượng để ép ra quyết định.

### 2.5 KTC
Bootstrap 2.000 lần, seed 20261107, phân vị 2,5–97,5 %, tính lại chỉ số trên mỗi mẫu (không KTC từng box):
- **LV:** lấy mẫu lại **15 video** có hoàn lại.
- **Hydro:** lấy mẫu lại **114 cụm** (khoá chia `split_hydro_lock.json`; 33 / 114 cụm trải > 1 video → cụm là đơn vị độc lập, **không** theo video — CONS-042 §5). Khung sạch: theo đoạn sạch (`score._clean_segments`). Không có KTC theo cáp (chỉ 3 cáp).

### 2.6 Chọn ×1 / ×2 cho E3 (khám phá — không tuyên bố thắng)
Bỏ ngưỡng ΔF1 0,05 (CONS-042). Luật đăng ký trước:
1. Chỉ xét cấu hình có D6 ≠ DỪNG.
2. So **R @ IoU 0,5** theo cặp ảnh (cùng ảnh ×1 vs ×2), KTC bootstrap theo video của hiệu. KTC không chứa 0 → chọn cấu hình cao hơn. (`defect_id` không dùng để chọn — Andy #743.)
3. KTC chứa 0 → xét `FP / ảnh` cùng cách; vẫn chứa 0 → **×1** (Andy #744, thay #742 — "theo trả lời sau cùng"): *"Khi kết quả so sánh ×1 và ×2 trên tập pilot không cho thấy khác biệt đủ rõ về khả năng tìm vùng và gánh nặng sửa, chọn ×1 làm cấu hình E3 vì chi phí và độ trễ thấp hơn. Đây là quyết định chọn cấu hình vận hành, không phải kết luận ×1 có chất lượng tương đương ×2 trên toàn bộ dữ liệu."* Điều kiện: nếu ×2 phát hiện thêm vùng quan trọng (nhất là vết nhỏ / mảnh — báo R theo cỡ cạnh ngắn < 20 px) hoặc giảm rõ công sửa → **trình Andy xem lại**, không tự chọn.
4. Báo đủ cả hai cấu hình; ghi là quyết định pilot.

### 2.7 Kiểm theo bài học LVL (AIMS E11)
| Ô | Điền |
|---|---|
| Đơn vị đếm + luật vết nhỏ (BH-M1) | box + vết (`defect_id`, §2.1); LV cạnh ngắn 10,2–130,1 px, không bỏ box nhỏ; Hydro mọi box chuyên gia trên khung |
| Cách ghép (BH-M2) | 1–1 Hungarian IoU 0,5 (chính) · ghép tâm 1–1 + hit nhiều–một (chẩn đoán) |
| IoU + lý do theo cỡ box (BH-M3) | IoU 0,5 (FID-000 / F16); box mảnh dài dễ trượt IoU → ghép tâm + ngoại lệ "bất đồng ghép" trong D6 |
| Nguồn gốc thước (BH-M4) | LV: Andy vẽ mù (vòng 1 khoá sha `1354d48b…`; lớp gợi ý M1 xem sau khoá, không đổi vị trí); `defect_id` xác nhận **trước** khi thấy đầu ra GPT tìm vùng. Hydro: chuyên gia CableInspect-AD. Không thước nào do GPT sinh |
| Luật kết luận + KTC (BH-M5) | D6 4 trạng thái (§2.4) + KTC (§2.5) |
| Chọn cấu hình / đọc mấy lần (BH-M7 / M8) | ×1 / ×2 chọn trên 25 ảnh (X4: pilot chỉ cho E1) → thiên lệch lạc quan, ghi là khám phá; E3 dùng ảnh khác, cấu hình khoá. Prompt / ngưỡng không chỉnh sau khi xem số |
| Giao nhau train ↔ tập kiểm (BH-D3 / M9) | không train; kiểm code: 0 ảnh `_09` / `_14` (đã kiểm 0 / 25), 0 ảnh thuộc 50 Gold LVL |
| GPU dài / thử khô (BH-P3) | GPU chỉ dải cáp 25 ảnh (vài phút); GPT thử khô 3 khung Hydro ngoài tập; ghi `goi_*.jsonl` từng dòng, chạy lại bỏ dòng đã có |
| Số trích từ EXP khác (BH-R8) | giá token: EXP-017 config (V2 bên thứ ba, chưa xác nhận) · token / lượt: EXP-017 `ket_qua.json` chính thức (1.416 lượt) · box pilot: tệp khoá vòng 1 b2 |

## 3. Cách chạy

### 3.1 Model + khoá cấu hình (A1)
| Mục | Giá trị |
|---|---|
| Model gửi | `gpt-6.1-sol` · **model ID trả về** (`response.model`) ghi từng lượt (EXP-017: 1.416 / 1.416; T11 M1: 270 / 270 trả `gpt-6.1-sol` — V0). Trả khác → dừng, hỏi Andy |
| API | OpenAI Chat Completions, SDK `openai` (phiên bản → RUN_INFO) · `image_detail: high` · không `temperature` · `max_completion_tokens: 4000` · `response_format: json_schema` strict (§3.3) · sai schema → gọi lại 1 lần → `error` |
| Khoá | `env_file` như EXP-017 — đọc lúc chạy, không chép / in / ghi log |
| **Manifest lượt gọi** | `runs/ALN-EXP-019/manifest_goi.csv` sinh **trước** khi gọi: mỗi dòng = bộ · ảnh · crop · lượt · lý do (chinh / on_dinh / thu_kho) · sha ảnh gửi · cỡ ảnh gửi (px) |
| Ghi mỗi lượt | UTC · model trả về · request ID · sha prompt · sha ảnh gửi · cỡ + byte ảnh gửi · crop_xyxy · zoom · token vào / ra (+ token ảnh nếu có) · giây · raw · parsed · lỗi |
| Đi qua | `autoline.leak_guard` (MIME image/jpeg, q 90 như EXP-017) + `scripts/run_exp.py` (RUN_INFO, hash config) |
| **Kiểm thu nhỏ ảnh** (thử khô) | cùng khung ×1 và ×2: ghi cỡ gửi + token vào. Token ×2 ≈ ×1 → API có thể đã thu nhỏ ×2 → ghi giới hạn; token chỉ là tín hiệu gián tiếp. Quy tắc thu nhỏ riêng của `gpt-6.1-sol` **chưa xác minh** (V3) |

### 3.2 Dữ liệu + tiền xử lý
**E1-LV — 25 ảnh pilot** `runs/ALN-044/pilot/danh_sach.json` (sha256 `87bec595b92a…`, seed 20261031) · ảnh `data/raw/linevue/<path>` 1.920 × 1.080, cáp dọc · 15 video · 15 thư mục `anomaly` + 10 `good` (nhãn thư mục lệch nhãn Andy) · không `_09` / `_14` / `old_defect_folder`.
Tham chiếu: `runs/ALN-044/cvat/vong1_khoa_20261102_b2.json` sha256 `1354d48b90794dbdb5441b57a7177c9d302374783f01c8c28296a12f6c29f712` — 82 box + 8 `bat_dinh`; 5 ảnh không lỗi (P07, P15, P18, P20, P25). **Tập đánh giá vận hành, không phải gold** (A10).

| Mã | Video | Thư mục | sha256 (12) | Box | bat_dinh |
|---|---|---|---|---|---|
| P01 | new_inspection_15 | anomaly | `0102c7ce0387` | 8 | 0 |
| P02 | new_inspection_40 | anomaly | `ea143613baed` | 9 | 0 |
| P03 | new_inspection_29 | anomaly | `5c492581c4d5` | 10 | 0 |
| P04 | new_inspection_19 | anomaly | `8702be1ac704` | 3 | 0 |
| P05 | new_inspection_04 | anomaly | `eb5ae17fc64c` | 5 | 0 |
| P06 | new_inspection_19 | good | `0a56102de5e6` | 2 | 0 |
| P07 | new_inspection_22 | anomaly | `d05f65d7ffbd` | 0 | 0 |
| P08 | new_inspection_15 | good | `685bb1e72413` | 3 | 0 |
| P09 | new_inspection_22 | anomaly | `92b5473a3cbb` | 2 | 6 |
| P10 | new_inspection_40 | good | `2e1cbaf5400b` | 9 | 0 |
| P11 | old_video_1 | good | `8cf341a5961f` | 2 | 1 |
| P12 | new_inspection_46 | anomaly | `b0380de5d924` | 4 | 1 |
| P13 | new_inspection_29 | good | `8ff1b7535a32` | 2 | 0 |
| P14 | new_inspection_05 | good | `d0bb0489162f` | 2 | 0 |
| P15 | old_video_2 | good | `6df22f90271a` | 0 | 0 |
| P16 | new_inspection_20 | anomaly | `f357f4e831b1` | 4 | 0 |
| P17 | new_inspection_47 | anomaly | `47ee6e5d835f` | 2 | 0 |
| P18 | old_video_3 | good | `5064ba246703` | 0 | 0 |
| P19 | new_inspection_05 | anomaly | `f0603f65d4b6` | 4 | 0 |
| P20 | new_inspection_49 | anomaly | `dff02027cc4d` | 0 | 0 |
| P21 | new_inspection_46 | anomaly | `94bf8079ea42` | 3 | 0 |
| P22 | new_inspection_04 | good | `cc7b37bddae7` | 3 | 0 |
| P23 | new_inspection_15 | anomaly | `0468624c285f` | 1 | 0 |
| P24 | new_inspection_47 | anomaly | `eab27ad9db69` | 4 | 0 |
| P25 | old_video_4 | good | `fa4db86c59e7` | 0 | 0 |
Lớp tham chiếu (chỉ báo R theo lớp): long scratch 39 · crushed 33 · deposit 9 · welded strand 1.

**Dải cáp LV — chạy lại cả 25 ảnh** (CONS-042; không trộn 13 dải LVL cũ): Qwen3-VL-2B-Instruct fp16 (`models/qwen3vl_2b`) tìm box "the cable" với PROMPT nguyên văn `D:\LineVue_Label\scripts\linevue_cable_mask.py` → SAM 3 tracker fp16 (`models/sam3`) → mask → `crop_xyxy` = khung bao mask + lề 16 px, chiều cao đủ ảnh. Code chép theo AIMS §13 (SO_KE_THUA + COPY_MANIFEST); đối chiếu sha model với LVL. 13 dải LVL cũ (`cable_map_full.csv`, `sam3_iou` 0,9595–0,9937) chỉ dùng **đối chiếu** dải mới. Lưu mask · crop · tham số · sha. **`crop_edge_risk`**: mask chạm biên crop, **hoặc** box tham chiếu bị crop cắt (phần ngoài crop > 0) → đếm; vết bị cắt khỏi crop **không** tính GPT bỏ sót (báo riêng). **Andy xem ảnh ghép 25 dải** (cả mép cáp, sợi lòi) trước khi gửi GPT; lề không đủ → sửa luật lề **một lần** cho cả 25 ảnh, ghi lý do, rồi khoá. Không xoay ảnh. Ước GPU 5–20 phút (V3).

**E1-HY — Hydro, chạy bắt buộc** (Andy #736): 226 khung đại diện EXP-017 (`runs/ALN-EXP-017/chinh/don_vi.jsonl`) · tham chiếu = **mọi** box chuyên gia trên khung (loader EXP-016 `nap`) = **389 box · 193 nhóm vết · 114 cụm · 18 video**; cáp 1 / 2 / 3 = 92 / 76 / 58 khung. Số do Claude tính khi viết README (loader EXP-016 + `n1.nhom_da_xem()`); `e1.py` tính lại, lệch → dừng.

| Nhóm khung | Khung | Box | Kết luận được phép |
|---|---|---|---|
| Andy chưa xem (mọi box thuộc nhóm chưa xem khi đặt luật) | 110 | 150 | chẩn đoán trên vết ít tiếp xúc nhất |
| Andy đã xem (mọi box thuộc 67 nhóm REF-011) | 73 | 115 | hành vi trên vết đã tiếp xúc |
| hỗn hợp | 43 | 124 | báo riêng, không gộp vào "chưa xem" |
| khung sạch | 40 | 0 | FP / khung sạch · % khung có ≥ 1 box GPT — **không** vào P |
| tổng 226 khung | 226 | 389 | tập tuyển có chủ đích, không ngẫu nhiên |

**40 khung sạch:** `sach = True` trong loader, ngẫu nhiên seed 20261108, ≤ 3 khung / video, không trùng 226, cách khung có box ≥ 30 khung cùng video; danh sách + sha → `runs/ALN-EXP-019/hy_khung_sach.json` **trước** gọi GPT.
Dải cáp Hydro: mask M_CORE FID-003 (`data/derived/cableinspect_ad_nen_v1_xam128/*_mask.png`, 4.798 / 4.798 ĐẠT — RPT-011) → `crop_xyxy` = khung bao mask + lề 16 px, đủ chiều rộng, cắt trên **ảnh gốc**; cùng luật `crop_edge_risk`. Mask rỗng → khung loại, báo.

**Vai trò Hydro** (nguyên văn đề xuất GPT, sửa số theo V0 — CONS-042): *Hydro được chạy bắt buộc như một expert-labeled diagnostic benchmark để kiểm tra khả năng GPT tìm vùng trên các khung có box tham chiếu do chuyên gia tạo: 226 khung có lỗi, 389 box thuộc 193 nhóm vết / 114 cụm độc lập / 18 video, và 40 khung sạch. Kết quả báo riêng theo nhóm Andy chưa xem, đã xem, hỗn hợp, và FP trên khung sạch; đơn vị bất định là cụm. Do khung có lỗi được tuyển từ các trường hợp đã dùng ở thí nghiệm trước và Hydro không có holdout độc lập, kết quả chỉ mô tả hành vi GPT trên tập Hydro đã chọn — không phải ước lượng tổng quát hoá. Hydro không thay E1-LineVue, không được dùng để đảo D6 LineVue, không so trực tiếp F1 hai miền.*

**Crop:** ×1 = cắt dải giữ cỡ · ×2 = cắt dải + phóng ×2 LANCZOS (như LVL-EXP-038 `exp038.py` dòng 77–80). Không cửa sổ trượt, không nhánh nguyên khung trong E1 (CONS-042).

### 3.3 Prompt (D3 — khoá sha khi APPROVED)
F05: trung tính, quét đầu → cuối, mọi vết kể cả nhẹ, không giới hạn số, **không tên lớp**, không bỏ vì chưa rõ loại, chỉ xét cáp; + luật "một vết liên tục = một box" (CONS-042). **Không** nhắc chấm đen (X1), không câu chống FP, không ảnh mẫu, không anchor. Cùng văn bản cho LV / Hydro, ×1 / ×2.
**v2.2 (QĐ 96 bổ sung, Andy #773–#775 — hiện hành; khoá sha `3ae87cae9fc554a0bb57832770d28ac1d7b9fdd69907520402d47ff731102576`, 1.525 byte, tệp [prompt.txt](prompt.txt)).** Khác v2.1 (`a040fb35…`, [prompt_v21.txt](prompt_v21.txt)) đúng một chỗ: dòng 3 → liệt kê nền đất, bê tông, cỏ, rừng bên dưới, khung đỡ / thanh / con lăn vắt ngang cáp, dây khác + "Every box must lie on the conductor" (Andy: GPT hay báo nhầm trên các thứ này). Cả v1, v2.1 chưa từng gửi GPT.
```text
This image is a strip cut along an overhead power-line conductor. The conductor may be built
from round strands or from wide, flat strands, and strand size differs between cables.
Only consider the conductor itself. Ignore everything else, even where it appears inside the
strip: the ground, soil, concrete, grass, trees or forest below, the metal support frame and
the bars or rollers crossing the conductor, brackets, clamps, bolts and any other wires.
Every box must lie on the conductor.
Scan the conductor systematically from one end of the strip to the other.
Report every area of clear, significant physical damage to the conductor: damage that visibly
changes the shape, continuity or surface of the metal over an area, and larger foreign material
built up on the surface.
Do not report: tiny pits or dents, rows of small dots, small or thin scratches, thin dark lines
or black marks, mold spots, stains, dirt, discoloration, shadows, reflections, or the normal
texture and gaps between strands.
Do not name or classify the damage, and do not skip a candidate because its type is unclear.
Use one bounding box for one continuous, visually connected damage area; for a long continuous
scratch or strand defect, use one box covering its full visible extent. Use separate boxes
only for visually separate damage areas with a clear gap between them.
Coordinates are integers on a 0-1000 scale relative to the image width and height:
[x1, y1, x2, y2] with x1 < x2 and y1 < y2. If there is no damage, return an empty list.
```
*(v1 — thay bởi QĐ 96, giữ ở [prompt_v1.txt](prompt_v1.txt) sha `041a0aba…`, chưa từng gửi GPT.)*
Schema (strict): `{"boxes": [{"bbox_2d": [int, int, int, int]}]}` — không `label`.

### 3.4 Lượt chạy
| Bước | Nội dung | Gọi GPT |
|---|---|---|
| `dai_cap` | 25 dải LV (GPU) + `crop_edge_risk` + ảnh ghép → **Andy xem** | 0 |
| `thu_kho` | 3 khung Hydro **ngoài** 226 + 40 sạch, ×1 + ×2: token / giây / lỗi / schema / model trả về / kiểm thu nhỏ — không chấm | 6 |
| `lv` | 25 ảnh × (×1, ×2) + độ ổn định 5 ảnh × ×2 × 2 lượt thêm | 50 + 10 |
| — | **Chấm E1-LV + D6 → báo Andy NGAY** (§4 + sổ cái) | 0 |
| `hy` | 266 khung × (×1, ×2) — **chạy luôn, kể cả D6 = DỪNG** | 532 |
| `cham` | toàn bộ §2.3 + hình | 0 |
**Tổng 598 lượt** (= 6 + 60 + 532) — manifest §3.1 là nguồn chính thức.

### 3.5 Chi phí (D5 = 10 USD cho E1 + E3)
- Giá như EXP-017 (2 / 10 USD mỗi triệu token vào / ra — V2 bên thứ ba, chưa xác nhận; đối chiếu usage OpenAI sau lượt).
- Ước (V3): ~2.000 token vào + 300–800 ra / lượt → 0,007–0,012 USD → **~4–7 USD** cho 598 lượt; LV ≈ 0,4–0,7 USD.
- **Trần E1 = 7 USD** (≥ 3 USD cho E3). Code dừng khi vượt; đo lại sau `thu_kho` — ước mới > 7 USD → hỏi Andy (nâng trần / giảm phần khác) — **không** cắt Hydro.

### 3.6 Đầu ra
`runs/ALN-EXP-019/`: `dai_cap/` (25 mask + crop + ảnh ghép + `dai_cap.json` sha + `crop_edge_risk`) · `manifest_goi.csv` · `goi_<bo>.jsonl` · `hy_khung_sach.json` · `ket_qua.json` · RUN_INFO. Trong git: `config.yaml` · `prompt.txt` (sha) · `e1.py` · test · `ket_qua.json` (chỉ số) · `figs/`.

## 4. Kết quả
### 4.1 E1-LV (chạy 2026-11-03, prompt v2.2 `3ae87cae…`, thước b3, run `20261103t031633z-cd9142` gọi · `…031951z-a9e4c7` chấm) — V0
Số đọc từ [ket_qua_lv.json](ket_qua_lv.json). 60 / 60 lượt, 0 lỗi, model trả `gpt-6.1-sol`; thử khô 6 / 6 (Hydro ×2 ~3.250 token vào vs ×1 ~1.350 → API không thu ảnh ×2 về ×1).

| Chỉ số (IoU 0,5, 1–1, bỏ lớp) | ×1 | ×2 |
|---|---|---|
| TP · FP · FN · ignore | 8 · 11 · 74 · 1 | 6 · 18 · 76 · 1 |
| **P** (KTC 95 % theo video) | **0,421** (0,143–0,643) | **0,250** (0,103–0,444) |
| **R** (KTC) | **0,098** (0,025–0,196) | **0,073** (0,037–0,118) |
| F1 | 0,158 | 0,113 |
| **D6 (QĐ 94)** | **INCONCLUSIVE** (KTC P cắt sàn 0,5) | **DỪNG** (cận trên P < 0,5 và R < 0,2) |
| R ghép tâm (chẩn đoán) | 0,183 | 0,183 |
| Defect Coverage (tâm) · phủ ≥ 50 % | 0,195 · 0,110 | 0,207 · 0,146 |
| box GPT / ảnh · ảnh GPT trả 0 box | 0,80 · 11 / 25 | 1,00 · 10 / 25 |
| FP / ảnh (có lỗi · không lỗi) | 0,44 (0,50 · 0,20) | 0,72 (0,85 · 0,20) |
| FP nhỏ (cạnh < 10 px) · box gộp ≥ 2 vết | 0 · 0 | 0 · 2 |
| Độ nhạy `bat_dinh` (b) — P | 0,400 | 0,240 |

**R theo lớp (×1):** long scratch 3 / 39 · crushed 2 / 33 · deposit 2 / 9 · welded 1 / 1. **Theo cạnh ngắn vết:** < 20 px 0 / 18 · 20–40 px 2 / 42 · > 40 px 6 / 22.
**Chọn cho E3 (§2.6):** ×1 — "chỉ một cấu hình không DỪNG"; hiệu R ×1 − ×2 KTC (−0,036; 0,101), hiệu FP / ảnh (−0,64; 0,09).
**Độ ổn định (×2, 5 ảnh × 3 lượt):** P02 2 / 3 / 1 box (0 lặp lại) · P05, P06 1 / 1 / 1 (lặp) · P11, P19 0 / 0 / 0.
**Chi phí:** LV 0,359 USD (93.146 token vào · 17.272 ra · 9,1 giây / lượt); cộng thử khô 0,397 USD (giá V2 chưa xác nhận).

![E1-LV P / R ×1 / ×2 + D6](figs/lv_p_r_d6.png)
![25 ảnh ×1 — đỏ = box GPT · xanh dương = box Andy xoay · trắng = box Andy thẳng (A = số box Andy, G = số box GPT)](figs/lv_25_anh_x1.png)

Hình vẽ bằng [figs/ve_lv.py](figs/ve_lv.py).

**Đọc hình (Claude, V1):** GPT trả **rất ít box** (0,8 / ảnh vs 3,3 vết Andy / ảnh; 11 / 25 ảnh trả 0). GPT bắt được vết **lớn, rõ** (deposit P03, P05, P09; welded) nhưng bỏ gần hết **long scratch mảnh** và crushed nhỏ — cạnh ngắn < 20 px: 0 / 18. Có 2 box GPT dài suốt dải: **P06 = TP** (IoU 0,78 với vết long scratch dài 43,8 px — *đính chính v1.1: bản đầu ghi nhầm là FP*) · **P15 = FP** (ảnh không lỗi, box phủ 18,9 % dải). **Nghi nguyên nhân chính (V3, chưa kiểm):** prompt v2.2 có câu "Do not report: … small or thin scratches, thin dark lines" — trong khi thước Andy có 39 long scratch (lớp Hydro "long scratch" vốn mảnh). Câu loại trừ đã chặn đúng lớp vết đang chấm.

### 4.1b Phân tích từng box E1-LV (Andy #785) — V0 số · V1 cách đọc
Bảng đầy đủ mỗi box Andy và mỗi box GPT (v2.2 / v2.3, ×1): `runs/ALN-EXP-019/tung_box_lv.csv` (ngoài git — toạ độ trên ảnh khách), sinh bằng [phan_tich_tung_box.py](phan_tich_tung_box.py). "Đúng chỗ" = tâm box GPT trong box Andy nới nhưng IoU < 0,5.

| Ảnh | Andy nhận xét (#785) | Số liệu (v2.2 ×1) | v2.3 (khám phá) |
|---|---|---|---|
| P01 | không detect gì — vết xước nhỏ | 8 vết (long scratch) · GPT 0 box | 3 TP · 3 FP |
| P02 | xước lớn hơn nhưng không nổi bật → không thấy | 9 vết · GPT 0 box | 2 TP · 6 đúng chỗ |
| P03 | detect tốt deposit / vết có màu; deposit lớn trên cùng không thấy (bóng râm?); hàng loạt xước lớn không thấy | 10 vết · 2 TP (deposit b3 IoU 0,53, b7 0,63) · 1 FP · deposit b1 (46 px) + b9 bỏ sót · 5 long scratch bỏ sót / không khít | 1 TP · 6 đúng chỗ · deposit b1, b9 **vẫn sót** |
| P04 | 1 đốm nhiều vết trắng gom lại; xước vẫn khó | 3 vết · 1 TP (IoU 0,70) | 2 TP |
| P05 | vết xước to nhất thấy, xước nhỏ không | 5 vết · 1 TP (IoU 0,74, box 10,9 % dải) | 1 TP |
| P09 | welded OK | welded b1 **TP IoU 0,93**; deposit b0 (25 px) sót | welded TP 0,91 · deposit TP 0,63 |
| P10 | vết xước nhỏ vẫn nhận được | 9 vết · GPT 1 box **đúng chỗ** long scratch b8 nhưng IoU 0,36 → tính FP + FN | 1 TP (b6) · b8 mất |
| P15 | sai hoàn toàn — bề mặt không lỗi mà box to | 0 vết · 1 FP phủ **18,9 % dải** | 1 FP |
| P19 | deposit lớn không thấy + hàng loạt vết khác | 4 vết · GPT 0 box; deposit b0 (59 px) sót | deposit **vẫn sót**; 1 TP long scratch |

**Năm kiểu lỗi (Claude, V1):**
1. **GPT tìm theo tương phản màu / sáng, không theo hình học vết.** Trúng: deposit tối, đốm trắng gom (P04), welded (P09), vết rộng > 40 px. Sót: xước **cùng màu kim loại** dù dài (P01, P02, P03, P19) — v2.2 0 / 18 vết rộng < 20 px.
2. **Deposit lớn bị sót có hệ thống ở cả hai prompt** (P03 b1, b9 · P19 b0, rộng 33–59 px) — khớp giả thuyết **bóng râm / tương phản thấp** của Andy (V3, chưa đo độ sáng vùng).
3. **Đúng chỗ nhưng không khít → thước IoU tính 2 lỗi** (1 FP + 1 FN): P10 b8 (IoU 0,36), P03 b0, b6. Với người sửa đây là nháp có ích; thước tâm / phủ mới phản ánh.
4. **Ảo giác box to trên bề mặt sạch** (P15: 18,9 % dải; v2.3 thêm 3–4 box trên mỗi ảnh không lỗi P07, P18, P20, P25).
5. **Prompt chặn nhầm lớp** (v2.2 "thin scratches" → long scratch; Hydro "gaps between strands" → spaced strand).

**Gợi ý cho prompt v3 (chưa duyệt):** nói rõ "long scratches may have the same colour as the metal — look for linear marks along strands"; "inspect shadowed parts of the conductor as carefully as bright parts"; "do not draw a box over a clean area or a whole strand length unless damage is visible along it"; "draw the box tight around the damaged area".

### 4.2 E1-HY — chẩn đoán (prompt v2.2, lượt chính) — V0
Số đọc từ [ket_qua_hy.json](ket_qua_hy.json) (gọi: run `…032019z-80b398` 192 lượt key cũ + `…034328z-452ea4` 324 lượt key mới; chấm `…035431z-d18990`). 516 / 516 lượt hợp lệ, `gpt-6.1-sol`, 3,65 USD. **Tập chuyên gia đã tuyển chọn — không phải test độc lập, không suy ra LineVue.**

| 226 khung có lỗi (389 vết, 114 cụm) | ×1 | ×2 |
|---|---|---|
| TP · FP · FN | 118 · 164 · 271 | 111 · 185 · 278 |
| **P** (KTC theo cụm) | **0,418** (0,332–0,515) | 0,375 (0,281–0,484) |
| **R** (KTC) | **0,303** (0,253–0,362) | 0,285 (0,233–0,345) |
| R ghép tâm | 0,512 | 0,496 |
| box GPT / khung · khung 0 box | 1,25 · 46 / 226 | 1,31 · 47 / 226 |
| Nhóm chưa xem · đã xem · hỗn hợp — R | 0,293 · 0,426 · 0,202 | 0,287 · 0,383 · 0,194 |
| 32 khung sạch — box sai / khung · khung có ≥ 1 box | 0,28 · 4 / 32 | 0,38 · 6 / 32 |

**R theo lớp chuyên gia (×1):** welded 28 / 33 · deposit 34 / 57 · crushed 16 / 44 · bent 7 / 24 · broken 18 / 71 · long scratch 8 / 38 · **spaced strand 7 / 122**. **Theo bề rộng vết:** < 40 px 10 / 33 · 40–80 px 31 / 128 · > 80 px 77 / 228.

![E1-HY chẩn đoán](figs/hy_chan_doan.png) — vẽ bằng [figs/ve_hy.py](figs/ve_hy.py)

**Đọc (Claude, V1):** cùng prompt v2.2, GPT tìm vết Hydro tốt hơn LineVue (R 0,30 vs 0,10; P ngang 0,42) — nhưng **không so trực tiếp làm kết luận** (khác người vẽ, khác miền, Hydro là tập tuyển chọn). Mạnh ở vết lớn / rõ (welded, deposit); **rất yếu ở spaced strand (7 / 122)** — prompt v2.2 có câu "Do not report … the normal texture and gaps between strands", mà spaced strand chính là **khe giữa sợi bất thường** → prompt lại chặn đúng một lớp (cùng kiểu lỗi với long scratch ở LV, V3). Nhóm "đã xem" R cao hơn "chưa xem" (0,43 vs 0,29) — có thể do vết đã xem dễ hơn khi Andy chọn, không phải do GPT "biết" (GPT không thấy luật).

### 4.3 KHÁM PHÁ — prompt v2.3 trên 25 ảnh đã xem (QĐ 97) — **không phải phép đo độc lập, không phải kết quả xác nhận, không thay D6 §4.1**
Số đọc từ [ket_qua_lv_v23.json](ket_qua_lv_v23.json) (run gọi `…033915z-0906d2` · chấm `…034329z-ef8968`, V0). 60 / 60 lượt (6 key cũ + 54 key mới), 0 lỗi sau khi đổi key, `gpt-6.1-sol`, 0,58 USD.

| ×1 | v2.2 (chính) | v2.3 (khám phá) |
|---|---|---|
| TP · FP · FN | 8 · 11 · 74 | **21** · 83 · 61 |
| P (KTC) | 0,421 (0,143–0,643) | 0,202 (0,124–0,267) |
| R (KTC) | 0,098 (0,025–0,196) | **0,256** (0,163–0,375) |
| R ghép tâm · Defect Coverage · phủ | 0,183 · 0,195 · 0,110 | **0,537** · 0,537 · 0,341 |
| box GPT / ảnh · FP / ảnh · ảnh 0 box | 0,80 · 0,44 · 11 | **4,28** · 3,32 · 0 |
| R long scratch · crushed · deposit | 3 / 39 · 2 / 33 · 2 / 9 | **13 / 39** · 5 / 33 · 2 / 9 |
| R vết < 20 px · 20–40 · > 40 | 0 / 18 · 2 / 42 · 6 / 22 | 4 / 18 · 12 / 42 · 5 / 22 |
| D6 (chỉ để tham khảo) | INCONCLUSIVE | INCONCLUSIVE |
×2 v2.3: P 0,133 · R 0,232 · R tâm 0,622 · FP / ảnh 4,96. Chọn ×1 (FP / ảnh ×1 thấp hơn rõ: hiệu −2,54 … −0,62). Ổn định ×2: P02 7 / 9 / 9 box (6 lặp) · P06 5 / 5 / 5 (5 lặp) · P11 6 / 3 / 2 (0 lặp).

![v2.2 vs v2.3 (khám phá)](figs/lv_v22_vs_v23.png) — vẽ bằng [figs/ve_v22_v23.py](figs/ve_v22_v23.py)

**Đọc (Claude, V1):** sửa câu loại trừ xước làm GPT **báo nhiều hơn 5 lần** → R tăng 2,6 lần (long scratch 3 → 13 / 39) nhưng P giảm một nửa (3,3 box sai / ảnh). **R ghép tâm 0,54 ≫ R IoU 0,26**: một nửa vết được GPT đặt box đúng chỗ nhưng **không khít** (IoU < 0,5) — hợp với vết xiên mảnh (box thẳng trục của GPT vs box xoay của Andy quy về AABB). Giả thuyết "prompt v2.2 chặn long scratch" được ủng hộ (khám phá, cùng 25 ảnh đã xem).

### 4.4 KHÁM PHÁ — prompt MỞ kiểu LVL-EXP-037 trên 25 ảnh đã xem, chỉ ×1 (QĐ 98) — **không phải phép đo độc lập, không thay D6 §4.1**
Prompt [prompt_mo.txt](prompt_mo.txt) sha `a1f3be07…` = câu ngữ cảnh + "Find every defect on the cable that may need repair. For each defect give one tight bounding box." nguyên văn LVL-EXP-037 `A_box` (bỏ phần đặt tên, đổi câu toạ độ theo schema E1) — **không** có danh sách "Do not report". Số đọc từ [ket_qua_lv_mo.json](ket_qua_lv_mo.json) (gọi `…045217z-2790e3` · chấm `…045329z-6a477f`, V0). 25 / 25 lượt, 0 lỗi, `gpt-6.1-sol`, **0,12 USD** (tổng E1 ≈ 4,74 USD). Sửa `e1.py`: nhánh khám phá khai `zoom` / `on_dinh` riêng; chấm lại v2.3 bằng code mới ra **tệp trùng từng byte** (run `…045339z-34c2ae`).

| ×1, IoU 0,5, cùng 25 ảnh / 82 vết b3 | v2.2 (chính) | **mở EXP-037** | v2.3 |
|---|---|---|---|
| P (KTC video) | 0,42 (0,14–0,64) | **0,32** (0,19–0,44) | 0,20 (0,12–0,27) |
| R (KTC) | 0,10 (0,03–0,20) | **0,15** (0,09–0,22) | 0,26 (0,16–0,38) |
| TP · FP | 8 · 11 | 12 · 26 | 21 · 83 |
| R ghép tâm | 0,18 | 0,26 | 0,54 |
| box GPT / ảnh · ảnh 0 box | 0,8 · 11 | 1,6 · 3 | 4,3 · 0 |
| FP / ảnh không lỗi (5 ảnh) | 0,2 | 0,4 | 2,4 |
| long scratch · crushed · deposit · welded | 3 / 39 · 2 / 33 · 2 / 9 · 1 / 1 | 6 / 39 · 4 / 33 · 1 / 9 · 1 / 1 | 13 / 39 · 5 / 33 · 2 / 9 · 1 / 1 |
| cạnh ngắn < 20 · 20–40 · > 40 px | 0 / 18 · 2 / 42 · 6 / 22 | 0 / 18 · 6 / 42 · 6 / 22 | 4 / 18 · 12 / 42 · 5 / 22 |
| D6 (chỉ tham khảo) | INCONCLUSIVE | INCONCLUSIVE | INCONCLUSIVE |

![3 prompt cùng 25 ảnh](figs/lv_3_prompt.png) — vẽ bằng [figs/ve_3_prompt.py](figs/ve_3_prompt.py)

**Đọc (Claude, V1):** bỏ hết câu cấm (prompt mở) **không** cho recall cao nhất — R 0,15 nằm giữa v2.2 (0,10) và v2.3 (0,26); vết < 20 px vẫn 0 / 18. Chỉ v2.3 (dặn **rõ** "xước dọc sợi kể cả hẹp phải báo") mới kéo được vết nhỏ, đổi lại 3,3 box sai / ảnh. → Mặc định GPT **không coi xước mảnh là "defect that may need repair"**; câu cấm của v2.2 làm tệ thêm, nhưng gốc là phải **dặn thêm** mới có recall, và recall đi kèm FP. Ba prompt là ba điểm trên cùng đường đánh đổi P ↔ R; KTC chồng nhau (25 ảnh) → không chọn được prompt "thắng".

## 5. Kết luận
**KẾT LUẬN CUỐI — QĐ 99 (Andy #800–#801, khép bước 6):** câu 1 (GPT tìm được bao nhiêu vết) **KHÔNG ĐẠT mức làm nháp đủ** trên LineVue pilot: lượt chính v2.2 ×1 R 0,10 (D6 INCONCLUSIVE) · ×2 DỪNG; hai lượt khám phá (v2.3 R 0,26 · prompt mở R 0,15) chỉ đổi điểm trên đường đánh đổi P ↔ R. GPT zero-shot = **nháp một phần cho vết to, rõ** (welded, deposit, vết > 40 px); vết < 20 px, crushed nhỏ, spaced strand (Hydro 7 / 122) không bắt được ở mọi prompt → **để detector học từ nhãn đã duyệt** (đã biết từ LVL; Hydro G-579 IoU 0,5: GPT-6 Astra R 0,54 vs RF-DETR train 0,67, spaced 0,15 vs 0,63 — [RPT-013 Phụ lục A](../../docs/records/reports/ALN-RPT-013_20261103_BAO_CAO_GIUA_KY_E1/PHU_LUC_A_RA_SOAT_GPT_QWEN_PROMPT.md)). Không làm prompt v2.4. Câu "nháp có nhanh hơn vẽ tay" chuyển sang **Gate 2 (E2 / E3 bấm giờ)**. Báo cáo khép: [ALN-RPT-013 v1.0](../../docs/records/reports/ALN-RPT-013_20261103_BAO_CAO_GIUA_KY_E1/README.md).

**E1-HY (V0, chẩn đoán):** ×1 P 0,418 · R 0,303 · R tâm 0,512; khung sạch 0,28 box sai / khung; spaced strand gần như không tìm được (7 / 122).
**E1-LV (V0):** D6 ×1 = **INCONCLUSIVE**, ×2 = **DỪNG**. Cấu hình duy nhất có thể sang E3 là ×1, và chỉ ở trạng thái INCONCLUSIVE → **Andy quyết** (QĐ 94). Không kết luận GPT zero-shot "không dùng được" nói chung: kết quả gắn với prompt v2.2 + 25 ảnh pilot.

## 6. Đánh giá, bài học, vì sao không chọn phương án khác
**Bài học (phiên 17, sau §4.4 + rà soát [RPT-013 Phụ lục A](../../docs/records/reports/ALN-RPT-013_20261103_BAO_CAO_GIUA_KY_E1/PHU_LUC_A_RA_SOAT_GPT_QWEN_PROMPT.md); chi tiết [RPT-013 §6c](../../docs/records/reports/ALN-RPT-013_20261103_BAO_CAO_GIUA_KY_E1/README.md)):** (1) prompt không phải đòn bẩy chính — 3 prompt (v2.2 · mở · v2.3) là 3 điểm trên một đường đánh đổi P ↔ R; Hydro cùng 31 khung prompt cũ ≈ v2.2 · (2) GPT zero-shot chỉ bắt vết to, rõ; vết < 20 px / spaced strand không bắt được ở mọi prompt → để detector học · (3) chọn prompt bằng giờ công (E2 / E3), không bằng P / R · (4) tra số cũ trước khi gọi API (CA-025) · (5) 25 ảnh pilot đã mòn → quyết định cần lô mới.
*(sau khi chạy)* Không làm trong E1: cửa sổ trượt + WBF · nhánh nguyên khung · ×3 · card lớp trong prompt · Grounding DINO / OWLv2 (A5) · toạ độ pixel · câu chống FP trong prompt (lý do: [CONS-042](../../docs/records/consultations/ALN-CONS-042_20261102_CONSULTATION_REPORT_TONG_HOP_E1_GPT_TIM_VUNG.md) §5). Mở rộng LineVue để kết luận chiến lược → lô mới sau E1 (GPT gợi ý ~60–100 ảnh / 20–30 video — V3, mục tiêu lập kế hoạch).

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v1.2 | 2026-11-03 | **DONE — QĐ 99** (Andy #801 "Bước 6 · VLM tìm vết = E1 viết báo cáo khép lại và chuyển sang phần mới"): §5 kết luận cuối · không làm v2.4 · sang Gate 2 |
| v1.1 | 2026-11-03 | (QĐ 98, phiên 17) §4.4 khám phá prompt mở EXP-037 ×1 25 lượt · `e1.py` nhánh khám phá có `zoom` / `on_dinh` riêng — không đổi kế hoạch / luật đã duyệt |
| v1.1 | 2026-11-03 | **APPROVED — QĐ 96** (Andy #772): + prompt v2.1 (sha `a040fb35…`) · chẩn đoán FP theo cỡ / phủ / gộp · lề LV 16 · Hydro 32 · số lượt 582 |
| v1.1 | 2026-11-03 | DRAFT sau CA-024: thước b3 (góc xoay) · AABB bao box xoay · khung LV sát mask SAM 3 (Andy #762–#765) · `defect_id` 10 / 10 riêng trên b3 · khung sạch 32 · bỏ cờ mask chạm biên · ghi chú luật bao trùm · câu lề Hydro |
| v1.0 | 2026-11-02 | **APPROVED — QĐ 95** (Andy #752 "duyệt E1 … README E1 v0.2 (Gate 1)"): nội dung = v0.2; khoá prompt.txt sha `041a0aba…`. Gate 1 mở |
| v0.2 | 2026-11-02 | (cùng ngày, Andy #745–#751) `defect_id`: 7 / 7 cặp = hai vết riêng → 82 box = 82 vết; phiếu khoá sha `e00af32971f2…` |
| v0.2 | 2026-11-02 | (cùng ngày, Andy #744) hoà ×1 / ×2 → **×1** (thay #742) + điều kiện trình lại khi ×2 lợi rõ ở vết nhỏ · phiếu `defect_id` 3 kết quả (cung / khac / chua_xac_dinh) |
| v0.2 | 2026-11-02 | (cùng ngày, Andy #742 / #743) hoà ×1 / ×2 → ×2 (đã thay ở #744) · `defect_id` chỉ cho báo cáo phụ Defect Coverage: số chính câu 1 = R @ IoU 0,5, chọn ×1 / ×2 theo R · xuất ảnh 7 cặp |
| v0.2 | 2026-11-02 | Theo CONS-042 + **QĐ 94** (Andy #741): 3 câu hỏi (§1) · `defect_id` + 7 cặp ứng viên · `defect_hit_rate` / `image_hit_rate` / `FP / ảnh` / `box / vết` · `bat_dinh` (a) + độ nhạy (b) + cờ bao trùm · D6 4 trạng thái IoU 0,5 + KTC video + leave-one-video-out · bootstrap Hydro theo cụm · luật chọn ×1 / ×2 theo cặp · dải cáp chạy lại 25 ảnh + `crop_edge_risk` · manifest lượt gọi + request ID + kiểm thu nhỏ · prompt thêm luật một vết = một box · Hydro 193 nhóm / 114 cụm / 18 video + đoạn vai trò |
| v0.1 | 2026-11-02 | (Andy #736) 4 mối lo · chỉ số tìm được vùng + FP / ảnh · Hydro bắt buộc |
| v0.1 | 2026-11-02 | Kế hoạch (Andy #733) |

## 8. Câu Andy chốt khi duyệt
| # | Câu | Lựa chọn |
|---|---|---|
| 1 | ~~§2.6 bước 3: ×1 và ×2 không phân biệt được → chọn~~ | **XONG — ×1** (Andy #744 thay #742) |
| 2 | ~~`defect_id`: 7 cặp box ứng viên~~ | **XONG — 7 / 7 riêng** (Andy #745–#751; ảnh [xuat_cap_defect_id.py](xuat_cap_defect_id.py); phiếu sha `e00af32971f2…`) |
| 3 | ~~Duyệt README v0.2 (Gate 1)~~ | **XONG — APPROVED v1.0** (Andy #752, QĐ 95) |

**v1.1 — Andy cần chốt:**
| # | Câu | Lựa chọn |
|---|---|---|
| 1 | ~~Lề khung dải Hydro~~ | **XONG — LV lề 16 · Hydro lề 32** (Andy #769 "chính xác vậy claude làm ok") |
| 2 | ~~Duyệt README v1.1~~ | **XONG — APPROVED** (Andy #772, QĐ 96) + prompt v2.1 |
