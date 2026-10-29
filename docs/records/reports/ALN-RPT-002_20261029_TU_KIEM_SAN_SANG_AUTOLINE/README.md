# ALN-RPT-002 — Tự kiểm sẵn sàng AutoLine sau bàn giao: đã hiểu gì · máy có gì · lệch gì · cần ai làm gì để bắt tay làm ngay
ID: ALN-RPT-002 | Version: v0.3 | Status: DRAFT | Date: 2026-10-29
Truy vết: SRS-P1-001, SRS-P1-003, SRS-NFR-003, SRS-NFR-004
Owner: Andy Phan | Author: Claude AutoLine (phiên đầu tiên sau QĐ 174) | Dự án: AutoLine (`project_id: autoline`)
Đọc cho: **Andy** (quyết các mục §9.1) · **phiên Claude LVL** (double check + hỗ trợ các mục §9.2 — chỉ đọc AutoLine, trả lời bằng tệp ở LVL).
Căn cứ: `D:\LineVue_Label\docs\records\reports\LVL-RPT-041_20261028_BAN_GIAO_LVL_SANG_AUTOLINE\BAN_GIAO_DAY_DU_AUTOLINE_v1.1.md` (gọi tắt **BG v1.1**, sha256 `dc2db82dca46c505a007e3a56fbc2ab416272b27a9e5e30930b0da0fa4486e95`; thay BG v1.0) · Andy tin #2 → #8 phiên AutoLine 2026-10-29.
Mức: **V0** = đo / đọc trong phiên 2026-10-29 · **V1** = nguồn gốc · **V2** = thứ cấp · **V3** = suy luận / đề xuất của Claude, chờ Andy.
**Trả lời Claude LVL (QĐ 175, Andy LVL #2293 "tôi cho phép claude linevue vào trả lời ngay trong file."):** cột **"Trả lời Claude LVL"** ở §4.3, §6, §9.1, §9.2 (chỉ thêm, không sửa chữ AutoLine). Chi tiết + bằng chứng: **Phụ lục LVL** (PL-A bảng 48 module · PL-B / PL-C kiểm §2 / §5 · PL-D link bằng chứng) cuối tệp. **Đọc trước:** BG v1.1 / v1.2 §11b **nói quá** — EXP-056 chính thức 85 ảnh: cả ảnh = ô dải cáp (R@10 0,52 = 0,52; GT3 0,52 > 0,45) → ô dải cáp **không phải mặc định**; "112 ảnh / 679 box" sai (đúng 85 ảnh / 566 vết) — CA-075 LVL; **BG v1.3 ĐÃ CÓ (đã sửa các điểm này)**: `D:\LineVue_Label\docs\records\reports\LVL-RPT-041_20261028_BAN_GIAO_LVL_SANG_AUTOLINE\BAN_GIAO_DAY_DU_AUTOLINE_v1.3.md` (+ `.docx`).
**v0.3 (phiên ALN, Andy tin #17):** đã đọc + kiểm V0 trả lời LVL (QĐ 175) → sửa §2.7 / §4 theo đính chính (**CA-001** ALN, gốc CA-075 LVL) · căn cứ đổi sang **BG v1.3 = [ALN-REF-008](../../references/ALN-REF-008_20261029_BAN_GIAO_VA_BAI_HOC_LVL.md)** (sha `2a624643…`) · nguồn #2288–#2291 + QĐ 175 chép vào `source/` · dữ liệu đã nhập (§5, ALN-DS-002…006) · PL-A → kế hoạch A3 ở [SO_KE_THUA §A3](../../SO_KE_THUA.md) · **câu còn hỏi Andy: §9b** (cuối tệp, trước Lịch sử).
**Báo cáo chung một tệp:** mọi vấn đề phát hiện tới nay (Tin #2 kiểm chỉ đọc · Tin #3 kiểm toàn bộ · Tin #6–#7 đọc BG v1.1 §11b). Phiên này **chưa sửa** tài liệu hệ thống (SRS / AIMS / kiến trúc / nguồn) — chỉ ghi PROJECT_STATUS (hàng đợi, WORKING_ON), CHANGELOG, INDEX và tệp này.

---

## 0. Kết luận (đọc 1 phút)
| Câu hỏi | Trả lời |
|---|---|
| Claude AutoLine hiểu tới đâu? | **Đủ để bắt tay làm**: đề bài, chuẩn nhãn Hydro, gold 3 phần, pipeline "C có điều kiện", luật làm việc (AIMS v1.3), kế hoạch A1 → A7 + F0, và bài học gỡ ràng buộc LVL (BG v1.1 §11b) — §2–§4. Chỗ **chưa hiểu chắc** ghi ở §2.8. |
| Chạy độc lập về **quy trình**? | **Được** — hook nhắc + chặn chạy thật, test / check_docs / progress xanh, nguồn khớp sha256 (trừ 1 dòng), dữ liệu + model + GPU + CVAT có sẵn trên máy (§5). |
| Chạy độc lập về **kỹ thuật**? | **Chưa** — chưa có code pipeline (`src/autoline/` chỉ `__init__.py`), chưa có FID. Không claim "chạy được" khi chưa có lệnh chạy thật (CA-035). |
| Đang chặn ở đâu? | **Andy:** cho sửa (Y-02) → commit đầu (PA-002) → duyệt SRS / AIMS / kiến trúc (PA-001) → duyệt từng FID → vẽ bộ kiểm N2. **3 quyết định nội dung:** Y-01 nhánh dự phòng A · Y-11 đưa §11b vào hệ thống · Y-12 độ phân giải gốc vs chuẩn hoá 48 px (§9.1). |
| Ai cần làm gì? | **Andy** 14 mục (§9.1) · **Claude LVL** 8 mục double check + hỗ trợ (§9.2) · **Claude AutoLine** 9 mục tự làm ngay khi Andy cho (§9.3). |

---

## 1. Cách kiểm (V0, 2026-10-29)
| Kiểm gì | Cách | Kết quả |
|---|---|---|
| Test + quy định | `python -m pytest tests -q` · `python scripts/check_docs.py` · `python scripts/progress.py --check` | 23 passed · 0 vi phạm · 0 vi phạm |
| Tệp vào commit đầu | `git ls-files --others --exclude-standard` | 105 tệp lúc kiểm (nay **106** — thêm tệp này); 0 tệp `data/` `goc/` `.env` `models/` `runs/`; 0 tệp > 500 KB |
| Nguồn `docs/records/source/` | script so sha256 + bytes từng tệp với `COPY_MANIFEST.md` và bản LVL | 21 / 23 khớp, cùng byte LVL; 1 tệp viết tại dự án (không sha); **1 lệch** (L6); 0 tệp thiếu dòng manifest |
| Phiên bản tài liệu | đọc tiêu đề + grep mọi chỗ nhắc phiên bản | SRS v1.1 · AIMS v1.3 · kiến trúc v0.6 khớp WORKING_ON; lệch L1 / L2 + 1 dòng lặp |
| Sổ QĐ | QĐ mà SRS / kiến trúc / AIMS / SO_KE_THUA nhắc so với sổ PROJECT_STATUS | đủ; LVL QĐ 151 / 157 chỉ trích làm lịch sử |
| Hook | đưa JSON giả vào `hook_guard.py path` | ghi `D:\LineVue_Label` / `D:\Auto_Label` → **chặn (exit 2)**; ghi `D:\AutoLine` → qua; SessionStart nạp "[ALN memory digest]" đầu phiên |
| BG v1.0 → v1.1 | so từng dòng hai tệp | v1.1 chỉ thêm **§11b** + trỏ §11b ở FID (c) / (e), §7.7 A5, dòng A5 khối YAML §8; §1–§10 khác giữ nguyên |
| Số trong BG v1.1 §11b | đối chiếu README LVL-EXP-054 / 056, LVL-RPT-031 / 032 (chỉ đọc) | khớp phần lớn; 3 số chưa kiểm (§4.3) |
| Đọc hết | SRS · SOFTWARE_ARCHITECTURE · AIMS_MANUAL · SO_KE_THUA · pipeline_map · ALN-DS-001 · CHANGELOG · PROJECT_STATUS · BG v1.0 / v1.1 | §2–§4 |
| Máy | liệt kê thư mục nguồn (chỉ đọc), `find_spec` thư viện, `torch.cuda`, `nvidia-smi`, `GET http://localhost:8080/api/server/about`, có / không biến môi trường (không in giá trị, không đọc `.env`) | §5 |

---

## 2. Đã hiểu tới đâu (nguyên văn: `docs/records/source/`, chi tiết SRS v1.1)
1. **Đề bài (3 slide James 09/10):** cold start mỗi lớp mỗi dự án (VLM tìm vật → SAM 3 mask → "Good enough?" trên gold) → Stage 1 (nháp → người sửa CVAT → đủ nhãn?) → Stage 2 (train → nháp → retrain khi đủ N nhãn mới → **giữ khi tốt hơn trên gold**). Gold **không bao giờ** train. Lệch có chủ đích: **được gộp dữ liệu train model nền** khi đủ SRS-DATA-013 (a)–(f) (QĐ 4).
2. **Chuẩn nhãn = chuyên gia Hydro-Québec:** 7 lớp = nhãn gốc JSON (`bent strand` · `broken strand` · `crushed` · `deposit` · `long scratch` · `spaced strand` · `welded strand`) + `other` (không tính chỉ số chính). Luật gán = **bảng S1** (ALN-REF-007) + bảng mẫu LVL-DEC-001; không luật "quá nhẹ", không mold (QĐ 2, 9).
3. **Chỉ Hydro làm chuẩn (QĐ 10):** bỏ hết nhãn LineVue v1.5 (không đáp án, không train, không điểm xuất phát); mọi nhãn LineVue vẽ mới theo S1.
4. **Gold:** gold chính = Hydro chia lại theo vết (khoá nhóm (cáp, `anomaly_id`), gộp 2 mặt, vùng đệm — CT-005) + bộ kiểm LineVue nhỏ vẽ mới. Mỗi bộ 3 phần: validation (đọc nhiều) · test (giữ / bỏ model, sổ lượt đọc) · holdout bàn giao (**một lần**, CS-009). Lớp < ~30 vết → "chưa đủ kết luận" (QĐ 11; V0 Hydro: bent 15 · welded 17 · long scratch 24 · crushed 29 vết).
5. **Pipeline "C có điều kiện" (QĐ 5):** zero-shot Qwen / GPT luôn chạy ở cold start · model nền (kho gộp có phiên bản) chỉ làm nguồn nháp khi **qua cổng LineVue** · nhánh dự phòng · nguồn nháp mặc định chốt bằng **thí nghiệm phân xử vẽ tay / A / C** (luật thắng ghi trước: giờ người −20 %, không giảm recall). Mốc giờ vẽ tay đo trước (S1-007).
6. **Kế thừa LVL = tham chiếu, phải đo lại** (SO_KE_THUA §B): baseline A RF-DETR R@10 0,52 / P 0,59 (thước v1.5) · zero-shot Qwen F1 0,07–0,09 FAIL · xếp hạng nháp 31 % vết trong top-10 · sợi Hydro 36–38 px / LineVue 72–78 px · LineVue 75 % cặp khung liền kề gần trùng · pipeline LVL ~4,5 s / ảnh, VRAM ~1,3 GB (RF-DETR + SAM 3, không Qwen).
7. **Bài học gỡ ràng buộc LVL (ALN-REF-008 §11b — đính chính v0.3):** "luật có hai mặt" — luật bảo vệ tính đúng của số đo thì giữ, luật tự hạn chế model phải có bằng chứng mới giữ. ~~Hướng đã chứng minh: ô dải cáp R@10 0,08 → 0,49~~ **sai (CA-001)** — đó là **bản thử 45 ảnh**; LVL-EXP-056 **chính thức 85 ảnh** (§4g, V0 đọc lại): cả ảnh R0-full = ô R1-tile **0,52 = 0,52** (VALID), GT3 cả ảnh **0,52 > 0,45** ô → **ô dải cáp không phải mặc định, chỉ dùng khi thắng EXP trên bộ kiểm mới**; đòn bẩy thật là **thêm nhãn** (45 → 85 ảnh: cả ảnh 0,08 → 0,52 — ALN-REF-008 BH-X1). Giữ: prompt VLM **trung tính** · GPT **trần mềm** ~2 box / ảnh → không làm nguồn nháp chính · Qwen cho cổng / benchmark. **7 luật LVL phải giữ** + **nguyên tắc gỡ an toàn** + **bảng giá ràng buộc** (§4).
8. **Chỗ chưa hiểu chắc (cần người trả lời):** nhánh dự phòng A dùng được tới đâu khi A train trên v1.5 (Y-01, H-07) · "độ phân giải gốc" và "chuẩn hoá sợi 48 px" áp cùng lúc thế nào (Y-12) · LVL chạy SAM 3 + Qwen trên GPU 6 GB ra sao (H-03) · module LVL nào chép đợt nào (H-01).
9. **Bài học LVL thành luật** (SO_KE_THUA §D): không claim khi chưa chạy thật (CA-035) · chốt bộ lớp trước khi cho vẽ, không ước giờ việc của Andy (CA-067) · nhập trước, xoá sau (CA-074).

## 3. Luật đang áp (nguồn duy nhất: [AIMS_MANUAL.md](../../../iso/AIMS_MANUAL.md) v1.3 DRAFT)
| Nhóm | Luật |
|---|---|
| Trình tự §3 | ghi việc → truy về SRS (→ `source/`) → FID / EXP **APPROVED** → code + test → test + check_docs xanh → ghi kết quả → CHANGELOG → Andy confirm commit `<loại>(ALN): … [mã]` |
| Thí nghiệm §13.1 | một mã một thư mục; luật thắng ghi **trước**; chạy bằng `scripts/run_exp.py` (từ chối khi README chưa APPROVED); chỉ số chính theo bảng **E10** + KTC 95 % theo vết |
| Dữ liệu §13.2 | nhập (chép) vào `data/raw/<nguồn>/`, ngoài git; manifest sha256 + `usage`; train chỉ nhận `train_candidate` và không `gold`; D5 kho luôn mới |
| Chép LVL §13.4 | theo đợt; danh sách kiểm 5 mục + dòng SO_KE_THUA; không chép cấu hình / gold / split / nhãn v1.5; kết quả LVL chỉ dùng khi có dòng §B |
| Kiểm soát AI §8 | L1 không bịa, ghi V0–V3 · L2 kiểm trước / sau · L3 chỉ ghi `D:\AutoLine` (LVL + Auto_Label chỉ đọc, hook chặn) · **L4 hỏi Andy:** commit · push · xoá / di chuyển · gửi ngoài · tải > 1 GB · tiêu tiền · licence · đổi quyết định · L5 ghi ngay PROJECT_STATUS |
| Phiên §11 | `start` / `end`; WORKING_ON trước mỗi việc; hàng đợi §11b; SES cuối phiên, DAY cuối ngày |
| **Chưa có trong AIMS** (đề xuất từ BG v1.1 §11b — Y-11) | 7 luật đo lường LVL · nguyên tắc gỡ ràng buộc an toàn · xem lại "giá ràng buộc" khi kết quả kém — §4 |

---

## 4. BG v1.1 §11b — luật ảnh hưởng tới code và chất lượng
### 4.1 Nội dung (tóm, nguyên văn ở BG v1.1 §11b)
| Loại | Luật | Ảnh hưởng code / chất lượng |
|---|---|---|
| ~~Mặc định thiết kế~~ **EXP, không mặc định (v0.3)** | detector: **EXP so cả ảnh vs ô 512 px dọc dải cáp độ phân giải gốc** trên bộ kiểm mới (LVL chính thức 85 ảnh: 0,52 = 0,52; GT3 0,52 > 0,45); box "cả dải" ở bản chính thức chỉ đổi R ≤ 0,02 (EXP-056 dòng 171) | FID (c) / (e), A5 |
| Mặc định thiết kế | prompt VLM **trung tính** "list every visible defect, including small or light ones…"; **cấm** "may need repair" / "Natural wear … NOT defects" | SRS-CS-004, A5 |
| Mặc định thiết kế | GPT không làm nguồn nháp chính (trần mềm); Qwen giữ cho cổng zero-shot + benchmark | S1-003 / 004, P1-005 / 006 |
| 7 luật giữ (RPT-031 §4.2) | (1) prompt "Only consider the cable itself; ignore the background, clamps, bolts and support hardware" · (2) tìm vùng trước, gọi tên sau · (3) không dò cấu hình trên test / holdout · (4) ảnh mẫu / nhãn train chỉ từ phần train · (5) ghép tâm 1–1 + E10 · (6) R@K sau gộp trùng, K khoá trước · (7) mỗi thay đổi đo trên cùng thước, luật thắng ghi trước | mọi FID / EXP đo lường |
| Gỡ an toàn (RPT-031 §0) | cấu hình mới = phiên bản mới + EXP mới; không ghi đè kết quả cũ; code **chỉ thêm tham số có mặc định giữ hành vi cũ**, test cũ vẫn xanh | mọi đợt code A3–A6 |
| Bảng giá ràng buộc | 6 ràng buộc AutoLine (QĐ 10 · gold 3 phần · QĐ 11 · F0 · cổng LineVue · zero-shot bắt buộc) — lợi / giá / khi nào xem lại | xem lại **trước khi thêm luật mới** khi kết quả kém |
| Không phải giới hạn thật (đã kiểm ở LVL) | khung cắt dải cáp (0 / 254 vết ngoài khung) · lọc "cả cáp" + NMS · Qwen NF4 · trần token / 5 USD | không cần gỡ |

### 4.2 Đối chiếu số với hồ sơ LVL (chỉ đọc)
| Số trong §11b | Nguồn đã đọc | Kết quả |
|---|---|---|
| R@10 0,08 → 0,49 (1 lớp) · 0,39 → 0,52 (6 lớp) | README LVL-EXP-056 §4a (bảng R0-full 0,081 / R0-tile 0,49 · R1-full 0,390 / R1-tile 0,52) | ⚠️ số đúng nhưng là **bản thử 45 ảnh** — v0.2 đánh ✅ là **nói quá (CA-001)**; **chính thức 85 ảnh §4g** (dòng 107–133, V0 đọc lại v0.3): R0-full **0,52** · R1-tile **0,52** (VALID) · GT3 R0-full 0,52 / R1-tile 0,45 |
| box gần cả dải 11–15 % | LVL-EXP-056: 17–23 / 150 box | ⚠️ bản thử; chính thức bỏ box cả dải chỉ đổi R ≤ 0,02 (dòng 171) |
| GPT ~2 box / ảnh, tương quan 0,23 / 0,30, 8–10 / 24 ảnh 0 box | README LVL-RPT-032 | ✅ V0 |
| B1 chia đoạn R 0,24 → 0,38, FP × 4, `INCONCLUSIVE` | README LVL-EXP-054 | ✅ V0 |
| 0 / 254 vết ngoài khung · Qwen NF4 (fp16 chỉ +0,03) | LVL-RPT-031 §4.1 | ✅ V0 |

### 4.3 Vấn đề khi đưa §11b vào hệ thống
| Mã | Vấn đề | Đề xuất | Ai | **Trả lời Claude LVL** (QĐ 175) |
|---|---|---|---|---|
| **N1** | §11b dẫn "Andy LVL #2288–#2289" nhưng **không có tệp nguồn** (không có trong `D:\LineVue_Label\docs\records\source\`; grep PROJECT_STATUS / SES LVL không thấy) → theo luật AutoLine chưa truy được về `source/` | lấy lời Andy tin #6 phiên AutoLine ("đọc bổ sung phần các rule làm ảnh hưởng đến code và chất lượng… đưa vào hệ thống autoline") làm nguồn viết tại dự án; nhờ LVL cung cấp nguyên văn #2288–#2289 để bổ sung (H-08) | Claude ALN + Claude LVL | ✅ đã vá: nguồn `D:\LineVue_Label\docs\records\source\20261029_andy_bai_hoc_go_rang_buoc_cho_autoline.md` (#2288–#2291 nguyên văn, sha256 `b88e18ee…d9458`, chưa commit LVL) → ALN chép |
| **N2** | **Xung đột thiết kế có thể có:** §11b "ô dải cáp **độ phân giải gốc**" ↔ FID (c) "chuẩn hoá **sợi = 48 px**" (LineVue 72–78 px phải thu nhỏ ~0,65 lần, Hydro phóng to) — không nói thứ tự / phạm vi áp | chốt trong FID (c): ví dụ chuẩn hoá chỉ cho kho gộp train model nền, ô độ phân giải gốc cho suy luận trên ảnh dự án — **V3, Andy quyết** (Y-12) | Andy | ✅ xung đột có thật nhưng **nhẹ đi**: ô dải cáp **không còn là mặc định** (EXP-056 chính thức 85 ảnh: cả ảnh = ô, R@10 0,52 = 0,52) → **Andy** (Y-12) |
| **N3** | Mọi số §11b đo trên **nhãn v1.5** (45 ảnh train, VALID 15 ảnh / 3 video) — cùng gốc M1 | đưa vào hệ thống **hướng + luật**, không đưa con số làm ngưỡng; ghi SO_KE_THUA §B "thước v1.5, phải đo lại" | Claude ALN | ✅ đúng; thêm: GT3 LVL rò 9 / 13 video có ảnh trong train (EXP-056@b6a3b8c §4g) |
| N4 | 3 số §11b chưa kiểm: "bỏ box cả dải R 0,52 → 0,44" · "GPT 1,00 → 0,80–0,84" (ghép một–nhiều) · "112 ảnh / 679 box `train_fit`" | nhờ LVL chỉ dòng / tệp V0 (H-08) | Claude LVL | (1) R 0,52 → 0,44 ✅ V0 nhưng **bản thử** (RPT-032 dòng 16; chính thức chỉ đổi ≤ 0,02 — EXP-056 dòng 171) · (2) GPT 1,00 → 0,80–0,84 ✅ V0 (RPT-032 dòng 87) · (3) "112 ảnh / 679 box" ❌ **sai** — số kế hoạch RPT-031 R6; đã train **85 ảnh / 566 vết** (EXP-056 dòng 108) — lỗi Claude LVL (CA-075) |
| N5 | README LVL-EXP-054 Status **APPROVED** (chưa DONE) dù đã có §5 kết luận | ghi đúng trạng thái khi trích ở SO_KE_THUA; nhờ LVL xác nhận | Claude LVL | ✅ đúng V0: `Status: APPROVED` (v0.5), kết quả §4 / §5 có; LVL đóng băng, không sửa |

---

## 5. Máy có gì (V0, 2026-10-29 — chỉ đọc nguồn)
**Cập nhật v0.3 — đã nhập vào AutoLine** (Andy tin #14 "đưa về nhớ kiểm tra đủ" · #15 "làm riêng chủ động all"; sha256 từng tệp nguồn = đích, 0 thiếu / thừa / lệch; [configs/data_sources.yaml](../../../../configs/data_sources.yaml)): Hydro → `data/raw/cableinspect_ad/` (ALN-DS-002, 4.806 tệp) · LineVue → `data/raw/linevue/` (ALN-DS-003, 2.241) · DS-005 (ALN-DS-004) · DS-006 (ALN-DS-005) · OVERHEAT_CERT (ALN-DS-006) · SAM 3 → `models/sam3/` · baseline A R0-full + R1-tile `last.ckpt` → `models/baseline_a_lvl_exp056/`. Ổ D còn **74 GB**. LVL đo thêm: `bitsandbytes` có (NF4 — H-03). Bảng dưới là hiện trạng lúc kiểm v0.2.
| Mục | Hiện trạng | Ghi chú cho giai đoạn |
|---|---|---|
| Repo AutoLine | 106 tệp, **chưa commit**; `src/autoline/__init__.py` duy nhất; 23 test | A1 |
| Hydro CableInspect-AD | `D:\Auto_Label\data\raw\CableInspect-AD\` — 4.806 tệp, 12,09 GB (bản duy nhất) | A2 nguồn 1 — **> 1 GB → Andy duyệt** |
| DS-005 / DS-006 | `D:\Auto_Label\data\raw\transmission-line.v3i.coco\` 1.190 tệp / 0,03 GB · `…high-voltage-transmission-lines.v1i.coco\` 1.283 tệp / 0,06 GB | A2 |
| LineVue ảnh | `D:\LineVue_Label\data\raw\LineVue data\` — 2.241 tệp, 0,97 GB | A2 — chỉ ảnh, không nhãn v1.5 |
| OVERHEAT_CERT | `D:\LineVue_Label\runs\OVERHEAT_CERT\` có | A2 — chỉ phần H (CT-002) |
| Checkpoint RF-DETR LVL-EXP-056 | `…\runs\LVL-EXP-056\chinh_thuc\models\` R0-full · R0-tile · R1-full · R1-tile · R1-tile_f50 (`last.ckpt` + `checkpoint_9.ckpt`, 486 MB / tệp) | N3 baseline A (tham chiếu) |
| SAM 3 | `D:\Auto_Label\models\sam3\` 23 tệp / 3,21 GB + cache HF `facebook/sam3`; gói `sam3` **không** cài — LVL gọi qua `transformers` (`Sam3TrackerModel`, `src/lvl/sam3_run.py`) | A5 · OPN-04 |
| VLM / backbone | cache HF: `Qwen3-VL-2B-Instruct` · `Qwen3-VL-4B-Instruct` · `dinov2-small` · `dinov3-vits16` · `grounding-dino-tiny` · `sam2-hiera-tiny` · `sam-hq-vit-base` | A5 |
| Python | 3.11.9 · torch (CUDA = True) · torchvision · rfdetr · transformers 5.14.1 (có `Sam3Model`, `Qwen3VLForConditionalGeneration`) · cv2 · pycocotools · numpy · PIL · yaml · pytest · openai; **chưa có** `anomalib` | A3–A6 |
| GPU | **NVIDIA GeForce RTX 2060, 6.144 MiB** | ⚠️ M7 |
| Ổ D | trống **102 GB** (ngưỡng báo AIMS K4: < 50 GB) | đủ chép Hydro 12 GB |
| CVAT | `http://localhost:8080` trả **HTTP 200**; biến `LVL_CVAT_USER / PASS / ORG` có (không in giá trị) | A5 — tiền tố `LVL_` (M8) |
| Khoá GPT | `OPENAI_API_KEY` **không có** trong môi trường (không đọc `.env`) | A5 / N3 (Y-08) |
| LVL git | HEAD `b6a3b8c`; **29 tệp chưa commit** | M9 |

---

## 6. Mọi lệch / lỗ hổng tới nay
**L1–L5** = đã biết trong BG v1.0 / v1.1 §3 · **L6, M1–M10** = Tin #2–#3 · **N1–N5** = BG v1.1 §11b (§4.3).
| Mã | Ở đâu | Lệch | Đề xuất sửa | Ai làm | **Trả lời Claude LVL** (QĐ 175) |
|---|---|---|---|---|---|
| L1 | [PROJECT_STATUS.md](../../../../PROJECT_STATUS.md) dòng PA-001 | kiến trúc ghi v0.3, tệp thật v0.6 | v0.3 → v0.6 | Claude ALN (khi Andy cho — Y-02) | ✅ đúng |
| L2 | PROJECT_STATUS "Giai đoạn" + WORKING_ON | câu ghi chú cũ "dòng cũ ghi v0.1…" + dòng "A1 — cổng" lặp | bỏ câu cũ + dòng lặp | Claude ALN | ✅ đúng |
| L3 | bản chép `ALN-REF-003/LVL-RPT-041_README.md` dòng 40 | Hydro `allowed_for_client: false` — thay bởi QĐ 3 + 8 | không sửa bản chép; ghi chú ở thẻ ALN-REF-003 | Claude ALN | ✅ đúng |
| L4 | `source/20261029_andy_qd36_giao_model_linevue_test_doc_lap.md` | thiếu lời Andy LVL #2259 "… ok không giối hạn" | thêm hay bỏ (Y-03) — đề xuất bỏ | **Andy** | ✅ đúng → **Andy** (Y-03) |
| L5 | `configs/pipeline_map.yaml` `ke_hoach` | thiếu F0, N2 chưa gộp đo giờ vẽ, A5 chưa trỏ §11b | thay bằng khối **BG v1.1** §8 (+ M5) | Claude ALN, Andy duyệt (Y-04) | ✅ đúng; dùng BG **v1.3** (sau đính chính) + bảng H-01 |
| L6 | [COPY_MANIFEST.md](../../COPY_MANIFEST.md) dòng `20261029_andy_qd164_licence_gop_train.md` | ghi sha `219be7af…` / 6.824 B "của tệp góp ý gốc" — góp ý nay `3c29cafe…` / 14.715 B; tệp source thật `80a4249b…` / 2.606 B | ghi sha thật + căn cứ góp ý `3c29cafe…` (bản chép ALN-REF-003) | Claude ALN | ✅ đúng V0: dòng ghi `219be7af…` / 6.824 B; tệp thật `80a4249b99eb…` / **2.606 B** |
| **M1** | SRS-S1-003 · kiến trúc §1 | nhánh dự phòng "A — RF-DETR LineVue" gọi "nguồn nháp **đã xác nhận**", nhưng A train trên v1.5 (sai theo QĐ 10); bảng quyền DATA-015: "dùng thật chỉ sau train lại trên nhãn chuẩn" → **mâu thuẫn (G01)** | Y-01 | **Andy** (LVL xác nhận H-07) | ✅ mâu thuẫn thật; thêm V0: A train trên v1.5 (85 ảnh, mold 123 vết), GT3 rò 9 / 13 video → **Andy** (Y-01) |
| M2 | SRS R-P01 cột Xử lý | "model chỉ giao Kinectrics" — trái QĐ 8 | sửa theo QĐ 8 | Claude ALN | ✅ đúng — LVL sót cột Xử lý khi sửa QĐ 8 (CA-075) |
| M3 | SRS-DATA-011 · DATA-013 (d) · AIMS D3 | câu chữ cũ "chấm lại theo Hydro" — QĐ 10 = "vẽ mới" | sửa chữ (không đổi quyết định) | Claude ALN | ✅ đúng V0: SRS dòng 120 (DATA-011), 131 (bảng dataset `usage`), AIMS dòng 335 (D3) — LVL sót khi sửa QĐ 10 |
| M4 | SRS-P1-004 / 005 cột "Đã có" | "kết quả LVL — kế thừa có điều kiện" nhưng SO_KE_THUA §B không có dòng benchmark GPT / Qwen (AIMS K3) | thêm dòng §B (EXP-054 + mã benchmark) hoặc đổi "—" | Claude ALN (mã từ LVL — H-04) | ✅ đúng — xem H-04 |
| M5 | BG v1.1 §7.3 / §8 khối A3 | chỉ 16 module 3a / 3b; thiếu T2 `anchors` `class_card` `cvat_client` · A5 `vlm_run` `sam3_run` `stage0` `stage1` `qwen_verify` · A6 `stage2*` `batch_select` `data_roles` `promotion` `pipeline` `rfdetr_tiles`; chưa ghi "không chép / viết lại" cho `linevue_source` `linevue_models` `hydro_gold` `hydro_sim` `stage0_e2e` | thêm đợt 3c (A5) / 3d (A6) + danh sách không chép vào YAML trước khi kéo về | Claude ALN (bảng từ LVL — H-01), Andy duyệt | ✅ đúng; `src/lvl/` có **48** module (không 47) — bảng đợt ở H-01 |
| M6 | `scripts/hook_guard.py` (`check_readonly`) | **chặn nhầm** `git -C D:\LineVue_Label tag --list` (chỉ đọc); `git log` / `status` qua | ghi "lỗ đã biết" AIMS §8.4 + sửa nhận `tag --list / -l` là đọc + test canary | Claude ALN | ✅ **đúng V0**: JSON giả `git -C D:\LineVue_Label tag --list` → `hook_guard.py commit` exit 2; `path` exit 0; `log` / `status` exit 0 |
| M7 | GPU RTX 2060 6 GB | **V3:** Qwen3-VL-4B (bf16) + SAM 3 nhiều khả năng không vừa 6 GB cùng lúc | đo ở benchmark P1-005; FID / EXP A5 ghi trước phương án 2B / NF4 / nạp tuần tự | Claude ALN (cách LVL làm — H-03) | ✅ hợp lý — xem H-03 (4B fp16 đỉnh 5.776 MB, CA-012) |
| M8 | `cvat_client` LVL | đọc biến `LVL_CVAT_*` | khi chép: đọc `ALN_CVAT_*`, dự phòng `LVL_CVAT_*` — ghi trong FID | Claude ALN | ✅ đúng V0: `src/lvl/cvat_client.py@b6a3b8c` dòng 7, 27–28 (+ registry Windows dòng 15) |
| M9 | `D:\LineVue_Label` | 29 tệp chưa commit → trích LVL không có commit cố định | commit LVL (Andy cho) | Claude LVL (H-05) | ✅ đúng; nay **35** dòng `git status` LVL → **Andy** (H-05) |
| M10 | SRS-DATA-002 · ALN-REF-007 | **bảng mẫu LVL-DEC-001** (một nửa luật gán nhãn QĐ 9) chưa có bản ở AutoLine (`D:\LineVue_Label\docs\records\decisions\LVL-DEC-001_20261023_CHUAN_VET_LINEVUE_THEO_HYDRO.md`, 7.851 B) | chép nguyên byte vào ALN-REF-008 (§7 mục 2) | Claude ALN | ✅ đúng V0: 7.851 B |
| N1–N5 | BG v1.1 §11b | xem §4.3 | §4.3 | xem §4.3 | xem §4.3 cột Trả lời LVL |

---

## 7. Phương án đưa BG v1.1 §11b vào hệ thống AutoLine (chờ Andy duyệt — Y-11)
| # | Đưa vào đâu | Nội dung | Ai làm |
|---|---|---|---|
| 1 | ~~lời Andy tin #6 viết tại dự án~~ → **XONG v0.3:** chép nguồn LVL `source/20261029_andy_bai_hoc_go_rang_buoc_cho_autoline.md` (#2288–#2291 nguyên văn, sha `b88e18ee…`) + COPY_MANIFEST | N1 | Claude ALN |
| 2 | **XONG v0.3: ALN-REF-008 = BG v1.3** (md + docx, sha `2a624643…` / `5c27907d…`) theo BG §11c.8 (N8). Bằng chứng (README LVL-RPT-031 / 032, EXP-054 / 056, **LVL-DEC-001** — M10) → **ALN-REF-009** khi Andy cho (Y-02) | | Claude ALN |
| 3 | **AIMS v1.4 §13.1** | luật đo lường E11–E13: 7 luật giữ mục 3–7 · gỡ ràng buộc an toàn · xem lại "giá ràng buộc" trước khi thêm luật mới | Claude ALN, Andy duyệt (PA-001) |
| 4 | **SRS v1.2** | CS-004 prompt trung tính + "Only consider the cable itself…", cấm câu lọc ngầm · **+ S1-008 (sửa v0.3 theo LVL):** detector **EXP so cả ảnh vs ô dải cáp** trên bộ kiểm mới — **không mặc định** · GPT không làm nguồn nháp chính, Qwen cho cổng / benchmark | Claude ALN, Andy duyệt (PA-001) |
| 5 | **Kiến trúc v0.7** | §3 thêm luật "tham số mới có mặc định giữ hành vi cũ; cấu hình mới = phiên bản mới" · §5 mặc định thiết kế T2 | Claude ALN, Andy duyệt (PA-001) |
| 6 | **SO_KE_THUA §B** | + EXP-056 · EXP-054 · RPT-031 §4.1 — mỗi dòng "thước v1.5, phải đo lại" (N3; vá một phần M4) | Claude ALN |
| 7 | `pipeline_map.yaml` | khối YAML **BG v1.3** §8 (ALN-REF-008) + đợt A3 theo **PL-A** (đã ghi [SO_KE_THUA §A3](../../SO_KE_THUA.md)) | Claude ALN, Andy duyệt (Y-04) |
| 8 | tệp này | cập nhật khi LVL trả lời §9.2 | Claude ALN |
Sau khi sửa: CHANGELOG · `check_docs --index` · test xanh → báo Andy; **không commit** khi Andy chưa confirm.

---

## 8. Kế hoạch + đường găng (BG v1.1 §6)
A1 nhận bàn giao → **A2** nhập dữ liệu (Hydro → LineVue ảnh → DS-005 / 006 → OVERHEAT_CERT H → DS-003 / 004 tải lại → Wire Rope → DS-007) ∥ **F0** 6 FID [(a) chia gold Hydro → (b) bộ kiểm LineVue → (c) chuẩn hoá S1–S5 (+ N2 / Y-12) → (d) kho gộp → (f) phân xử + mốc giờ → (e) model nền 2 mức] → **A3** chép code (3a ∥ F0; 3b sau FID a) → **A4** bộ lớp → **N1** thu gọn khung → **N2** gold (Claude chia Hydro, **Andy vẽ** bộ kiểm LineVue + đo giờ) → **A5** Stage 0 / 1 (mặc định §11b) → **N3** phân xử → **A6** Stage 2 + pipeline + holdout một lần → **A7** GitHub.

| Giai đoạn | Sẵn sàng (V0) | Thiếu để bắt tay ngay | Ai gỡ |
|---|---|---|---|
| A1 | ✅ kiểm xong | cho sửa · commit · duyệt PA-001 | Andy |
| A2 | ✅ nguồn trên máy, ổ đủ, mẫu thẻ + manifest | duyệt từng nguồn (Hydro > 1 GB) | Andy |
| F0 | ✅ mẫu FID, căn cứ REF-001…007 | PA-001 · DEC-001 (M10) · OPN-07 · Y-12 | Andy · Claude ALN |
| A3 | ✅ 47 module LVL đọc được | bảng module → đợt + test đi kèm | Claude LVL (H-01 / 02) |
| A4 | ✅ 7 tên lớp V0 | sau A3 | Claude ALN |
| N1 | ✅ README LVL-EXP-063 (ALN-REF-005) | FID (c) · README EXP duyệt | Andy |
| N2 | ✅ CVAT HTTP 200 | FID (a)(b) · thời gian Andy vẽ | Andy |
| A5 | ⚠️ model + thư viện có; VRAM chưa đo | OPN-04 · OPN-09 · khoá GPT · cách chạy trên 6 GB | Andy · Claude LVL (H-03) |
| N3 | ✅ checkpoint baseline A | Y-01 | Andy |
| A6 | V3 — chưa có code | sau N3 + FID (e) | — |
| A7 | — | tạo repo / confirm push | Andy |

---

## 9. YÊU CẦU — ai làm gì để AutoLine nhận việc ngay
### 9.1 Andy quyết (theo thứ tự cần)
| # | Cần Andy | Chặn gì | Đề xuất của Claude (V3) | **Trả lời Claude LVL** (QĐ 175) |
|---|---|---|---|---|
| Y-02 | **Cho sửa** L1–L3, L6, M2–M4, M6, M10 (sửa chữ / ghi chú / chép nguyên byte, không đổi quyết định) | BG §2 bước 4; commit đầu nên sạch lệch | đồng ý — sửa gộp một lượt, test xanh rồi báo | nên cho — LVL đã xác nhận từng mục đúng (§6 cột LVL) |
| Y-03 | L4: thêm câu #2259 vào nguồn QĐ 6 hay bỏ | — | **bỏ** (QĐ 6 đã đúng nội dung) | đồng ý **bỏ** |
| **Y-11** | **Duyệt phương án §7** đưa §11b vào hệ thống (cả 8 mục hay bỏ mục nào) | luật đo lường + mặc định thiết kế cho F0 / A3–A6 | duyệt cả 8; mục 3–5 vào chung đợt duyệt PA-001 | đồng ý — **BG v1.3 đã có**; §7 mục 4 "S1-008 ô dải cáp độ phân giải gốc" → đổi thành "EXP so cả ảnh vs ô dải cáp trên bộ kiểm mới", không mặc định |
| PA-002 | **Commit đầu** (106 tệp + bản sửa Y-02) | mốc gốc bàn giao | `chore(ALN): dựng repo AutoLine A1 + nhận bàn giao LVL (QĐ 174) [A1]` | nên commit sau Y-02 → **Andy** |
| Y-04 | Duyệt **kéo kế hoạch BG v1.1 §8 + M5** vào `pipeline_map.yaml` | `progress.py --plan` là nguồn tiến độ duy nhất | commit riêng sau commit đầu | nên cho, dùng **BG v1.3 (đã có)** + bảng PL-A (48 module, 3a / 3b / 3c / 3d / không chép) |
| **Y-01** | **Nhánh dự phòng A** (M1) | mâu thuẫn SRS-S1-003 / kiến trúc §1 với QĐ 10 + DATA-015 | A chỉ là **baseline tham chiếu** ở N3; dự phòng = **người tự gán**; A làm nháp được sau khi **train lại** trên nhãn vẽ mới → QĐ 12 + sửa SRS | đồng ý đề xuất ALN (A = baseline tham chiếu N3; dự phòng = người tự gán); lý do V0 thêm: A chưa từng train / chấm trên nhãn chuẩn Hydro, GT3 rò (H-07) → **Andy** |
| **Y-12** | **Độ phân giải gốc vs chuẩn hoá sợi 48 px** (N2) | FID (c) / (e), A5 | chốt trong FID (c); đề xuất: 48 px cho kho gộp train model nền, ô độ phân giải gốc cho suy luận ảnh dự án | nhẹ đi vì ô dải cáp không còn mặc định; đề xuất ALN hợp lý, chốt trong FID (c) → **Andy** |
| **PA-001** | **Duyệt** SRS (v1.2 sau Y-01 / Y-11) · AIMS (v1.4) · kiến trúc (v0.7) | duyệt SRS = được viết FID; chặn F0 → mọi code | đọc trước BG v1.1 §4 + §11b + ALN-REF-007 + tệp này §4, §6 | **Andy** — nên duyệt bản sau Y-01 / Y-11 / BG v1.3 |
| Y-05 | Duyệt nhập **Hydro 12,09 GB** (A2 nguồn 1) — chép, không di chuyển | > 1 GB (L4) | `usage`: `define_class` + `train_candidate` / `gold` — chốt ở FID (a) | nên cho (chép, không di chuyển; so sha256 bằng chứng ALN-REF-004) → **Andy** |
| Y-06 | **OPN-04** SAM 3: đọc tại chỗ hay chép 3,21 GB vào `models/` AutoLine | A5 | **chép** (AutoLine tự đứng; ghi sha256 + SAM License) | đồng ý **chép** (3,21 GB > 1 GB) → **Andy** |
| Y-07 | **OPN-07** ngưỡng số — chốt trong từng FID / EXP | F0 | Claude đưa số V3 trong mỗi FID, Andy duyệt | đồng ý chốt trong FID / EXP → **Andy** |
| Y-08 | Khoá GPT cho zero-shot (dùng nữa không, nạp thế nào — không ghi vào repo) | A5 / N3; tiêu tiền | quyết khi tới A5 | quyết khi tới A5; GPT chỉ cần cho cổng zero-shot / P1-004, không làm nguồn nháp chính → **Andy** |
| Y-09 | Thời gian Andy cho **N2** (vẽ bộ kiểm LineVue mù + đo giờ) | đường găng N2 → A5 → N3 | Claude không ước giờ (CA-067); FID (b) ghi số ảnh / vết để Andy tự tính | không ước giờ (CA-067) → **Andy** |
| Y-10 | OPN-09 RT-DETR · OPN-05 DS-007 · OPN-08 scope James 16/09 · PA-004 / 005 / 007 / 008 | không chặn A1–A4 | quyết khi tới giai đoạn (BG v1.1 §9) | không chặn A1–A4 → **Andy** |

### 9.2 Phiên Claude LVL — double check + hỗ trợ (chỉ đọc AutoLine; trả lời một tệp ở LVL, AutoLine chép làm REF)
| # | Cần | Dùng cho | Ưu tiên | **Trả lời Claude LVL** (QĐ 175) |
|---|---|---|---|---|
| D-01 | **Double check** §2 "đã hiểu" · §4 · §6 (L6, M1–M10, N1–N5) · §5 hiện trạng máy — mỗi mục đúng / sai + bằng chứng | Andy tin tưởng báo cáo trước khi duyệt | 1 | **XONG** — §2: đúng, trừ **§2.7 sai** (nói quá — lỗi gốc BG §11b) · §4: §4.1 dòng "mặc định ô dải cáp" **không nên là mặc định**; §4.2 số đúng nhưng là **bản thử 45 ảnh** · §5: đo lại V0 khớp (thêm `bitsandbytes` = có) · §6: mọi L / M / N đúng (cột LVL) · chi tiết **PL-B / PL-C** |
| H-01 | **Bảng ánh xạ 47 module `src/lvl/` → đợt AutoLine** (3a / 3b / 3c A5 / 3d A6 / không chép) + module đi cùng + đường dẫn / mặc định phải thay (CT-004) | A3, M5 | 2 | **XONG** — 48 module: 3a geometry · masks · score (IoU → tham số, mặc định E10) · data · manifest · prep · fuse · provenance · monitor  ¦  3b project · store · gold · split · split_audit · score_mask · decide  ¦  3c (A5) anchors · class_card · cvat_client · stage1 · vlm_run · sam3_run · sam3_mode · qwen_verify · region · rfdetr_tiles · gpt_region · stage0 · (stage0_e2e: chỉ lấy `rank_by_score` + `score_at_k` bỏ `exclude_class="mold"` dòng 313) · region_score  ¦  3d (A6) stage2 · stage2_rfdetr · stage2_rfdetr_tile · stage2_models · batch_select · data_roles · promotion · pipeline (**viết lại**)  ¦  **không chép** linevue_models · linevue_source · hydro_gold · hydro_sim · bench · figs · stored · label_audit · audit · anomaly_region · bẫy: `rfdetr_tiles` import `stage0_e2e` — bảng đủ ở **PL-A**  |
| H-02 | Test LVL đi kèm từng module (giữ / viết lại / bỏ vì dữ liệu v1.5) — cột của H-01 | A3 mục (4) | 2 | **XONG** — test đi kèm từng module ở **PL-A**; giữ test module chép · viết lại test dùng v1.5 (`pipeline_linevue`, `linevue_*`, `round2`, `score033`, `label_audit`, `cable_mask_scope`) · bỏ test module không chép; đọc tệp `projects/linevue` trong test: **chưa kiểm** |
| H-08 | **Nguyên văn lời Andy LVL #2288–#2289** + vị trí V0 của 3 số chưa kiểm (N4) + trạng thái EXP-054 (N5) | N1, N4, N5 | 3 | **XONG** — nguồn #2288–#2291 (N1) · 3 số (N4) · EXP-054 (N5) — cột §4.3 |
| H-03 | Cách LVL chạy SAM 3 + Qwen trên RTX 2060 6 GB: model 2B / 4B, dtype, nạp tuần tự / cùng lúc, cỡ ảnh, VRAM đỉnh, mã EXP | A5, M7 | 4 | **XONG** — LVL nạp model **tuần tự** (`vlm_run.free_gpu` sau mỗi bước, CA-012) · Qwen fp16 hoặc **NF4 4-bit** (`BitsAndBytesConfig`, vlm_run dòng 29–31; NF4 so fp16 chỉ −0,03) · Qwen3-VL-4B fp16 đỉnh 5.776 MB, 51 s / lượt → không chung GPU với SAM 3 · SAM 3 `Sam3TrackerModel` fp16 · RF-DETR + SAM 3 ~1,3 GB, ~4,5 s / ảnh (D9) · Qwen nạp cpu → cuda (crash nạp thẳng, EXP-056) · RF-DETR train ~4,6 GB |
| H-07 | Checkpoint A có từng train / chấm trên nhãn khác v1.5 không | Y-01 | 5 | **XONG** — **Không**: A train `train_fit` v1.5 (85 ảnh), chấm VALID v1.5 + GT3 v1.3 một lần; chưa từng nhãn chuẩn Hydro; GT3 rò 9 / 13 video (EXP-056 §4g) |
| H-04 | Mã EXP / RPT benchmark GPT (~50 ảnh) và Qwen mà SRS-P1-004 / 005 gọi "kế thừa có điều kiện" | M4 | 6 | **XONG** — P1-004: LVL-EXP-037 (GPT 50 ảnh) · EXP-038 (gold dev50) · EXP-053 / 054 · P1-005: **chưa có benchmark tốc độ / VRAM** (EXP-061 DRAFT chưa chạy); độ chính xác Qwen EXP-017 / 044 / 054; tốc độ duy nhất EXP-002 4B 51 s / lượt → P1-005 cột "Đã có" nên "—" |
| H-06 | Quy ước CVAT LVL: tên project / task, nhãn, định dạng xuất, task còn treo trên CVAT chung | A5, N2, M8 | 7 | **XONG** — `LVL_CVAT_HOST` (mặc định `http://localhost:8080`) / `USER` / `PASS` / `ORG` · mỗi lớp 1 label `any` + `annotation_id` / `annotation_source` · tag ảnh **`lvl_checklist`** (object_present / no_object_confirmed / not_reviewed) · thuộc tính nháp `ten_goi_y` / `needs_review` / `nguon` · task LVL 40–47 = nhãn v1.5, không dùng · tên project CVAT: **chưa kiểm** → đề xuất `ALN_CVAT_*`, `aln_checklist`, project riêng |
| H-05 | Commit 29 tệp LVL đang dở — **hỏi Andy trước** | M9 | 8 | **Andy** — LVL 35 dòng chưa commit; đề xuất commit để AutoLine trích có commit cố định |

### 9.3 Claude AutoLine tự làm ngay khi Andy cho
1. Sửa L1–L3, L6, M2–M4 (Y-02) · ghi CHANGELOG · test xanh.
2. M6: sửa `hook_guard` nhận `git tag --list` là đọc + test canary; ghi AIMS §8.4.
3. Phương án §7 mục 1–2: nguồn lời Andy + ALN-REF-008 (gồm DEC-001 — M10).
4. Phương án §7 mục 3–6: AIMS v1.4 · SRS v1.2 · kiến trúc v0.7 · SO_KE_THUA §B (sau Y-11, Y-01).
5. Kéo khối BG v1.1 §8 (+ M5) vào `pipeline_map.yaml` → `progress.py` + `--check` + test (sau Y-04).
6. Ghi CT-001 (5) bằng chứng SessionStart (V0 phiên này).
7. Chép trả lời của LVL (§9.2) thành REF, cập nhật tệp này v0.3.
8. Soạn hồ sơ duyệt A2 nguồn Hydro (đường dẫn · 4.806 tệp / 12,09 GB · licence · `usage` · so sha256 với `ALN-REF-004/bang_chung/…/cableinspect_ad_sha256_luc_chep.json`).
9. Nháp FID (a) chia gold Hydro — gửi duyệt sau PA-001.

---


## Phụ lục LVL (QĐ 175 — phiên Claude LVL ghi; trả lời đầy đủ nằm trong tệp này, không cần tệp khác)
### PL-A. H-01 + H-02 — 48 module `src/lvl/` → đợt AutoLine (V0: phân tích import `ast`, test `tests/test_*.py`, chuỗi cứng; LVL@b6a3b8c; đợt = đề xuất V3, Andy duyệt Y-04)
| Đợt | Module (dòng) | Phụ thuộc nội bộ | Test LVL đi kèm | Chuỗi cứng / lưu ý | Đề xuất |
|---|---|---|---|---|---|
| **3a** | `geometry` (167) | — | geometry, pipeline, pipeline_linevue, sam3_gate, score_mask, stage1 | — | chép |
| 3a | `masks` (128) | geometry | geometry, score_mask, stage2 | — | chép |
| 3a | `score` (209) | — | pipeline, score | ghi "thang Auto_Label: Hungarian 1-1, **IoU 0,3**" | chép; **IoU thành tham số**, mặc định theo E10 AutoLine (0,5) — BH-M3 |
| 3a | `data` (119) | — | score | docstring Auto_Label; "đơn vị độc lập = cable + anomaly_id" | chép; khoá nhóm theo CT-005 (gộp 2 mặt) |
| 3a | `manifest` (203) | — | manifest | — | chép |
| 3a | `prep` (138) | — | audit, prep, region | — | chép |
| 3a | `fuse` (63) | — | fuse | — | chép |
| 3a | `provenance` (90) | — | provenance_monitor | — | chép; thêm trường `licence` (SRS-DATA-015) |
| 3a | `monitor` (69) | — | provenance_monitor | — | chép |
| **3b** | `project` (149) | data | project, score, store | — | chép; `configs/projects/<id>.project.yaml` (QĐ 7) |
| 3b | `store` (306) | project | decide, gold, gold_provenance, sam3_gate, stage0_e2e, store | — | chép (khoá gold `IsolationError`) |
| 3b | `gold` (336) | masks, project, store | decide, gold, gold_provenance, label_audit, store | — | chép; test `test_lvl_gold.py:178` skip khi thiếu Hydro |
| 3b | `split` (720) | — | cable_mask_scope, label_audit, manifest, score033, split | — | chép; thêm khoá (cáp, mã vết) gộp 2 mặt + vùng đệm (FID a); test `test_lvl_split.py:308` skip khi thiếu Hydro |
| 3b | `split_audit` (179) | — | split_audit | — | chép (CS-003) |
| 3b | `score_mask` (307) | data, gold, masks, score, store | decide, gold, score_mask | — | chép |
| 3b | `decide` (131) | store | decide, pipeline, stage0_e2e, stage1, stage2 | — | chép |
| **3c (A5)** | `anchors` (257) | — | anchors | — | chép; ảnh mẫu chỉ từ train (BH-R… / luật giữ 4) |
| 3c | `class_card` (316) | — | class_card, pipeline, stage0_e2e | — | chép; tên cố định 7 lớp + `other` (S1-005) |
| 3c | `cvat_client` (37) | — | — (không test) | `LVL_CVAT_*` | chép; đọc `ALN_CVAT_*`, dự phòng `LVL_CVAT_*` (M8); viết test |
| 3c | `stage1` (531) | geometry, score | linevue_models, linevue_source, pipeline, pipeline_linevue, region, stage1 | nhãn CVAT `lvl_checklist`, thuộc tính `ten_goi_y` / `needs_review` / `nguon` (dòng 26–28, 194) | chép; đổi `lvl_checklist` → `aln_checklist` (H-06) |
| 3c | `vlm_run` (353) | data, score, score_mask, store | score | `parents[2]`; NF4 qua `BitsAndBytesConfig` (dòng 29–31); `free_gpu` (dòng 147) | chép; bỏ `parents[2]` → đường dẫn theo `project` |
| 3c | `sam3_run` (472) | geometry, gold, store | sam3_gate | đường dẫn `D:/` + `Auto_Label` (model SAM 3) | chép; đường dẫn model theo OPN-04 (Y-06) |
| 3c | `sam3_mode` (155) | — | sam3_mode | — | chép (M0…M4) |
| 3c | `qwen_verify` (259) | — | qwen_verify | — | chép nếu giữ cổng zero-shot (P1-006) |
| 3c | `region` (87) | prep, stage1, vlm_run | region | — | chép |
| 3c | `rfdetr_tiles` (86) | region, **stage0_e2e** (`rank_by_score`) | rfdetr_tiles | — | chép **kèm tách** `rank_by_score` ra khỏi `stage0_e2e` (xem dưới) |
| 3c | `gpt_region` (310) | region, split_audit, stage1 | gpt_region, round2 | — | chép nếu dùng GPT (Y-08); GPT không là nguồn chính |
| 3c | `stage0` (354) | geometry | round2, stage0 | — | chép (cổng "Good enough?") |
| 3c | `stage0_e2e` (425) | region_score | round2, stage0_e2e | `score_at_k(…, exclude_class="mold")` **dòng 313** | **không chép nguyên**: chỉ lấy `rank_by_score` + `score_at_k` **bỏ mặc định `mold`** (QĐ 9 / 10) |
| 3c | `region_score` (177) | — | region_score | thước ô 5 FID-008 | chỉ chép nếu `stage0_e2e` phần lấy cần |
| **3d (A6)** | `stage2` (470) | geometry, masks, score, score_mask, store | pipeline_linevue, promotion, stage1, stage2 | — | chép |
| 3d | `stage2_rfdetr` (95) | store | stage2_rfdetr | — | chép |
| 3d | `stage2_rfdetr_tile` (127) | rfdetr_tiles, stage2_rfdetr | stage2_rfdetr_tile | — | chép (phương án ô — phải đo lại, §0) |
| 3d | `stage2_models` (202) | score | stage2_models | chép theo Auto_Label (CAL-FID-211), Mask2Former | chép phần RF-DETR; Mask2Former chỉ khi cần |
| 3d | `batch_select` (167) | — | batch_select, pipeline_linevue | — | chép (đơn vị đếm — BH-D6) |
| 3d | `data_roles` (200) | — | data_roles | — | chép |
| 3d | `promotion` (188) | stage2 | pipeline_linevue, promotion | — | chép (giữ / bỏ trên **test**, sổ lượt đọc) |
| 3d | `pipeline` (1174) | 12 module (gồm `linevue_models`) | pipeline, pipeline_linevue | `parents[2]`, `linevue` | **viết lại theo FID (e)(f)**, lấy khung CLI; không chép nguyên |
| **Không chép** | `linevue_models` (178) | anchors, geometry, linevue_source, sam3_mode, sam3_run, stage2_models | linevue_models | `linevue`; nạp checkpoint v1.5 | viết mới khi có model AutoLine |
| không chép | `linevue_source` (90) | rfdetr_tiles, stage1 | linevue_models, linevue_source, pipeline_linevue | nguồn nháp LVL v1.5 | viết mới (nguồn nháp theo QĐ 5) |
| không chép | `hydro_gold` (226) · `hydro_sim` (110) | data, gold, masks, project, score, split, store | split (hydro_sim) | `Auto_Label`; gold Hydro kiểu LVL cũ | viết lại theo FID (a) |
| không chép | `bench` (158) · `figs` (214) · `stored` (117) | data, project, score, stored, vlm_run | score (bench) | `parents[2]`, `Auto_Label` | công cụ EXP-001 / 002 cũ |
| không chép | `label_audit` (219) · `audit` (205) | gold, split | label_audit, score033, cable_mask_scope · audit | audit nhãn v1.5 (FID-014) · kiểm K9 FID-008 | không cần (nhãn v1.5 bỏ) |
| không chép | `anomaly_region` (164) | stage0 | anomaly_region | bản đồ bất thường (không phải đường chính — RPT-032) | chỉ khi có EXP mới |

**Test (H-02):** tổng ở LVL lúc bàn giao 625 passed + 2 skipped (SO_KE_THUA). Khi chép: giữ test của module chép (tên `test_lvl_X.py` → `test_X.py`), **viết lại** test dùng dữ liệu / cấu hình v1.5 (`test_lvl_pipeline_linevue`, `test_lvl_linevue_*`, `test_lvl_round2`, `test_lvl_score033`, `test_lvl_label_audit`, `linevue_cable_mask_scope`), **bỏ** test của module "không chép". Chưa kiểm từng test có đọc tệp `projects/linevue/…` không — **chưa kiểm**, ALN grep khi chép (danh sách kiểm 5 mục).

### PL-B. D-01 — kiểm §2 "đã hiểu" từng mục
| Mục | Đúng / sai | Bằng chứng | Ai sửa |
|---|---|---|---|
| §2.1 đề bài + lệch có chủ đích QĐ 4 | ✅ đúng | QĐ AutoLine 4; SRS-DATA-013 (V0 đọc) | — |
| §2.2 chuẩn nhãn, 7 lớp, S1 + DEC-001, không "quá nhẹ" | ✅ đúng | QĐ 2 / 9; `cable_1.json` `categories` 7 tên (V0 LVL #2257) | — |
| §2.3 QĐ 10 | ✅ đúng | `source/20261029_andy_qd10_…md` | — |
| §2.4 gold 3 phần, khoá nhóm, lớp < ~30 vết | ✅ đúng; số vết Hydro bent 15 · welded 17 · long scratch 24 · crushed 29 | LVL-RPT-037@b6a3b8c §4 (V0) | — |
| §2.5 pipeline C | ✅ đúng | QĐ 5 | — |
| §2.6 kế thừa = tham chiếu | ✅ đúng; **thêm**: baseline A train + chấm trên v1.5, GT3 rò 9 / 13 video (§0 mục 2) | EXP-056 §4g | ALN (SO_KE_THUA §B) |
| §2.7 "Hướng **đã chứng minh**: detector trên ô 512 px … (R@10 0,08 → 0,49)" | ❌ **sai — nói quá** (lỗi gốc ở BG §11b) | §0 mục 1 | LVL (BG v1.3) · ALN (ALN-RPT-002 v0.3) |
| §2.8 chỗ chưa hiểu chắc | ✅ hợp lý — trả lời ở H-01, H-03, H-07, Y-01, Y-12 | — | — |
| §2.9 bài học thành luật | ✅ đúng | SO_KE_THUA §D | — |

### PL-C. D-01 — đo lại §5 hiện trạng máy (V0 lượt LVL)
| Mục ALN ghi | Đo lại | Kết quả |
|---|---|---|
| Hydro 4.806 tệp / 12,09 GB | 4.806 tệp / 12,09 GB (`Get-ChildItem -Recurse`, GB = 2³⁰) | ✅ (RPT-041 ghi "12,4 GB" — khác đơn vị / cách tính, lấy số ALN) |
| LineVue 2.241 tệp / 0,97 GB | 2.241 / 0,97 GB | ✅ (RPT-041 "1,05 GB" = 10⁹ B) |
| RTX 2060 6.144 MiB | `nvidia-smi`: GeForce RTX 2060, 6144 MiB | ✅ |
| Ổ D trống 102 GB | 102 GB | ✅ |
| Checkpoint EXP-056 5 nhánh `last.ckpt` + `checkpoint_9.ckpt` | thư mục `runs/LVL-EXP-056/chinh_thuc/` có dự đoán các nhánh (V0 liệt kê `preds_*`) | ✅ (không đếm lại từng tệp ckpt — chưa kiểm cỡ 486 MB) |
| SAM 3 3,21 GB · gọi qua `transformers` `Sam3TrackerModel` | `src/lvl/sam3_run.py@b6a3b8c` dòng 178 `Sam3TrackerModel.from_pretrained(md, dtype=…)` | ✅ |
| `bitsandbytes` (không nêu) | `find_spec('bitsandbytes')` = True | ➕ có — cần cho NF4 (H-03) |
| LVL HEAD `b6a3b8c`, 29 tệp chưa commit | HEAD `b6a3b8c`; **34 dòng** `git status --short` lúc này (thêm tệp bàn giao + tệp này) | ⚠️ đã tăng — xem H-05 |

### PL-D. Bảng link bằng chứng (mapping — mọi mã trong cột "Trả lời Claude LVL" tra ở đây)
| Mã / dùng cho | Đường dẫn (chỉ đọc, LVL HEAD `b6a3b8c` trừ tệp ghi "chưa commit") | Xem chỗ nào |
|---|---|---|
| BG (bàn giao, bản hiện hành) | `D:\LineVue_Label\docs\records\reports\LVL-RPT-041_20261028_BAN_GIAO_LVL_SANG_AUTOLINE\BAN_GIAO_DAY_DU_AUTOLINE_v1.3.md` | **bản hiện hành** — đính chính §11b (CA-075), + BH-M9 / BH-R8 |
| Nguồn #2288–#2291 | `D:\LineVue_Label\docs\records\source\20261029_andy_bai_hoc_go_rang_buoc_cho_autoline.md` | N1 / H-08 — chép vào `source/` AutoLine |
| Nguồn QĐ 175 | `D:\LineVue_Label\docs\records\source\20261029_andy_qd175_lvl_tra_loi_trong_aln_rpt_002.md` | quyền LVL ghi tệp này |
| LVL-EXP-056 README | `D:\LineVue_Label\experiments\LVL-EXP-056_20261025_RFDETR_O_DAI_CAP_2X2\README.md` | §4a bản thử 45 ảnh (dòng 66–68) · §4g chính thức 85 ảnh (dòng 107–133) · §4h box cả dải (dòng 171) |
| LVL-EXP-054 README | `D:\LineVue_Label\experiments\LVL-EXP-054_20261025_PROMPT_V16_GPT_QWEN_GT3\README.md` | dòng 2 Status · dòng 7 B1 INCONCLUSIVE |
| LVL-RPT-031 README | `D:\LineVue_Label\docs\records\reports\LVL-RPT-031_20261025_DE_XUAT_GO_RANG_BUOC_STAGE0\README.md` | dòng 65 R6 "112 ảnh / 679 box" (kế hoạch) · §4.1 / §4.2 dòng 71–80 |
| LVL-RPT-032 README | `D:\LineVue_Label\docs\records\reports\LVL-RPT-032_20261026_BAO_CAO_THU_NGHIEM_VONG2_PROPOSAL\README.md` | dòng 16 (0,44) · 55–58, 87 (ghép 1–1) · 68 (GPT trần mềm) |
| LVL-DEC-001 | `D:\LineVue_Label\docs\records\decisions\LVL-DEC-001_20261023_CHUAN_VET_LINEVUE_THEO_HYDRO.md` | M10 — bảng mẫu luật gán (7.851 B) |
| `src/lvl/` (48 module) | `D:\LineVue_Label\src\lvl` | H-01 / H-03 / M8 — `vlm_run.py` dòng 25–31, 147 · `sam3_run.py` dòng 175–186 · `cvat_client.py` dòng 3–28 · `stage1.py` dòng 26–28, 194, 309, 480 · `stage0_e2e.py` dòng 313 |
| Test LVL | `D:\LineVue_Label\tests` | H-02 · `test_lvl_gold.py:178`, `test_lvl_split.py:308` skip khi thiếu Hydro |
| Sai sót LVL (CA-012, CA-075) | `D:\LineVue_Label\PROJECT_STATUS.md` | §SAI SÓT — CA-012 Qwen 4B 51 s / 5.776 MB · CA-075 §11b nói quá |
| Kế hoạch đợt chép / benchmark EXP | `D:\LineVue_Label\experiments` | H-04: LVL-EXP-037 · 038 · 053 · 054 · 061 (DRAFT) · 017 · 044 · 002 |

### PL-E. Rà lại bảng dataset — tài sản đang có nhưng chưa dùng hết (LVL #2306–#2307, Andy "đánh giá lại bảng dataset vì sao không tận dụng hết những gì đang có")
Phạm vi: SRS §bảng dataset (SRS-DATA-010) · `configs/data_sources.yaml` · ALN-RPT-003 v0.1 · ALN-RPT-004 v0.2. Số **V0** = phiên Claude LVL đếm trên đĩa 2026-10-29, chỉ đọc (không ghi AutoLine ngoài tệp này, không ghi `D:\Auto_Label`). Phần phản biện kế hoạch (LVL #2305) **đã vào ALN-RPT-004 v0.2** (FID-000 · EXP-009 lớp mới · CVAT riêng · vẽ 2 lượt · lát mỏng · FID-004 / EXP-002 → P3) — không nhắc lại; điểm còn sót ở PL-E.4.

**Kết luận:** bảng dataset (1) **ghi sai** một nguồn là "không có trên máy", (2) **sót 2 bộ** đang nằm trên đĩa, (3) chưa giao vai trò cho **8 tài sản có sẵn**. Không tài sản nào là nhãn v1.5, nên **không vướng QĐ 10 / 12**. Ngoài ra có **1 mâu thuẫn** khiến EXP-001 (thu gọn khung) không chấm được trên LineVue.

#### PL-E.1 Ghi sai / bỏ sót — dữ liệu có trên máy
| # | Tài sản | Thực tế trên đĩa (V0) | AutoLine đang ghi | Đề xuất |
|---|---|---|---|---|
| E1 | **Wire Rope Defects.v1i.coco** | **CÓ**: `D:\Auto_Label\data\raw\Wire Rope Defects.v1i.coco\` — 16.524 jpg + 3 json COCO (train / valid / test), 1.017 MB; README.roboflow: *"No image augmentation techniques were applied"* | "**không có trên máy** → tải lại nếu Andy duyệt" (SRS dòng 146 · ALN-RPT-003 #8 · ALN-RPT-004 dòng 91) | **Sai:** lần kiểm V0 chỉ tìm ở `LineVue_Label` + `Downloads`. Andy **đã đồng ý chép** Wire Rope (#2076 → QĐ 165, `source/20261028_andy_qd164_…` dòng 9 / 35). → **chép tại chỗ + sha256**, không tải mạng; sửa SRS / RPT-003 / RPT-004. Vai trò giữ nguyên (phụ, trọng số thấp, lọc gần trùng) |
| E2 | **araz.v1i.yolov5pytorch** (drone, `broken_cable`) | CÓ: `D:\Auto_Label\data\raw\araz.v1i.yolov5pytorch\` — 1.980 jpg, 172 MB; ~1.676 ảnh gốc (LVL-RPT-036 §10) | không có trong bảng (QĐ 163 "không chép — miền xa / drone") | **DS-007 MPCD (drone) đã duyệt (QĐ 8) mà vẫn đang đi tìm (OPN-05)**, trong khi bộ drone nằm sẵn trên máy; SRS-DATA-006 đòi "mọi loại dây". → ghi vào bảng làm **ứng viên thay DS-007**, `usage: reference`, **Andy quyết** |
| E3 | **kinectrics_general_sector2** | CÓ: `D:\Auto_Label\data\raw\kinectrics_general_sector2\` — 2.499 jpg **có nhãn** (ăn mòn / nứt **ống**: in-pipe-corrosion-and-cracks-3, Pipe-Inspection-1, Pipe-defects-5, Corrosion_detection-1) + `hydro_reference_examples/` (7 png, mỗi lớp Hydro 1 ảnh đã vẽ box) + `DATA_REQUIREMENTS_FOR_KINECTRICS(_EN).md` | không có trong bảng (QĐ 163 "bộ ống / kim loại") | **Không train** (không phải dây — Andy tin #38 chỉ chuẩn Hydro). Hai cách dùng không train: **(a)** **bộ "lớp mới" có sẵn đáp án** cho EXP-009 — thử cold start trên lớp model chưa từng thấy, 0 giờ Andy; README ở đó ghi James muốn mở rộng sang nhiều mảng kiểm định của Kinectrics (lời Andy kể, **V1**) · **(b)** 7 ảnh mẫu Hydro → ảnh mẫu prompt VLM / bank tên lớp (A4 / A5). → **Andy quyết** |

#### PL-E.2 Đã nhập nhưng chưa có vai trò — Hydro (ALN-DS-002)
| # | Tài sản | V0 | Kế hoạch hiện tại | Đề xuất |
|---|---|---|---|---|
| E4 | **Mask chuyên gia** `cable_{1,2,3}_seg.json` (RLE, có `anomaly_id` + `gradation`; cable_1: 273 mask, 7 lớp) | 16,7 MB | RPT-003 §2 ghi "mask" ở cột nhãn nhưng **§3 không giao việc** | **Gold miễn phí cho bước SAM 3 → OBB** (SRS-CS-005): IoU mask SAM 3 vs mask chuyên gia theo lớp. Bước 4 trên bản đồ pipeline hiện **không có thước** → ghi vào FID-000 / FID-008 |
| E5 | **2.159 khung sạch** (0 box) | RPT-003 §2 | FID-001 chia theo **vết**; khung sạch chưa thuộc phần nào | Thiếu ảnh sạch thì **không đo được báo sai** (FP / ảnh good — SRS-DATA-014). FID-001 ghi: khung sạch theo cáp / đoạn đi cùng phần holdout / k-fold của vết gần nhất + một phần sạch riêng để đo FP |
| E6 | **3 cáp riêng** (Cable_1 / 2 / 3) | V0 | k-fold theo vết trộn 3 cáp | k-fold theo vết vẫn rò "dáng cáp" sang phần chấm. Thêm chỉ số phụ **bỏ 1 cáp ra** (3 lượt) — gần "khách mới, cáp mới" hơn; 0 nhãn thêm. Ghi vào FID-001 / FID-000 |
| E7 | OVERHEAT_CERT dòng L 445 / X 77 | RPT-003 §2 | chỉ dùng H 56 | Giữ — chỉ ghi **lý do bỏ L / X** vào thẻ ALN-DS-006 |

#### PL-E.3 Tài sản LVL **không phải nhãn v1.5** (QĐ 10 / 12 không cấm) — chưa dùng
| # | Tài sản (chỉ đọc) | V0 | Đề xuất |
|---|---|---|---|
| E8 | **Khung dải cáp Qwen** `D:\LineVue_Label\data\clean\LineVue_v1_cable\boxes_qwen.json` | **883 ảnh** có khung · 572 thiếu (`boxes_qwen_missing.json`) | vị trí **dây**, không phải vết → FID-003 (đo sợi, S1–S5) · EXP-005 cả ảnh vs ô dải cáp (S1-008) · EXP-001 cách M3 (dịch chuyển dọc dây). Không phải làm lại từ đầu; nhập theo SRS-DATA-008 (`usage: reference`) |
| E9 | **Đầu ra AI đã chạy / đã trả tiền**: `runs\LVL-EXP-054\gpt_cache.jsonl` (75 dòng) · `qwen_valid.jsonl` (702) · `runs\LVL-EXP-017\raw_{box,point}_qwen3vl_{2b,4b}.jsonl` (4 × 296) | V0 đếm dòng | là **dự đoán**, không phải nhãn. Nếu bộ kiểm LineVue vẽ mới **gồm các ảnh này** (chọn ngẫu nhiên phân tầng **trong** tập đó — không chọn theo kết quả) → EXP-004 zero-shot chấm lại trên gold mới **0 USD, 0 GPU**. → FID-002, **Andy quyết** |
| E10 | **Bank Hydro** `runs\LVL-EXP-046\hydro_bank\` (`hydro_bank.json` + canvas / strip) | V0 | dựng từ **nhãn Hydro** (không v1.5) → hợp chuẩn AutoLine; dùng cho gợi tên lớp top-3 (S1-005) ở A5 thay vì dựng lại; kiểm lại hash ảnh nguồn khớp ALN-DS-002 trước khi dùng |
| E11 | Script lọc trùng + số đo LVL-EXP-063 §1 (11 ảnh trùng; 75 % cặp khung liền kề gần trùng, dhash ≤ 6) | README LVL-EXP-063 dòng 9 | RPT-003 §5 ghi "AutoLine chưa kiểm" → **chép script** (A3, theo nhu cầu) rồi đo lại; không dùng số LVL làm kết quả |

#### PL-E.4 Mâu thuẫn + điểm kế hoạch còn sót
| # | Vấn đề | Bằng chứng | Đề xuất |
|---|---|---|---|
| E12 | **EXP-001 không chấm được "phủ vết 100 % clip LineVue"** | luật này lấy từ LVL-EXP-063 (README dòng 11, 28): đo bằng **vị trí vết v1.5** + 107 clip anomaly. QĐ 10 / 12 bỏ v1.5; LineVue ở AutoLine "chưa có nhãn nào" (RPT-003 §5); EXP-001 chạy **trước** khi vẽ | Andy chọn: **(a)** ngoại lệ QĐ 10: vị trí v1.5 **chỉ** để kiểm độ phủ khi giữ khung (không nhãn, không gold, không train) · **(b)** LineVue chỉ dùng luật hình học (không hở chiều dài dây — E8), chấp nhận không đo phủ vết · **(c)** vẽ bộ kiểm trên khung chưa thu gọn rồi đo bằng nhãn mới (tốn giờ Andy). ~~LVL nghiêng **(a)**: rủi ro thấp vì chỉ dùng để giữ khung, không chấm model~~ **🆕 (LVL #2310–#2312) thêm cách (d) — đo phủ theo cụm anomaly từ tên tệp + luật A / B / C, không cần v1.5 → LVL đổi đề xuất sang (d); xem PL-E.7** |
| E13 | **Holdout LineVue = trọn video `new_inspection_14`** (226 ảnh — RPT-003 §5, RPT-004 E2 #3) | 1 video = 1 đoạn cáp; số vết theo lớp trong đó **chưa ai biết** | lớp trọng yếu có thể có 0 vết ở holdout → ACC-05 thủng. FID-002: holdout **2–3 video**, đếm vết theo lớp sau lượt 1; thiếu → ghi "lớp X không báo được trên holdout" từ đầu |
| E14 | Trang tự sinh ALN-RPT-001 (bản PDF Andy xem 29/10) | "dữ liệu đến **.**" trống ngày · bước 0 "Kho dữ liệu ❌" trong khi E1 2/3 · bước 4 "chờ OPN-04" trong khi OPN-04 đã đóng · cột "Liên quan" trong HTML toàn "—" | cho `test_progress` đỏ khi ngày trống / hai bảng lệch; sửa ghi chú bước 4 trong `pipeline_map.yaml` |

#### PL-E.5 Andy quyết (LVL đề xuất — ghi vào bảng §9b khi phiên ALN nhận)
| # | Câu | Đề xuất LVL |
|---|---|---|
| Y-13 | Chép Wire Rope từ `D:\Auto_Label` (đã ok #2076), sửa "không có trên máy" ở SRS / RPT-003 / RPT-004 | có |
| Y-14 | araz vào bảng — ứng viên thay DS-007 drone (`reference`) | có (vào bảng); dùng train → EXP sau |
| Y-15 | kinectrics_general_sector2 vào bảng — bộ thử "lớp mới" cho EXP-009, **chỉ đánh giá** | có |
| Y-16 | E12: chọn (a) / (b) / (c) / **🆕 (d)** | ~~(a)~~ **🆕 (d)** — PL-E.7 (LVL #2312) |
| Y-17 | E9: bộ kiểm LineVue ưu tiên ảnh đã có đầu ra GPT / Qwen (chọn ngẫu nhiên trong tập đó) | có |
| Y-18 | E4–E6 vào FID-000 / 001 / 008 (mask Hydro chấm SAM 3 · khung sạch đo FP · bỏ 1 cáp) | có |

#### PL-E.6 LineVue là ảnh cắt từ video — EDA + làm sạch phải đi TRƯỚC FID (LVL #2308–#2309, Andy "dataset linevue thường là video và phải có eda hay làm sạch tiết kiệm data chuẩn hoá")
**Đã báo AutoLine (đúng, giữ):** thu gọn khung (SRS-DATA-005 · ALN-REF-005 · RPT-004 EXP-001) · chuẩn hoá S1–S5 + sợi ≈ 75 px + 3 cỡ dây (SRS-DATA-006 / 007 · FID-003) · 75 % khung liền kề gần trùng (ALN-REF-004 RPT-037 §7.1 · thẻ ALN-DS-003).
**Chưa báo / bị rơi:** EDA chỉ là đầu ra phụ của EXP-063 (`eda_video.json`, ALN-REF-005 dòng 12); RPT-004 E2 #2 chỉ còn "khung đại diện + bảng phủ vết" → **EDA mất khỏi kế hoạch**, trong khi FID-000 / 002 / 003 cần số EDA để viết (cỡ mẫu, chọn holdout, cỡ sợi / dây theo video).

**E15. Tên tệp đã chứa đủ siêu dữ liệu video — V0, 2.241 / 2.241 tách được (phiên LVL, regex trên tên tệp `data/raw/LineVue data/`):**
mẫu `val_{anomaly|normal}_{video}_{nhãn khách}_f{số khung}_{số}.jpg`; `old_defect_folder` dùng `idx{n}` (không phải số khung video). Nhãn khách trong tên: `unspecified` 2.239 · `cable_deform` 2 (new_inspection_22). Thẻ ALN-DS-003 đang ghi "đơn vị độc lập xác định ở N1" → **làm được ngay**, không cần chờ.

| Video | Ảnh | anomaly | normal | Khoảng cách khung (trung vị) | Cụm anomaly (khoảng hở > 30 khung) |
|---|---|---|---|---|---|
| new_inspection_19 | 284 | 198 | 86 | 9 | 20 |
| new_inspection_29 | 255 | 138 | 117 | 12 | 5 |
| new_inspection_20 | 252 | 252 | **0** | 6 | 23 |
| new_inspection_14 | 226 | 120 | 106 | 12 | 8 |
| new_inspection_09 | 194 | 103 | 91 | 12 | 11 |
| new_inspection_04 | 173 | 79 | 94 | 30 | 12 |
| new_inspection_05 | 148 | 38 | 110 | 54 | 6 |
| new_inspection_40 | 138 | 61 | 77 | 12 | 7 |
| new_inspection_15 | 119 | 9 | 110 | 51 | 1 |
| new_inspection_22 | 107 | 107 | **0** | 6 | 7 |
| new_inspection_47 | 73 | 73 | **0** | 3 | 4 |
| new_inspection_49 · _46 | 22 · 11 | 22 · 11 | **0** | 6 | 2 · 1 |
| old_video_1…4 | 73 · 65 · 40 · 22 | **0** | 200 | 240–480 | — |
| old_defect_folder | 39 | 39 | 0 | (idx, không phải khung) | — |
| **Tổng** | **2.241** | **1.250** | **991** | | **107 cụm** (khớp "107 clip anomaly" LVL-EXP-063 — kiểm chéo V0) |

Ngưỡng "> 30 khung" để đếm cụm là **V3** (chọn để kiểm chéo, chưa chốt) — FID-003 / EXP-001 chốt ngưỡng thật.

**Đọc bảng (V0 → hệ quả V3):**
- **Đơn vị độc lập thật ≈ 107 cụm anomaly, không phải 1.250 ảnh** (trung bình ~12 ảnh / cụm, khung anomaly lấy dày cách 3–9 khung). Cỡ mẫu FID-002 và k-fold phải tính theo **cụm / vết**, không theo ảnh.
- **5 video chỉ có anomaly** (20, 22, 47, 49, 46) và **4 old_video chỉ có normal** → chia theo video **lệch hẳn tỉ lệ good / anomaly**; trên 5 video đầu **không đo được báo sai trên ảnh sạch**. Phân tầng khi chia phải theo cả video lẫn good / anomaly.
- **Holdout `new_inspection_14`** (E13): 226 ảnh nhưng chỉ **8 cụm anomaly** → bổ sung lý do chọn 2–3 video.
- **old_video_1…4** lấy thưa (240–480 khung) → gần như không trùng, nguồn **ảnh sạch đa dạng** rẻ cho đo FP / ảnh good.
- `good` / `anomaly` vẫn **không phải đáp án** (SRS-DATA-014) — chỉ dùng phân tầng + chọn lô.

**E16. Làm sạch — LVL đã làm, có số V0 (`D:\LineVue_Label\data\clean\LineVue_v1\clean_map.csv`, 2.241 dòng; cột `action` / `duplicate_of`):**
| Việc | V0 LVL | AutoLine đang ghi | Đề xuất |
|---|---|---|---|
| Trùng y hệt (sha256) | **11** bỏ (`drop_duplicate`): new_inspection_05 ×4 · old_defect_folder ×3 · _04 ×2 · _29 ×2 | RPT-003 §5 "chưa kiểm" | kiểm lại trên `data/raw/linevue/` (cùng sha256 tổng → kết quả phải trùng); bảng trùng vào manifest, **không xoá ảnh gốc** |
| **Ảnh PNG RGBA mang đuôi `.jpg`** | **36** (toàn bộ ở `old_defect_folder`) → LVL đổi sang JPEG RGB q95. 🆕 **Đính chính (LVL #2315):** đếm magic bytes trên `D:\AutoLine\data\raw\linevue\` = **39** tệp PNG đuôi `.jpg` (V0). 36 là số LVL **đổi định dạng**; 3 tệp còn lại có lẽ nằm trong 3 ảnh trùng `old_defect_folder` bị bỏ (V3, chưa đối chiếu từng tệp). Số đúng cho T1 = **39** | **chưa báo ở đâu** | không xử lý → đọc ảnh 4 kênh, sha256 / model sai lặng lẽ. FID-003: kiểm định dạng thật (magic bytes) + kênh màu ở bước nạp; đổi định dạng = tệp mới có sha256 riêng, ghi `provenance` |
| Gần trùng | 75 % cặp khung liền kề (dhash ≤ 6) | có (EXP-001) | giữ |
| Độ nét / mờ | chỉ là cột trong `eda_video.json` (kế hoạch EXP-063, chưa chạy) | không có | thêm điểm nét (vd phương sai Laplacian trên dải cáp) — bỏ khung mờ **trước** khi chọn khung đại diện |
| Khung dải cáp | 883 ảnh có (`boxes_qwen.json`), 572 thiếu | không có | dùng lại (E8); 572 ảnh còn lại chạy khi FID-003 |

**E17. Thứ tự đề xuất — thêm EDA-0 (CPU, 0 giờ Andy, 0 USD) làm bước đầu E2:**
`EDA-0 (tách tên tệp → bảng video / cụm · trùng y hệt · định dạng thật · độ nét · cỡ dây / sợi theo video · tỉ lệ good / anomaly)` → **FID-000 / 002 / 003 viết từ số EDA-0** → EXP-001 thu gọn khung → FID-002 chọn bộ kiểm + holdout → Andy vẽ.
Lý do: không có EDA-0 thì cỡ mẫu (FID-002), ngưỡng gộp khung (FID-003) và chọn holdout (E13) đều là đoán.

**E18. "Tiết kiệm" phải ra số:** đầu ra EDA-0 + EXP-001 ghi **số khung cần vẽ còn lại theo video** (trước → sau thu gọn) → từ đó mới ước giờ vẽ của Andy theo lô (mốc phút / vết đo ở FID-002 lượt 1). Không ước giờ trước khi có số này (CA-067).

**E19. Hydro cũng là khung video** (4.798 khung / 193 vết, 12–17 khung / vết — RPT-003 §4) → EDA-0 chạy chung cho Hydro (khung / vết, dải xanh, khung sạch theo đoạn — E5).

| # | Andy quyết | Đề xuất LVL |
|---|---|---|
| Y-19 | Thêm **EDA-0** làm bước đầu E2 (trước FID-000 / 002 / 003), CPU, 0 USD | có |
| Y-20 | Đơn vị đếm LineVue = **cụm anomaly** (≈ 107) cho cỡ mẫu / k-fold, không theo ảnh | có — ngưỡng cụm chốt trong FID-003 |
| Y-21 | 36 PNG RGBA + 11 trùng: xử lý trong FID-003 bước nạp (không xoá gốc) | có |

#### PL-E.7 🆕 MỚI (LVL #2310–#2312, 2026-10-29) — Thu gọn khung không làm mất vết: đo phủ không cần nhãn v1.5 (bổ sung E12)
**Phần nào mới so với các bản trước:** toàn bộ mục PL-E.7 là mới. Ở chỗ khác chỉ sửa 2 điểm, đều có dấu 🆕: ô đề xuất của **E12** (đổi (a) → (d)) và dòng **Y-16**. **Không có trong** ALN-REF-005 (README LVL-EXP-063), RPT-004 hay PL-E.1–E.6: (1) cách (d) dùng **cụm anomaly lấy từ tên tệp** để thay vị trí vết v1.5; (2) **số V0 khung / vết của Hydro**; (3) phân tích **khung normal lấy thưa là chỗ dễ mất vết nhất**; (4) **luật B (khung cô lập)** và **luật C (khung mờ)**. Luật A có sẵn trong LVL-EXP-063 (cách M3), ở đây chỉ đổi vai trò từ "một cách thử" thành **luật bắt buộc**.

**Vấn đề (nhắc lại E12):** vết chỉ thấy ở 1 khung, mà đúng khung đó bị bỏ, thì vết mất khỏi bộ dữ liệu:
```
Video:   khung 1   khung 2   khung 3   khung 4   khung 5
Vết X:      ·        [X]        ·         ·         ·      ← chỉ thấy ở khung 2
Thu gọn: giữ 1 ─── bỏ 2 ─── bỏ 3 ─── giữ 4 ─── bỏ 5        → MẤT vết X
```
Muốn đo "% vết còn giữ" thì phải biết vết ở khung nào. LineVue chưa có nhãn chuẩn mới; v1.5 bị cấm (QĐ 10 / 12).

**🆕 E20. Rủi ro có thật không — V0, phiên LVL đếm trên nhãn chuyên gia Hydro** (`D:\Auto_Label\data\raw\CableInspect-AD\cable_{1,2,3}.json`, đếm số khung khác nhau theo (cáp, `anomaly_id`), chỉ đọc):
| Chỉ số | Giá trị |
|---|---|
| Số vết | 193 |
| Số khung / vết | trung vị **15** · nhỏ nhất **1** · lớn nhất 71 |
| Vết chỉ thấy ở 1 khung (đúng ca vết X) | **1** |
| Vết thấy ở ≤ 2 khung | 2 |
| Vết thấy ở ≤ 3 khung | 5 |
→ Có xảy ra nhưng hiếm (~0,5 %). Luật thắng "phủ ≥ 99 %" (mất ≤ 1 vết) **có thể đúng là để mất vết X** → 5 vết ≤ 3 khung phải là **phép thử bắt buộc** của EXP-001 (E23).

**🆕 E21. LineVue — khung nào dễ mất vết** (V0 từ tên tệp, bảng PL-E.6 E15):
- Khung **anomaly** lấy **dày** (cách nhau 3–9 khung) → một vết nằm ở nhiều khung liền nhau → ít khi rơi vào ca vết X.
- Khung **normal** lấy **thưa** (cách nhau 12–480 khung; old_video 240–480) → hai khung kề có thể **không chồng nhau** → vết trên ảnh normal **dễ là vết X nhất**. LVL đo 90 % ảnh `good` đã vẽ có vết (SRS-DATA-014), nên ảnh normal không an toàn.

**🆕 E22. Cách (d) — đo phủ không cần v1.5, gồm 2 thước + 3 luật giữ khung:**
| | Nội dung | Cần gì | Chặn được |
|---|---|---|---|
| Thước 1 — phủ cụm | **107 / 107** cụm anomaly (từ tên tệp: cờ `anomaly` của khách + số khung; ngưỡng gom cụm V3, chốt ở FID-003) còn ≥ k khung sau thu gọn. Cờ `anomaly` trong tên tệp là của khách lúc cắt ảnh, **không phải nhãn v1.5** → QĐ 10 / 12 không cấm; chỉ dùng để giữ khung, không làm đáp án (SRS-DATA-014) | tên tệp | mất cả cụm |
| Thước 2 — phủ dây | không có đoạn dây nào nằm ngoài mọi khung được giữ (khoảng hở dọc dây ≤ 0) | khung dải cáp + dịch chuyển | mất đoạn dây (gồm vết trên ảnh normal) |
| **Luật A — phủ dọc dây** (có sẵn M3 / LVL-EXP-063, nay thành **bắt buộc**) | đo dây trôi giữa các khung (tương quan pha trên dải cáp); **mỗi đoạn dây phải nằm trong ≥ 1 khung giữ** → vết nằm trên dây nên còn, dù chưa ai biết vết ở đâu | khung dải cáp (E8: 883 ảnh có, 572 thiếu) | ca vết X do bỏ khung giữa |
| **🆕 Luật B — khung cô lập** | khung **không gần trùng** khung nào khác (dhash lớn hơn ngưỡng) thì **không được bỏ**; chỉ bỏ khung khi có một khung giữ lại gần như giống hệt nó | dhash | ca vết X khi không đo được dịch chuyển |
| **🆕 Luật C — khung mờ** | nhiều khung cùng thấy một đoạn dây → giữ khung **nét nhất** (vd phương sai Laplacian trên dải cáp); bỏ khung mờ chỉ khi có khung nét phủ cùng đoạn (luật A kiểm) | điểm nét | vết có nhưng mờ, không vẽ được |
| **🆕 Ảnh không đo được dây** | không tìm được dải cáp → **giữ nguyên, không thu gọn** (tiết kiệm ít hơn, an toàn) | — | luật A mù |

Minh hoạ luật A với ví dụ trên:
```
Video:    khung 1   khung 2    khung 3    khung 4
Đoạn dây: [0–100]   [90–190]   [180–280]  [270–370]
Vết X:              [X ở 150]
Giữ 1 → có đoạn 0–100 · Giữ 4 → có đoạn 270–370
Đoạn 100–270 chưa khung nào phủ → BẮT BUỘC giữ 2 hoặc 3 → vết X còn
```

**🆕 E23. Kiểm luật đúng (ghi vào luật thắng EXP-001, Andy duyệt README):**
1. **Hydro (có đáp án):** chạy A + B + C → báo riêng **5 vết ≤ 3 khung** (nhất là vết 1 khung): còn / mất từng vết. Giữ luật "phủ ≥ 99 %, mỗi lớp mất ≤ 1 vết", và thêm: **vết ≤ 3 khung mất 0** (đề xuất V3 — Andy chốt).
2. **LineVue (chưa có đáp án):** Thước 1 = 107 / 107 cụm còn ≥ k khung · Thước 2 = 0 đoạn dây hở · giảm khung ≥ 50 %.
3. **Hậu kiểm sau khi Andy vẽ bộ kiểm (FID-002):** 🆕 **(sửa theo PL-E.8 B6: Andy phải vẽ trên TOÀN BỘ khung chưa thu gọn của 2–3 video đó, nếu không phép kiểm luôn = 0)** trên 2–3 video, đối chiếu nhãn mới với các **khung đã bỏ** → vết nào chỉ có trong khung bị bỏ = mất thật → nới luật, chạy lại EXP-001. Ghi số "vết mất / vết vẽ" vào báo cáo EXP.

**Giới hạn (ghi rõ trong README EXP-001):** thước 1 và 2 là **thước gián tiếp**: nó cho biết "không mất cụm, không hở dây", chứ chưa cho biết "không mất vết". Độ phủ vết thật của LineVue chỉ có sau hậu kiểm (E23.3). Một cụm có nhiều vết thì giữ 1 khung chưa đủ → k ≥ 2 / cụm, trải theo dịch chuyển dọc dây (k chốt ở FID-003).

| # | Andy quyết | Đề xuất LVL |
|---|---|---|
| 🆕 Y-16 (thay) | E12 chọn (d) thay (a): không dùng vị trí v1.5, đo bằng cụm + phủ dây + luật A / B / C | có |
| 🆕 Y-22 | Thêm vào luật thắng EXP-001: "vết Hydro ≤ 3 khung mất 0" + hậu kiểm LineVue sau FID-002 | có |

#### PL-E.8 🆕 MỚI (LVL #2313–#2314, 2026-10-29) — Phản biện "cách (b)" của Claude AutoLine cho E12
**Phần nào mới:** toàn bộ PL-E.8. Điểm **B2** đã có ở PL-E.7 E23 (nhắc lại cho đủ); **B1, B3, B4, B5, B6** chưa có ở bất kỳ mục nào trước. **B6** sửa luôn **E23.3** của PL-E.7 (hậu kiểm), có dấu 🆕 dưới.

**Cách (b) như Claude AutoLine đề xuất (Andy chuyển, tóm):** (1) đo trên Hydro: đếm chính xác % vết còn giữ sau thu gọn, yêu cầu ≥ 99 % → "chứng minh thuật toán an toàn"; (2) LineVue: luật hình học, các khung giữ lại phủ kín chiều dài dây, kiểm bằng vị trí dải cáp đã có (883 ảnh, E8); (3) không đụng v1.5 (QĐ 12); (4) giới hạn: chưa đếm từng vết LineVue, sau khi Andy vẽ lượt 1 thì đếm lại vết chỉ thấy ở khung đã bỏ.

**Đánh giá chung:** hướng đúng: Hydro làm thước có đáp án, hình học cho LineVue, không v1.5. Phần hình học của (b) chính là **luật A** của (d). Nhưng (b) có **7 chỗ hở**; **B1, B3, B6** làm (b) **chưa đủ an toàn** nếu giữ nguyên.

| # | Chỗ hở của (b) | Bằng chứng | Mức | Sửa |
|---|---|---|---|---|
| **B1** | **Đạt trên Hydro ≠ an toàn trên LineVue.** Hydro lấy khung dày, LineVue normal lấy thưa; qua được trên dữ liệu dày chưa chứng minh gì cho dữ liệu thưa, mà chỗ thưa mới là chỗ dễ mất vết (E21) | V0: Hydro trung vị **15 khung / vết** (E20) · LineVue normal cách **12–480 khung**, old_video 240–480 (E15) | cao | thêm lượt thử trên **Hydro lấy thưa giả lập** (vd giữ 1 / 10 và 1 / 20 khung, gần mật độ LineVue normal) → báo % vết còn ở từng mật độ |
| **B2** | **"≥ 99 %" cho phép mất đúng vết X.** 193 vết × 1 % = được mất 1 vết, mà Hydro có đúng 1 vết chỉ thấy ở 1 khung | V0 E20: 1 vết 1 khung · 5 vết ≤ 3 khung | cao | thêm "**vết ≤ 3 khung: mất 0**" (= E23.1, Y-22) |
| **B3** | **Vị trí dải cáp không đo được dây trôi dọc.** Khung dải cáp cho biết dây nằm **ở đâu trong ảnh**, không cho biết camera đã đi **dọc dây** bao xa giữa hai khung → không biết hai khung có chồng nhau không | bản chất dữ liệu `boxes_qwen.json` (1 box dải cáp / ảnh, E8) | cao — lỗi kỹ thuật | đo dịch chuyển bằng **ghép ảnh hai khung** (tương quan pha / khớp đặc trưng) **trong** dải cáp = luật A (M3, LVL-EXP-063); dải cáp chỉ để khoanh vùng ghép |
| **B4** | **Chỉ phủ 39 % ảnh.** (b) không nói làm gì với phần còn lại | V0: có khung dải cáp **883 / 2.241 (39 %)** · `boxes_qwen_missing.json` 572 · không có trong cả hai tệp ≈ 786 | vừa | ghi rõ: **chưa có dải cáp → không thu gọn** (giữ nguyên); hoặc chạy dò dải cáp cho đủ trước (FID-003) |
| **B5** | **Tập gốc đã hở sẵn** → "phủ kín chiều dài dây" không đạt được bao giờ: khách cắt ảnh thưa, giữa hai ảnh có đoạn dây không ai thấy | V0 khoảng cách khung E15; "có đoạn không ai thấy" = **V3** (suy từ khoảng cách, chưa đo chồng ảnh) | vừa — viết sai mục tiêu thì EXP FAIL vô lý hoặc bị nới cho qua | đổi mục tiêu: **thu gọn không tạo thêm khoảng hở nào so với tập gốc** (so khoảng hở trước / sau, theo từng video) |
| **B6** | **Kiểm chéo sau lượt 1 là vòng tròn.** Andy chỉ vẽ **khung đã giữ** → vết ở khung bị bỏ Andy không bao giờ thấy → đếm "vết chỉ thấy ở khung đã bỏ" luôn = 0 | logic | **cao nhất** — phép kiểm không bao giờ báo lỗi | 🆕 sửa **E23.3**: chọn **2–3 video** (có cả anomaly + normal, mật độ khác nhau), **Andy vẽ trên toàn bộ khung chưa thu gọn** → chạy thu gọn → đếm vết mất thật. Tốn giờ Andy → **ghi vào FID-002 từ đầu** (cỡ = ít video, ghi giờ thật), không để "kiểm sau" |
| **B7** | **Bỏ phí tin có sẵn + thiếu luật ca khó:** không dùng cờ anomaly + số khung trong tên tệp (107 cụm, kiểm "không mất cụm" miễn phí); không có luật **giữ khung cô lập** khi ghép ảnh hỏng; không có luật **giữ khung nét nhất** (khung mờ vẫn "phủ" dây nhưng không vẽ được vết) | V0 E15 (107 cụm) | vừa | thêm Thước 1 (cụm) + luật B + luật C (PL-E.7 E22) |

**Kết luận:** (b) + 6 sửa (B1, B2, B3, B4, B5, B6) + B7 = **(d)** ở PL-E.7. Không cần chọn (b) **hay** (d): lấy (b) làm lõi, bổ sung đủ các điểm trên.

| # | Andy quyết | Đề xuất LVL |
|---|---|---|
| 🆕 Y-23 | Luật thắng EXP-001 thêm: Hydro lấy thưa giả lập (B1) · mục tiêu "không thêm khoảng hở so với tập gốc" (B5) · đo dịch chuyển bằng ghép ảnh (B3) · chưa có dải cáp → không thu gọn (B4) | có |
| 🆕 Y-24 | FID-002 có **2–3 video Andy vẽ toàn bộ khung chưa thu gọn** để kiểm mất vết thật (B6) — tốn thêm giờ Andy | có (ít video, ghi giờ thật; không ước trước — CA-067) |
| 🆕 Y-25 | Gộp (b) vào (d): một cách duy nhất cho E12 | có |

#### PL-E.9 🆕 MỚI (LVL #2315–#2316, 2026-10-29) — Rà README `experiments/ALN-EXP-000_20261029_EDA_0/README.md` v0.1 DRAFT → việc cho Claude AutoLine sửa trước khi Andy duyệt
**Cách làm:** phiên LVL **không sửa** README / config EXP-000 (QĐ 175 — LVL chỉ ghi tệp này). Số **V0** = LVL đếm trực tiếp trên `D:\AutoLine\data\raw\linevue\` (chỉ đọc, magic bytes + sha256 + tên tệp), 2026-10-29.
**Kết luận:** **gần ổn, chưa duyệt được** — **2 lỗi** (R1, R2) + **3 thiếu** (R3–R5); còn lại là góp ý nhỏ. Sửa R1–R3 là đủ để Andy duyệt; R4–R5 thêm cùng lúc vì gần như không tốn công.

**Đối chiếu T1 (V0):**
| Mục | README / config | LVL đếm lại | |
|---|---|---|---|
| Ảnh LineVue | 2.241 | 2.241 | ✅ |
| PNG mang đuôi `.jpg` | 39 | **39** (magic bytes) | ✅ — README đúng; LVL từng ghi 36 trong PL-E.6 là sai (đã đính chính 🆕 ở E16) |
| Trùng y hệt sha256 | 11 | 11 bản thừa / 9 nhóm | ✅ |
| Hydro 193 vết · 7 lớp | | khớp (V0 PL-E.7 E20) | ✅ |

| # | Loại | Vấn đề | Bằng chứng | Claude AutoLine sửa |
|---|---|---|---|---|
| **R1** | **lỗi** | **T2 chắc chắn ra INCONCLUSIVE, vì luật đặt sai.** Luật: "số cụm thay đổi giữa 15 ↔ 60 < 15 % thì chọn 30" | V0 số cụm anomaly (bỏ `old_defect_folder`) theo ngưỡng 5 / 15 / 30 / 60 khung = **673 / 142 / 107 / 102** → (142 − 102) / 142 = **28 %** | đổi luật sang **tìm đoạn ổn định**: chọn ngưỡng nhỏ nhất mà từ đó tới ngưỡng gấp đôi số cụm đổi < 10 % (V0: 30 → 60 lệch **5 %** → 30). Thêm ngưỡng 45 vào `config.yaml` `cum.nguong_khung`; sửa `doi_toi_da` + mô tả T2 |
| **R2** | **lỗi** | §3 viết script "dựa trên `eda_linevue.py` (bản kiểm phiên trước)", nhưng **tệp không tồn tại** trong `D:\AutoLine` | V0: tìm `eda_linevue*` trong toàn `D:\AutoLine` → 0 tệp | ghi đường dẫn thật nếu có ở chỗ khác, nếu không thì **bỏ câu**, ghi "viết mới" |
| **R3** | thiếu | **Không đo độ chồng giữa hai khung liền nhau** — câu hỏi lớn nhất cho EXP-001 (PL-E.8 B3 / B5: tập gốc hở sẵn? khung normal lấy thưa có chồng nhau không?) | V0 khoảng cách khung: anomaly 3–9 · normal 12–480 (PL-E.6 E15) | thêm **Q6 + T6**: chọn mẫu cặp khung liền nhau mỗi video (seed cố định, tách anomaly / normal) → ghép ảnh (tương quan pha) trong dải cáp → báo **% cặp có chồng / không chồng** + dịch chuyển (px) theo video. Không có ngưỡng ĐẠT, chỉ báo số (đầu vào FID-003 mục tiêu "không tạo thêm khoảng hở") |
| **R4** | thiếu | **Không đo độ nét** (PL-E.6 E16, luật C ở PL-E.7) | — | thêm vào Q2: điểm nét (vd phương sai Laplacian trong dải cáp), phân bố theo video, **chỉ báo, không loại ảnh** |
| **R5** | thiếu | **Ngưỡng gần trùng khác LVL:** T4 dùng dHash ≤ **4**, còn số "75 % cặp liền kề gần trùng" của LVL đo bằng ≤ **6** → không kiểm chéo được | RPT-037 §7.1 (ALN-REF-004) · LVL-EXP-063 dòng 9 (ALN-REF-005) | T4 báo **cả ≤ 4 và ≤ 6**; với ≤ 6 đối chiếu 75 % (lệch lớn → ghi lý do) |
| R6 | góp ý | T1 thiếu 2 số đã biết | V0 PL-E.6 E15 | thêm: **5 video chỉ anomaly** (20, 22, 47, 49, 46) · **4 old_video chỉ normal** · **107 cụm @ 30** |
| R7 | góp ý | T5 tìm dải cáp bằng độ sáng: dải xanh đáy ảnh Hydro có thể làm nhiễu | CT-007 (dải xanh) | che dải xanh trước khi đo; kiểm chéo bề rộng dải với `D:\LineVue_Label\data\clean\LineVue_v1_cable\boxes_qwen.json` (883 ảnh, chỉ đọc — PL-E.3 E8) |
| R8 | góp ý | Q5 nêu holdout `new_inspection_14` | V0: _14 chỉ **8 cụm** anomaly (PL-E.6 E15) | Q5 báo số cụm từng video ứng viên; đề xuất 2–3 video (E13) |
| R9 | giữ | Phần đã tốt: không model · đếm theo đơn vị độc lập · xuất `group_keys.csv` cho FID-001 / 002 · thử khô `--limit 20` · ghi rõ rủi ro "nhìn trước holdout" | — | không đổi |

**Thứ tự cho Claude AutoLine:** sửa README + `config.yaml` theo R1–R8 (vẫn v0.x DRAFT, chưa chạy nên sửa được) → Andy duyệt → viết `eda0.py` → thử khô `--limit 20` → chạy hết.

## 9b. Sau trả lời LVL (v0.3) — đã làm · còn hỏi Andy
**Đã làm (phiên ALN, Andy tin #17):** đọc hết cột "Trả lời Claude LVL" + PL-A…PL-D · kiểm V0 độc lập: nguồn #2288–#2291 (`b88e18ee…`), nguồn QĐ 175 (`82d151d6…`), BG v1.3 (`2a624643…`) có thật; EXP-056 §4g chính thức 85 ảnh / 566 vết, 0,52 = 0,52, GT3 0,52 > 0,45 (đúng như LVL) · chép 2 nguồn → `source/` + COPY_MANIFEST · **ALN-REF-008** = BG v1.3 · QĐ 175 vào sổ QĐ · **CA-001** (lỗi nói quá §2.7 / §4.2 của ALN) · PL-A → [SO_KE_THUA §A3](../../SO_KE_THUA.md) · TP-001 đóng.
**LVL kết luận khác ALN cần ghi nhớ:** `src/lvl/` có **48** module (không 47) · LVL `git status` nay 34–35 dòng (M9) · "112 ảnh / 679 box" sai → **85 ảnh / 566 vết** · GT3 LVL rò 9 / 13 video (BH-M9).

**Andy trả lời (tin #18, nguồn `source/20261029_andy_aln_qd12_nhan_linevue_chi_linevue_cho_sua.md`):** Y-02 + Y-11 + Y-03 bỏ → **"Cho sửa tất cả" — ĐÃ SỬA** (SRS v1.2 · AIMS v1.4 · kiến trúc v0.7 · ALN-REF-009 · M6 hook + test · mẫu EXP / FID) · Y-01 → **QĐ 12** (nhãn LineVue v1.5 chỉ cho dự án LineVue; AutoLine Hydro only; dự phòng = người tự gán) · PA-002 / Y-04 / H-05 → "xem câu trả lời đâu" = **chưa quyết, chưa commit**.
**Còn hỏi Andy** (mục LVL ghi "→ Andy"; Claude ALN không tự quyết):
| # | Câu hỏi | Đề xuất ALN + LVL |
|---|---|---|
| Y-02 | Cho sửa L1–L3, L6, M2–M4, M6, M10 (+ ALN-REF-009 bằng chứng)? | cho — LVL xác nhận từng mục đúng |
| Y-03 | L4: câu #2259 thêm hay bỏ? | **bỏ** (ALN + LVL cùng ý) |
| Y-11 | Duyệt §7 (8 mục; mục 4 đã sửa "EXP, không mặc định")? | duyệt |
| Y-01 | Nhánh dự phòng A: A = baseline tham chiếu N3, dự phòng = người tự gán, A làm nháp chỉ sau train lại nhãn chuẩn (→ QĐ 12 + sửa SRS)? | đồng ý (ALN + LVL; A chưa từng gặp nhãn Hydro, GT3 rò) |
| Y-12 | Độ phân giải gốc vs chuẩn hoá 48 px — chốt trong FID (c)? | có; nhẹ đi vì ô không còn mặc định |
| PA-002 | Commit đầu (sau Y-02)? | có |
| Y-04 | Kéo kế hoạch BG v1.3 §8 + PL-A vào `pipeline_map.yaml`? | có, commit riêng sau commit đầu |
| PA-001 | Duyệt SRS v1.2 · AIMS v1.4 · kiến trúc v0.7 (bản sau Y-01 / Y-11)? | duyệt bản sau sửa |
| H-05 | Cho phiên LVL commit 34–35 tệp đang dở (để AutoLine trích có commit cố định)? | có |
| Y-07…Y-10 | ngưỡng số · khoá GPT · thời gian vẽ N2 · OPN-05 / 08 / 09 | quyết khi tới giai đoạn; không chặn A1–A4 |
| ~~Y-05 / Y-06~~ | ~~nhập Hydro · chép SAM 3~~ | **XONG** — Andy tin #14 / #15 (§5) |

## 10. Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v0.3 + LVL (9) | 2026-10-29 | Phiên Claude LVL (QĐ 175, LVL #2315–#2316): + **PL-E.9 🆕** rà README ALN-EXP-000 v0.1 — R1 luật T2 chắc chắn INCONCLUSIVE (cụm 673 / 142 / 107 / 102) · R2 `eda_linevue.py` không tồn tại · R3 thêm Q6 độ chồng khung · R4 độ nét · R5 dHash 4 + 6 · R6–R8 góp ý. LVL không sửa README EXP-000 |
| v0.3 + LVL (8) | 2026-10-29 | Phiên Claude LVL (LVL #2315): đính chính PL-E.6 E16 — PNG đuôi `.jpg` = **39** (magic bytes trên bản AutoLine), không phải 36 (36 = số LVL đổi định dạng). Có dấu 🆕 |
| v0.3 + LVL (7) | 2026-10-29 | Phiên Claude LVL (QĐ 175, LVL #2313–#2314): + **PL-E.8 🆕** phản biện cách (b) của Claude AutoLine — B1 Hydro dày ≠ LineVue thưa · B2 ≥ 99 % mất đúng vết 1 khung · B3 dải cáp không đo dịch dọc dây · B4 39 % ảnh · B5 tập gốc hở sẵn · B6 hậu kiểm vòng tròn (sửa E23.3, 🆕) · B7 · Y-23…Y-25. Không sửa chữ AutoLine, giữ số phiên bản |
| v0.3 + LVL (6) | 2026-10-29 | Phiên Claude LVL (QĐ 175, LVL #2310–#2312): + **PL-E.7 🆕** thu gọn khung không mất vết — cách (d) đo phủ bằng 107 cụm anomaly (tên tệp) + phủ dây, luật A (M3 thành bắt buộc) / B khung cô lập / C khung mờ, số V0 Hydro khung / vết (trung vị 15; 1 vết chỉ 1 khung; 5 vết ≤ 3), kiểm Hydro + hậu kiểm LineVue · E12 + Y-16 đổi (a) → (d) (đánh dấu 🆕) · + Y-22. Không sửa chữ AutoLine, giữ số phiên bản |
| v0.3 + LVL (5) | 2026-10-29 | Phiên Claude LVL (QĐ 175, LVL #2308–#2309): + **PL-E.6** LineVue là khung video — bảng EDA V0 theo video (2.241 / 2.241 tách từ tên tệp, 107 cụm anomaly) · làm sạch V0 LVL (11 trùng · **36 PNG RGBA đuôi .jpg**) · EDA-0 trước FID · Y-19…Y-21. Không sửa chữ AutoLine, giữ số phiên bản |
| v0.3 + LVL (4) | 2026-10-29 | Phiên Claude LVL (QĐ 175, LVL #2306–#2307): + **PL-E** rà lại bảng dataset — Wire Rope có trên máy (ghi sai) · araz / kinectrics_general_sector2 bị sót · mask Hydro / khung sạch / 3 cáp / tài sản LVL không phải nhãn v1.5 chưa dùng · mâu thuẫn EXP-001 phủ vết LineVue · Y-13…Y-18. Không sửa chữ AutoLine, giữ số phiên bản |
| v0.3 | 2026-10-29 | Phiên ALN (Andy tin #17 "đọc cột trả lời → nâng ALN-RPT-002 v0.3 → chép nguồn #2288–#2291 + BG v1.3 làm ALN-REF-008 → dùng PL-A cho A3"): kiểm V0 trả lời LVL · sửa §2.7 / §4.1 / §4.2 (CA-001 — nói quá ô dải cáp) · §5 dữ liệu đã nhập · §7 mục 1 / 2 / 4 / 7 · + §11 việc đã làm + câu còn hỏi Andy · ALN-REF-008 · SO_KE_THUA §A3 (PL-A). Giữ nguyên cột / phụ lục LVL |
| v0.2 + LVL (3) | 2026-10-29 | Phiên Claude LVL (LVL #2295–#2296): trỏ **BG v1.3** (đã sửa §11b) ở đoạn đầu, PL-D, Y-04, Y-11 |
| v0.2 + LVL (2) | 2026-10-29 | Phiên Claude LVL (QĐ 175, LVL #2294): + **Phụ lục LVL** PL-A…PL-D (bảng 48 module, kiểm §2 / §5, link bằng chứng) — trả lời đủ trong một tệp; bỏ trỏ tới tệp TRA_LOI ở LVL |
| v0.2 + LVL | 2026-10-29 | **Phiên Claude LVL** (QĐ 175, LVL #2293): thêm cột "Trả lời Claude LVL" §4.3 / §6 / §9.1 / §9.2 + đoạn đầu (đính chính §11b) — không sửa chữ AutoLine, giữ số phiên bản (không đụng INDEX); phiên AutoLine nâng v0.3 khi cập nhật |
| v0.2 | 2026-10-29 | Andy tin #8 "viết toàn bộ báo cáo vào file… cần hỗ trợ gì ai làm… báo cáo chung file các vấn đề đến nay": căn cứ đổi sang BG v1.1 (§11b) · + §4 luật ảnh hưởng code / chất lượng + đối chiếu số + N1–N5 · + §7 phương án đưa §11b vào hệ thống · cột "Ai làm" ở §6 / §8 · §9 tách Andy (Y-01…Y-12) / Claude LVL (D-01, H-01…H-08) / Claude ALN · §2.8 chỗ chưa hiểu chắc |
| v0.1 | 2026-10-29 | Tạo (Andy tin #4) — từ kiểm chỉ đọc tin #2 / #3 theo BG v1.0 |
