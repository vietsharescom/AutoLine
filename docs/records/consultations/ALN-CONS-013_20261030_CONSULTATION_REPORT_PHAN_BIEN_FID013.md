# ALN-CONS-013 — Tổng hợp tư vấn: Grok + GPT phản biện ALN-FID-013 (bộ chặn rò)
ID: ALN-CONS-013 | Version: v1.0 | Status: DONE | Date: 2026-10-30
Loại: TỔNG HỢP TƯ VẤN
Liên quan: [ALN-FID-013](../../features/ALN-FID-013_20261030_BO_CHAN_RO.md) · ALN-047 · ALN-RPT-007 §3f · QĐ 24 / 26–29
Nguồn tư vấn: Grok · GPT — nguyên văn ở `ALN-CONS-013/` (không sửa)
Dự án: AutoLine (project_id: autoline)

<!-- Andy Tin #250: "cross check …\Andy_Note\GROK.md". Không có phiếu yêu cầu: Andy tự gửi FID-013 v0.1 cho Grok. -->

## 1. Nguồn tư vấn
| Nguồn | Tệp nguyên văn (byte, sha256) | Trả lời cho câu hỏi nào | Ngày |
|---|---|---|---|
| Grok | [grok_fid013.md](ALN-CONS-013/grok_fid013.md) — 6.447 B · `32e8fbe8e9a4…` (chép nguyên byte từ `Andy_Note/GROK.md`, sha khớp, V0) | Andy tự hỏi: phản biện ALN-FID-013 v0.1 | 2026-10-30 |
| GPT | [gpt_fid013.md](ALN-CONS-013/gpt_fid013.md) — 23.234 B · `efcef2b6dd6c…` (chép nguyên byte từ `Andy_Note/GPT.md`, sha khớp, V0) | như trên (GPT đọc bản v0.1) | 2026-10-30 |

## 2. Phân tích từng báo cáo
### 2.1 Grok
- **Ý chính:** kế hoạch đúng hướng và đủ tốt để triển khai, nhưng phạm vi đợt đầu hơi rộng. Ưu tiên tuyệt đối LG-2 + LG-3 + LG-5, các phần khác làm mỏng trước.
- **Đề xuất cụ thể:**
  1. Ưu tiên: P0 LG-2 / 3 / 5 · P1 LG-1 / 4 · P2 LG-6 / 7.
  2. LG-1 tối giản: mã mờ + cấm đường dẫn; bỏ mã hoá lại ảnh; canary T1, T2, T4 là đủ.
  3. LG-6 mỏng: chỉ chặn anchor từ video gold + thiếu nguồn; phash và fold để sau.
  4. **Bằng chứng lúc chạy:** run nào không có `guard_report.json` thì coi là fail.
  5. Câu giới hạn bắt buộc trong báo cáo: Leak Guard không phủ R24, R28, trí nhớ người.
  6. Đồng ý 4 câu FID §6: SRS-CS-011 · coi ứng viên là gold · không cờ bỏ qua · đợt A ngay.
- **Điểm mạnh:**
  - **Bằng chứng lúc chạy** là điểm mới đúng: T14 chỉ kiểm tĩnh, không chứng minh một run cụ thể đã qua cửa.
  - Cảnh báo "cảm giác an toàn giả" đúng.
  - Hoãn phash anchor hợp lý: chưa có bằng chứng phash trên crop nhỏ đủ tin cậy.
- **Điểm yếu / sai (kiểm V0):**
  - **SAI — xếp LG-7 "để đợt sau" gộp cả R29.** ALN-031 Andy vẽ (ưu tiên 3) đứng **trước** code nền (ưu tiên 4) trong backlog. Gold đã vẽ từ nháp thì **không sửa lại được**, phải vẽ lại. R29 là kiểm rẻ nhất trong LG-7 (0 annotation lúc tạo). Phải tách R29 lên đầu; R32 / R33 mới để sau (chưa có code train).
  - **SAI — "bất biến prompt chi phí bảo trì cao khi template đổi".** Bất biến so **hai lần render cùng một mẫu**, không ghi cứng nội dung mẫu, nên đổi mẫu **không phải sửa test**. Grok cũng hiểu lệch thành "perceptual invariance", trong khi đây là so chuỗi. Và T2 mà Grok khuyên giữ **chính là** bất biến này → tự mâu thuẫn.
  - **Không đúng — "mã hoá lại ảnh nặng, dễ lỗi".** V0: LVL `gpt_region.py:152–157` đã gửi `jpeg_bytes` qua `data:image/jpeg;base64`; `vlm_run.ask` đã `Image.open(...).convert("RGB")`. Không có việc mới, chỉ là giữ cách đang làm.
  - **Bỏ sót phụ thuộc:** "đợt A làm LG-5" — phần chính của LG-5 nằm trong `gold.read_for_scoring`, thuộc đợt 3b (ALN-042, đang Blocked bởi ALN-025 + ALN-040). Đợt A chỉ làm được hàm thuần xét sổ đọc; LG-5 chưa chặn gì tới khi nối.
  - **LG-6 "fold để sau":** kiểm fold chỉ là một phép so `source_group` với tập fold chấm, không tốn thêm. Dòng dõi do chính AutoLine tạo lúc chọn anchor, nên không thiếu dữ liệu ("INCONCLUSIVE thường xuyên" không đúng với anchor tự tạo). QĐ 27 (4) đã quyết. Giữ fold, chỉ hoãn phash.
  - "Regex dễ bị bypass qua base64": đúng về lý thuyết, nhưng regex chỉ là lớp phụ; lớp chính là bất biến + kiểu đầu vào chỉ nhận pixel.

### 2.2 GPT
- **Ý chính:** duyệt có điều kiện (*APPROVE WITH REQUIRED CHANGES*). Giữ đúng 7 bộ chặn, không mở rộng. Có 5 điểm P0 và 5 điểm P1 trước khi code. Điểm then chốt: **kiểm bằng chứng, không kiểm lời khai**.
- **Đề xuất cụ thể:**
  - P0-1 `preflight` nhận ID manifest / artifact; guard tự đọc, không tin `ctx` của caller;
  - P0-2 provenance tính từ manifest, có `parent_model_ids`, `source_lineage_complete`; `EXTERNAL_PRETRAIN_UNVERIFIED` cho zero-shot;
  - P0-3 2 hash (`source_file_sha256`, `canonical_pixel_sha256`); bất biến cả **request**, không chỉ prompt;
  - P0-4 LG-5 tách `score_holdout` / `view_existing_report` / `rescore_holdout`;
  - P0-5 `fixed: true`, `human_blank` không được là bằng chứng tự khai; snapshot task CVAT;
  - P1 T14 thêm integration test, API có kiểm soát · `official_comparison` tách `diagnostic_analysis` · `old_defect_folder` = QUARANTINED · chính thức hoá R40 · trạng thái `IMPLEMENTED_UNWIRED` + 6 điều cho ENFORCED;
  - ma trận canary từng luật; ma trận điểm vào × bộ chặn; 4 loại manifest; văn bản SRS-CS-011 hẹp theo LG-1…7.
- **Điểm mạnh:** sâu nhất. **Bắt được lỗi thiết kế thật:** v0.1 / v0.2 nhận `ctx` do caller tạo; `train_videos: []` cho zero-shot đọc như "sạch"; `fixed: true` và `human_blank` là lời tự khai; T9 / T12 / T13 gộp nhiều luật nên một lỗi che lỗi khác; tiêu chí "7.039 ảnh 0 vi phạm" trộn kho thô với tập train.
- **Điểm yếu / sai (kiểm V0):**
  - **GPT đọc v0.1**, chưa thấy v0.2 (A1 / A2, T16). Không xung đột.
  - **Không cần — "R40 chưa chính thức, danh mục có 39 mục".** V0: RPT-007 v1.1+ có 40 mục, R40 có định nghĩa, bằng chứng FID-007 §3.5, QĐ 27 (4). Giữ mã riêng vì cơ chế khác R30 (fold Hydro vs video gold).
  - **SAI một phần — "LG-5 mâu thuẫn".** FID chỉ cho chấm nhiều lần với gold `decision`; holdout lần hai đã dừng. Không mâu thuẫn. Phần tách hành động vẫn đáng nhận.
  - **Không nhận — `rescore_holdout` mở campaign mới khi Andy duyệt.** SRS-CS-009 ghi rõ: đọc lần hai = bộ đã lộ → **phải dựng bộ mới**. Mở lại bộ cũ trái SRS.
  - **Bổ sung:** "ghi lịch sử thay đổi annotation" phụ thuộc CVAT chưa kiểm (V3) → chỉ cam kết snapshot lúc tạo + export cuối.
  - **Chi phí:** các P0 làm đợt A1 lớn hơn; GPT không ước công. Ghi rủi ro + đường cắt trong FID §6.

## 3. So sánh các báo cáo
§3 so ý Grok + GPT với FID-013 v0.1 / v0.2 và dữ liệu.
| Chủ đề | Grok | FID-013 v0.1 | Claude kiểm chứng (V0 / V1 / SAI / V3) | Kết luận |
|---|---|---|---|---|
| Cắt đợt đầu, ưu tiên LG-2 / 3 / 5 | có | đợt A làm hết | V1: hậu quả lớn nhất, kiểm bằng metadata | **Nhận**: đợt A1 = LG-2, 3, 5 + R29 + LG-1 mỏng + T14–T16 |
| LG-7 để sau | cả bộ | đợt D | **SAI với R29** (ALN-031 trước code nền; V0 backlog) | **Tách**: R29 → A1; R32 / R33 → đợt D |
| Bất biến prompt tốn bảo trì | có | giữ | **SAI**: so 2 lần render, không ghi cứng mẫu | **Giữ** |
| Bỏ mã hoá lại ảnh | có | có | **V0**: LVL đã luôn gửi JPEG | **Giữ**, nhưng ghi là "giữ cách LVL", không phải việc mới |
| LG-6 mỏng | bỏ phash + fold | có cả hai | phash V3 chưa kiểm; fold chỉ một phép so | **Nhận một phần**: hoãn phash, giữ fold + dòng dõi |
| Bằng chứng lúc chạy | thiếu report = fail | chỉ ghi report | V1: khoảng trống thật của T14 | **Nhận**: `compare` / báo cáo từ chối kết quả không có report khớp sha (T16) |
| Câu giới hạn | có | §6 có ý | V1 | **Nhận**: vào `limitations` của mọi report + RPT-007 |
| LG-5 ở đợt A | có | có | **V0**: nằm trong `gold.py`, đợt 3b, ALN-042 Blocked | **Sửa**: đợt A1 chỉ hàm thuần; chặn thật ở đợt B |
| 4 câu §6 | đồng ý cả 4 | đề xuất | — | Khớp cả GPT; vẫn chờ Andy |
| Bằng chứng vs lời khai (GPT P0-1, P0-5) | — | `ctx` do caller tạo | V1: đúng là lỗi thiết kế | **Nhận**: guard tự đọc manifest / artifact |
| Provenance model (GPT P0-2) | — | `train_videos` | V1; zero-shot `[]` đọc nhầm thành sạch | **Nhận** đủ trường + kiểm đệ quy + `EXTERNAL_PRETRAIN_UNVERIFIED` |
| Bất biến cả request (GPT P0-3) | prompt tốn bảo trì (đã bác) | chỉ prompt | V1 | **Nhận** qua `build_request` |
| LG-5 (GPT P0-4) | — | holdout một lần | SRS-CS-009 | **Nhận** tách hành động; **không nhận** campaign mới trên bộ cũ |
| Ma trận canary + điểm vào (GPT) | — | T9 / T12 / T13 gộp | V1 | **Nhận** |
| `IMPLEMENTED_UNWIRED` + 6 điều (GPT) | — | "có hàm + test" | khớp CA-006 | **Nhận** |
| R40 (GPT) | — | đã có | **V0 RPT-007: đã chính thức** | **Không cần sửa** |
| `old_defect_folder` QUARANTINED (GPT) | — | train sau chuẩn hoá | chặt hơn QĐ 29 (5) | **Đề xuất nhận** → Andy quyết (câu 5) |

Hai nguồn cùng ý ≠ đúng (C4). Ý V3 không đưa vào SRS / FID.

## 4. Phương án tốt nhất + kế hoạch thử nghiệm đề xuất
- **Phương án:** sửa FID-013 → **v0.2** (bản DRAFT, chưa có code):
  1. tách đợt A: **A1** = khung `preflight` + LG-2 + LG-3 + R29 + LG-1 mỏng + hàm thuần LG-5 + T14–T16 · **A2** = LG-4 + LG-6 (dòng dõi + fold);
  2. thêm **bằng chứng lúc chạy** (T16);
  3. hoãn phash anchor;
  4. thêm câu giới hạn cố định.
- **Cần thử nghiệm?** Không. Kiểm bằng canary + chạy trên manifest thật (FID-013 §4).
- **Cập nhật sau GPT:** FID-013 → **v0.3** (đã áp, Tin #253). Nguyên tắc Andy Tin #252 ghi vào FID §1.
- **Andy cần quyết:** 5 câu FID-013 §6 (4 câu cũ + cách ly `old_defect_folder`).

## 5. Không nhận — vì sao (để lần sau không hỏi lại)
- **Để R29 sang đợt sau:** Andy vẽ trước code nền; gold vẽ từ nháp không sửa được.
- **Bỏ bất biến prompt vì tốn bảo trì:** không tốn; đổi mẫu không phải sửa test.
- **Bỏ gửi ảnh cùng định dạng:** LVL đã làm vậy, không có chi phí mới.
- **Hoãn kiểm fold ở LG-6:** một phép so tập hợp; QĐ 27 (4) đã quyết.
- **`rescore_holdout` qua campaign mới trên bộ cũ (GPT):** trái SRS-CS-009 — đọc lần hai thì dựng bộ mới.
- **"Chính thức hoá R40" (GPT):** đã xong ở RPT-007 v1.1 + QĐ 27 (4); GPT đọc thông tin cũ.
- **Cam kết lịch sử annotation CVAT (GPT):** chưa kiểm CVAT làm được (V3).

## 6. Việc tiếp theo
- FID-013 v0.3 → Andy trả lời 5 câu §6 → thêm SRS-CS-011 → APPROVED → code đợt A1.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-30 | Tạo (Andy Tin #250): Grok phản biện FID-013 v0.1; đối chiếu V0 backlog, code LVL; nhận cắt đợt đầu + bằng chứng lúc chạy + hoãn phash; không nhận hoãn R29 + bỏ bất biến prompt |
| v0.2 | 2026-10-30 | Thêm GPT (Andy Tin #252, nguyên byte `gpt_fid013.md`): nhận 5 P0 + phần lớn P1; không nhận campaign mới trên holdout (SRS-CS-009), "chính thức hoá R40" (đã có); câu 5 cách ly `old_defect_folder` chờ Andy |
| v1.0 | 2026-10-30 | **DONE** — Andy quyết đủ 5 câu (QĐ 30, Tin #254 "ok"); FID-013 v1.0 APPROVED |
