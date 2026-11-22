# ALN-RPT-058 — TỔNG KẾT THỬ NGHIỆM TECHNICAL SPECIFICATION (giai đoạn 1 · LineVue) — CHỐT trước khi sang bước mới
ID: ALN-RPT-058 | Version: v1.0 | Status: DONE — CHỐT | Date: 2026-11-21 | Phiên 68 → 71
Yêu cầu: Andy Tin #2850 — *"viết toàn bộ báo cáo thử nghiệm về spec technical. và chốt lại ở đây chuẩn bị qua bước mới"*
Phạm vi: **chỉ LineVue** (QĐ 374) · 0 USD (máy Andy, không API trả phí) · Gold inspection_14 và ảnh vẽ mù **không dùng** (CA-061 / 062) · gold không train.
Báo cáo sống đi kèm (chi tiết từng ngưỡng): [ALN-RPT-053 v1.6](../ALN-RPT-053_20261117_TONG_HOP_TECHNICAL_SPECIFICATION/README.md) §5b–§5e · bàn giao nhóm lỗi [ALN-RPT-057](../ALN-RPT-057_20261120_BAN_GIAO_PHIEN68_DAC_TINH_KY_THUAT_THEO_NHOM_LOI/README.md) dòng 1–22.
**Kết quả cũ đã tra:** `python scripts/tra_cuu.py "technical spec"` (17 mục sổ cái: SC-20261120-34 … -42 phiên 68 · SC-20261121-07 / -09 / -12 phiên 70–71) · ALN-RPT-053 v1.6 · ALN-RPT-057 · ALN-RPT-055 · EXP-138 (gọi tên) · EXP-141 / RPT-054 (`d_canh`) — báo cáo này tổng hợp lại, không đo mới (0 USD).
Nguồn máy đọc: [`configs/ref018_v3/defect_spec.yaml`](../../../../configs/ref018_v3/defect_spec.yaml) **v0.22** · Sổ [ALN-REF-018 V3](../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx) **77 dòng** (sinh từ YAML).

---

## 0. CHỐT — đọc phần này là đủ
1. **Technical spec có hiệu quả**, nhưng **không phải để lọc box hay tự quyết lỗi**. Dùng đúng 3 vai (QĐ 406):
   - **Gọi tên (CHÍNH):** tầng 1 = **17 chỉ tiêu** đo trong box → bộ phân loại học từ nhãn Andy (EXP-138 C2, macro-F1 **0,699**; trên box GPT + RF đúng **23 / 34** vết, deposit 7 / 8). Tầng 2 = **luật riêng** gọi dạng con / lớp hiếm (băng keo đen · băng chảy đỏ · WELDED).
   - **Gợi ý box (PHỤ):** 4 cờ (A2 · DĐ · NL · XN) chỉ gắn cờ / thứ tự xem, sau GPT + RF, trước SAM 3 + người. Box có cờ đúng **0,33** ↔ không cờ 0,16.
   - **Xác nhận lỗi (cờ người xem):** các ngưỡng so good **cùng video** (deposit k ≥ 4, sủi bọt, vết keo …) → "nghi lỗi", người quyết.
2. **Không làm:** spec xếp hạng / chọn box = lọc mất vết (53 → 31 vết, Tin #2807) — **bỏ**. Gộp 4 cờ vào bộ gọi tên — không lợi (0,699 → 0,684). Cờ đo theo box so vành — không đạt.
3. **Lớp giai đoạn 1 chốt (QĐ 376 + QĐ 408):** LONG_SCRATCH · ABRASION · DEPOSIT · **WELDED_STRAND** + OTHER. WELDED gọi tên bằng luật + người, **chưa train RF** (tới ≥ 30 box người xác nhận / ≥ 3 video + Andy duyệt), **không gộp nhãn Hydro** (Tin #2843). BENT · CRUSHED · BROKEN · SPACED = giai đoạn 2.
4. **Mọi ngưỡng spec vẫn TẠM / MEASURED** (mẫu nhỏ, 1 người gán nhãn, chưa tập độc lập) → máy chỉ **gắn cờ / điền sẵn**, người xác nhận. Lên THRESHOLD_VALIDATED cần tập độc lập + Andy duyệt.
5. **Chốt bước T55 (thử technical spec)** — không mở thử nghiệm spec mới; ngưỡng tiếp tục chỉnh **trong vận hành** khi có nhãn người xác nhận (Andy Tin #2386 "đi tiếp, không test hoài"). Bước mới: §9.

---

## 1. Mục đích & câu hỏi
Mục đích dự án (QĐ 107 / 119): máy điền sẵn, người xác nhận → tiết kiệm công gán nhãn. Technical spec = "mắt của máy" ở mỗi bước (tìm · gọi tên · gắn cờ · tạo nhãn · đo).
Câu hỏi thử nghiệm phiên 68–71:
- Q1 Đặc tính đo (pixel) nào tách **lỗi ↔ good** cho từng nhóm lỗi LineVue? Ngưỡng bao nhiêu?
- Q2 Spec đặt **ô nào** trong luồng GPT → RF-DETR → SAM 3 → người, và làm **việc gì** (lọc · xếp hạng · cờ · gọi tên)?
- Q3 Spec có **gọi tên** được trên box máy (không phải box người vẽ) không?
- Q4 Các lớp / dạng hiếm (băng keo · sủi bọt · welded · bent) nhận ra bằng gì?

## 2. Hai bộ spec khác nhau (Tin #2818 / #2819)
| | **17 chỉ tiêu (Sổ V3, `machine_spec`)** | **Ngưỡng `defect_spec`** (cờ · luật) |
|---|---|---|
| Đo | trong box − vành nền 1 sợi (số liên tục) | ô / đai trên dải cáp, so good cùng video hoặc chính ảnh |
| Ranh giới | **máy học** từ nhãn Andy (logistic) | **ngưỡng cứng** người đặt từ khảo sát |
| Hợp với | **gọi tên** lớp lớn | **gắn cờ** · gọi dạng con / lớp hiếm bằng luật |
| Mức | MEASURED (EXP-138) | TẠM / MEASURED (từng dòng) |

## 3. Đã thử gì (theo thời gian)
| Phiên | Andy Tin | Thử | Kết quả chính | QĐ / nguồn |
|---|---|---|---|---|
| 68 (20/11) | #2650–#2698 | khảo sát 18 nhóm mẫu Andy (good / anomaly) → ngưỡng theo nhóm lỗi | xước: gom ≥ 7,8 sợi · dày đặc AUC 0,970 · nổi / lõm 34 / 34; mài mòn k ≥ 2,5 AUC 0,82; deposit k ≥ 4 AUC 0,920; welded 3 / 3 ô | QĐ 396–400 · RPT-057 · RPT-053 §5b |
| 69 (20–21/11) | #2700–#2741 | chạy spec trên ảnh thật · CVAT 65 | xước pixel không giữ trên tập độc lập · k mài mòn theo video | QĐ 401 · CA-062 |
| 70 (21/11) | #2742–#2784 | Andy đánh giá 10 ảnh trước / sau từng nhóm | vai xước (chính / phụ / tham khảo) · tắt nổi / lõm cáp B / C · A2 → xước (bắt 9 / 18) · NL deposit lấm chấm 6 / 10 | QĐ 402–405 · RPT-053 §5c |
| 71 (21/11) | #2787–#2821 | luồng GPT → RF → spec → SAM 3, 25 ảnh anomaly, 85 vết | GPT + RF 53 vết · spec xếp hạng 31 (bỏ) · chỉ cờ 53, cờ đúng 0,33 ↔ 0,16 | **QĐ 406** · RPT-053 §5d |
| 71 | #2822–#2827 | gọi tên 17 chỉ tiêu trên box GPT + RF · thêm 4 cờ · cờ theo box | 23 / 34 vết · thêm cờ không lợi · cờ theo box không đạt | RPT-053 §5d |
| 71 | #2828–#2836 | Deposit 2 (băng keo) · Deposit 3 (sủi bọt) · kiểm nhầm lớp | đen 5 / 5 · đỏ 5 / 5 · vết keo 9 / 9 (nhưng bật cả xước / mài) · sủi bọt 1 ảnh | Sổ F029–F032 · RPT-057 dòng 19–21 |
| 71 | #2837–#2849 | Welded chảy tràn · Bent | welded 3 / 4, deposit 0 / 196 (sau thêm màu) · bent: khe xéo 13,8° (1 ảnh) | **QĐ 407 · 408 · 409** · RPT-053 §5e |

## 4. Kết quả theo VAI
### 4.1 Gọi tên (Q3)
| Thử | Dữ liệu | Kết quả |
|---|---|---|
| EXP-138 C2 — 17 chỉ tiêu → logistic, bỏ-1-video | 343 box Andy (3 lớp) | macro-F1 **0,699** · trên 216 box chung: máy 0,687 ↔ GPT 0,46–0,47 |
| cùng bộ trên **box GPT + RF** (học bỏ video đang gọi) | 25 ảnh anomaly, 267 box, 34 vết Andy | đúng **23 / 34** · xước 16 / 26 (nhầm sang mài mòn 8) · deposit **7 / 8** · "luôn gọi xước" = 26 / 34 → giá trị thật ở deposit |
| + 4 cờ làm đầu vào phụ | như trên | 0,699 → 0,684 · 34 vết ±1 → **không lợi** |
| tầng 2 · băng keo đen / chảy đỏ | Deposit 2 19 ảnh + thư mục lỗi khác | 5 / 5 · 5 / 5 · đỏ **0 nhầm** mọi lớp · đen 0 nhầm ngoài deposit |
| tầng 2 · WELDED | 4 ảnh + 196 deposit + 70 good … | **3 / 4** · good 0 · deposit 0 · xước 0 · mài 0 · băng keo 2 / 19 |
Giới hạn: nhãn Andy pilot / Q4 theo chuẩn Hydro (không có mài mòn) → **chưa chấm được gọi tên mài mòn** (cần ALN-375).

### 4.2 Gợi ý box / cờ (Q2)
| Cấu hình (25 ảnh, 85 vết, IoU ≥ 0,3) | Vết bắt | Box đúng |
|---|---|---|
| chỉ GPT | 23 | 0,19 |
| chỉ RF top-7 | 44 | 0,29 |
| **GPT + RF** | **53** | 0,24 |
| + spec xếp hạng (bỏ) | 31 | 0,23 |
| **+ spec chỉ cờ (QĐ 406)** | **53** | 0,24 · có cờ 0,33 ↔ không cờ 0,16 |
Theo cờ: XN 0,54 · A2 0,38 · NL 0,30 · DĐ 0,22. 22 / 53 vết chỉ có box **không cờ** → cờ không được dùng để lọc. Cờ bật dọc dải phản quang — giới hạn đã biết; sửa bằng đo theo box so vành **không đạt** (0,24 ↔ 0,23).

### 4.3 Xác nhận lỗi (Q1) — so good cùng video
| Nhóm | Chỉ tiêu | Lỗi | Good | Vai |
|---|---|---|---|---|
| Xước gom lại | tổng phủ ≥ 7,8 sợi | Y143 11 / 11 | box RF thô vượt 84 % good → cần lọc box (ALN-376) | CHÍNH (QĐ 402) |
| Xước dày đặc · nổi / lõm | 3,85 / sợi² · chấm tối ≥ 2,0 | AUC 0,970 · 34 / 34 | 2 / 139 | PHỤ |
| Mài mòn | k_v theo video ≥ 6 / 4–6 | 4 / 8 | — | kết luận / người xem (QĐ 401) |
| Deposit | k = z(L p10) + z(ô vạch sáng) + z(coh) ≥ 4 | 49 / 65 · Deposit 2: 19 / 19 | 12 / 280 · 13 / 111 | người xem |
| Deposit lấm chấm | NL ≥ 2,0 / sợi² | 59 / 230 · Andy 6 / 10 | 4 / 280 | PHỤ (QĐ 405) |
| Vết keo · sủi bọt | đai tối / bậc mép · trắng + lỗ tối | 9 / 9 · 1 ảnh | 1–2 / 111 · 0 / 540 ô | cờ lỗi chung (bật cả xước / mài) |

## 5. Kết quả theo LỚP / DẠNG — bảng nhận dạng tên
Xem đầy đủ [RPT-053 §5e](../ALN-RPT-053_20261117_TONG_HOP_TECHNICAL_SPECIFICATION/README.md) (8 tên · dấu hiệu · ngưỡng · mẫu · mức · thêm mẫu thì làm gì). Tóm tắt:
| Tên | Máy nhận ra bằng | Mẫu | Mức |
|---|---|---|---|
| Xước · deposit · mài mòn | 17 chỉ tiêu → bộ phân loại | 343 box | MEASURED · tầng 1 |
| Deposit · băng đen / chảy đỏ | % tối / % cam đỏ của đai ngang | 5 + 5 | MEASURED · tầng 2 |
| Deposit · vết keo · sủi bọt | đai tối + bậc mép · trắng + lỗ tối | 9 · 1 | cờ lỗi (không gọi tên) |
| **WELDED** (chảy tràn) | nứt ngắn + ô sáng + chói + trắng xám (`luat_chat_v2`, Andy đồng ý Tin #2849) | 4 | TẠM · tầng 2 · chưa train |
| BENT | khe xéo so khe cùng khoảng cách viền | 1 | chưa ngưỡng · GĐ 2 |

## 6. Đã thử, KHÔNG đạt / bỏ (bài học)
| Thử | Vì sao bỏ | Bài học |
|---|---|---|
| Spec xếp hạng / chọn top box | 53 → 31 vết | xếp hạng = lọc; spec chỉ cờ (QĐ 406) |
| 4 cờ làm đầu vào bộ gọi tên | 0,699 → 0,684 | thông tin đã có trong 17 chỉ tiêu |
| Cờ đo theo box so vành | 0,24 ↔ 0,23, k cao đảo chiều | box trúng vết to, vết lan ra vành |
| Trắng dạng tròn (sủi bọt) | 0 ô vết vượt good | bọt dính cụm méo |
| Vết keo / sủi bọt để **gọi tên** | bật Scratch 1 / 9 · 6 / 9, Abrasion 4 / 41 · 11 / 41 | ngưỡng so good ≠ ngưỡng so lớp khác — phải kiểm cả hai |
| Luật welded không màu | deposit _29 5 / 196 (mép cặn nâu) | thêm màu trắng xám → 0 / 196 |
| Góc khe bent sát viền | lẫn hiệu ứng chiếu | so khe **cùng khoảng cách viền**; cần bent giữa cáp |
| Xước pixel trên tập độc lập (phiên 69) | không giữ | lệch miền video; ngưỡng phải theo video |

## 7. Trạng thái CHỐT (đã ghi, máy đọc)
| Hạng mục | Chốt tại | Phiên bản |
|---|---|---|
| Ngưỡng / luật theo lớp | `configs/ref018_v3/defect_spec.yaml` | **v0.22** |
| Đặc tính + quyền dùng (Sổ) | `machine_spec` · `feature_dictionary` (F001–F032) · `decision_spec` → Sổ V3 Excel | **77 dòng** (55 MEASURED · 22 CANDIDATE) |
| Deposit / băng keo chi tiết | `configs/deposit_v0.yaml` | v0.2 |
| Quyết định | QĐ 396–409 (`docs/records/source/`) | 406 vai · 407 chảy tràn = WELDED · 408 WELDED vào lớp v1 · 409 định nghĩa BENT |
| Script đo (0 USD, chạy lại khi thêm ảnh) | `khao_sat_mau_andy.py` · `khao_sat_deposit2.py` · `khao_sat_deposit3.py` · `kiem_nham_lop_keo_bot.py` · `khao_sat_welded.py` · `do_bent.py` · `goi_ten_box_gpt_rf.py` · `hinh_gpt_rf_spec_10_mau.py` | — |
| Trạng thái 6 mức (CLAUDE.md §7) | CODE EXISTS ✔ · UNIT TEST PASSED ✔ (1.663 test) · RAN ON REAL DATA ✔ · HUMAN CONFIRMED **một phần** (Andy 10 ảnh / nhóm · CVAT 65 · Tin #2849) · INDEPENDENTLY EVALUATED ✘ · APPROVED ✘ | — |

## 8. Rủi ro / giới hạn
- Mẫu nhỏ: welded 4 · sủi bọt 1 · bent 1 · băng keo 19 ảnh; nhiều ngưỡng 1–3 video → **dễ quá khớp** (luật welded thêm màu chỉnh trên 4 ảnh).
- 1 người gán nhãn; nhãn pilot / Q4 theo chuẩn Hydro → mài mòn chưa chấm gọi tên.
- Ảnh Q4 cùng video RF đã train → số GPT + RF lạc quan.
- Chưa IoU với box người cho các luật tầng 2 (mới mức ảnh / ô).
- Hai nguồn spec (Sổ V3 ↔ `defect_spec`) chưa gộp (đề xuất, chờ Andy).
- Cờ bật dọc dải phản quang — giới hạn đã biết, không lọc nên không mất vết.

## 9. BƯỚC MỚI — bàn giao
Bước hiện hành theo pipeline: **bước 9 — Stage 1 OPERATE (T53, QĐ 381 / 382 / 383)**: nháp B (GPT + RF) → đo pixel → luật → **người xác nhận theo lô** → nhãn có provenance → Stage 2 (Andy quyết train).
| Thứ tự | Việc | Mã | Ai | Cần gì |
|---|---|---|---|---|
| 1 | Andy xác nhận OP02 / OP03 trên CVAT (nhãn LineVue có mài mòn → chấm được gọi tên mài mòn + kiểm độc lập ngưỡng) | ALN-375 | **Andy** | chặn INDEPENDENTLY EVALUATED |
| 2 | Lắp chuỗi gọi tên 2 tầng vào lô vận hành: tầng 1 (17 chỉ tiêu) + tầng 2 (băng keo · WELDED `luat_chat_v2`) + 4 cờ — điền sẵn, không lọc | ALN-393 (+ việc mới cho tầng 1 nếu Andy đồng ý) | Claude | không chờ |
| 3 | Cổng lọc box trước luật "gom lại" (box RF thô vượt 84 % good) | ALN-376 | Claude | — |
| 4 | Đo báo nhầm NL / A2 trên good cùng video | ALN-391 | Claude | — |
| 5 | Chạy lô Stage 1 (Y143 · OP02 · OP03 · OP04M) → chỉ số lô → chỉnh ngưỡng trong vận hành | ALN-356 | Claude + Andy chấm | nhãn người xác nhận |
| 6 | Lớp hiếm: Andy dán hình bent / thêm ảnh sủi bọt → chạy lại script cùng dòng §5e | — | Andy dán · Claude đo | — |
Còn mở chờ Andy (không chặn bước mới): ALN-390 (chỉ tiêu deposit khối nổi mép cáp) · nâng XN khỏi "tham khảo" · gộp Sổ V3 ↔ `defect_spec` · commit / push.

## 10. Nguồn
QĐ nguyên văn: [406](../../source/20261121_andy_aln_qd406_vai_spec_goi_ten_va_co_box.md) · [407](../../source/20261121_andy_aln_qd407_chay_tran_linevue_la_welded.md) · [408](../../source/20261121_andy_aln_qd408_welded_vao_lop_linevue_v1_chua_train.md) · [409](../../source/20261121_andy_aln_qd409_dinh_nghia_bent_strand_linevue.md) · QĐ 396–405 (PROJECT_STATUS §QUYẾT ĐỊNH).
Sổ cái: SC-20261120-… (phiên 68) · SC-20261121-05 … -20.
Hình: `runs/STAGE1/gpt_rf_spec/` (luồng + gọi tên) · `runs/STAGE1/khao_sat_mau_andy/{deposit2_dai, deposit3_soi_bot, kiem_nham_lop, welded_v2, bent}/`.

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v1.0 | 2026-11-21 | Phiên 71, Andy Tin #2850: tổng kết thử nghiệm technical spec phiên 68–71 + CHỐT + bàn giao bước mới (Stage 1 OPERATE) |
