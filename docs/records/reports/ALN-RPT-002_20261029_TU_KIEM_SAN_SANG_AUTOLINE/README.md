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
| v0.3 | 2026-10-29 | Phiên ALN (Andy tin #17 "đọc cột trả lời → nâng ALN-RPT-002 v0.3 → chép nguồn #2288–#2291 + BG v1.3 làm ALN-REF-008 → dùng PL-A cho A3"): kiểm V0 trả lời LVL · sửa §2.7 / §4.1 / §4.2 (CA-001 — nói quá ô dải cáp) · §5 dữ liệu đã nhập · §7 mục 1 / 2 / 4 / 7 · + §11 việc đã làm + câu còn hỏi Andy · ALN-REF-008 · SO_KE_THUA §A3 (PL-A). Giữ nguyên cột / phụ lục LVL |
| v0.2 + LVL (3) | 2026-10-29 | Phiên Claude LVL (LVL #2295–#2296): trỏ **BG v1.3** (đã sửa §11b) ở đoạn đầu, PL-D, Y-04, Y-11 |
| v0.2 + LVL (2) | 2026-10-29 | Phiên Claude LVL (QĐ 175, LVL #2294): + **Phụ lục LVL** PL-A…PL-D (bảng 48 module, kiểm §2 / §5, link bằng chứng) — trả lời đủ trong một tệp; bỏ trỏ tới tệp TRA_LOI ở LVL |
| v0.2 + LVL | 2026-10-29 | **Phiên Claude LVL** (QĐ 175, LVL #2293): thêm cột "Trả lời Claude LVL" §4.3 / §6 / §9.1 / §9.2 + đoạn đầu (đính chính §11b) — không sửa chữ AutoLine, giữ số phiên bản (không đụng INDEX); phiên AutoLine nâng v0.3 khi cập nhật |
| v0.2 | 2026-10-29 | Andy tin #8 "viết toàn bộ báo cáo vào file… cần hỗ trợ gì ai làm… báo cáo chung file các vấn đề đến nay": căn cứ đổi sang BG v1.1 (§11b) · + §4 luật ảnh hưởng code / chất lượng + đối chiếu số + N1–N5 · + §7 phương án đưa §11b vào hệ thống · cột "Ai làm" ở §6 / §8 · §9 tách Andy (Y-01…Y-12) / Claude LVL (D-01, H-01…H-08) / Claude ALN · §2.8 chỗ chưa hiểu chắc |
| v0.1 | 2026-10-29 | Tạo (Andy tin #4) — từ kiểm chỉ đọc tin #2 / #3 theo BG v1.0 |
