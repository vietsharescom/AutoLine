# ALN-CONS-019 — Tổng hợp tư vấn: Copilot + Grok + GPT phản biện FID-006 v0.2 + đối chiếu FID-003 v1.0, FID-005 v1.0
ID: ALN-CONS-019 | Version: v1.0 | Status: DONE | Date: 2026-10-30
Loại: TỔNG HỢP TƯ VẤN
Liên quan: ALN-FID-006 v0.2 DRAFT · FID-003 v1.0 · FID-005 v1.0 · FID-013 · RPT-007 (trạng thái 4 tầng) · `src/autoline/leak_guard.py`
Nguồn tư vấn: Copilot · Grok · GPT — nguyên văn ở `ALN-CONS-019/` (không sửa). GPT đọc bản v0.2, chưa thấy v0.3.
Dự án: AutoLine (project_id: autoline)

## 1. Nguồn tư vấn
| Nguồn | Tệp nguyên văn (byte, sha256) | Trả lời cho câu hỏi nào (phiếu ALN-CONS-… / Andy tự hỏi: "…") | Ngày |
|---|---|---|---|
| Copilot | [copilot_fid006.md](ALN-CONS-019/copilot_fid006.md), 5.229 byte, `59bc20ff…` | không có phiếu; Andy gửi FID-006 v0.2. Andy Tin #487 "phải trình fid 06 luôn. vì fid 06 liên quan 03" | 2026-10-30 |
| Grok | [grok_fid006.md](ALN-CONS-019/grok_fid006.md), 6.835 byte, `09fc989b…` | như trên | 2026-10-30 |
| GPT | [gpt_fid006.md](ALN-CONS-019/gpt_fid006.md), 48.568 byte, `ae70120c…` | không có phiếu; Andy Tin #489 "phản biện gpt rất giá trị" | 2026-10-30 |

## 2. Phân tích từng báo cáo
Cả hai không đọc code; đều đề nghị duyệt gần nguyên trạng.

### 2.1 Copilot, theo dòng tệp nguyên văn
| Dòng | Copilot nói | Claude kiểm chứng | Kết luận |
|---|---|---|---|
| 28–40 | Điểm 10 / 9,5 / 10 / 10, APPROVE | Không thang, không căn cứ | Bỏ qua điểm |
| 43–86 | `GatePass` là đường duy nhất vào train; nhờ đó chặn R20, R23, R31 | Đúng cho R20, R31. **R23** (model nhiễm chấm gold) chặn ở `score_gold` (G5), không ở `GatePass` | Nhận, sửa phạm vi |
| 88–168 | H1, H2, H3 là lỗ thật; H3 nguy hiểm nhất với Hydro | **V0** `leak_guard._root` (dòng 105–116): dừng ở bản ghi không có `parent_image_id` rồi tin `source_video` của nó → H1 đúng | Nhận |
| 170–208 | L14, L15 hay nhất | Đúng | Nhận |
| 210–244 | **L17**: ảnh gold lưu lại nén khác → sha khác, pixel gần giống | Đúng là lỗ, đã ghi ở §6 rủi ro 5 FID-006. **Không chặn được** khi FID-013 cấm dựa vào băm cảm nhận toàn khung (FID-005 MF: `near_duplicates` chỉ ghi). Canary phải đỏ thì không viết được | **Nhận dạng giới hạn**: L17 là test ghi nhận "hiện LỌT" (xfail chặt), đổi khi có cách chặn R08 |
| 246–282 | `IsolationError` ST1–ST3; G3 gold từ nháp | Đúng | Nhận |
| 284–305 | Đổi `IMPLEMENTED_WIRED_GATE` thành thang DESIGNED → IMPLEMENTED → WIRED → ENFORCED → VERIFIED | **Đúng là trạng thái tự đặt.** Thang đã duyệt ở RPT-007 (QĐ 27, 30): DECIDED · SIMULATED · IMPLEMENTED_UNWIRED · ENFORCED · VERIFIED. Thêm tầng mới = sửa RPT-007 đã duyệt | **Nhận ý, dùng thang có sẵn**: sau FID-006 là `IMPLEMENTED_UNWIRED` + ghi "đã nối `train_gate`, chờ code train" |
| 307–350 | FID-003 tạo dòng dõi, FID-006 thực thi; FID-003 phải ghi `parent_image_id`, `transformation`, sha | **Đúng và chưa khớp:** FID-003 §3.5 không có trường `transformation`; FID-006 §3.3 chỉ nêu 3 trường. Xem §2.3 | Nhận |
| 352–407 | "chain of custody"; duyệt + L17 | Khung nhìn đúng | Ghi nhận |

### 2.2 Grok, theo dòng tệp nguyên văn
| Dòng | Grok nói | Claude kiểm chứng | Kết luận |
|---|---|---|---|
| 1–11 | Điểm tốt: H1–H3, `GatePass`, không cờ bỏ qua, trạng thái trung thực; thận trọng: nặng, gold LineVue chưa có, băm lại tốn, người viết test = người viết code | Đúng. Người viết test = người viết code đã có QĐ 42 | Nhận |
| 12–24 | Duyệt 4 quyết định cốt lõi | Khớp | Nhận |
| 29–31 | L14 chỉ bắt cùng pixel → ghi rõ giới hạn | Trùng Copilot L17 | Nhận như trên |
| 31 | Thiếu canary "dẫn xuất của dẫn xuất khai sai `transformation` hoặc mất parent giữa chuỗi" | Mất parent giữa chuỗi: **đã có** L5, L6. **Khai sai / thiếu `transformation`: chưa có** | Nhận phần sau (L19) |
| 32 | PJ1, SM1, SM2, D1, D2 cơ bản; phải chắc gọi đúng đường guard | Đúng; xem §2.3 về `score_mask` | Nhận |
| 35, 84–88 | Ưu tiên L1–L16 + F1 + W1–W3 trước; thứ tự H1–H3 → `train_gate` → `store` / `gold` → còn lại | Hợp lý, khớp test-first | **Nhận**: thứ tự làm |
| 75 | Bảng rủi ro: đường train vòng Rất cao · H1 / H2 Cao · canary yếu Cao | Khớp | Nhận |
| 82 | Băm lại chậm: sau này cache sha + mtime / size, **không bỏ kiểm nội dung** | Đúng; chưa đo thời gian | Nhận: đo ở T7 |
| 89–92 | Nguyên tắc cứng: chỉ qua `GatePass`; thiếu parent = INCONCLUSIVE; report ghi cả khi chặn | Đã có (§3.3, L5, W5) | Đã có |

### 2.3 Đối chiếu FID-006 với FID-003 v1.0 + FID-005 v1.0 (Claude, Andy Tin #487)
| # | Chỗ lệch | Bằng chứng | Sửa |
|---|---|---|---|
| X1 | **Fold Hydro không đi theo dòng dõi.** FID-003 bắt mọi ảnh Hydro train là dẫn xuất (tô nền). F1 / F2 chỉ kiểm "ảnh fold chấm / khung `drop`" — nếu `check_fold` đọc khung của **bản ghi dẫn xuất** thay vì **ảnh gốc** thì mọi ảnh dẫn xuất đều lọt | FID-003 §3.5 "Train chính thức: chỉ ảnh dẫn xuất PASS"; FID-006 §3.2 H3, F1, F2 | `check_fold` đi qua `_root` như R20; canary **F7** (dẫn xuất của khung fold chấm → R01) · **F8** (dẫn xuất của khung `drop` → R05) |
| X2 | **Ảnh dẫn xuất REVIEW / FAIL không bị cổng chặn.** FID-003 T8: "0 ảnh REVIEW / FAIL trong manifest train"; FID-006 không có kiểm `status` | FID-003 §3.4, §4 T8, §5 N8 | `train_gate` kiểm `status == PASS` cho mọi bản ghi dẫn xuất; canary **L18** |
| X3 | **Trường dòng dõi chưa thống nhất.** FID-006 §3.3: `parent_image_id`, `transformation`, `sha256`. FID-003 §3.5: 14 trường, không có `transformation` (có `normalize_version`, `processor_config_hash`, `mask_sha256`…) | hai FID | Một schema dẫn xuất chung: 14 trường FID-003 + `transformation` = (`normalize_version`, `processor_config_hash`); `train_gate` từ chối khi thiếu trường bắt buộc; canary **L19** (thiếu / sai `transformation`) |
| X4 | **H2 trùng với FID-005.** FID-005 `provenance` tầng `LINEAGE_VERIFIED` (hash khai ↔ tệp thật) và MF9 (ghi `development` nhưng thuộc gold) | FID-005 v1.0 §3.3, §5 | `train_gate` **gọi** `provenance.verify_lineage` + `manifest` của FID-005, không viết lần hai |
| X5 | **`score_mask` dùng "score mới"** nhưng FID-000 chỉ có box (§2, mask để sau); `score` FID-005 không có mask | FID-000 §2 | **Hoãn `score_mask`** tới khi có đầu ra mask (giảm phạm vi, Grok dòng 8) |
| X6 | **Trạng thái tự đặt** `IMPLEMENTED_WIRED_GATE` | RPT-007 thang 4 tầng | Dùng `IMPLEMENTED_UNWIRED` + ghi chú (Copilot 284–305) |
| X7 | **Phụ thuộc ghi "FID-005 xong trước (`score`, `masks`, `manifest`, `provenance`)"** — FID-005 nay 2 đợt | FID-005 v1.0 §2 | FID-006 cần **đợt 3a-2** (`manifest`, `provenance`) xong trước; `score` chỉ cho `gold.read_for_scoring` |

### 2.4 GPT, theo dòng tệp nguyên văn
Bài sâu nhất (APPROVE WITH REQUIRED CHANGES, 12 P0). GPT thấy được cả X1 (fold theo dẫn xuất, dòng 146–159) mà Copilot, Grok bỏ sót. GPT đọc FID-005 bản v0.2 (nay v1.0 APPROVED).

| Dòng | GPT nói | Claude kiểm chứng | Kết luận |
|---|---|---|---|
| 17–55 | Tách trách nhiệm 6 thành phần; `GatePass` là giấy phép có điều kiện, gắn manifest / split / fold / checkpoint / cấu hình | Đúng | Nhận |
| 58–103 | **P0-1** chỉ đòi có parent chưa đủ: child có thể khai parent sạch giả; xác minh cạnh bằng nội dung; nhiều parent phải kiểm hết | **Đúng, lỗ thật:** `_root` chỉ kiểm parent **tồn tại**. FID-003 T7 đã đòi "dựng lại từ gốc + mask ra đúng `output_sha256`" → dùng chính phép dựng lại để **xác minh từng cạnh**. Nhiều parent: FID-003 chỉ tô nền, 1 parent | **Nhận**: cạnh được xác minh bằng dựng lại; schema chỉ cho **1 parent**, khai nhiều → từ chối |
| 104–123 | **P0-2** 3 tầng: sha tệp · sha pixel · dòng dõi; "không trùng hash ≠ không phải dẫn xuất gold" | `leak_guard` đã có sha tệp + `canonical_pixel_sha256` (dòng 160, 209–213). Crop / resize bắt bằng dòng dõi | Nhận; trùng L17 |
| 124–159 | **P0-3** fold kiểm theo ID / hash thực, kể cả dẫn xuất; fold phải có trong tệp khoá | Trùng X1 (F7, F8) | Nhận |
| 160–191 | **P0-4** `GatePass` là lớp Python, ai cũng tạo được → vé giả; phải không tự tạo được, không sửa, không dùng lại sai ngữ cảnh | **Đúng.** Cách không cần mật mã: `train_gate` lưu sổ vé đã cấp (`StateLog`); code train gọi `train_gate.redeem(pass)` đối chiếu sổ + hash nội dung, không tin đối tượng | **Nhận** |
| 192–219 | **P0-5** lập danh mục mọi điểm vào (CLI, API, resume, cache, prep, export, notebook) + mutation từng điểm | Đúng. Nhiều điểm chưa có code (train, resume, cache ở 3d). `guard_points.yaml` đã là danh mục | **Nhận**: danh mục đủ, điểm chưa có code ghi "chưa có", điểm mới bắt buộc đăng ký |
| 220–255 | **P0-6** đọc gold theo **chiến dịch** đã khoá (checkpoint, prompt, cấu hình, gold hash); log ghi trước khi trả dữ liệu; log có thể bị xoá cả tệp | Đúng cho **holdout khách** (CS-009). Hydro k-fold đọc nhiều lần là bình thường (QĐ 15, 26) | Nhận cho holdout khách |
| 256–285 | **P0-7** `freeze` khoá cả ảnh + nhãn + taxonomy + chính sách vẽ + ánh xạ lớp + `muc` + dòng dõi; nguồn nhãn 5 loại thay cờ `gold_assisted` | Đúng; khớp FID-007 (taxonomy hash) | Nhận |
| 286–305 | **P0-8** `score_mask` / GOLD không dùng chọn ngưỡng, tiền xử lý, prompt…; `decide` không hợp thức hoá vi phạm | `score_mask` đã hoãn (v0.3). Phần chọn trên gold đã có R26 `check_selection` | Nhận nguyên tắc cho `score_gold` |
| 309–337 | **P0-9 TOCTOU**: băm lúc cấp vé, tệp đổi trước khi train đọc | **Đúng, v0.3 chưa xử lý.** Sao chụp toàn bộ 13 GB Hydro mỗi lần train đắt. Cách rẻ: **băm khi đọc** — bộ nạp dữ liệu băm đúng bytes đọc vào rồi so sổ vé trước khi giải mã | **Nhận**, cách băm khi đọc + chặn liên kết thoát vùng |
| 338–363 | **P0-10** công bố mô hình đe doạ: Python guard chống nhầm lẫn / cấu hình sai, không chống script cố ý cùng quyền HĐH | **Đúng, phải ghi thẳng.** ACL Windows là việc môi trường | **Nhận ghi giới hạn**; ACL = câu hỏi Andy |
| 364–387 | **P0-11** "đọc lần 2" khi crash giữa chừng; hỏi Andy: một lần theo ảnh / tập / chiến dịch | Đúng, câu hỏi thật | **Câu hỏi Andy** (khuyến nghị: 1 chiến dịch, mỗi ảnh giải phóng 1 lần, crash → INTERRUPTED, chiến dịch mới cần Andy) |
| 388–410 | **P0-12** `store` chống thoát vùng: `..`, symlink, **junction Windows**, hard link | Đúng; máy Andy là Windows | Nhận |
| 413–428 | `project` kiểm thêm taxonomy / policy version, đường dẫn ngoài root | Rẻ | Nhận |
| 429–453 | `StateLog` chuỗi hash chỉ là **phát hiện sửa** (tamper-evident), không chống sửa | Đúng | Nhận câu chữ + canary xoá / đảo / quay lui |
| 465–488 | Nhiễm checkpoint 4 loại (dữ liệu train · chọn model · chỉnh prompt / ngưỡng · không rõ) | Đã có: `model_status` (CONTAMINATED / UNKNOWN_PROVENANCE) + R26 `check_selection` | Nhận ghép tên, không viết lại |
| 489–500 | `split_audit` không chép dHash nhưng vẫn kiểm trùng sha / pixel | Đã có R21 `check_cross_video` | Đã có |
| 532–543 | Tách 3 loại test: chặn đúng · cho qua đúng · mutation; mỗi canary ghi guard / trạng thái / đối tượng / đích mutation | Rẻ, rõ | Nhận |
| 596–607 | T2: lỗi nội bộ không được quy thành R20 → `FAILED_INTERNAL` | Đúng | Nhận |
| 608–620 | T3 thêm đối chứng; "không phát hiện vi phạm ≠ có bằng chứng được dùng" | Đúng | Nhận |
| 634–663 | **T5 sai số liệu:** "7.039 ảnh LineVue" | **Đúng một nửa:** V0 FID-013 §4 mục 3: 7.039 = **2.241 LineVue + 4.798 Hydro** → FID-006 ghi "LineVue" là **sai** (lỗi Claude). **GPT sai** khi nghi 39 cách ly chỉ vì đuôi tệp: RPT-007 R18 (V0) 39 PNG = 39 khác cỡ = 39 `old_defect_folder`, cách ly theo QĐ 30 | Nhận sửa T5 tách T5a–g |
| 669–688 | FID-005 chưa khoá nên FID-006 chưa được dựa vào | Đã cũ: FID-005 v1.0 APPROVED (QĐ 44). Ý thống nhất schema giữ | Nhận phần schema |
| 690–730 | Thang trạng thái mới; điều kiện ENFORCED riêng R20, R23, R27 | Thang: như Copilot, dùng thang RPT-007. Điều kiện riêng: đúng, bổ sung 6 điều FID-013 | Nhận điều kiện riêng |

### 2.5 GPT kiểm chéo FID-003 v1.1 với FID-005 / FID-006 (Andy Tin #511, #513, [gpt_fid003_v11_crosscheck.md](ALN-CONS-019/gpt_fid003_v11_crosscheck.md), 35.412 byte, `e9b1153e…`)
Verdict: "REVISE BEFORE IMPLEMENTATION — approve the direction, not the implementation contract". GPT đọc FID-005 bản v1.0 (nay v1.3).

| Dòng | GPT nói | Claude kiểm chứng (đọc FID-003 v1.1 toàn văn) | Kết luận |
|---|---|---|---|
| 12–43 | **P0-1** "thành phần lớn nhất = `M_core`" làm mất sợi đứt / tách xa | **Đúng, lỗ thật:** §3.2 bước 2 chỉ nhận thành phần **sát** `M_core` làm `M_ext`; thành phần không sát, không phải thước **không có chỗ** → thực chất thành nền. Trái mục tiêu Andy Tin #451 | Nhận: phần còn lại → `U` giữ; N24 |
| 44–65 | **P0-2** luật màu xanh có thể xoá thông tin thật; vùng xanh sát sợi, lỗi **hoặc box nhãn** → `U` / REVIEW | Đúng phần sợi / `U`. **Không nhận "sát box nhãn"**: dùng box gold để quyết vùng giữ = xử lý khác nhau giữa ảnh có lỗi và không lỗi → tín hiệu rò nhãn, trái QĐ 32 (cùng cách xử lý mọi ảnh). Box chỉ dùng để kiểm (T2) | Nhận một phần; thêm N25, N36 |
| 66–87 | **P0-3** T2a–c không bắt box giữ 95 % mà phần lỗi bị tô → T2d xem mọi box giao `BG` | Đúng: T2c chỉ xem < 50 % và mẫu 50–90 % | Nhận: T2d, N26 |
| 88–116 | **P0-4** loại REVIEW / FAIL có thể bỏ đúng ca khó → báo cáo loại trừ; cặp bị loại hết → Andy quyết | Đúng, chưa có | Nhận: báo cáo + T9 |
| 122–140 | **P0-5** mask là đầu vào nhưng không có trong đồ thị dòng dõi | Đúng | Nhận: `mask_source_image_id = parent`, N27 |
| 141–168 | **P0-6** "cùng từng byte" cần hợp đồng ghi tệp (encoder, chunk, metadata, nén); chỉ hứa trong môi trường khoá | Đúng; khớp tệp khoá FID-005 v1.3 | Nhận: `serialization_contract`, N28, N29 |
| 169–188 | **P0-7** `transformation` là tên ghép, cần danh mục bất biến, FID-006 dựng lại theo nội dung | Đúng | Nhận: `configs/transformations.yaml`, N35 |
| 189–203 | **P0-8** vai trò dẫn xuất do FID-006 tính lại, không tin trường ghi sẵn | Khớp FID-006 H3 / F7 | Nhận: ghi rõ, N31, N32 |
| 204–227 | **P0-9** "tạo mask gold LineVue cho chấm" chưa gắn chiến dịch FID-006; tách đường gold chấm khỏi đường LineVue train | **Đúng:** §3.2 v1.1 vừa nói LineVue làm sau, vừa cho tạo mask gold | Nhận: 2 đường tách riêng |
| 240–253 | Đặt tên hash mới (`source_file_sha256`…) | Ý đúng; tên **đã khoá ở FID-005 v1.3** (`source_sha256` = byte tệp parent) — dùng tên đó, thêm `output_image_content_id` | Nhận ý, giữ tên FID-005 |
| 254–265 | Liên kết nhãn qua dẫn xuất; `box_transform` kiểm bằng dữ liệu | Đúng | Nhận: `annotation_ref` |
| 266–277 | `prep` không có nhánh "mask lỗi dùng ảnh gốc"; thiếu `status` → từ chối | Khớp FID-005 PR2 / PR5 | Nhận: thiếu `status` = FAIL, N37 |
| 291–304 | Điểm vào tạo dẫn xuất phải là API / CLI thật + mutation; ghi thẳng `data/derived` | Đúng | Nhận: N33; FID-006 W15 |
| 319–326 | 3 trạng thái dẫn xuất gold: `DERIVED_GOLD` · `SCORING_AUTHORIZED` · `TRAIN_BLOCKED`; PASS ≠ quyền dùng | Đúng ý; không cần trạng thái mới — FID-006 tính từ tổ tiên + chiến dịch | Nhận ý, ghi "PASS không cấp quyền" |
| 365 | N18: 2 ảnh gốc trùng pixel → dựng lại vẫn khớp, không chứng minh đúng parent | **Đúng.** Bù: parent xác minh bằng ID + `source_sha256` của chính tệp; trùng nội dung giữa 2 video đã bị R21 `check_cross_video` chặn | Nhận, ghi rõ |
| 384–399 | EXP §3.6 so sánh công bằng; ghép cặp theo cụm; RAW không trộn | Đúng | Nhận |
| 400–452 | Làm ngay / chưa train / không tuyên bố; thứ tự làm | Khớp | Nhận |

### 2.6 GPT kiểm chéo FID-006 v0.4 với FID-003 / FID-005 (Andy Tin #517, [gpt_fid006_v04_crosscheck.md](ALN-CONS-019/gpt_fid006_v04_crosscheck.md), 29.949 byte, `68173a5b…`)
Verdict "REVISE BEFORE IMPLEMENTATION". GPT đọc v0.4 (trước v0.5) và FID-005 v1.2 (nay v1.3). Bảng từng ý → chỗ sửa: **FID-006 v0.6 §6** (đặt trong FID theo Andy Tin #515). Tóm tắt kiểm:
- **Đúng, chưa có ở v0.5:** vé không đủ ngữ cảnh + chưa rõ phạm vi dùng một lần (P0-4, P0-5) · H3 không bắt ảnh fold chấm chép đổi tên (P0-6) · `human_created` thiếu bằng chứng tối thiểu (P0-7) · chiến dịch chưa gắn checkpoint thật được nạp (P0-8) · thiếu một hàm duy nhất tính vai trò (P0-10) · FID-003 DRAFT → không code cứng (P0-12) · `LINEAGE_VERIFIED` ≠ được train (P0-3) · `verify_edge` thiếu kết quả rõ (P0-2) · bộ nạp có thể băm rồi mở lại đường dẫn (P1-5, W21) · thứ tự: `StateLog` phải có trước vé (P1-16).
- **Lỗi Claude v0.4 GPT bắt:** P4, P5 xếp vào "đối chứng PASS" dù kết quả là từ chối · L17 vừa xfail vừa nằm trong T2 "100 %".
- **Đã sửa ở v0.5 trước khi GPT đọc:** L23 "JPEG không mất" · tên hash · `mask_source_image_id` · PASS ≠ quyền · vai trò tính lại.
- **Giữ tên hash FID-005 v1.3** thay bộ tên GPT đề xuất (một nguồn tên).

## 3. So sánh các báo cáo
| Chủ đề | Copilot | Grok | GPT | Claude kiểm chứng | Kết luận |
|---|---|---|---|---|---|
| Duyệt v0.2 | gần nguyên trạng | hướng đúng | chưa, 12 P0 | 7 chỗ lệch + 4 lỗ GPT thấy | Sửa v0.4 |
| `GatePass` | duyệt | duyệt | **vé giả được** | đúng | sổ vé + `redeem` |
| H1 dòng dõi | duyệt | duyệt | **parent khai giả** | `_root` chỉ kiểm tồn tại | xác minh cạnh bằng dựng lại |
| TOCTOU | — | — | **có** | v0.3 chưa xử lý | băm khi đọc |
| Mô hình đe doạ | — | — | phải ghi | đúng | ghi giới hạn; ACL hỏi Andy |
| Fold theo dòng dõi | — | — | có | Claude thấy cùng lúc | F7, F8 |
| Dẫn xuất REVIEW / FAIL | — | — | — | Claude | L18 |
| T5 số liệu | — | — | "7.039 LineVue" sai | đúng; 39 ảnh GPT đoán sai | T5a–g |
| Ảnh nén lại | canary L17 | giới hạn | 3 tầng hash | không chặn được | L17 ghi nhận |
| Trạng thái | thang mới | — | thang mới | thang RPT-007 | giữ thang |

## 4. Phương án tốt nhất + kế hoạch thử nghiệm đề xuất
**FID-006 v0.3:** (1) `check_fold` theo ảnh gốc qua `_root`, F7, F8 · (2) `train_gate` chặn dẫn xuất không PASS, L18 · (3) schema dẫn xuất chung với FID-003, L19 · (4) gọi `provenance` / `manifest` FID-005, không viết lại · (5) hoãn `score_mask` · (6) trạng thái theo thang RPT-007 · (7) phụ thuộc đợt 3a-2 · (8) L17 test ghi nhận giới hạn · (9) thứ tự làm theo Grok · (10) T7 đo thời gian băm lại trên dữ liệu thật. Không cần EXP.

**Thêm từ GPT (v0.4):** (11) xác minh từng cạnh dòng dõi bằng dựng lại (FID-003 T7), 1 parent · (12) sổ vé `GatePass` + `redeem` · (13) băm khi đọc chống TOCTOU, chặn symlink / junction · (14) danh mục điểm vào đủ, điểm mới bắt buộc đăng ký, mutation từng điểm · (15) chiến dịch gold cho holdout khách, log ghi trước khi trả dữ liệu · (16) `freeze` khoá cả nhãn + ngữ nghĩa, nguồn nhãn 5 loại · (17) mô hình đe doạ ghi thẳng · (18) `store` chống thoát vùng Windows · (19) `StateLog` = phát hiện sửa, canary xoá / đảo / quay lui · (20) T2 `FAILED_INTERNAL`, T3 thêm đối chứng, T5 tách a–g · (21) điều kiện ENFORCED riêng R20, R23, R27.

**Andy cần quyết:** (1) quy tắc đọc một lần holdout khách: khuyến nghị **1 chiến dịch, mỗi ảnh giải phóng 1 lần, crash → INTERRUPTED, chiến dịch mới cần Andy** · (2) ACL Windows cho thư mục gold: khuyến nghị **chưa làm, ghi giới hạn** (mô hình đe doạ = nhầm lẫn / cấu hình sai) · (3) duyệt FID-006 v0.4.

## 5. Không nhận — vì sao (để lần sau không hỏi lại)
- Điểm 10 / 9,5 / 10 / 10 (Copilot): không thang.
- Thang trạng thái mới (Copilot): thang RPT-007 đã duyệt, đổi phải sửa RPT-007.
- L17 là canary phải đỏ: chưa có cách chặn ảnh nén lại khi FID-013 cấm dựa vào băm cảm nhận toàn khung.
- "`GatePass` chặn R23" (Copilot): R23 chặn ở `score_gold`.
- Thang trạng thái mới (GPT): như Copilot.
- Sao chụp toàn bộ dữ liệu mỗi lần train (GPT P0-9 ưu tiên): đắt (Hydro 13 GB); băm khi đọc đạt cùng mục đích.
- Nghi 39 ảnh cách ly do đuôi tệp (GPT): V0 là 39 `old_defect_folder`, cách ly theo QĐ 30.
- "FID-005 chưa khoá" (GPT): đã APPROVED (QĐ 44).
- Đọc gold Hydro một lần: Hydro k-fold đọc nhiều lần là thiết kế (QĐ 15, 26); đọc một lần chỉ cho holdout khách.

## 6. Việc tiếp theo
Sửa FID-006 v0.3 theo §4 → Andy duyệt → code sau FID-005 đợt 3a-2.

## 7. Lịch sử
| Version | Date | Thay đổi |
|---|---|---|
| v0.1 | 2026-10-30 | Tạo (Andy Tin #487): Copilot + Grok + đối chiếu FID-003 v1.0, FID-005 v1.0 |
| v0.2 | 2026-10-30 | Thêm GPT (Andy Tin #489): parent khai giả · vé giả · TOCTOU · mô hình đe doạ · T5 "7.039 LineVue" sai · 2 câu hỏi Andy |
| v0.3 | 2026-10-30 | Thêm GPT kiểm chéo FID-003 v1.1 (§2.5, Andy Tin #511, #513) → FID-003 v1.2, FID-006 v0.5 |
| v0.4 | 2026-10-30 | Thêm GPT kiểm chéo FID-006 v0.4 (§2.6, Andy Tin #517) → FID-006 v0.6 |
| v1.0 | 2026-10-30 | DONE: FID-003 v1.2 (QĐ 48) + FID-006 v1.0 (QĐ 49) APPROVED, Andy Tin #523 |
