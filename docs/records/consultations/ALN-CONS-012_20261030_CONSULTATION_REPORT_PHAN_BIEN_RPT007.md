# ALN-CONS-012 — Tổng hợp tư vấn: Copilot + Grok + GPT phản biện danh mục nguồn rò (ALN-RPT-007 v0.1)
ID: ALN-CONS-012 | Version: v1.0 | Status: DONE | Date: 2026-10-30
Loại: TỔNG HỢP TƯ VẤN
Liên quan: [ALN-RPT-007 v0.1 DRAFT](../reports/ALN-RPT-007_20261030_DANH_MUC_NGUON_RO/README.md) · ALN-046 · ALN-027 (EXP-012) · ALN-028 (khoá chia) · ALN-FID-007 v0.3 §3.5 · QĐ 25 / 26 · CA-005 / CA-006
Nguồn tư vấn: Copilot · Grok · GPT — nguyên văn ở `ALN-CONS-012/` (không sửa)
Dự án: AutoLine (project_id: autoline)

<!-- Andy Tin #205 "ghi phân tích báo cáo …\Andy_Note\COPILOT.md" · Tin #207 "note lại và tiếp phản biệtn grok đáng giá …\Andy_Note\GROK.md"
     · Tin #209 "rất sâu báo cáo. …\Andy_Note\GPT.md". Không có phiếu yêu cầu: Andy tự gửi RPT-007 v0.1 cho 3 nguồn. -->

## 1. Nguồn tư vấn
| Nguồn | Tệp nguyên văn (byte, sha256) | Trả lời cho câu hỏi nào | Ngày |
|---|---|---|---|
| Copilot | [copilot_rpt007.md](ALN-CONS-012/copilot_rpt007.md) — 5.231 B · `1bb75ef7d337…` | Andy tự hỏi: phản biện ALN-RPT-007 v0.1 | 2026-10-30 |
| Grok | [grok_rpt007.md](ALN-CONS-012/grok_rpt007.md) — 6.301 B · `eb7920cd01fa…` | như trên | 2026-10-30 |
| GPT | [gpt_rpt007.md](ALN-CONS-012/gpt_rpt007.md) — 26.434 B · `8de67a77beea…` | như trên | 2026-10-30 |

Cả 3 tệp chép nguyên byte từ `docs/records/Andy_Note/{COPILOT,GROK,GPT}.md` trên đĩa 2026-10-30; sha khớp bản gốc (V0).

## 2. Phân tích từng báo cáo
### 2.1 Copilot
- **Ý chính:**
  - chấm 9 / 10;
  - tách **3 cấp**: rò thật · rò gần · bất ổn;
  - xếp hạng R04 · R05 · R20 · R16 · R14 · R07;
  - thêm **R40 — rò qua class card**.
- **Điểm mạnh:**
  - tách cấp đúng;
  - **R40 đúng và sắc hơn R30**;
  - nhóm "code gấp" R05 / R20 / R26 / R27 / R31 hợp lý.
- **Điểm yếu / cần kiểm:**
  - xếp R04 #1 trộn "mức hại" với "việc cần làm" (R04 đã chặn ở mô phỏng);
  - R07 "lên đầu EXP-012": **V0 không có metadata vị trí** (`cable_1.json`: ảnh chỉ có `id`, `width`, `height`, `file_name`, `license`, `flickr_url`, `coco_url`, `date_captured` = 0; box chỉ có `anomaly_id`, `rotation`, `gradation`; `readme.txt` cũng vậy);
  - hình "khung chung → cụm" đã có (REF-010 H2);
  - tự mâu thuẫn: gọi R16 là rò thật nhưng không xếp vào cấp A.

### 2.2 Grok
- **Ý chính:**
  - báo cáo "đủ tốt để làm việc" nhưng hơi "phình";
  - nâng **R14, R16, R23, R29** lên mức chặn;
  - hạ kỳ vọng vùng đệm R05;
  - R07 ghi là giới hạn.
- **Điểm mạnh:**
  - thấy R14 / R16 / R23 / R29 dễ xảy ra trong thực thi;
  - R07 làm giới hạn — khớp V0.
- **Điểm yếu / sai:**
  - **SAI đơn vị vùng đệm** (±3–5 ảnh đã trích — đã bỏ ở QĐ 26 (3), CA-005);
  - **trộn cổng:** coi R14 / R16 / R21 / R23 / R29 là chặn khoá chia Hydro, trong khi các mục này không đổi được phép gán cụm → fold;
  - R30 "thấp" sai sau R40; R20 chỉ "cao" là thấp;
  - đòi rút gọn danh mục, trái Andy Tin #189 "list tất cả".

### 2.3 GPT
- **Ý chính:** duyệt RPT-007 **"làm danh mục rủi ro chính thức — chưa phải bản phát hành phép chia"** (*APPROVE AS RISK REGISTER — NOT YET APPROVED AS SPLIT RELEASE*). Chia theo cụm là **điều kiện cần, không phải điều kiện đủ**. Ba thay đổi bắt buộc:
  1. sửa trạng thái CHẶN / LUẬT — không nhầm "luật đã ban hành" với "code đã chặn" và "manifest đã kiểm";
  2. đưa **R05 vào điều kiện khoá chia**;
  3. đầu ra EXP-012 có **INCONCLUSIVE** + nguồn gốc (provenance), không kết luận PASS khi chưa đủ dữ liệu.
- **Đề xuất cụ thể** (theo mục):
  - **Trạng thái 4 tầng:** `DECIDED` (đã quyết) · `SIMULATED` (đã kiểm trên mô phỏng) · `ENFORCED` (code ngăn vi phạm) · `VERIFIED_ON_MANIFEST` (đã kiểm trên manifest chính thức). R25 = `DECIDED`.
  - **Đặc tả phép chia cho ALN-028**, đủ 8 phần:
    1. đơn vị chia;
    2. luật gom cùng ảnh + 2 mặt;
    3. vùng đệm;
    4. khung sạch;
    5. trùng / gần trùng;
    6. seed + thuật toán;
    7. manifest có hash;
    8. bộ kiểm.
  - **R05:** vùng đệm theo thời gian, chuẩn hoá trong từng video. Đo riêng:
    - số cặp trong đệm theo từng ngưỡng;
    - số ảnh train bị loại;
    - số ảnh chấm bị ảnh hưởng;
    - số nhóm / lớp / lượt mất đại diện;
    - độ ổn định khi đổi ngưỡng.
    
    Không chọn đệm chỉ vì giảm rò mạnh nhất.
  - **R06:** chấm theo nhóm chỉ sửa được **chỉ số**. Nó không sửa được việc **huấn luyện** bị nhóm nhiều khung gần trùng chi phối (đóng góp gradient). Đo:
    - ảnh / nhóm / lượt;
    - box / nhóm / lượt;
    - tỉ lệ đóng góp của từng nhóm.
    
    Giữ 3 nhánh F0 / F1 / F2, không bắt buộc về 10 fps, không xoá ảnh nguồn.
  - **R07:** không có metadata thì ghi `NOT_AVAILABLE`, **không suy vị trí từ `anomaly_id`**.
  - **R08:** hash chính xác + hash cảm nhận trên **toàn bộ**, không chỉ mẫu; rồi so sau căn chỉnh; rồi xem tay. Phân biệt 4 loại: trùng · nén / đổi cỡ lại · cắt khác · khung kề.
  - **R09:** báo **thành phần cáp của từng fold**, không chỉ điểm theo cáp. **R10:** chỉ 3 cáp → bootstrap 114 cụm không phải mẫu lớn độc lập. **R11 / R12:** không bỏ lớp hiếm khỏi báo cáo.
  - **R14 tách khỏi R15.** Khi cắt / che dải xanh phải kiểm **không mất phần cáp / lỗi ở sát mép**.
  - **R16:** tách 3 loại định danh:
    - `opaque_image_id` cho mô hình / prompt;
    - `label_metadata` chỉ bộ chấm truy cập;
    - `source_metadata` (video, khung, lượt) cho bước cần.
    
    **Không xoá metadata nguồn trước khi chia** — cần nó để chặn rò, nhưng không đưa thành đặc trưng đầu vào.
  - **R18:** so hash → hash cảm nhận → tên / nguồn → mới quyết. Không loại chỉ vì tên thư mục đáng ngờ.
  - **R19:** chỉ là giả thuyết. Kiểm bằng ablation (gốc / che nền / cắt vùng cáp); không che mặc định dựa trên một phép ghép thất bại.
  - **R20:** chặn cả dữ liệu dẫn xuất: crop, augment, nhãn giả, cache, gói dữ liệu, **checkpoint đã học từ ảnh gold**.
  - **R23:** 3 trạng thái `CLEAN_PROVEN` · `CONTAMINATED` · `UNKNOWN_PROVENANCE`. `UNKNOWN_PROVENANCE` **không được coi là sạch** → Baseline A chỉ còn là tham khảo.
  - **R24:** giới hạn nguồn gốc, không phải việc phép chia giải được.
  - **R27:** sổ đọc gold ghi ai / lúc nào / tệp nào / chế độ nào / kết quả hiện ra / có đổi ngưỡng hay mô hình sau khi đọc không. Hash chỉ bảo vệ dữ liệu, không bảo vệ việc người học từ kết quả đã xem.
  - **R29:**
    - người gán không thấy nháp;
    - không lấy nhãn giả làm điểm xuất phát;
    - ghi nguồn gốc từng lần gán;
    - có quy trình phân xử bất đồng;
    - chỉ mở dự đoán để đối chiếu sau khi gold đã khoá.
  - **R30:** sha chưa đủ, vì crop / đổi cỡ từ gold có hash khác → kiểm thêm hash cảm nhận + lưu dòng dõi `anchor_id → source_image_id → source_video → transformation → hash`. Không rõ nguồn → không dùng.
  - **R32 / R33:** phân biệt tham số cố định định trước (dùng chung được) với tham số **fit từ dữ liệu** (chỉ fit trên train của fold).
  - **R36:** 3 trạng thái `CONFIRMED_CLEAN` · `DEFECT_PRESENT` · `UNKNOWN_OR_UNOBSERVABLE`. **R37:** gán theo đoạn, có nguồn gốc, chỉ dùng khung sạch có bằng chứng sạch. **R39:** trạng thái `ADJUDICATION_REQUIRED` cho FP nghi là lỗi nhẹ bị sót; không tự sửa ground truth vì mô hình bắt thêm.
  - **3 cổng:**
    - **A** chặn ALN-028 = R05, R07, R08, R14, R36, R37 + R01–R04 kiểm trên **manifest cuối**;
    - **B** chặn Baseline A = R16, R18, R21, R23, R29, R30, R20–R31;
    - **C** trước khi kết luận hiệu quả = R06, R09–R13, R19, R32–R34, R38–R39.
  - **EXP-012 = bộ kiểm rò** 4 nhóm (toàn vẹn phép chia · nhiễm nội dung · khung sạch · nguồn gốc). Mỗi kiểm có:
    - `status` PASS / FAIL / INCONCLUSIVE / NOT_APPLICABLE;
    - `checked_count`, `violation_count`;
    - `evidence_path`;
    - `input_manifest_sha256`, `config_sha256`;
    - `code_version`, `timestamp`;
    - `limitations`.
    
    Không tự sửa rồi tự tuyên PASS → lưu manifest trước / báo vi phạm / quyết định / manifest sau / kiểm lại.
  - **"Không phát hiện rò" ≠ "không có rò"** → không có kết luận `LEAK_FREE = TRUE`. Kết luận theo 6 nhóm; riêng phơi nhiễm lúc huấn luyện trước = KNOWN / UNKNOWN / NOT_VERIFIABLE.
- **Điểm mạnh:**
  - sâu nhất trong 3 nguồn;
  - bắt được **lỗi thật của RPT-007** ở trạng thái CHẶN (§2.4);
  - biến từng mục thành **điều kiện kiểm được** (trạng thái, trường đầu ra, 3 trạng thái R23 / R36);
  - điểm mới đúng: R06 phía huấn luyện, R14 kiểm mất lỗi sát mép, R16 không xoá metadata nguồn trước khi chia, R20 gồm checkpoint, R30 dòng dõi + hash cảm nhận.
- **Điểm yếu / cần kiểm:**
  - **R05 vào cổng A: vòng lặp.**
    - Cỡ đệm chỉ chốt được ở **Bước 2** (đo bằng mô hình, QĐ 26 (3)).
    - Bước 2 cần lần train đầu, mà train lại cần phép chia đã khoá → nếu cỡ đệm phải chốt trước ALN-028 thì không bao giờ khoá được.
    - Bản thân GPT (CONS-010 Q3 / Q10) đề nghị Bước 2 dùng lần train nhỏ đầu tiên.
    - Phần **đúng**: đặc tả khoá phải có **phương pháp** đệm (đơn vị thời gian) + **cỡ tạm** ghi rõ, và quy tắc **khung sạch** (R37) phải chốt trong cổng A — vì quy tắc khung sạch **có** đổi phép gán của khung sạch.
    - Đổi QĐ 26 (3) là việc của Andy (§4).
  - **R14 vào cổng A:** băng dán không đổi phép gán cụm → fold. Phát hiện băng lộ chỉ dẫn tới cắt / che ảnh (cổng train). Vì EXP-012 chạy trước ALN-028 và kiểm R14 rẻ, nên thực tế không làm chậm → nhận đưa vào EXP-012. Lý do ghi đúng: "kiểm sớm vì rẻ", không phải "chặn phép gán".
  - **R08 "toàn bộ":** khả thi. EXP-010 đã tính dHash cho 3.186 cặp trong lượt + 566 cặp giữa lượt (V0). Toàn bộ 4.798 ảnh ≈ 11,5 triệu cặp dHash là phép tính CPU nhẹ (V3, chưa chạy). Ảnh căn chỉnh chỉ chạy trên cặp ứng viên.
  - F0 / F1 / F2 (R06) **đã có** ở EXP-010 S8 (chỉ so sánh) và thuộc EXP-001 — không cần nhánh mới, chỉ thêm thước "đóng góp mỗi nhóm".

### 2.4 Lỗi của RPT-007 v0.1 do GPT phát hiện (Claude tự kiểm, V0)
- RPT-007 v0.1 định nghĩa **CHẶN = "luật đã chốt và đã kiểm"**, nhưng:
  - **R25** (cấm nhãn v1.5) ghi "**CHẶN** (luật)". Bằng chứng chỉ là QĐ 10 / SRS-CS-002 — một **quyết định**, chưa có code nào từ chối nhãn v1.5.
  - **R01–R04** ghi CHẶN dựa trên [leak_check.csv](../../../experiments/ALN-EXP-010_20261029_GROUP_EDA/results/leak_check.csv) (V0 phiên này): 9 dòng PASS, gồm holdout 20 % · 5 fold · 3 cách bỏ 1 cáp. Đó là 9 phép chia **ứng viên trong mô phỏng**, chưa phải manifest chính thức (ALN-028 chưa tồn tại). Chưa có code chặn ở lệnh train.
- → Báo cáo đã để người đọc hiểu "đã chặn" khi thực tế mới "đã quyết" (R25) / "đã mô phỏng" (R01–R04). Ghi **CA-006**.

## 3. So sánh các báo cáo
| Chủ đề | Copilot | Grok | GPT | Claude kiểm chứng (V0 / V1 / SAI / V3) | Kết luận |
|---|---|---|---|---|---|
| Phân loại | 3 cấp: rò thật · rò gần · bất ổn | 2 nhóm | 3 vấn đề: rò thật · lạc quan / bất ổn · **bất định nhãn** | V1: R36–R39 không phải rò, cũng không phải bất ổn thống kê — là nhãn chấm không chắc | **Nhận 4 cấp**: A rò thật · B rò gần · C bất ổn · **D bất định nhãn** (R36–R39) |
| Trạng thái CHẶN / LUẬT | — | — | 4 tầng DECIDED / SIMULATED / ENFORCED / VERIFIED_ON_MANIFEST | **V0: R25 chỉ DECIDED; R01–R04 chỉ SIMULATED** (leak_check.csv) — RPT-007 sai | **Nhận**: thay cột trạng thái bằng 4 tầng (+ MỞ / CHƯA KIỂM cho mục chưa quyết) · CA-006 |
| Mức hại tách khỏi trạng thái | ngầm | bảng 4 bậc | ngầm (cổng) | R04 đã mô phỏng vẫn xếp #1 (Copilot) | **Nhận**: cột Mức hại riêng |
| Cổng | — | trộn vào khoá chia | A / B / C | khớp đề xuất S / G / T của CONS-012 v0.2 | **Nhận tên A / B / C của GPT** (= S / G / T), trừ 2 mục dưới |
| R05 vùng đệm | lớn nhất chưa đóng | quá cao, ±3–5 ảnh | **chặn ALN-028** | V0 22,5 % chưa phải mức tăng điểm; **cỡ cần Bước 2 → cần train → cần phép chia: vòng lặp** | **Nhận một phần**: đặc tả khoá ghi **phương pháp + cỡ tạm**; cỡ cuối sau Bước 2 (không đổi phép gán). Grok "±3–5 ảnh" **SAI** (QĐ 26 (3)). → Andy quyết |
| R06 hai video 30 fps | — | — | thêm phía **huấn luyện** (đóng góp gradient) | V0 lượt 03 có 1.811 box / 976 / 1.077 | **Nhận**: thêm thước đóng góp mỗi nhóm; nhánh F0 / F1 / F2 = EXP-001 (đã có ở EXP-010 S8) |
| R07 | đầu EXP-012 | giới hạn | `NOT_AVAILABLE`, không suy từ `anomaly_id` | V0 không có metadata | **Nhận GPT**: ghi `NOT_AVAILABLE` + giới hạn; bỏ ý "tra nghĩa `anomaly_id`" của v0.1 — chỉ dùng nếu bài báo định nghĩa rõ (V1) |
| R08 gần trùng | gói EXP-012 | gói EXP-012 | **toàn bộ** + 4 loại trùng | khả thi trên CPU (V3) | **Nhận GPT** |
| R14 / R15 | ưu tiên | cực cao, chặn chia | cổng A; tách R14 / R15; kiểm mất lỗi sát mép | không đổi phép gán (V1) | **Nhận** kiểm trong EXP-012 (rẻ) + tách R14 / R15 + kiểm sát mép; ghi lý do "kiểm sớm", không phải "chặn phép gán" |
| R16 | top 4 | cực cao | 3 loại định danh; không xoá metadata nguồn | V0 tên tệp / thư mục mang nhãn | **Nhận GPT** → kiến trúc (SOFTWARE_ARCHITECTURE) + FID |
| R18 | — | — | so trước, quyết sau | v0.1 ghi "loại hoặc tách" quá sớm | **Nhận** |
| R19 | — | — | giả thuyết, ablation | V3 EXP-000 T6 | **Nhận**: bỏ "che khi chuẩn hoá" khỏi v0.1 |
| R20 / R23 | ship stopper | cực cao | gồm **checkpoint**; 3 trạng thái nguồn gốc | V0 checkpoint LVL có; manifest train chưa kiểm | **Nhận GPT** |
| R27 / R29 / R30 / R40 | R40 | R29 | sổ đọc chi tiết · điều kiện gold độc lập · dòng dõi anchor | V0 FID-007 §3.5: ảnh mẫu từ box Hydro | **Nhận** cả ba; R30 + R40 dùng chung dòng dõi anchor |
| R36 / R37 / R39 | gói EXP-012 | gói EXP-012 | 3 trạng thái khung · gán theo đoạn · `ADJUDICATION_REQUIRED` | V0 6 / 494 cặp có khoảng hở | **Nhận** |
| Đầu ra EXP-012 | — | — | bộ kiểm, INCONCLUSIVE, provenance, không tự sửa | V1 | **Nhận toàn bộ** → README EXP-012 |
| "Không phát hiện" ≠ "không có" | — | — | không có `LEAK_FREE = TRUE` | V1 | **Nhận** |
| Rút gọn danh mục | — | có | không | Andy Tin #189 | **Không bỏ mục** |

Ba nguồn cùng ý ≠ đúng (C4). Ý V3 không đưa vào SRS / FID.

## 4. Phương án tốt nhất + kế hoạch thử nghiệm đề xuất
- **Phương án (theo GPT, sửa 2 chỗ):** duyệt RPT-007 là **danh mục rủi ro chính thức, chưa phải bản phát hành phép chia**. Sửa RPT-007 → **v0.2**:
  1. **4 cấp** A rò thật · B rò gần · C bất ổn · D bất định nhãn;
  2. **trạng thái 4 tầng** DECIDED / SIMULATED / ENFORCED / VERIFIED_ON_MANIFEST (+ MỞ / CHƯA KIỂM); R25 → DECIDED; R01–R04 → SIMULATED;
  3. cột **Mức hại** + cột **Cổng** A / B / C (theo GPT);
  4. thêm **R40**; R14 tách khỏi R15; R07 = `NOT_AVAILABLE`; R18 / R19 bỏ quyết định sớm;
  5. trỏ hình REF-010 H2; bảng hành động ngắn ở đầu;
  6. nhận các điều kiện chi tiết của GPT cho R05, R06, R08, R16, R20, R23, R27, R29, R30, R36, R37, R39.
- **Cổng A (chặn ALN-028)** = R01–R04 kiểm trên **manifest cuối** · R07 (`NOT_AVAILABLE` chấp nhận được, ghi giới hạn) · R08 · R36 · R37 · R05 **phương pháp + cỡ tạm**. R14 chạy cùng EXP-012 (rẻ), không chặn phép gán.
- **Cần thử nghiệm? Có → ALN-EXP-012** = bộ kiểm rò 4 nhóm, đầu ra theo khuôn GPT. Không cần EXP riêng cho tư vấn này.
- **Andy cần quyết:**
  1. Duyệt RPT-007 v0.2 theo 6 điểm trên, và duyệt nó là "danh mục rủi ro, chưa phải bản phát hành phép chia"?
  2. **R05 (đổi hay giữ QĐ 26 (3)):**
     - (a) **giữ** — khoá phép gán trước, đặc tả ghi phương pháp + cỡ tạm, cỡ cuối sau Bước 2 (Claude đề xuất; tránh vòng lặp);
     - (b) **theo GPT** — chốt cỡ đệm trước ALN-028. Khi đó cần chốt cỡ bằng đo không cần mô hình (chi phí / tỉ lệ khung kề), bỏ Bước 2 cho việc chọn cỡ.
  3. **R40:** 51 ảnh mẫu FID-007 dùng cho ai?
     - chỉ người vẽ → không chặn thêm;
     - cả prompt / class card VLM → chọn ảnh mẫu theo fold, chỉ từ fold train, có dòng dõi anchor.

- **Andy đã quyết (QĐ 27):**
  - Tin #215 "đồng ý duyệt trên": câu 1 duyệt (RPT-007 v1.0 — danh mục rủi ro, chưa phải bản phát hành phép chia) · câu 2 **(a)** giữ QĐ 26 (3);
  - Tin #221 "đồng ý cladue": câu 3 R40 — hiện chỉ cho người; khi vào prompt → anchor theo fold từ phía train, không từ video gold, có dòng dõi, không dành riêng tập dữ liệu (FID-007 v0.4 §3.5).

## 5. Không nhận — vì sao (để lần sau không hỏi lại)
- **Xếp R04 đầu danh sách việc (Copilot):** R04 đã mô phỏng 0 vi phạm. Còn lại chỉ việc kiểm trên manifest cuối (cổng A), không phải việc lớn.
- **Vùng đệm ±3–5 ảnh đã trích (Grok):** trái QĐ 26 (3) (CA-005).
- **R14 / R16 / R21 / R23 / R29 chặn khoá chia Hydro (Grok); R14 chặn phép gán (GPT):** không đổi được phép gán cụm → fold. R14 vẫn kiểm trong EXP-012 vì rẻ.
- **R30 mức thấp (Grok):** sai sau R40.
- **Rút gọn danh mục (Grok):** Andy yêu cầu đủ.
- **Tra nghĩa `anomaly_id` để ước vị trí (CONS-012 v0.1, của chính Claude):** GPT đúng — không suy vị trí khi bài báo không định nghĩa.
- **Vẽ hình mới cho cụm (Copilot):** REF-010 H2 đã có.
- **Nhánh F0 / F1 / F2 mới cho R06 (GPT):** đã có ở EXP-010 S8 / EXP-001.

## 6. Việc tiếp theo
- Andy trả lời 3 câu §4 → Claude sửa **RPT-007 v0.2** (+ FID-007 §3.5 nếu R40 dùng cho prompt; + QĐ 26 (3) nếu Andy chọn (b)) → **README EXP-012** (ALN-027) theo khuôn bộ kiểm rò của GPT.
- Tạo việc backlog **cổng B** "kiểm LineVue trước gold / Baseline A" (R16 / R18 / R21 / R23 / R29 / R30, R20 gồm checkpoint), khi Andy duyệt.
- Kiến trúc định danh R16 (`opaque_image_id` / `label_metadata` / `source_metadata`) → SOFTWARE_ARCHITECTURE, khi viết FID code nền.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-30 | Tạo (Andy Tin #205): Copilot phản biện RPT-007 v0.1; nhận 3 cấp + R40 |
| v0.2 | 2026-10-30 | Thêm Grok (Andy Tin #207); đề xuất cột Cổng chặn S / G / T; không nhận vùng đệm theo ảnh |
| v0.3 | 2026-10-30 | Thêm GPT (Andy Tin #209, nguyên byte `gpt_rpt007.md`): phân tích sâu từng mục; nhận trạng thái 4 tầng (RPT-007 v0.1 ghi CHẶN sai cho R25 / R01–R04 → **CA-006**) · 4 cấp (thêm bất định nhãn) · cổng A / B / C · đầu ra EXP-012 có INCONCLUSIVE; không nhận R05 chặn ALN-028 nguyên văn (vòng lặp với Bước 2) → Andy quyết |
| v1.0 | 2026-10-30 | **DONE** — Andy quyết đủ 3 câu §4 (QĐ 27, Tin #215 + #221) |
