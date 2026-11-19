# ALN-RPT-056 — Tư vấn kiến trúc quản trị và kiểm soát AI (Claude Code) cho AutoLine
ID: ALN-RPT-056 | Version: v0.4 | Status: APPROVED (kiến trúc, QĐ 390) — GĐ 1 QĐ 392 · GĐ 4 QĐ 393 · GĐ 2–3 QĐ 394 đã làm · §J đối chiếu hệ thống cũ ↔ mới (Tin #2571) | Date: 2026-11-19
Truy vết: SRS-NFR-003 (LVL chỉ đọc — §J dòng 4) · SRS-NFR-008 (vòng đời — §J dòng 13) · AIMS §8 K1–K5 · QĐ 389 · 390 · 391 · 392 · 393 · 394 · ALN-361 · ALN-367 · ALN-369 · ALN-370 · ALN-371
Trạng thái cũ (v0.3): Version: v0.3 | Status: **APPROVED (kiến trúc) — [QĐ 390](../../source/20261119_andy_aln_qd390_duyet_kien_truc_quan_tri_rpt056.md), Andy Tin #2554 "1 ok"** · triển khai từng giai đoạn chờ duyệt riêng · quyết định 2–4 còn chờ | Date: 2026-11-19
v0.3 (Andy Tin #2551 / #2552 "bổ sung"): lồng tầng G vào thân báo cáo (§0 · §D · §F.3 · §F.4 · §G) · thêm **§I ba nguồn sai lệch tự phát hiện** (Claude · dữ liệu đầu vào · cơ chế quản trị — nguyên tắc Andy Tin #2550) · kiểm dòng nhắc "[Đang chờ Andy …]" = đúng.
v0.2 (Andy Tin #2547): tích hợp ALN-361 → thêm **§H tầng G** + dòng G ở §C. *(Đính chính: dòng v0.2 trước đây ghi "sửa §C · §D · §F · §G" — thực tế v0.2 chỉ sửa §C; §D · §F · §G sửa ở v0.3.)* ALN-361 đã áp theo QĐ 389 (Tin #2546) trước yêu cầu này — §H.1 rà lại cả phần đã áp.
Yêu cầu: Andy Tin #2541 / #2542 — nguyên tắc **"AI suy luận, máy kiểm soát, bằng chứng xác minh, con người quyết định"**; chỉ khảo sát · phân tích · tư vấn; **không đổi code, không đổi quy định**.
Phạm vi khảo sát (đã kiểm thật 19/11): `.claude/settings.json` · `~/.claude/settings.json` · `.git/hooks` · `.claude/commands/` · memory (37 tệp) · `scripts/` (86 .py) · `tests/` (108 tệp, 1.589 test) · AIMS v2.26 (674 dòng) · CLAUDE.md (86 dòng) · 385 QĐ nguyên văn · tình huống khảo sát xước (Tin #2504–#2540).
**Kết quả cũ đã tra:** AIMS §8 (K1–K5, thẻ nhắc) · CA-052 / 053 / 055 / **056** (thiên về kiểm chứng) · ALN-361 "điều trị bias tầng chỉ dẫn" (Tin #2408, Waiting Andy: 5 memory · check_docs 5.965 cảnh báo cũ · hook sinh tài liệu) · CONS-078 · RPT-055.
Ký hiệu: **V0** đã kiểm trên máy · **V3** đề xuất / suy luận, chưa kiểm.

---

## 0. ĐỌC NHANH
1. **Hiện trạng: phần lớn kiểm soát là CHỮ để AI đọc, không phải MÁY ép.** Máy hiện chỉ *nhắc* (hook mỗi tin) và *báo* (test khi có người chạy). **Không có cơ chế nào chặn được hành động** (V0): không git hook · không hook PreToolUse · cài đặt toàn cục cho phép sẵn `git commit*` và `python:*`.
2. **AIMS ghi có điều thực tế không có** (V0): §8.3 K3 "hook chặn ghi ngoài dự án" — không tồn tại hook nào như vậy. Đây là ví dụ đúng loại rủi ro Andy nêu: tuyên bố khả năng cưỡng chế khi thực tế không có.
3. **Nguyên nhân gốc lỗi khảo sát xước** không phải thiếu quy định (AIMS đã có §13.2 D6, CA-052, CA-053) mà là: (a) điểm dừng tìm kiếm do AI phán đoán; (b) không có máy đo độ phủ nguồn; (c) không có công cụ quan hệ code; (d) quy định không gắn với bộ kiểm.
4. **Đề xuất:** 6 tầng A–F **+ tầng G cắt ngang (quản trị chỉ dẫn & bias, v0.2)** + một **Sổ quy tắc máy đọc** (`quy_tac.yaml`): mỗi quy tắc khai báo *ai thực thi* (AI · code · hook · test · Andy) và *bằng chứng thực thi*; test đỏ khi quy tắc khai "máy ép" mà không có bộ kiểm thật → chấm dứt kiểu "thêm một dòng quy định mỗi lần lỗi".
5. **6 Quality Gate** tách rõ: hoàn thành quy trình ≠ phủ nguồn ≠ đủ bằng chứng ≠ **đúng kỹ thuật** ≠ đủ test ≠ sẵn sàng phát hành. Máy kiểm được G1–G3, G5 phần lớn; **G4 (đúng kỹ thuật) máy không chứng minh được** — cần GT độc lập + Andy.
6. **Lộ trình 4 giai đoạn, 0 USD**, không thêm model / thư viện / dịch vụ. Giai đoạn 1 (chặn hành động K4 + nhắc đúng; nhật ký đọc chuyển sang GĐ 2 theo §F.4) có giá trị cao nhất, chi phí thấp nhất.
7. **(v0.2) Bias hai chiều cùng một gốc — chỉ dẫn.** 18/11 thiên kiểm chứng (CA-056) ↔ 19/11 kết luận sớm (CA-057): cả hai do *cái gì được nạp vào ngữ cảnh, nhấn mạnh bao nhiêu lần, có đúng không*. Đo thật: ~31.000 ký tự tự nạp mỗi đầu phiên + ~870 ký tự mỗi tin · "commit" lặp 12 lần, "gold" 12 lần · **dòng nhắc "[Hàng đợi phiên] trống" SAI ở mọi tin hôm nay** (có 18 việc; lỗi regex `session_digest.queue`). → thêm **tầng G** quản trị chỉ dẫn + kiểm toán bias **hai chiều**; chính bộ kiểm soát mới cũng phải có đối trọng (§H.7).
8. **(v0.3) Nguyên tắc Andy Tin #2550:** không chỉ bắt Claude làm đúng quy trình, mà hệ thống phải **tự phát hiện khi một trong ba nguồn đang tạo sai lệch — (1) chính Claude · (2) dữ liệu đầu vào · (3) cơ chế quản trị** (§I). Bằng chứng cả ba đã xảy ra trong phiên 65: Claude đi tắt (CA-057) · dữ liệu lệch / tự chứng (anomaly 323 / 327 ở cáp A, GT lớp máy gọi, GE20 là ống kim loại) · cơ chế nhắc sai (dòng hàng đợi) + AIMS ghi hook không tồn tại.

---

## A. HIỆN TRẠNG (Phần 1)

### A.1 Kiểm kê 11 thành phần
Mức bắt buộc: **Cưỡng chế** = chặn được hành động · **Phát hiện** = báo sau / khi chạy · **Nhắc** = đưa chữ vào ngữ cảnh · **Tự giác** = phụ thuộc AI đọc và làm theo.

| # | Thành phần | Chức năng | Phạm vi | Khi hoạt động | Mức bắt buộc | Kiểm soát được | KHÔNG kiểm soát được | Nguy cơ |
|---|---|---|---|---|---|---|---|---|
| 1 | **Claude model** | Hiểu, suy luận, viết code, quyết "đủ chưa" | Mọi việc | Mỗi lượt | — | Chất lượng suy luận khi có đủ ngữ cảnh | **Điểm dừng tìm kiếm** (thấy đủ là dừng) · nhớ dài hạn · tự kiểm khách quan | Đi tắt, bỏ bước, tự tin quá mức (vd khảo sát xước 8 / 200+ nguồn) |
| 2 | **Claude Code** (khung Anthropic) | Công cụ (Read / Grep / Edit / Bash / PowerShell / agent con), hook, quyền, auto-mode | Phiên | Mỗi lệnh công cụ | **Cưỡng chế** ở mức quyền + bộ phân loại auto-mode (đã chặn `pip install`, Tin #2515) | Quyền theo mẫu lệnh · hook trước / sau công cụ · chặn khi Stop | Không biết quy định AutoLine trừ khi được cấu hình · bộ phân loại auto-mode do Anthropic, dự án không chỉnh được tiêu chí | Hiểu nhầm là "Claude Code tự bảo vệ dự án" |
| 3 | **CLAUDE.md toàn cục** | Hồ sơ Andy, quy tắc chung, từ kích hoạt | Mọi dự án | Nạp đầu phiên | Tự giác | — | Mọi thứ | Trùng / lệch với CLAUDE.md dự án |
| 4 | **CLAUDE.md dự án** (86 dòng) | Hợp đồng vận hành, thứ bậc thẩm quyền, K4, IPO × 5M | AutoLine | Nạp đầu phiên, luôn trong ngữ cảnh | Tự giác | — | Mọi thứ | Dài dần theo từng lỗi; AI đọc nhưng vẫn bỏ sót |
| 5 | **Memory** (37 tệp) | Bài học, sở thích Andy | AutoLine | Mục lục nạp đầu phiên; nội dung đọc khi liên quan | Tự giác | — | Mọi thứ; mục lục không đảm bảo AI mở đúng tệp | Trùng CLAUDE.md / AIMS; lỗi thời không ai rà |
| 6 | **Commands** (`start` · `note` · `end` · `khao_sat`) | Quy trình từng bước | Khi gọi | Khi Andy / Claude gọi | Tự giác (quy trình là chữ) | Ai gọi thì có đủ bước trong ngữ cảnh | AI có làm đủ bước không; không gọi thì không có tác dụng | `/khao-sat` mới, chưa từng chạy trọn |
| 7 | **Hooks** — SessionStart (2) · UserPromptSubmit (4) · PostToolUse (2 nhóm) | Nạp trạng thái · dòng nhắc · tự sinh Word / lưu đồ / Sổ · mở notebook | Phiên | Đầu phiên · mỗi tin · sau mỗi lần ghi tệp | **Nhắc + tự sinh** — **không có hook nào chặn** (V0: không PreToolUse, không Stop) | Nhắc đúng lúc · hồ sơ sinh lại tự động | Hành động sai không bị chặn | Hook mỗi tin nặng (`ve_luu_do_tu_dong` timeout 200 s) → chậm, dễ bị tắt |
| 8 | **Scripts** (`check_docs` · `session_digest` · `tra_cuu` · `kiem_ke` · `data_table` · `ref018_v3` · `ban_do_dac_ta` · `progress` · `backlog` · `leak_guard` …) | Kiểm hồ sơ, kiểm kê, kiểm rò dữ liệu, sinh bảng | Theo script | Khi được gọi (hoặc qua hook / test) | **Phát hiện**; `leak_guard` cưỡng chế *bên trong* luồng train | Kiểm khách quan được: tên tệp, liên kết, sha, sổ cái thiếu, rò Gold | Script không ai gọi thì vô dụng; đúng sai về kỹ thuật | Trùng chức năng (`tra_cuu` ↔ `kiem_ke` một phần) |
| 9 | **Tests** (1.589) | Hồi quy code + hồ sơ | Repo | **Chỉ khi có người chạy** — không git hook, không CI (V0) | Phát hiện | Mọi điều kiện viết được thành assert | Không chạy → không có tác dụng; test chỉ kiểm điều đã nghĩ tới | Xanh ≠ đúng kỹ thuật |
| 10 | **IPO × 5M** (QĐ 388) | Khung phân tích 15 ô | Phân tích / khảo sát | Khi làm notebook | Test ép **khung** (ô không trống) | Có ô / không trống | **Nội dung ô đúng hay không**; Claude có bỏ qua cả notebook | Hình thức hoá: điền đủ ô nhưng sai |
| 11 | **AIMS** (674 dòng, v2.26) + 385 QĐ | Quy trình, K1–K5, vòng đời | Toàn dự án | Đọc khi cần | Tự giác (trừ phần đã gắn test) | Phần có test | Phần chỉ là chữ | **Tuyên bố cưỡng chế không có** (K3); quá dài để AI đọc trọn mỗi lần |

### A.2 Phát hiện kiểm thật (V0)
| # | Phát hiện | Bằng chứng | Hệ quả |
|---|---|---|---|
| F1 | Không có git hook | `.git/hooks` chỉ `*.sample`; `core.hooksPath` trống | Commit không qua test / check_docs |
| F2 | Toàn cục cho phép sẵn `Bash(git commit*)` · `Bash(git add*)` · `Bash(python:*)` | `~/.claude/settings.json` | "Không commit khi Andy chưa confirm" **chỉ dựa vào AI tự giác** (+ auto-mode tuỳ trường hợp) |
| F3 | Không có hook PreToolUse / Stop | `.claude/settings.json` chỉ có SessionStart · UserPromptSubmit · PostToolUse | Không chặn được xoá / di chuyển / commit / push / ghi ngoài dự án |
| F4 | AIMS §8.3 K3 ghi "hook chặn ghi ngoài dự án" | Không tồn tại | Tài liệu quản trị không khớp thực tế |
| F5 | AIMS §8.3 K4 tự ghi "hook chặn commit **không nối** từ QĐ 275" | AIMS | Đã biết, chấp nhận — nhưng F2 làm K4 phụ thuộc hoàn toàn AI |
| F6 | ≥ 58 mã CA xuất hiện trong PROJECT_STATUS | grep `CA-0nn` | Lỗi lặp được xử lý bằng thêm chữ, không thêm bộ kiểm |
| F7 | Không có nhật ký "AI đã đọc nguồn nào" | Không có | Không đo được độ phủ nguồn (khảo sát xước: không biết đã đọc 8 nguồn cho tới khi tự kể) |
| F8 | Không có công cụ quan hệ code (ai gọi ai, script đọc khoá YAML nào) | Có một phần: `ban_do_dac_ta.py` (ngưỡng code ↔ YAML), `pipeline_map.yaml` (bước ↔ EXP) | Sót mắt xích không mang tên đối tượng (top-7, gộp vết dài, soi_px …) |
| F9 | ~~UserPromptSubmit chạy 4 script mỗi tin, nặng~~ **Đính chính (đo 19/11, ALN-361):** mỗi hook 0,05–0,13 s; word / lưu đồ / Sổ đã chỉ sinh lại khi nguồn đổi (so thời gian sửa); lưu đồ chỉ nặng (≤ 200 s) khi `.mmd` đổi | đo `Measure-Command` | Không phải vấn đề — đánh giá ban đầu chưa đo (CA-057 cùng loại) |

---

## B. VẤN ĐỀ VÀ NGUYÊN NHÂN GỐC
| Vấn đề quan sát (phiên 65) | Nguyên nhân trực tiếp | Nguyên nhân gốc |
|---|---|---|
| Khảo sát xước dùng ~8 / 200+ nguồn, sót X113V1 / V2, GE20, EXP-065, EXP-113, RPT-049 | AI thấy "đủ" thì dừng; tìm theo tên | **R1** Điểm dừng do AI phán đoán, không có tiêu chí phủ nguồn đo được |
| Bỏ qua kiểm sha dù AIMS §13.2 D6 đã quy định | Quy định là chữ | **R2** Quy định không gắn bộ kiểm; không biết quy định nào máy ép, quy định nào tự giác |
| Sót mắt xích pipeline không chứa chữ "scratch" | Chỉ có grep | **R3** Thiếu công cụ quan hệ code / luồng dữ liệu |
| GT tự chứng (lớp máy gọi) mà vẫn báo AUC | Không có cổng "GT độc lập" | **R4** Hoàn thành checklist bị đồng nhất với đúng kỹ thuật |
| Ghi đè nhầm ô notebook | Mã ô theo vị trí | (lỗi công cụ — đã sửa bằng id cố định) |
| Mỗi lỗi → thêm QĐ / memory / dòng CLAUDE.md | Không có nơi phân loại quy tắc theo cách thực thi | **R5** Kiến trúc quản trị phẳng: một tầng chữ ngày càng dài |
| K4 (commit / push / xoá) chỉ do AI tự giác | Cho phép sẵn, không hook | **R6** Quyền của Andy không được máy bảo vệ |

---

## C. KIẾN TRÚC ĐỀ XUẤT (Phần 2)
Nguyên tắc: **AI suy luận · Máy kiểm soát · Bằng chứng xác minh · Con người quyết định.**

| Tầng | Vai trò | Thành phần (đã có → bổ sung) | Dùng chung / tách |
|---|---|---|---|
| **A. AI INTELLIGENCE** | Hiểu yêu cầu, suy luận, phân tích, đề xuất, viết code | Claude model · agent con (đọc song song) | Dùng chung (Anthropic). **Không giao** cho tầng này việc tự kiểm / tự cho phép |
| **B. PROJECT KNOWLEDGE** | Sự thật dự án: QĐ, dữ liệu, kết quả, lịch sử | `docs/records/source/` (QĐ) · registry `data_sources.yaml` · DATASET_TABLE · Sổ đặc tính · EXP / RPT · sổ cái · `kiem_ke.py` · **+ chỉ mục quan hệ code** (`quan_he_code.py`, AST) | Tách khỏi quy tắc: **tri thức ≠ luật** |
| **C. WORKFLOW GOVERNANCE** | Quy trình, thứ tự, tiêu chuẩn | AIMS (rút gọn còn *nguyên tắc*) · commands (`start` / `end` / `khao-sat`) · IPO × 5M · **+ Sổ quy tắc máy đọc `configs/quy_tac.yaml`** (mỗi quy tắc: mã · nội dung 1 dòng · nguồn QĐ · loại thực thi · bộ kiểm) | CLAUDE.md chỉ trỏ tới; memory chỉ giữ **sở thích trình bày**, không giữ luật |
| **D. EXECUTION CONTROL** | Chặn / cho phép hành động | **+ PreToolUse hook** (commit · push · xoá · di chuyển · ghi ngoài dự án · lệnh tốn tiền) · **+ cờ duyệt Andy** do hook UserPromptSubmit ghi khi tin Andy chứa lệnh tương ứng · **+ git pre-commit** (pytest + check_docs) · quyền `settings.json` (bỏ cho phép sẵn `git commit*` — Andy quyết) | Tách: chỉ tầng này được **chặn** |
| **E. QUALITY ASSURANCE** | Kiểm thử, xác minh, nghiệm thu | tests · check_docs · `kiem_dau_vao` (sha) · `test_ipo_5m` · **+ nhật ký đọc nguồn** (PostToolUse Read) · **+ cổng Stop** (không cho kết thúc lượt "XONG" khi gate máy kiểm được chưa đạt) · **+ kiểm trích dẫn** kết luận | Tách: QA không do chính AI làm việc tự chấm |
| **F. HUMAN AUTHORITY** | Quyết định, duyệt, chịu trách nhiệm | Andy: K4 · Gold · chuẩn · train · release · tiền · gửi ngoài · QĐ | Không uỷ quyền cho tầng A–E; máy chỉ **bảo vệ** quyền này |
| **G. INSTRUCTION & BIAS GOVERNANCE** (v0.2) | Quản trị **cái gì được nạp vào ngữ cảnh AI**, thứ bậc, xung đột, độ nhấn mạnh, tính đúng của dòng nhắc · kiểm toán bias hai chiều | CLAUDE.md §2 thứ bậc · memory · `session_digest` · ALN-361 (QĐ 389) → **+ Sổ quy tắc mở rộng** (thêm trường *phạm vi vòng đời · mặt trái · đối trọng · nơi nạp*) · **+ kiểm chỉ dẫn** (trùng · xung đột · lỗi thời · nhắc sai · ngân sách ngữ cảnh) · **+ chỉ số bias mỗi phiên** | **Tầng cắt ngang**, không xếp chồng: đứng giữa B / C (nguồn luật) và A (AI). Dùng chung Sổ quy tắc với C — **không tạo sổ thứ hai** (§H.4) |

**Luồng một yêu cầu:** Andy (F) → AI hiểu + lập phiếu IPO × 5M (A, C) → máy kiểm kê nguồn + quan hệ code (B) → AI đọc theo hạng, phân tích (A) → máy đo phủ nguồn, kiểm sha, kiểm trích dẫn (E) → hành động nhạy cảm bị chặn chờ cờ Andy (D, F) → gate trước khi báo "xong" (E) → Andy duyệt (F).

---

## D. MA TRẬN PHÂN QUYỀN AI / CODE / HOOK / TEST / ANDY (Phần 3 + 4)
✅ = chủ thể chính · ◐ = hỗ trợ · — = không. Cột "Hiện có?" là V0.

| Cơ chế kiểm soát | AI suy luận | Code kiểm tự động | Hook cưỡng chế | Test xác minh | Andy | Hiện có? | Giới hạn kỹ thuật |
|---|---|---|---|---|---|---|---|
| **1 Request understanding** — mục tiêu, phạm vi, đối tượng, chủ đề | ✅ viết phiếu: mục tiêu · phạm vi · đối tượng (mã lớp / tập) · chủ đề · ngoài phạm vi | ◐ kiểm phiếu đủ trường | — | ◐ | ✅ duyệt phiếu khi việc lớn | Một phần (hàng đợi PROJECT_STATUS) | Máy không biết AI hiểu **đúng** ý Andy; chỉ biết phiếu có đủ trường |
| **2 Investigation** — không dừng vì "thấy đủ" | ◐ | ✅ `kiem_ke` + phủ nguồn: đã đọc / chưa đọc so danh sách hạng đầu | ◐ Stop: báo / chặn nếu phủ < mức | ◐ | ✅ duyệt mức phủ tối thiểu | Một phần (`kiem_ke` mới) | Phủ = đã **mở** tệp, không chứng minh đã **hiểu** |
| **3 Source discovery** — đa phương pháp | ✅ hiểu ngữ nghĩa phần đã đọc | ✅ tên (cây lớp) · **quan hệ code (AST)** · luồng dữ liệu (`pipeline_map`) | — | ✅ test: từ khoá mở rộng · đồ thị có mắt xích đã biết | — | Tên: có · quan hệ code: **chưa** | Không có tìm theo ý toàn repo (embedding) — chỉ thêm khi A + C vẫn sót |
| **4 Evidence traceability** | ✅ gắn nguồn cho mỗi kết luận | ✅ kiểm trích dẫn (mỗi dòng Kết luận có mã EXP / RPT / SC / tệp + sha) | — | ✅ | — | **Chưa** | Kiểm có trích dẫn, **không kiểm trích dẫn có chứng minh điều đó** |
| **5 Workflow compliance** | ◐ | ✅ Sổ quy tắc: quy tắc "máy ép" phải có bộ kiểm | ◐ | ✅ test Sổ quy tắc | ✅ duyệt quy tắc mới | **Chưa** | Quy tắc chỉ suy luận được (vd "hiểu đúng ý") vẫn tự giác — ghi rõ là tự giác |
| **6 Execution permission** | — | — | ✅ PreToolUse chặn commit · push · xoá · di chuyển · ghi ngoài dự án · lệnh tốn tiền khi **không có cờ Andy** | ✅ test hook | ✅ cấp cờ bằng lời trong tin | **Chưa** (F1–F3) | Script Python (`python:*` cho phép) có thể tự xoá / ghi — hook chỉ thấy **lệnh**, không thấy bên trong script; chặn đủ cần thêm bỏ cho phép sẵn + rà script |
| **7 Quality gate** | ◐ tự báo mức trạng thái | ✅ G1–G3, G5 | ✅ Stop: không kết thúc với "XONG" khi gate máy chưa đạt | ✅ | ✅ G4 · G6 | Một phần (test, check_docs) | G4 đúng kỹ thuật: máy không chứng minh |
| **8 Session continuity** | ◐ | ✅ `session_digest` · PROJECT_STATUS · sổ cái · SES | ✅ SessionStart / UserPromptSubmit (đã có) | ✅ | ◐ | **Có** | Trạng thái chỉ đúng khi AI ghi đúng — đối chiếu git ↔ PROJECT_STATUS ở `start` · **dòng nhắc hàng đợi đang SAI** (§H.1) |
| **9 Instruction governance** (tầng G, v0.3) | ◐ phân loại luật / sở thích, đề xuất luật phân xử | ✅ N8: trùng · xung đột đã khai · lỗi thời · ngân sách ký tự · **dòng nhắc đúng với tệp** | — | ✅ test Sổ quy tắc + test dòng nhắc | ✅ duyệt luật phân xử, ngân sách, danh sách chuyển memory | **Chưa** (ALN-361 làm phần memory / check_docs bằng chữ + mức nền) | Xung đột ngầm (không khai `chieu`) máy không thấy |
| **10 Bias audit hai chiều** (tầng G) | ◐ giải thích bất thường | ✅ N9: chỉ số dừng sớm (phủ nguồn, vi phạm mới khi báo xong) **và** kiểm chứng quá mức (đề xuất EXP khi OPERATE) mỗi phiên | — | ✅ | ✅ xem xu hướng 5 phiên | **Chưa** | Chỉ số là đại diện; có thể bị "tối ưu chỉ số" (§H.7) |
| **11 Input-data bias** (§I, v0.3) | ◐ nhận diện tập không đại diện | ✅ N10: sha · phân bố theo cáp / video / thư mục · tỉ lệ GT tự chứng · tập "chỉ tham khảo" | — | ✅ | ✅ quyết tập nào đủ đại diện | Một phần (`kiem_dau_vao` sha, `leak_guard`) | Máy biết **lệch phân bố**, không biết dữ liệu có **đại diện cho khách** không |

---

## E. CƠ CHẾ QUALITY GATE (Phần 5)
**Nguyên tắc: qua checklist ≠ đúng kỹ thuật.** Mỗi gate ghi rõ ai / máy chấm và điều nó KHÔNG chứng minh.

| Gate | Câu hỏi | Ai / cái gì chấm | Điều kiện đạt (đề xuất) | KHÔNG chứng minh |
|---|---|---|---|---|
| **G1 Process completeness** | Đã đi đủ bước quy trình? | Máy: `test_ipo_5m` (15 ô) · phiếu yêu cầu · hàng đợi | Đủ ô, không "…", có ô kiểm đầu vào | Nội dung ô đúng |
| **G2 Source coverage** | Đã tìm và đọc đủ nguồn? | Máy: `kiem_ke` (tên + quan hệ code) × nhật ký đọc | 100 % nguồn hạng đầu đã mở · nguồn không đọc có lý do | Đã hiểu đúng nguồn |
| **G3 Evidence completeness** | Mọi kết luận có nguồn, đầu vào khớp? | Máy: kiểm trích dẫn · `kiem_dau_vao` (sha) | Mọi dòng Kết luận có trích dẫn · sha khớp | Nguồn chứng minh được kết luận |
| **G4 Technical completeness** | Kết quả kỹ thuật **đúng**? | AI phân tích + **GT độc lập** + Andy | Thước đo + mức đạt viết trước · GT không tự chứng · mức trạng thái ≥ INDEPENDENTLY EVALUATED cho mọi kết luận dùng vận hành | — (đây là gate thật về kỹ thuật) |
| **G5 Test completeness** | Code mới / sửa có test, toàn bộ xanh? | Máy: pytest + git pre-commit | Toàn bộ xanh · code mới có test hồi quy | Test viết đúng điều cần kiểm |
| **G6 Release readiness** | Được dùng / phát hành? | Andy (AIMS §15.6) | G1–G5 đạt + QĐ Andy | — |

Báo cáo nào cũng ghi **6 dòng gate** với trạng thái đạt / chưa / không áp dụng — không còn một chữ "DONE".

---

## F. KIẾN TRÚC TRIỂN KHAI + LỘ TRÌNH (Phần 6 + 8)

### F.1 Đã có — giữ (tận dụng, không trùng)
`check_docs.py` · `session_digest.py` · `tra_cuu.py` + `kiem_ke.py` (gộp: `tra_cuu` = tra nhanh, `kiem_ke` = kiểm kê đầy đủ) · `ban_do_dac_ta.py` · `pipeline_map.yaml` · `leak_guard` · `kiem_dau_vao` · `test_ipo_5m` · commands `start` / `end` / `note` / `khao_sat` · hook SessionStart / UserPromptSubmit / PostToolUse · PROJECT_STATUS · sổ cái · SES / DAY.

### F.2 Cần sửa
| # | Sửa | Vì sao |
|---|---|---|
| S1 | AIMS §8.3 K3 / K4: ghi đúng cái đang có (không có hook chặn) | F4 — tài liệu nói có cưỡng chế khi không có |
| S2 | Cho phép sẵn `git commit*` / `git add*` trong `~/.claude/settings.json` (cài đặt của Andy) | F2 — Andy quyết giữ hay bỏ |
| S3 | ~~Hook mỗi tin: tách việc nặng~~ — **bỏ**: đo thật không nặng (F9 đính chính); ALN-361 đã xong (QĐ 389) | — |
| S4 | Rút gọn CLAUDE.md / memory: luật chuyển vào Sổ quy tắc, memory giữ sở thích | R5 — chữ ngày càng dài |

### F.3 Cần xây mới (đều Python có sẵn, 0 USD)
| # | Thành phần | Tầng | Làm gì | Giới hạn |
|---|---|---|---|---|
| N1 | `configs/quy_tac.yaml` + `tests/test_quy_tac.py` | C, E | Mỗi quy tắc: mã · 1 dòng · nguồn QĐ · loại thực thi {AI · code · hook · test · Andy} · bộ kiểm. Test đỏ khi khai "hook / test" mà bộ kiểm không tồn tại | Quy tắc loại "AI" vẫn tự giác — nhưng **được ghi rõ là tự giác** |
| N2 | Hook PreToolUse `scripts/chan_hanh_dong.py` + cờ duyệt (UserPromptSubmit ghi `runs/_phien/duyet.json` khi tin Andy chứa commit / push / xoá …) | D | Chặn lệnh commit · push · `rm` / `Remove-Item` / `Move-Item` · ghi ngoài `D:\AutoLine` · lệnh gọi API trả phí khi không có cờ | Không thấy hành động **bên trong** script Python; nhận diện lệnh bằng mẫu → có thể lọt / chặn nhầm |
| N3 | git `pre-commit` (pytest nhanh + check_docs) | D, E | Commit không qua test thì không vào | Có thể bỏ qua bằng `--no-verify` (CLAUDE.md cấm; N2 chặn cờ này) |
| N4 | Nhật ký đọc: hook PostToolUse `Read|Grep` → `runs/_phien/da_doc.jsonl` | E | Biết đã mở nguồn nào; so với `kiem_ke` → % phủ | Mở ≠ hiểu |
| N5 | `scripts/quan_he_code.py` (AST: import · gọi hàm · đọc tệp / khoá YAML) | B | Từ một hàm / khoá / lớp → mắt xích trước / sau | Không thấy quan hệ động (tên ghép chuỗi, `importlib` theo đường dẫn) — cần đánh dấu "chưa chắc" |
| N6 | Kiểm trích dẫn `scripts/kiem_trich_dan.py` (ô Kết luận notebook / §0 RPT) | E | Mỗi dòng kết luận có mã nguồn | Không kiểm nội dung trích dẫn đúng |
| N7 | Hook Stop `scripts/cong_ket_thuc.py` | E | Khi lượt kết thúc với việc đánh "XONG": chạy G1–G3 / G5 máy kiểm được; chưa đạt → chặn, nói thiếu gì | Chỉ thấy tệp / trạng thái; không chặn được câu chữ "đã xong" trong chat nếu không gắn trạng thái |
| N8 (v0.3) | `scripts/kiem_chi_dan.py` + test — **mở rộng `check_docs` / `session_digest`, không tạo công cụ thứ ba** | G | Trùng / xung đột (từ Sổ quy tắc) · memory trỏ QĐ / tệp không tồn tại hoặc đã bị thay · đếm ký tự tự nạp so ngân sách · **dòng nhắc khớp PROJECT_STATUS / backlog / runs** | Không biết chỉ dẫn "đúng về nội dung" |
| N9 (v0.3) | Chỉ số bias hai chiều trong lệnh `end` → SES + sổ cái | G | Phủ nguồn % · vi phạm mới lúc báo xong · số đề xuất EXP / README khi OPERATE · số lần Andy nhắc "đi tiếp" / "sao không đọc" | Đại diện, không phải đo bias trực tiếp |
| N10 (v0.3) | Mở rộng `kiem_dau_vao` thành **hồ sơ đầu vào** chung (dùng lại `kiem_ke` material + registry) | B, E | Sha · phân bố theo cáp / video / good–anomaly · nguồn nhãn (máy / người / vẽ mù / Gold) · cờ "tự chứng" · cờ "chỉ tham khảo" (vd `_14` ống kim loại) | Đại diện cho khách: cần Andy / dữ liệu mới (T45) |

### F.4 Lộ trình (mỗi giai đoạn Andy duyệt trước khi làm)
| GĐ | Nội dung | Chi phí | Nghiệm thu |
|---|---|---|---|
| **0** | Andy duyệt kiến trúc (QĐ) · quyết S2 · luật phân xử "hỏi ↔ làm" (§H.5) | 0 | QĐ nguyên văn |
| **1 Bảo vệ quyền Andy + nhắc đúng** | N2 · N3 · S1 · **sửa `session_digest.queue()` + test dòng nhắc (phần đầu N8)** | 0 USD · ~1 lượt | Lệnh commit / xoá / ghi ngoài dự án **bị chặn** khi không có cờ, **qua** khi Andy gõ "commit"; pre-commit chặn khi test đỏ; **dòng nhắc hàng đợi khớp PROJECT_STATUS** |
| **2 Điều tra đủ + dữ liệu vào** | N4 · N5 · **N10** · gắn vào `/khao-sat` | 0 USD · ~1–2 lượt | Chạy lại khảo sát xước: G2 báo đúng nguồn đã / chưa đọc; N5 ra mắt xích top-7 · `gop_vet_dai` · `soi_px` · `lop_sau_chan`; **N10 tự gắn cờ: anomaly 323 / 327 ở cáp A · GT "nhận dạng" tự chứng · GE20 chỉ tham khảo** |
| **3 Bằng chứng + cổng** | N6 (+ mục "bằng chứng ngược", cờ GT độc lập) · N7 · 6 dòng gate trong báo cáo | 0 USD · ~1 lượt | Kết luận thiếu trích dẫn → đỏ; báo "XONG" khi G2 chưa đạt → bị chặn |
| **4 Gọn quy tắc + tầng G** | N1 Sổ quy tắc **mở rộng 4 trường G** · S4 · **N8 phần còn lại · N9** · gộp phần còn lại ALN-361 | 0 USD · ~1–2 lượt | Mọi quy tắc trong CLAUDE.md / AIMS có mã; tỉ lệ "máy ép" báo được; **số quy tắc tự nạp giảm** · ký tự tự nạp ≤ ngân sách · bias audit có cả hai chiều |
*(§H.8 đã gộp vào bảng này ở v0.3.)*

**Rủi ro:** chặn nhầm làm chậm việc (giảm: cờ duyệt theo tin, danh sách mẫu lệnh hẹp) · hook lỗi trên Windows / PowerShell (đã gặp lỗi trích dẫn) · máy kiểm hình thức → hình thức hoá (giảm: G4 bắt buộc GT độc lập, Andy duyệt) · quá nhiều hook làm chậm mỗi tin · Python script lách hook (N2 giới hạn).

---

## G. KIỂM CHỨNG BẰNG TÌNH HUỐNG XƯỚC (Phần 7)
| Yêu cầu | Hiện trạng (V0) | Kiến trúc đề xuất làm thế nào | Đã chứng minh? |
|---|---|---|---|
| Phát hiện X113V1 · X113V2 · GE20 | **Đã phát hiện** bằng `kiem_ke` bảng `material_so_box` (X113V1 58 · X113V2 21 · GE20 16 vết xước) | Giữ; G2 bắt buộc chạy | ✅ V0 (Tin #2537) |
| Tìm thành phần không chứa chữ "scratch" | Làm **tay** ở Tin #2539.2 (top-7, gộp vết dài, soi_px, lop_sau_chan …) | N5 đồ thị AST từ `LONG_SCRATCH` / `vung_ba` / `do_vet_v4` | ❌ chưa — nghiệm thu GĐ 2 phải ra lại đúng các mắt xích đã biết |
| Truy vết mắt xích pipeline | `pipeline_map.yaml` + lưu đồ (ô 09 → 17), nối tay | N5 + `pipeline_map` | ◐ một phần |
| Nguồn đã đọc / chưa đọc | Không đo được (chỉ AI tự kể) | N4 × `kiem_ke` | ❌ chưa |
| Phát hiện kết luận thiếu bằng chứng | Không | N6 + G3; G4 bắt GT độc lập (vd AUC "Nhận dạng" dùng lớp máy gọi → bị gắn "tự chứng") | ❌ chưa |
| Ngăn tuyên bố hoàn thành sớm | Không — khảo sát xước từng báo "XONG" khi phủ nguồn ~8 / 200+ | N7 cổng Stop + 6 dòng gate | ❌ chưa |
| (v0.3) Phát hiện **cơ chế quản trị** sai | Dòng nhắc "[Hàng đợi phiên] trống" sai mọi tin 19/11 — **chỉ phát hiện nhờ AI tình cờ đối chiếu** (Tin #2547) · dòng "[Đang chờ Andy …]" kiểm tay = đúng | N8 test dòng nhắc khớp tệp | ❌ chưa (phát hiện tay) |
| (v0.3) Phát hiện **dữ liệu đầu vào** lệch | Anomaly 323 / 327 ở cáp A · GT "nhận dạng" là lớp máy gọi · GE20 là ống kim loại — **AI tự ghi giới hạn bằng tay** trong notebook | N10 hồ sơ đầu vào gắn cờ tự động | ◐ một phần (sha: `kiem_dau_vao`) |
| (v0.3) Phát hiện **chính Claude** lệch | CA-056 / 057 do **Andy phát hiện**, không phải máy | N9 bias audit hai chiều + N4 phủ nguồn | ❌ chưa |

**Không giả định hệ thống đạt chỉ vì có công cụ:** mỗi giai đoạn nghiệm thu bằng **chạy lại đúng tình huống xước** và so với danh sách lỗi đã biết ở bảng trên.

---

## H. TẦNG G — INSTRUCTION & BIAS GOVERNANCE (v0.2, Andy Tin #2547)

### H.1 Rà lại phát hiện ALN-361 (gồm phần đã áp theo QĐ 389) — đo 19/11
| Mục | Hiện trạng đo được (V0) | Bias gây ra | ALN-361 đã xử lý? | Còn lại |
|---|---|---|---|---|
| **Memory** (37 tệp, mục lục 5.903 ký tự nạp mỗi phiên) | 5 tệp viết cho PILOT áp nhầm sang OPERATE · nhiều tệp chứa **luật** (không chỉ sở thích) · không có ngày rà / hạn hiệu lực | Thiên kiểm chứng (CA-056) | ✅ 5 tệp thu phạm vi PILOT | Luật vẫn nằm trong memory → trùng CLAUDE.md / AIMS; không ai rà định kỳ |
| **CLAUDE.md** (dự án 12.100 + toàn cục 1.592 ký tự) | Toàn cục **tự lặp** (GLOBAL RULES ↔ BEHAVIOR: commit / push / xoá ghi 2 lần) · toàn cục "Hỏi ngay khi không chắc, không tự đoán" ↔ dự án §3 "không hỏi 'có muốn làm không'" — **căng thẳng**, không mâu thuẫn hẳn (hỏi khi *không chắc* ≠ xin phép khi *đã rõ*) nhưng không có luật phân xử | Dao động hỏi nhiều ↔ tự làm | ❌ ngoài phạm vi | Cần một dòng phân xử (§H.5) |
| **Thứ bậc chỉ dẫn** | CLAUDE.md §2 có thứ bậc 6 tầng — **chỉ là chữ**; memory ở tầng 6 nhưng nạp *mỗi phiên*, QĐ ở tầng 2 nhưng chỉ đọc *khi tra* → **độ nổi (salience) ngược thẩm quyền** | Tầng thấp nhưng luôn có mặt lấn tầng cao ít khi đọc | ❌ | §H.5 |
| **Nạp ngữ cảnh** | ~31.000 ký tự đầu phiên (CLAUDE.md dự án 12.100 · digest 11.466 · mục lục memory 5.903 · toàn cục 1.592) + ~870 / tin · "commit" 12 lần · "gold" 12 lần | Chủ đề lặp nhiều = được AI coi là quan trọng hơn thực tế | ❌ | Ngân sách ngữ cảnh (§H.5) |
| **Hook / dòng nhắc** | **Dòng "[Hàng đợi phiên] trống" SAI ở mọi tin 19/11** — `session_digest.queue()` khớp `^\| \d+ \|`, dòng thật `\| (phiên 65) 1 · …` → 0 khớp · dòng "[Đang chờ Andy …]" **kiểm v0.3 = ĐÚNG** (GE14 · OP04M chưa có tệp chấm; ALN-326 / 356 / 328 / 358 đúng Waiting Andy) | **Máy đưa thông tin sai vào ngữ cảnh mỗi tin** — thiên lệch do chỉ dẫn từ chính bộ nhắc | ❌ (phát hiện mới) | Sửa regex + test "dòng nhắc phản ánh đúng tệp" (Giai đoạn 1, rất rẻ) |
| **check_docs** | Trước: 6.018 vi phạm lẫn lộn → cảnh báo bị lờn · nay mức nền 5.984 + 35 MỚI | Lờn cảnh báo → bỏ qua cả lỗi thật | ✅ mức nền (QĐ 389) | Mức nền có thể giấu lỗi thật cũ → chỉ số "mức nền giảm dần" (§H.7) |
| **Quy định trùng / xung đột** | ~33 tài liệu chống 2 bệnh, ~85 % chữ (Tin #2544) · QĐ 109 (README trước) ↔ QĐ 275 (không chặn, làm tiếp) kéo ngược nhau · AIMS K3 ghi hook không tồn tại | Bias lật qua lật lại theo luật vừa đọc | ◐ QĐ 381 / 389 đã phân vùng PILOT ↔ OPERATE cho một phần | Chưa có máy phát hiện trùng / xung đột |

### H.2 Quan hệ 6 loại bias — chuỗi nhân quả (minh hoạ khảo sát xước)
```
INSTRUCTION BIAS (cái gì được nạp, nhấn bao nhiêu, đúng không)  ← gốc
   ├─ đặt "điểm dừng" ─→ PREMATURE STOPPING (thấy đủ là dừng)        hoặc ngược lại OVER-VALIDATION (CA-056)
   ├─ đặt "cách tìm"   ─→ SOURCE DISCOVERY FAILURE (chỉ tìm theo tên)
   └─ luật chỉ là chữ  ─→ WORKFLOW NON-COMPLIANCE (bỏ bước kiểm sha dù có quy định)
                               │
SOURCE DISCOVERY FAILURE + PREMATURE STOPPING ─→ EVIDENCE BIAS (chỉ có bằng chứng tìm thấy trước; sót X113 / GE20 / EXP-065)
                               │
EVIDENCE BIAS ─→ CONFIRMATION BIAS (đọc số theo giả thuyết đầu: "độ sáng là chỉ tiêu", rồi "bề rộng Hydro"; GT tự chứng vẫn báo AUC)
                               │
                       kết luận sai / thiếu  ─→ Andy phát hiện ─→ thêm một quy định chữ ─→ INSTRUCTION BIAS mới (vòng lặp)
```
**Điểm cắt vòng lặp:** không phải thêm quy định, mà (a) làm đúng / gọn cái được nạp (G), (b) đo độ phủ và bằng chứng bằng máy (E), (c) GT độc lập (B / E).

### H.3 Đánh giá kiến trúc A–F: cần chỉnh không?
- **Cần**, nhưng **không thêm tầng chồng**. G là **tầng cắt ngang**: mọi tầng sinh chỉ dẫn (B QĐ · C quy trình · E bộ nhắc / gate · F lời Andy) đều đi qua G trước khi vào A.
- Chỉnh **C**: Sổ quy tắc (N1) không chỉ ghi "ai thực thi" mà thêm 4 trường của G (§H.4) — một sổ cho cả C và G.
- Chỉnh **E**: thêm "đúng của bộ nhắc" — dòng nhắc / digest là **đầu ra máy phải được test** như code (lỗi `queue()` cho thấy bộ kiểm soát cũng có thể sai).

### H.4 Sổ quy tắc mở rộng (một sổ — `configs/quy_tac.yaml`, chưa tạo)
| Trường | Ý nghĩa | Phục vụ |
|---|---|---|
| `ma` · `noi_dung` (1 dòng) · `nguon` (QĐ / AIMS §) | định danh | C |
| `tang_tham_quyen` (1–6 theo CLAUDE.md §2) | thứ bậc | G — hierarchy |
| `pham_vi` (PILOT / BUILD / OPERATE / IMPROVE / RELEASE / mọi) · `het_hieu_luc` | chỉ áp đúng giai đoạn (bài học ALN-361) | G — memory / context |
| `chieu` (thận trọng ↑ / đi tiếp ↑ / trung tính) · `doi_trong` (mã quy tắc cân lại) | phát hiện cặp kéo ngược (QĐ 109 ↔ 275) | G — conflict |
| `noi_nap` (CLAUDE.md / memory / dòng nhắc / chỉ tra) | độ nổi; đếm lặp | G — context |
| `thuc_thi` (AI · code · hook · test · Andy) · `bo_kiem` | máy ép hay tự giác | C · D · E |
| `mat_trai` (bias có thể gây) | §H.7 | G — bias audit |

### H.5 Cơ chế
| Cơ chế | Thiết kế | Máy làm | AI làm | Andy làm | Giới hạn |
|---|---|---|---|---|---|
| **Instruction hierarchy** | Thứ bậc CLAUDE.md §2 → trường `tang_tham_quyen`; **luật chỉ ở QĐ / AIMS / Sổ quy tắc**, memory chỉ giữ sở thích trình bày + bài học tham chiếu tới mã luật | test: memory không chứa luật chưa có mã trong Sổ | phân loại memory hiện có | duyệt danh sách chuyển | phân loại "luật hay sở thích" cần phán đoán |
| **Conflict detection** | Cặp quy tắc cùng chủ đề, phạm vi chồng nhau, `chieu` ngược mà không có `doi_trong` → báo | test Sổ quy tắc | đề xuất luật phân xử (vd toàn cục "hỏi khi không chắc" ↔ dự án "không xin phép khi đã rõ": *không chắc về SỰ THẬT → tra / hỏi; đã rõ VIỆC → làm*) | quyết luật phân xử | chỉ thấy xung đột đã khai `chieu`; xung đột ngầm cần AI / Andy |
| **Memory governance** | Mỗi memory có `pham_vi` + `ngay_ra`; kiểm: trỏ tới QĐ / tệp không tồn tại hoặc đã bị thay · trùng nội dung CLAUDE.md · quá hạn rà | script kiểm (như check_docs) chạy ở `end` | rà nội dung khi bị báo | duyệt xoá / sửa memory | không biết memory "sai" về nội dung |
| **Context management** | **Ngân sách** tự nạp (vd đầu phiên ≤ 20.000 ký tự · mỗi tin ≤ 600) · dòng nhắc chỉ chứa **trạng thái**, không lặp luật · đếm lặp chủ đề | test kích thước + test "dòng nhắc đúng với PROJECT_STATUS / backlog" | — | duyệt ngân sách | rút gọn có thể làm mất chỉ dẫn cần — đo lại sau khi rút |
| **Evidence-based reasoning** | Mỗi kết luận: trích dẫn (N6) + mục **"bằng chứng ngược / giả thuyết khác"** + cờ GT độc lập / tự chứng | kiểm có trích dẫn, có mục ngược, có cờ GT | viết mục ngược thật (không hình thức) | đánh giá kết luận quan trọng | máy không biết mục ngược có thật lòng |
| **Bias audit** | Mỗi phiên (`end`) tự sinh **chỉ số hai chiều** (§H.6) vào SES; xu hướng 5 phiên vào sổ cái | script đếm từ tệp có sẵn (PROJECT_STATUS, backlog, nhật ký đọc, git) | giải thích bất thường | xem xu hướng, quyết chỉnh | chỉ số là đại diện, không phải bias thật |

### H.6 Phân loại bias theo cách kiểm
| Bias / dấu hiệu | **Code kiểm được** | **AI phân tích** | **Cần dữ liệu độc lập** | **Andy đánh giá** |
|---|---|---|---|---|
| Instruction bias | trùng · xung đột đã khai · lỗi thời · dòng nhắc sai · ngân sách ngữ cảnh | xung đột ngầm, chỉ dẫn mơ hồ | — | luật phân xử, ưu tiên |
| Premature stopping | % phủ nguồn (N4 × `kiem_ke`) · số vi phạm mới khi báo xong · gate G1–G3 | đủ sâu chưa ở nguồn đã đọc | — | mức phủ tối thiểu |
| Over-validation (ngược) | số đề xuất EXP / README khi đang OPERATE · số lần Andy nói "đi tiếp / test hoài" | đề xuất có cần thật không | — | chấp nhận rủi ro |
| Source discovery failure | so danh sách nguồn: tên × quan hệ code (N5) × đã đọc | nguồn liên quan về nghĩa không chung chữ | — | — |
| Workflow non-compliance | quy tắc có `bo_kiem` mà kiểm đỏ · bước `/khao-sat` thiếu | lý do bỏ bước | — | cho ngoại lệ |
| Evidence bias | cờ GT tự chứng · thiếu sha · thiếu trích dẫn | bằng chứng có chọn lọc không | **GT độc lập / Gold** | — |
| Confirmation bias | có mục "giả thuyết khác" (hình thức) | giả thuyết khác có được thử thật | **đánh giá độc lập (vẽ mù, video mới T45)** | kết luận cuối |

### H.7 Nguy cơ chính bộ kiểm soát mới gây bias — và đối trọng
| Bộ kiểm soát | Bias có thể sinh | Đối trọng (đo được) |
|---|---|---|
| IPO × 5M + `kiem_ke` + gate phủ nguồn | **Over-validation** quay lại (đọc mãi, không ra kết quả) | **Tương xứng theo cỡ việc**: hỏi đáp nhanh không cần 15 ô; chỉ số "thời gian tới kết quả" + "số đề xuất EXP khi OPERATE" trong bias audit |
| Test khung 15 ô · kiểm trích dẫn | **Hình thức hoá / Goodhart**: điền cho đủ, trích dẫn cho có | G4 cần GT độc lập; Andy chấm mẫu 1 / 5 báo cáo |
| Mức nền check_docs | Giấu lỗi thật cũ trong 5.984 | chỉ số "mức nền giảm theo phiên"; `--tat-ca` khi rà định kỳ |
| Chặn hành động (PreToolUse) | Ngại làm, hỏi Andy quá nhiều → chậm | chỉ chặn danh sách K4 hẹp; đếm số lần chặn nhầm |
| Dòng nhắc / digest | **Nhắc sai** (đã xảy ra) · lặp làm lờn | test đúng dòng nhắc; ngân sách ký tự |
| Bias audit | AI tối ưu chỉ số thay vì làm đúng | chỉ số **hai chiều** (không thể cùng tốt bằng cách cực đoan một phía); Andy xem xu hướng, không xem một con số |
| Tầng G (thêm luật về luật) | **Quy định chồng quy định** — đúng thứ Andy muốn tránh | G **không thêm luật hành vi**; chỉ quản lý luật đã có (gộp, phân vùng, gỡ). Chỉ số: tổng số quy tắc tự nạp phải **giảm** sau GĐ 4 |

### H.8 Lộ trình điều chỉnh
| GĐ | Thêm từ v0.2 |
|---|---|
| **1** | + sửa `session_digest.queue()` + test "dòng nhắc đúng" (lỗi nhắc sai mỗi tin — rẻ nhất, giá trị ngay) |
| **2** | + nhật ký đọc dùng cho chỉ số phủ nguồn của bias audit |
| **3** | + mục "bằng chứng ngược / giả thuyết khác" + cờ GT độc lập trong kiểm trích dẫn |
| **4** | Sổ quy tắc **mở rộng 4 trường G** (một sổ) · kiểm trùng / xung đột · memory governance · ngân sách ngữ cảnh · luật phân xử "hỏi ↔ làm" · bias audit hai chiều trong `end` · gộp ALN-361 (đã xong phần 1) |

**Nghiệm thu bổ sung:** dòng nhắc khớp PROJECT_STATUS (test) · tổng ký tự tự nạp ≤ ngân sách · số quy tắc tự nạp giảm · bias audit 5 phiên liên tiếp có cả hai chiều trong ngưỡng Andy đặt · không quy tắc mới nào thiếu `doi_trong`.

## I. BA NGUỒN SAI LỆCH — HỆ THỐNG TỰ PHÁT HIỆN (v0.3, nguyên tắc Andy Tin #2550)
> *"Không chỉ xây dựng Claude Code làm việc đúng quy trình AUTOLINE, mà xây dựng một hệ thống có khả năng phát hiện khi chính Claude, dữ liệu đầu vào hoặc cơ chế quản trị đang tạo ra sai lệch."*

Nguyên tắc thiết kế: **không nguồn nào tự chấm chính nó.** Mỗi nguồn được một nguồn khác soi.

| Nguồn sai lệch | Dấu hiệu (đã xảy ra phiên 65) | Ai / cái gì phát hiện | Bộ phát hiện (§F.3) | Cần người / dữ liệu độc lập khi |
|---|---|---|---|---|
| **1. Chính Claude** (suy luận, điểm dừng, chọn nguồn, đọc số) | Đi tắt ~8 / 200+ nguồn · từ khoá đoán tay · GT tự chứng vẫn báo AUC · đánh giá "hook nặng" chưa đo · đọc sai cấu trúc backlog rồi kết luận "không có" (Tin #2552, tự sửa) | **Máy** soi Claude: phủ nguồn, trích dẫn, gate, bias audit hai chiều · **Andy** soi xu hướng | N4 · N5 · N6 · N7 · N9 | Kết luận kỹ thuật (G4): cần GT độc lập |
| **2. Dữ liệu đầu vào** (tập, nhãn, phân bố, phiên bản) | Anomaly 323 / 327 ở cáp A → kết luận cáp B / C gần như không có cơ sở · GT "nhận dạng" = lớp máy gọi (tự chứng) · nhãn Andy ≠ chuyên gia · GE20 / Gold `_14` là ống kim loại · cohort 917 ảnh ≠ "toàn bộ" | **Máy** soi dữ liệu: sha, phân bố, nguồn nhãn, cờ tham khảo · **Claude** phải in hồ sơ đầu vào trước khi tính · **Andy** quyết tập đủ đại diện | N10 (mở rộng `kiem_dau_vao` + `kiem_ke` material + registry vai trò) | Dữ liệu có đại diện cho khách không: video mới T45, chuyên gia / James |
| **3. Cơ chế quản trị** (quy định, memory, hook, dòng nhắc, test, gate) | Dòng nhắc hàng đợi sai mọi tin · AIMS K3 ghi hook không tồn tại · 6.018 cảnh báo làm lờn (đã đặt mức nền) · QĐ 109 ↔ 275 kéo ngược · 5 memory PILOT áp nhầm OPERATE (đã sửa QĐ 389) · test chỉ ép khung (Goodhart) | **Test** soi cơ chế: dòng nhắc khớp tệp, tuyên bố cưỡng chế phải có bộ kiểm (Sổ quy tắc `thuc_thi` ↔ `bo_kiem`), xung đột / trùng · **Claude** báo khi quy tắc mâu thuẫn · **Andy** duyệt luật phân xử | N1 (Sổ quy tắc) · N8 · §H.7 đối trọng | Quy tắc có đáng giữ không: Andy |

**Vòng tự kiểm (không cần ai nhớ):**
1. Đầu phiên (`start`): N8 kiểm cơ chế (dòng nhắc, ngân sách, xung đột) → báo trong khối SESSION START.
2. Trước mỗi phép tính: N10 in hồ sơ đầu vào + cờ (lệch phân bố / tự chứng / tham khảo).
3. Trước khi báo "XONG": N7 gate + N4 phủ nguồn + N6 trích dẫn.
4. Cuối phiên (`end`): N9 chỉ số bias hai chiều → SES; 5 phiên → sổ cái; Andy xem xu hướng.
5. Khi một bộ phát hiện sai (vd dòng nhắc sai) → ghi CA với **nguồn = cơ chế quản trị**, không phải "Claude sai" — để biết lỗi nằm ở tầng nào.

**Giới hạn thật:** máy phát hiện được **lệch đo được** (phủ nguồn, phân bố, sha, khớp tệp, trùng / xung đột đã khai). **Không** phát hiện được: Claude hiểu sai ý Andy · dữ liệu không đại diện cho khách mà phân bố vẫn "đẹp" · quy tắc đúng hình thức nhưng sai mục đích → các điểm này luôn cần Andy và dữ liệu độc lập.

## J. ĐỐI CHIẾU HỆ THỐNG CŨ ↔ CẬP NHẬT MỚI (Andy Tin #2571 "autoline phải luôn tồn tại 1 hệ thống nhất quán", phiên 66)
Kiểm thật tệp ngày 19/11 (AIMS v2.27 · `.claude/settings.json` · `scripts/` · CLAUDE.md · commands). Loại: **A** Claude tự sửa (tài liệu sai / trùng code) · **C** Andy quyết.

| # | Thành phần cũ (trước 19/11) | Cập nhật mới (QĐ 389–394) | Xung đột / chồng chéo | Nên làm | Loại |
|---|---|---|---|---|---|
| 1 | **AIMS §0 QĐ 275** "không chặn" — chỉ dừng: commit · push · xoá · tiền · gửi ngoài · README chưa duyệt (QĐ 109) | Hook **Stop** chặn câu "XONG" khi khảo sát chưa đủ nguồn (QĐ 394) · QĐ 389: QĐ 109 chỉ PILOT | §0 không nhắc chặn mới · QĐ 109 chưa giới hạn PILOT | §0 thêm 1 dòng "QĐ 394 thay phần này: cổng Stop chỉ bật khi đang `/khao-sat`, chặn Claude, không chặn Andy" · QĐ 109 → "chỉ PILOT (QĐ 389)" | A |
| 2 | **AIMS §8.3 K1–K5** (Output · Validation · Governance · Human gate · Audit) | Kiến trúc 7 tầng **A–G** (RPT-056 §C) | **Hai hệ tên song song** → dễ thành nguồn lệch chỉ dẫn | Giữ **K1–K5 làm tên chính**; bảng §8.3 thêm cột "tầng RPT-056" + 1 dòng **G (quản trị chỉ dẫn)**; RPT-056 ghi "K = kiểm gì, A–G = ai kiểm" | A |
| 3 | **AIMS §8.4** ghi "settings chỉ có SessionStart + UserPromptSubmit"; "test đỏ không chặn commit" | Settings thật: PreToolUse `chan_hanh_dong` · PostToolUse `nhat_ky_doc` · **Stop** `cong_ket_thuc` · git pre-commit chặn khi test đỏ (QĐ 392) | **Tài liệu sai thực tế** (lỗi F4, chiều ngược) | Viết lại §8.4 = đúng 5 hook đang chạy + bộ kiểm + giới hạn | A |
| 4 | `scripts/hook_guard.py` (có test, **không nối**): chặn ghi ra ngoài dự án + **bảo vệ LVL / Auto_Label chỉ đọc** | `chan_hanh_dong.py` (nối): chặn K4 + ghi ngoài dự án | **Trùng chức năng**; phần bảo vệ LVL chỉ đọc qua shell **không chạy** (chỉ là chữ) | Gộp `check_readonly` của hook_guard vào `chan_hanh_dong` (một hook) → hook_guard thành thư viện / lịch sử; test giữ | A (code) · xoá tệp = C |
| 5 | **AIMS §1** "thêm loại tài liệu mới phải sửa sổ tay trước" · **§6** đăng ký mọi đường dẫn | Sổ quy tắc `configs/quy_tac.yaml` + 7 script + 2 test mới | 9 tệp **mồ côi** §6 · QĐ 393 / 394 chưa có COPY_MANIFEST | Đăng ký §1 (Sổ quy tắc = loại mới, tầng 3) + §6 + COPY_MANIFEST | A |
| 6 | `check_docs.py` + `session_digest.py` (nhắc) — RPT-056 N8 thiết kế "**mở rộng 2 công cụ này, không tạo công cụ thứ ba**" | Claude tạo `scripts/quy_tac.py` riêng | **Trái chính thiết kế đã duyệt** (QĐ 390) | `check_docs` gọi `quy_tac.kiem_truong / kiem_memory / ngan_sach` (một nơi báo lỗi); `quy_tac.py` giữ làm thư viện + bias audit | A |
| 7 | `kiem_dau_vao` có **2 bản**: `khao_sat_xuoc.py` (sha registry) · `src/autoline/cong_gt.py` (cổng GT) | `ho_so_dau_vao.py` (sha + phân bố + cờ) — N10 thiết kế "**mở rộng kiem_dau_vao**" | **3 bản kiểm đầu vào** | `khao_sat_xuoc.kiem_dau_vao` gọi `ho_so_dau_vao.kiem_sha`; `cong_gt` giữ (khác việc: chấm GT) — ghi rõ ranh giới | A |
| 8 | `tra_cuu.py` (tra nhanh) · `kiem_ke.py` (kiểm kê từ khoá, QĐ 388) | `quan_he_code.py` (quan hệ code) · `nhat_ky_doc.py` (độ phủ) | Không trùng — 4 công cụ nối tiếp nhau nhưng chưa có thứ tự viết ở một chỗ | `/khao-sat` + AIMS §16.4 ghi chuỗi: tra_cuu → kiem_ke → quan_he_code → nhat_ky_doc → ho_so_dau_vao → kiem_trich_dan | A |
| 9 | **Lệnh `start`** (15 dòng) — kiểm test · git · 2 bảng | RPT-056 §I vòng tự kiểm bước 1: "`start` kiểm cơ chế nhắc / ngân sách / xung đột" | `start` **chưa chạy** `quy_tac.py` | Thêm 1 bước vào `start.md`: `python scripts/quy_tac.py` → báo trong khối SESSION START | A |
| 10 | **CLAUDE.md §1 điều 6** sổ cái: câu "vi phạm → test đỏ, hook chặn commit" **và** "(QĐ 275: chỉ cảnh báo, không đỏ, không chặn)" trong cùng đoạn | Pre-commit nay chặn khi test đỏ; test sổ cái vẫn chỉ cảnh báo | **Tự mâu thuẫn trong một đoạn** (có từ trước) | Bỏ phần "cách ghi cũ, tham khảo" — giữ 1 câu đúng thực tế | C (CLAUDE.md = hợp đồng Andy) |
| 11 | **Memory** (36 tệp, mục lục MEMORY.md) | Sổ quy tắc có dòng M01–M36 + test "memory phải đăng ký" | Hai danh sách memory — lệch khi thêm memory | Đã có test bắt lệch (`test_memory_that_dang_ky_du`) · ghi vào `end` 4e ✅ | — (đã xử lý) |
| 12 | **Thẻ nhắc AIMS §8.1** (6 điều) · dòng nhắc · CLAUDE.md · memory — cùng một luật ở 3–4 nơi | Sổ quy tắc đánh dấu `trung_voi` (11 nhóm trùng) | Luật lặp = nhấn quá mức (§H.1) | Rút: luật chỉ giữ ở CLAUDE.md + QĐ; thẻ / memory trỏ mã — danh sách 11 nhóm | C |
| 13 | **AIMS §15 vòng đời** — OPERATE chủ động, không thêm kiểm chứng (QĐ 381–383, CA-056) | Cổng G2 / G3 khi khảo sát | Nguy cơ **kiểm mãi quay lại** ở OPERATE | Đã giới hạn: chỉ bật khi gọi `/khao-sat` · trần 30 nguồn · thoát bằng `--ly-do` · bias audit đo "lần chặn" — theo dõi 5 phiên | — (theo dõi) |
| 14 | **AIMS §16 IPO × 5M** (QĐ 388) · `test_ipo_5m` | 6 dòng gate G1–G6 + mục bằng chứng ngược (kiem_trich_dan) | Hai mẫu báo cáo (15 ô 5M · 6 gate) chưa ghép | Mẫu notebook `_mau_ipo_5m.ipynb` thêm ô "Kết luận + Bằng chứng ngược + 6 gate" — một mẫu | A |
| 15 | Chủ đề "điều tra" — 9 quy tắc thận trọng ↔ 3 đi tiếp, **chưa có luật phân xử** | Sổ quy tắc phát hiện | Gốc dao động CA-056 ↔ CA-057 | Luật phân xử "tương xứng cỡ việc" (Tin #2567 mục 1) | **C** |
| 16 | Không đổi: Gold không train · v1.5 khoá · QĐ 374 chỉ LineVue · SRS / SAD / `src/autoline` | — | **Không xung đột** | — | — |

**Thứ tự đề xuất:** A1 → A3 → A2 → A5 → A9 (tài liệu khớp thực tế, AIMS v2.28) → A4 → A6 → A7 (gộp code trùng) → A8 · A14 (một chuỗi khảo sát) → toàn bộ test. C10 · C12 · C15 chờ Andy.

**Đã làm (Andy Tin #2572 "đồng ý làm ngay", phiên 66):** A1 §0 ✅ · A2 §8.3 cột tầng + dòng G ✅ · A3 §8.4 viết lại ✅ · A4 LVL chỉ đọc nối vào `chan_hanh_dong` ✅ (thử thật `Remove-Item D:\LineVue_Label\… -WhatIf` → chặn) · A5 §1 + §6 + COPY_MANIFEST QĐ 388–394 ✅ · A6 `check_docs.quy_tac_vi_pham()` ✅ · A7 `kiem_sha` dùng chung ✅ · A8 §16.4 chuỗi 8 bước ✅ · A9 `start` 5d ✅ · A14 mẫu notebook ô `ket-luan` ✅ → AIMS **v2.28**.
**Phát hiện thêm khi làm:** (17) AIMS §13.4 cũng dùng tên **K1–K4** (luật kế thừa LVL) — trùng 5 lớp → đổi **KT1–KT4** ✅ · (18) `session_digest.queue()` đếm việc XONG có chữ "CHỜ:" là việc chờ (nhắc sai, vượt ngân sách mỗi tin) → xét đầu ô trạng thái + test ✅ · (19) hook chặn nhầm khi văn bản tài liệu (có cả chữ lệnh git và đường dẫn LVL) nằm trong heredoc — giới hạn cũ đã ghi của `hook_guard`; cách làm: ghi script ra scratchpad (ghi §8.4).

## Giới hạn của báo cáo này
- Khảo sát cấu hình máy Andy tại 19/11; không kiểm cấu hình Claude Code trên máy khác.
- Hành vi bộ phân loại auto-mode của Anthropic: chỉ quan sát được (đã chặn `pip install`), không biết tiêu chí.
- Ước lượng "lượt" là ước, chưa đo.
- Không sửa code, quy định, cài đặt nào (đúng yêu cầu Tin #2542). Ngoại lệ ghi hồ sơ: 1 dòng hàng đợi PROJECT_STATUS (AIMS §11b).

## Quyết định chờ Andy
1. ~~Duyệt / sửa kiến trúc 6 tầng A–F + tầng G cắt ngang + §I ba nguồn sai lệch + Sổ quy tắc (một sổ).~~ **ĐÃ DUYỆT — QĐ 390 (Andy Tin #2554 "1 ok").**
2. ~~S2: giữ hay bỏ cho phép sẵn `git commit*` / `git add*`.~~ **ĐÃ QUYẾT — QĐ 391 (Andy Tin #2557 "khi nào cần commit claude báo andy"):** giữ cài đặt; Claude không tự commit, chủ động báo khi cần; ép bằng hook ở GĐ 1.
3. ~~Luật phân xử "hỏi ↔ làm".~~ **ĐÃ QUYẾT — QĐ 392 (Tin #2558).**
4. ~~Làm GĐ 1 ngay không.~~ **ĐÃ QUYẾT + ĐÃ LÀM — QĐ 392:** GĐ 1 xong 19/11 (hook PreToolUse + cờ duyệt · git pre-commit · AIMS K3 / K4 · dòng nhắc hàng đợi), thử thật bị chặn đúng. **Còn chờ Andy: GĐ 2–4 (duyệt riêng).** → GĐ 4 **QĐ 393** (Andy Tin #2567, phiên 66): phần máy xong (`configs/quy_tac.yaml` · `scripts/quy_tac.py` · test · digest 12.181 → 3.118 ký tự · bias audit trong `end`); rút / gộp quy định cụ thể chờ Andy duyệt danh sách (ALN-371). GĐ 2 / 3 = ALN-369 / 370 → **QĐ 394** (Andy Tin #2569): XONG phiên 66 — N4 · N5 · N6 · N7 · N10; nghiệm thu khảo sát xước ra lại đúng 4 / 4 mắt xích + 3 / 3 cờ dữ liệu; cổng Stop chặn "XONG" khi G2 0 / 15 (SC-20261119-11).

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v0.3 APPROVED | 2026-11-19 | **QĐ 390** — Andy Tin #2554 "1 ok": duyệt kiến trúc (chỉ quyết định 1); quyết định 2–4 còn chờ |
| v0.3 | 2026-11-19 | Andy Tin #2551 / #2552 "bổ sung": lồng tầng G vào §0 · §D (dòng 9–11) · §F.3 (N8 · N9 · N10) · §F.4 (gộp §H.8) · §G (3 ca mới) · **§I ba nguồn sai lệch** (Tin #2550) · dòng nhắc "[Đang chờ Andy]" kiểm = đúng · đính chính dòng phiên bản v0.2 · mục quyết định 4 điểm |
| v0.2 | 2026-11-19 | Andy Tin #2547: tích hợp ALN-361 → tầng G (§H) · rà lại memory / CLAUDE.md / thứ bậc / nạp ngữ cảnh / hook / check_docs (đo V0: ~31.000 ký tự tự nạp, "commit" lặp 12, **dòng nhắc hàng đợi sai mỗi tin**) · chuỗi 6 bias · phân loại kiểm bias · rủi ro bộ kiểm soát gây bias · đính chính F9 / S3 |
| v0.1 | 2026-11-19 | Phiên 65 — Andy Tin #2541 / #2542: khảo sát + tư vấn, chưa triển khai |
