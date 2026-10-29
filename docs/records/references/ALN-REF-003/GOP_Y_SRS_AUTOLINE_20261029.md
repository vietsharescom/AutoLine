# Góp ý SRS AutoLine v0.1 + lời Andy mới (2026-10-29) — cho phiên AutoLine đọc
Từ: phiên Claude ở `D:\LineVue_Label` (LVL đóng băng — chỉ ghi hồ sơ) · Cho: phiên Claude ở `D:\AutoLine` · Andy yêu cầu: #2230 "viết vào 1 file hỗ trợ tôi cho bên autoline đọc"
Tài liệu được kiểm: `D:\AutoLine\docs\iso\SRS.md` v0.1 DRAFT (đọc 2026-10-29, chỉ đọc) · Bàn giao gốc: [README.md](README.md) (LVL-RPT-041 v0.5)

## 0. Việc phiên AutoLine cần làm (theo thứ tự)
1. **Chép nguyên văn lời Andy ở §1 dưới** vào `D:\AutoLine\docs\records\source\` (vd `20261029_andy_qd164_licence_gop_train.md`) + thêm dòng COPY_MANIFEST (sha256). Đây là nguồn cho các sửa ở bước 2.
2. **Ghi QĐ AutoLine** cho 3 việc ở §1 (sổ QĐ trong PROJECT_STATUS AutoLine).
3. **Sửa SRS** theo 7 điểm ở §2 → SRS v0.2 → báo Andy duyệt.
4. Chạy check_docs + test; ghi hàng đợi.

## 1. Lời Andy mới — NGUYÊN VĂN (chat ở phiên LVL, 2026-10-29)
**#2225 — QĐ 164, 2 điểm còn treo** (tên `deposit` hay `overheating` · `other` có tính chỉ số chính không):
- Andy: "không. phải theo chuyên gia hydro định nghiễ"
- Claude hỏi lại cách hiểu: "(1) Tên + định nghĩa 7 lớp = đúng như Hydro (deposit giữ tên, nghĩa theo Hydro; không dùng 'overheating' làm lớp). (2) Chỉ số chính tính trên 7 lớp Hydro; `other` không phải lớp của chuyên gia Hydro → không tính chỉ số chính, chỉ báo riêng" → Andy chọn: **"Đúng cả hai"**

**#2226 — Văn bản giấy phép Hydro / Kinectrics:**
- Andy: "2. Kinectrics (A5 RPT-039) — có bản để kinetric lu7u"
- Cách hiểu của Claude (không phải lời Andy): văn bản giấy phép **do Kinectrics lưu giữ**; dự án không có bản sao; bằng chứng = lời Andy (V1).

**#2227–#2228 — Gộp dữ liệu để train (slide SL1-a "Client data is never pooled"):**
- Andy (gửi 2 lần): "gộp được ghi vào. đang làm dự án. phải train có model chạy rồi sau này mới có khách mới ít data nhưng model phải làm việc được đã"
- Cách hiểu của Claude: **được gộp** Hydro + LineVue + dataset ngoài để train **model nền** đủ tốt, dùng cho cả khách mới ít dữ liệu sau này. Đây là **lệch có chủ đích** so với slide SL1-a → ghi SRS D-13 + QĐ, nêu lý do; vẫn nên gửi James câu hỏi K10 để có xác nhận trong hồ sơ (không cần chờ).

## 2. Góp ý SRS v0.1 — 8 điểm phải sửa (+ §2b phương án pipeline chờ Andy)
| # | Chỗ trong SRS | Vấn đề | Sửa thành |
|---|---|---|---|
| 1 | **SRS-DATA-009**, §4 dòng 1, R-P02, **OPN-01** | ghi "tạm dừng gộp dữ liệu để train" | **gộp được** (#2227–#2228). Thêm **D-13** (hoặc đổi DATA-009): gộp Hydro + LineVue + dataset ngoài train model nền; lý do Andy (khách mới ít dữ liệu cần model chạy được). **Điều kiện:** ghi nguồn Hydro-Québec (NFR-001) · licence từng bộ trong thẻ DS + manifest `usage` · DS-007 chưa dùng (licence chưa kiểm) · nhãn LineVue chấm lại theo Hydro trước khi gộp (DATA-004) · gold không bao giờ train (CS-003). Đóng OPN-01 (ghi "Andy 2026-10-29; James K10 xác nhận sau") |
| 2 | **SRS-CS-008** "SHALL không gộp dữ liệu khách" (Must) | mâu thuẫn trực tiếp quyết định gộp | giữ câu slide, thêm **"ĐỔI — QĐ Andy 2026-10-29 (#2227–#2228): lệch có chủ đích, xem D-13"** — cách LVL ghi D-01 |
| 3 | **OPN-02**, R-P01, §4 dòng 2 ("allowed_for_client: false tới khi có văn bản") | ghi licence Hydro "chưa có văn bản" | văn bản **do Kinectrics lưu** (#2226) → đóng OPN-02; model train trên Hydro **được giao Kinectrics** (QĐ 161); vẫn ghi nguồn Hydro-Québec. Đề xuất (không bắt buộc): xin Kinectrics số / ngày văn bản ghi vào hồ sơ |
| 4 | **SRS-DATA-001** "7 lớp Hydro-Québec + `other` (melted strands · deposits · broken strands · spaced strands · crushing · long scratch · twisted / bent strands) … OPN-03" | (a) OPN-03 đã chốt (#2225). (b) **tên lấy theo trang web Hydro, không phải tên chuyên gia dùng khi gán nhãn** | **class_id = nhãn gốc chuyên gia** trong `D:\Auto_Label\data\raw\CableInspect-AD\cable_*.json` — V0 đọc `categories` của `cable_1.json`: **`bent strand` · `broken strand` · `crushed` · `deposit` · `long scratch` · `spaced strand` · `welded strand`**. Định nghĩa lấy trang dữ liệu mở Hydro (LVL REF-007 §3.3) + **bảng đối chiếu tên**: melted strands = welded strand · crushing = crushed · twisted / bent strands = bent strand · deposits = deposit · broken / spaced strands = broken / spaced strand. **Chỉ số chính = 7 lớp này; `other` báo riêng, không tính.** Không có lớp `overheating`. Đóng OPN-03 |
| 5 | **SRS-NFR-002** "(QĐ 36 → 171: LineVue được lên git nhưng hỏi Andy trước)" | sai nghĩa QĐ 36 | QĐ 36: **ảnh LineVue ngoài git; chỉ commit thẻ DS + sha256**; được gửi AI ngoài + GitHub = quyền, không phải đưa ảnh vào git (nguồn: `source/20261017_andy_quyen_du_lieu_linevue.md`) |
| 6 | ~~**BO-04** "P / R / F1 @ IoU 0,5"~~ | **RÚT LẠI (#2242, Claude sai):** IoU 0,5 **có nguồn** — là chỉ số chính chuẩn **E10** cho "box không có điểm — VLM zero-shot" ở AIMS AutoLine §13.1 (chép từ LVL AIMS §13.1, Andy duyệt #612 / #613) | **giữ nguyên BO-04**, chỉ thêm trỏ "theo AIMS §13.1 E10"; IoU 0,3 = số phụ |
| 7 | Dòng đầu "Viết mới từ `source/` … lời Andy QĐ 36, 161–171" | `source/` AutoLine (V0) **chưa có** lời Andy #2225–#2228 | làm bước 0.1 trước rồi mới sửa SRS |

| 8 | **Thiếu bảng dataset** (Andy #2233 "dataset là gì sao khg đề cập") | SRS chỉ nói chung "dataset ngoài" (DATA-007) và "nhập kho" (DATA-008); **không liệt kê bộ nào, vai trò gì** | thêm **SRS-DATA-010 + bảng dataset**: mỗi bộ một dòng — **Hydro CableInspect-AD** (4.798 ảnh, chuẩn nhãn + train, CC BY-NC-SA / giấy phép Kinectrics lưu, nguồn `D:\Auto_Label\data\raw\CableInspect-AD`) · **LineVue** (2.241 ảnh, khách — train sau chấm lại + **gold / validation / test**, QĐ 36 → 171, nguồn `D:\LineVue_Label\data\raw\LineVue data`) · **DS-005** james-hif1g (vẽ lại, CC BY 4.0, Auto_Label) · **DS-006** HV lines (nhãn cấp ảnh → vẽ lại, CC BY 4.0, Auto_Label) · **DS-003 / 004** Roboflow (tải lại, CC BY 4.0, quy đổi nhãn) · **Andytest** 43 ảnh corrosion (Andy chọn) · **DS-007** tạm bỏ. Cột: vai trò (train / validation / test / gold / chỉ tham khảo) · `usage.train` · licence · nguồn nhập. Chi tiết: LVL-RPT-040 §4b (`D:\LineVue_Label\docs\records\reports\LVL-RPT-040_…\README.md`) + RPT-037 §3 |

## 2b. Phương án cải tiến pipeline — SRS chưa có, cần Andy quyết (Andy #2232)
- **V0 (đọc hồ sơ LVL):** phương án cải tiến pipeline của Claude ở **LVL-CONS-051 Phần 2**: **C = giữ khung 3 slide James + B2 (model nền train trên Hydro + dữ liệu ngoài, làm **nguồn nháp Stage 0 ngay từ đầu**; zero-shot chỉ còn là cổng chấm + nguồn nháp cho lớp mới hoàn toàn) + B4 (hai tầng nhãn: box cho vết đếm được + nhãn cấp ảnh / đoạn cho tình trạng bề mặt)**. 3 / 3 AI chọn hướng này **có điều kiện**: quyết bằng **thí nghiệm phân xử** A (RF-DETR LineVue hiện có) vs C (model nền) trên 30–50 ảnh, đo giờ người gán + recall (LVL-DAY-20261028 §8).
- **Hồ sơ LVL không ghi Andy đã duyệt phương án này** — CONS-051 §3 "Kết luận Phần 2 (nháp — chờ Andy)". "Phương án B" Andy đã chọn hôm 28/10 (#2163) là **CONS-051 E8 B = tách repo mới** (thành QĐ 170), không phải pipeline. **LVL-RPT-040 không chứa phương án pipeline** (V0 đọc lại #2232) — RPT-040 chỉ chép lại pipeline hiện có (khung James).
- Quyết định #2227–#2228 của Andy ("train có model chạy … khách mới ít data") **trùng ý B2** (model nền).
- **RPT-038 v0.2 xác nhận (V0, #2236):** §5.3 "**B (chọn, QĐ 170)** = Nhà mới AutoLine, chép phần cần, LVL chỉ đọc" — "phương án B" Andy nhớ là **tổ chức dự án**, không phải pipeline.
- **RPT-037 v0.4 đã dùng hướng C** (V0 đọc lại #2234): §6.2 đợt C "~150 ảnh … **Train** — train lại RF-DETR (A) và **fine-tune model nền (C)**"; §7 kho gộp v1–v4 (Andy #2152 "gộp chung lại thành dataset").

### ✅ ANDY ĐÃ DUYỆT (2026-10-29, #2237–#2238) — pipeline AutoLine = **"C có điều kiện"** theo `D:\LineVue_Label\docs\records\consultations\LVL-CONS-051\DANH_GIA_PHAN_2.md`
Nguyên văn: Claude hỏi "Duyệt pipeline nào cho AutoLine?" → Andy trỏ "`…\LVL-CONS-051\DANH_GIA_PHAN_2.md` hay `…\LVL-CONS-051\pilot_phan2_v08.md`" → Claude hỏi lại (tổng hợp 3 AI "C có điều kiện" hay riêng Pilot "C\*") → Andy chọn **"DANH_GIA_PHAN_2 — C có điều kiện (Recommended)"**.
**Nội dung đã duyệt** (DANH_GIA_PHAN_2.md §4 dòng "Phương án chọn" + "Tổng hợp Bổ sung 1"):
1. **Giữ khung 3 slide James**; **zero-shot (Qwen / GPT) chạy thật ở cold start**, hiện rõ trong báo cáo (cổng chấm + nguồn nháp cho lớp mới hoàn toàn).
2. **Model nền (B2)** — train trên kho gộp Hydro + LineVue + dataset ngoài (khớp quyết định gộp #2227) — làm **nguồn nháp Stage 0** cho lớp đã có dữ liệu, **chỉ khi qua cổng LineVue**; không qua → nguồn đã xác nhận hoặc người tự gán (nhánh dự phòng).
3. Thứ tự thử thêm: **B2 → B4 → B3 → B1** (B4 hai tầng nhãn: hỏi khách 3 câu trước; B3 học chủ động / B1 luật dự án cũ: sau).
4. **Thứ tự làm:** (1) **chấm lại VALID theo chuẩn Hydro** (luật Hydro + bảng mẫu; bổ sung 8 vết sót; quy đổi mold / discoloration / deposit / other theo QĐ 164 / 166) → **khoá VALID v2** (sha256), cân nhắc mở rộng VALID (15 ảnh / 3 video quá nhỏ) · (2) **đo lại A** (RF-DETR LineVue v1.5) trên VALID v2 · (3) **zero-shot Qwen / GPT** trên VALID v2 · (4) **thí nghiệm phân xử vẽ tay / A / C** — luật thắng ghi trước: giờ người **−20 %** và **không giảm recall** lớp trọng yếu; chênh nhỏ → INCONCLUSIVE · (5) P7.
**Việc AutoLine:** chép nguyên văn khối này vào `source/` + QĐ AutoLine; SRS thêm: **P1-006 zero-shot cổng cold start** · **S1-003 model nền làm nguồn nháp Stage 0 qua cổng LineVue + nhánh dự phòng** · **DATA-012 chấm lại + khoá VALID v2 trước mọi so sánh** · **EXP phân xử A / C (luật thắng ghi trước)**; kiến trúc: 2 mức model (góp ý kiến trúc điểm 1 → K-1 coi như đã duyệt).

## 2c. Ba báo cáo LVL mà SRS AutoLine phải đưa vào (Andy #2234–#2235 trỏ RPT-040 · RPT-039 · RPT-037)
| Báo cáo (Word Andy trỏ) | Nội dung SRS phải phản ánh | Yêu cầu SRS đề xuất |
|---|---|---|
| **LVL-RPT-037 v0.4** — dataset + ground truth chuẩn Hydro (`D:\LineVue_Label\docs\records\reports\LVL-RPT-037_…\README.md`) | §2 thuật ngữ (chuẩn → ground truth → train / validation / test; gold = validation + test, không train) · §3 bảng dataset · §4 ground truth train theo 7 lớp · §5 bộ kiểm · §6 chấm lại LineVue **4 đợt A–D** (A = VALID 15 + GT3 24 = 39 ảnh) · §7 **kho gộp có phiên bản v1–v4** · §7.1 thu gọn khung trước khi chấm | DATA-010 bảng dataset (điểm 8) · **DATA-011 kho gộp có phiên bản** (mỗi phiên bản: nguồn + `usage` + sha256) · DATA-004 thêm "4 đợt A–D, đợt A trước" · CS-002 thêm "gold = validation + test của dự án" |
| **LVL-RPT-039 v0.4** — rà trộn lẫn (`…\LVL-RPT-039_…\README.md`) | luật P1–P11 (sổ dự án · dự án đóng băng không ghi · hồ sơ mang dự án · dữ liệu dẫn xuất theo dự án · script nhận `--project` · **nhãn xuất ghi `project_id` + ontology + nguồn dataset + bảng quy đổi** · **gold riêng mỗi dự án** · quyền train theo manifest) · rủi ro C1 / C4 (`deposit` 3 nghĩa, bảng quy đổi ngược chiều) | NFR thêm: **NFR-005 nhãn xuất mang `project_id` + ontology + nguồn + bảng quy đổi** (P6) · **NFR-006 gold riêng từng dự án, không dùng gold v1.5 khi chưa chấm lại** (P7) · **NFR-007 bảng quy đổi nhãn đặt tên nguồn → đích** (C4) |
| **LVL-RPT-040 v0.8** — phương án AutoLine (`…\LVL-RPT-040_…\README.md`) | §3 chép chọn lọc · §4 ISO · **§4b dataset** (vai trò từng bộ, nguồn nhập) · §5 A0–A7 · §6 quyền đọc LVL · sổ kế thừa | DATA-008 dẫn §4b · NFR-004 đã có · **không** chứa phương án pipeline (chỉ chép pipeline hiện có) |

- **Việc AutoLine:** sau khi Andy chốt, thêm vào SRS: yêu cầu **model nền** (B2) làm nguồn nháp Stage 0 · zero-shot vẫn chạy ở cold start làm cổng (đúng slide 1) · (nếu chọn) **B4** hai tầng nhãn · **thí nghiệm phân xử A vs C** trước khi đổi nguồn nháp mặc định · và kiến trúc 2 mức model (góp ý kiến trúc điểm 1).

## 3. Điểm SRS đã đúng (giữ nguyên)
- Bám 3 slide: cold start (CS-001…007), Stage 1 (S1), Stage 2 (S2, "Kept if better on the gold set"), pipeline một người dùng + Phase 1 (P1).
- Gold không bao giờ train, kiểm bằng code (ACC-02, CS-003).
- QĐ 161–171 đưa vào DATA-002…008, NFR-001 / 003 / 004.
- **NFR-003 "xong (hook A1)"**: đã kiểm V0 — `D:\AutoLine\scripts\hook_guard.py:77` `READONLY_NAMES = ("LineVue_Label", "Auto_Label")`.
- OPN-04 (SAM 3) · OPN-05 (DS-007) · OPN-06 (luật "quá nhẹ") · OPN-07 (ngưỡng số) · **OPN-08** (scope James 16/09) — giữ mở.

## 4. Câu hỏi còn mở sau khi sửa
| ID | Câu hỏi | Khi nào |
|---|---|---|
| OPN-04 | Nguồn model SAM 3: đọc `D:\Auto_Label\models\sam3` hay chép vào `models/` AutoLine | A5 |
| OPN-05 | DS-007 MPCD còn bản ở đâu | khi cần |
| OPN-06 | Luật "quá nhẹ" deposit / mold (A / B / C) cho chấm lại đợt A | trước N2 |
| OPN-07 | Ngưỡng số (good enough · đủ nhãn · N retrain · IoU) | trong FID |
| OPN-08 | Scope James 16/09 có vào `source/` AutoLine không | Andy |
