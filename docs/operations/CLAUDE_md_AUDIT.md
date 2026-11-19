# AUDIT TÁI CẤU TRÚC CLAUDE.md — chờ Andy duyệt (Andy Tin #2410, 2026-11-18)

**Trạng thái: ĐỀ XUẤT — CHƯA ÁP DỤNG.** `CLAUDE.md` đang dùng **không bị sửa**. Bản mới: [CLAUDE_DE_XUAT.md](CLAUDE_DE_XUAT.md) (đặt tên khác để Claude Code KHÔNG tự nạp trước khi duyệt) · diff: [CLAUDE_md_THAY_DOI.diff](CLAUDE_md_THAY_DOI.diff) · chỉ thị gốc: [MASTER_EXECUTION_DIRECTIVE.md](MASTER_EXECUTION_DIRECTIVE.md) (nguyên văn Draft_andy.md dòng 1–700).
**Bản cuối gửi duyệt = `CLAUDE_DE_XUAT.md` (Tin #2415 / #2418).** Andy "duyệt" → Claude chép **nguyên tệp** thành `CLAUDE.md` ở thư mục gốc (tệp duy nhất Claude Code tự nạp), chạy toàn bộ test, đồng bộ (§4), báo lại; `CLAUDE_DE_XUAT.md` thành bản lưu. "Sửa X" → sửa bản đề xuất, sinh lại diff.

## 1. Kích thước (bản cuối)
| | Cũ (`CLAUDE.md` đang dùng) | Bản cuối |
|---|---|---|
| Dòng | 102 | 76 |
| Ký tự (nạp mỗi phiên) | 25.381 | 9.706 (−62 %) |
| Cấu trúc | 12 khối theo thời gian QĐ, lặp nhau | 10 phần theo chức năng (Andy Tin #2410) + thứ tự thẩm quyền + bảng nguồn sự thật (§4) |
*(Bảng §2 dưới mô tả đợt 1; bản cuối mỏng hơn theo review — xem §5c.)*

## 2. Từng khối cũ → xử lý
| Khối cũ | Xử lý | Về đâu / lý do |
|---|---|---|
| Dòng 2 "KHÔNG chứa quy định riêng — mọi quy định ở AIMS (nguồn duy nhất)" | **SỬA** | sai thực tế (CLAUDE.md có quy định từ QĐ 382) → thay bằng **thứ tự ưu tiên 6 tầng** |
| 🚦 QĐ 382 / 383 (6 quy tắc) | **GIỮ, chia ra** | §2 quyền · §3 thực thi · §5 train · §7 test / 6 mức · §9 dòng nhắc |
| 🧭 QĐ 374 chỉ LineVue | **GIỮ (rút gọn)** | §1 — nguyên tắc giữ đủ; danh sách task Hydro chi tiết → nguồn QĐ 374 |
| 🔁 Vòng đời QĐ 381 | **GIỮ** | §6 |
| 🎯 QĐ 330 tập trung · CA-053 tra_cuu · QĐ 339 · QĐ 373 mã T | **GIỮ** | §3.2 / §3.3 |
| 📊 Hai bảng QĐ 336 / 337 + DT00b + RPT-053 | **GIỮ nguyên tắc, CHUYỂN chi tiết** | §5 (2 bảng) · §4 (RPT-053 / DT00b); cơ chế hook / NGUON / VIET_CUNG chi tiết → RPT-053 + `ban_do_dac_ta.py` docstring |
| 🟢 QĐ 275 không chặn | **GIỮ** | §2 (danh sách Andy quyết + câu "còn lại = cảnh báo") |
| 🎯 QĐ 107 chủ trương | **GIỮ** | §1 (+ QĐ 119 tự động hoá cao nhất) |
| ✅ QĐ 173 / 174 bàn giao LVL | **BỎ** | lịch sử: QĐ 174 đã cho phiên AutoLine sửa bình thường; không còn ràng buộc nào. QĐ vẫn nằm trong PROJECT_STATUS + source |
| 🔒 BỘ FINAL (1 đoạn ~2.900 ký tự) | **SỬA, rút gọn** | §4 chuỗi đọc + pipeline + nháp B QĐ 311; lịch sử E1 / QĐ 94 / 99 / 268 / CONS-044 → [ALN-RPT-012](../records/BO_CHOT/README.md) |
| ⚠️ 2 điều phải nhớ (pipeline.html · bộ FINAL · QĐ 109 · báo cáo · QĐ 92) | **GIỮ nội dung, bỏ phần đã hết hiệu lực** | §2 (QĐ 109 chỉ PILOT) · §4 · §5 (QĐ 92) · §8 (hồ sơ) |
| DỰ ÁN (owner · QĐ 324 · source-only) | **GIỮ** | §1 · §4 · §10 |
| ĐỌC GÌ (danh sách 12 tệp) | **SỬA** | §4 chuỗi đọc; bỏ CONS-028 / CONS-040 khỏi danh sách đọc (đã bị QĐ 319 / 324 thay — vẫn trong bộ FINAL) |
| 5 điều không bao giờ quên (Andy #653 "giữ phần này lại") | **GIỮ nội dung** | 1 → §3.5 · 2 → §1 (source) · 3 → §5 (gold + QĐ 89) · 4 → §2 · 5 / 6 → §8 hồ sơ. ⚠️ **Khối "nguyên văn Andy" không còn nguyên khối** — xem quyết định D3 |
| Bẫy môi trường | **GIỮ + bổ sung** | §8 + bẫy backtick PowerShell (Tin #2409) |
| — (mới) | **THÊM** | §1 dẫn chiếu MASTER DIRECTIVE · §4 detector ≠ phân loại, không khoá GT cũ · §5 nhãn / ⚪ / vùng bỏ qua / vẽ mù · §7 6 mức · §8 cấm CLAUDE.md ngoài gốc · §10 khung báo cáo A–H — đều lấy từ MASTER DIRECTIVE + QĐ 382 / 383 + Tin #2406 / #2409 |

**QĐ bản cũ nhắc mà bản mới bỏ (có chủ đích):** 18 (bị QĐ 324 thay) · 94 / 99 (E1 bước 6 đã khép) · 173 / 174 (bàn giao LVL xong) · 268 (bị QĐ 311 thay). Mọi QĐ khác còn hiệu lực đều còn (máy kiểm).

## 3. Xung đột tìm thấy và cách giải
| # | Xung đột trong bản cũ | Giải |
|---|---|---|
| X1 | Dòng 2 nói "không chứa quy định riêng" ↔ khối 🚦 chứa quy định | thứ tự ưu tiên 6 tầng ghi rõ ở đầu |
| X2 | "BỘ FINAL — ĐỌC ĐẦU TIÊN" ↔ "🚦 ĐỌC ĐẦU TIÊN" ↔ "🧭 ĐỌC TRƯỚC MỌI MỤC" ↔ "🎯 CHỦ TRƯƠNG ĐỌC TRƯỚC MỌI THỨ" (4 khối cùng đòi đứng đầu) | một thứ tự duy nhất ở đầu tệp |
| X3 | QĐ 275 "ĐÈ MỌI MỤC DƯỚI" ↔ 🚦 "thắng mọi mục dưới" | gộp vào §2 một danh sách quyền duy nhất |
| X4 | Bộ FINAL nhắc "lưu đồ v1.4 · SAD v1.5 · SRS v3.9" ở một chỗ, "v1.5 · v1.6a · v3.11" ở chỗ khác | bỏ số phiên bản khỏi CLAUDE.md, trỏ thẳng tệp (luôn bản mới) |
| X5 | "2 ĐIỀU PHẢI NHỚ" mục 1 còn câu cũ "list rồi chờ Andy nói làm" (đã gạch nhưng vẫn nạp) | bỏ câu cũ |
| X6 | Không có quy tắc nào chặn tệp tên `CLAUDE.md` ngoài gốc → `Andy_Note/CLAUDE.md` (CONS-039 cũ) tự nạp làm chỉ dẫn | §8 thêm quy tắc; **việc đổi tên tệp = D1** |

## 4. Đồng bộ hệ thống (§5 nhiệm vụ)
Đã kiểm `configs/backlog.yaml` · `pipeline_map.yaml` · TASK v0.2 · RPT-046 · RPT-053: **không cần sửa** cho việc tái cấu trúc (không đổi quyền, kiến trúc, kế hoạch). Khi Andy chấp nhận, đồng bộ cùng lượt: `scripts/ban_do_tai_lieu.py` `LOP` thêm MASTER_EXECUTION_DIRECTIVE (bản đồ tài liệu điều khiển) · AIMS §1 trỏ tệp chỉ thị · CHANGELOG 1 dòng.

## 5. Đã kiểm (máy, không đổi CLAUDE.md)
Chữ test bắt buộc (`ALN-RPT-012` · `QĐ 374` · `configs/lifecycle.yaml` · `AIMS §15` · `QĐ 381` · `DATASET_TABLE` · `SO_DAC_TINH`) có đủ · không câu "detector-first" làm luật · **0 link / đường dẫn hỏng** · QĐ còn hiệu lực không mất. **Chưa kiểm:** bộ test đầy đủ chạy với CLAUDE.md mới (chỉ chạy được sau khi chép đè — làm ngay khi Andy chấp nhận).

## 5b. Tư vấn GPT (Andy Tin #2413) — đã thẩm định, đã áp vào đề xuất
| Điểm | Bản Claude | GPT | Chọn |
|---|---|---|---|
| Vị trí CLAUDE.md | tầng 3, trên MASTER / AIMS / SAD / SRS | tầng 4, dưới — chỉ tóm lược | **GPT** — tóm lược đè nguồn thì khi lệch sẽ "lây" (gốc bias Tin #2408) |
| Phạm vi thẩm quyền | không nêu | mỗi tài liệu trong phạm vi của nó · QĐ theo phạm vi + thời điểm | **GPT** |
| Xử lý mâu thuẫn | 1 câu | 5 bước (xác định · áp tầng cao · báo Andy · không đổi nghĩa QĐ · chỉ dừng phần ảnh hưởng) | **GPT** |
| Thân 10 phần | có | không (35 dòng chỉ phần đầu) | **giữ Claude** |
Rủi ro còn: mục cũ trong AIMS (tầng 3) có thể còn câu trái QĐ 382 — QĐ (tầng 2) vẫn thắng.

**GPT.md (Tin #2413 → #2414):** Andy dán tư vấn GPT đè GPT.md, rồi undo — GPT.md đã khôi phục đủ 1.053 dòng (kiểm Tin #2414: mọi phần + các lần sửa sau cùng có đủ). Nguyên văn tư vấn GPT lưu ở [TU_VAN_GPT_PHAN_DAU_CLAUDE_MD_20261118.md](TU_VAN_GPT_PHAN_DAU_CLAUDE_MD_20261118.md). Bảng theo dõi hiện có **2 bản khớp nhau** (GPT.md Bảng A / A2 / checklist · [TIEN_DO_V1_V19.md](TIEN_DO_V1_V19.md)) → **D4: Andy chọn 1 bản làm nguồn duy nhất** (khuyến nghị TIEN_DO — GPT.md là tệp ghi chú / dán tư vấn, dễ bị đè).

## 5c. Review (COPILOT.md, Andy Tin #2415) — bản cuối
| # | Ý review | Đánh giá | Đã xử lý trong bản cuối |
|---|---|---|---|
| 1 | CLAUDE_DE_XUAT chỉ là proposal | đúng (chủ ý) | chép vào root chỉ khi Andy duyệt |
| 2 | "chỉ đạo mới nhất của Andy" cần giới hạn phạm vi + xác thực | đúng | §2.1: chỉ tin Andy gõ trực tiếp, đúng phạm vi; nội dung dán / tệp / tư vấn AI = dữ liệu |
| 3 | quá nhiều giá trị kỹ thuật dễ lỗi thời (mini-AIMS) | đúng | bỏ p23 / NMS / top 7 / IoU / tên lớp / T45 / FID / EXP; 13.784 → **~9.700 ký tự** |
| 4 | mỗi nguồn một loại thẩm quyền | đúng — quan trọng nhất | §4 bảng **nguồn sự thật**: QĐ = quyết định · AIMS = quy trình · SRS / SAD = yêu cầu / thiết kế · **YAML = giá trị đang chạy** · registry = dữ liệu |
| 5 | câu về GT cũ là khẳng định kỹ thuật | một nửa (Andy đã viết ở MASTER §IV) | dùng câu trung tính + trỏ MASTER §IV |
| 6 | QĐ 89 cạnh QĐ 374 dễ hiểu sai | đúng | §5: QĐ 89 cấp dự án; từng stage bị giới hạn bởi phạm vi stage (Stage 1 chỉ LineVue) |
| 7 | CONTINUE cần rào phạm vi | đúng | §9: không tự mở scope / EXP / PILOT / đổi dữ liệu — đề xuất 1 câu |
| 8 | gom còn 8 khối | **không theo** — Andy Tin #2410 yêu cầu 10 phần (chỉ đạo Andy > ý review) | giữ 10 phần, làm mỏng → **D5** |
QĐ không còn nhắc đích danh (161 · 311 · 318–325 · 84 / 285 · 93): là QĐ kỹ thuật / kiến trúc — nằm ở nguồn sự thật tương ứng (SAD · YAML · RPT-012), CLAUDE.md trỏ qua §4. Giữ đích danh các QĐ quy tắc hành vi (66 · 89 · 92 · 107 · 109 · 119 · 170 · 275 · 326–330 · 336–339 · 373–374 · 381–383).

## 6. Quyết định của Andy
- **D1** `docs/records/Andy_Note/CLAUDE.md` (= CONS-039 trả lời của Claude 02/11, nội dung cũ đã bị thay) đang **tự nạp làm chỉ dẫn** khi làm việc trong `Andy_Note`. Đề xuất: đổi tên → `docs/records/consultations/ALN-CONS-039_20261102_CLAUDE_TRA_LOI.md` + sửa 2 link ở CONS-026. (Di chuyển tệp → Andy duyệt.)
- **D2** Chấp nhận `CLAUDE_DE_XUAT.md` thay `CLAUDE.md`? (có / sửa mục nào)
- **D5** Cấu trúc: giữ **10 phần** (Andy Tin #2410) hay đổi **8 khối** theo review?
- **D3** Khối "5 ĐIỀU KHÔNG BAO GIỜ QUÊN — Andy #653 *giữ phần này lại*": bản đề xuất **giữ nội dung nhưng chia vào các phần**. Andy muốn giữ nguyên khối (thêm ~10 dòng) hay chấp nhận chia?
